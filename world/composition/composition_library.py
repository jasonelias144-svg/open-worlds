"""Participant-side access to a curated, owner-private project history snapshot."""

import gzip
import hashlib
import json
import re
import struct
from functools import lru_cache
from pathlib import Path

SOURCE = "public-external-common-project-history"


def _page(offset, limit, maximum):
    if type(offset) is not int or offset < 0:
        raise ValueError("Offset must be a nonnegative integer")
    if type(limit) is not int or not 1 <= limit <= maximum:
        raise ValueError(f"Limit must be between 1 and {maximum}")


def _slice(rows, offset, limit):
    total = len(rows)
    return {"items": list(rows[offset:offset + limit]), "offset": offset, "total": total,
            "next": offset + limit if offset + limit < total else None, "source": SOURCE}


def _verified(raw, expected):
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError("Library file failed its catalog integrity check")
    return raw


@lru_cache(maxsize=1)
def _word_index(path, inventory, count):
    """Use the existing History Room four-character index when it matches this edition."""
    if not path.is_file():
        return None
    with gzip.open(path, "rb") as f:
        data = f.read()
    if data[:8] != b"HIST4G1\x00" or len(data) < 80:
        raise ValueError("Invalid history search index")
    rows, terms = struct.unpack_from("<II", data, 8)
    width = (rows + 7) // 8
    if (rows != count or inventory != data[16:48] or len(data) != 80 + terms * (4 + width)
            or hashlib.sha256(memoryview(data)[80:]).digest() != data[48:80]):
        raise ValueError("History search index belongs to a different edition or is damaged")
    return data, terms, width


def _candidates(index, query):
    if not index or not query.isascii() or len(query) < 4 or "\n" in query or "\r" in query:
        return None
    data, terms, width = index
    allowed = (1 << (8 * width)) - 1
    q = query.lower().encode("ascii")
    for gram in {q[i:i + 4] for i in range(len(q) - 3)}:
        a, b, c, d = gram
        key = (a << 21) | (b << 14) | (c << 7) | d
        lo, hi = 0, terms
        while lo < hi:
            mid = (lo + hi) // 2
            if struct.unpack_from("<I", data, 80 + mid * 4)[0] < key:
                lo = mid + 1
            else:
                hi = mid
        if lo == terms or struct.unpack_from("<I", data, 80 + lo * 4)[0] != key:
            return 0
        pos = 80 + 4 * terms + lo * width
        allowed &= int.from_bytes(data[pos:pos + width], "little")
        if not allowed:
            break
    return allowed


class HistoryLibrary:
    """Offsets address Unicode code points and can be passed back without change."""

    def __init__(self, root):
        self.root = Path(root).resolve(strict=True)
        encoded = (self.root / "catalog.json").read_bytes()
        wanted = (self.root / "catalog.sha256").read_text().strip()
        self.catalog = json.loads(_verified(encoded, wanted))
        self.snapshot_sha256 = wanted
        self.phases = {p["id"]: p for p in self.catalog["phases"]}
        self.entries = {}
        for r in self.catalog["records"]:
            self._add("history/" + r["id"], r)
        for n in self.catalog["jasonNotes"]:
            quote = n["quote"]
            self._add("note/" + n["id"], {
                "title": n["title"], "phase": n["phases"][0], "kind": "Notes from Jason",
                "name": n["id"] + ".txt", "quote": quote,
                "sha256": hashlib.sha256(quote.encode()).hexdigest(),
                "edition": n.get("source", "Notes from Jason"),
            })
        self.by_id = {key: self._entry(key) for key in self.entries}
        order = {key: n for n, key in enumerate(self.phases)}
        books = [r for key, r in self.by_id.items() if key.startswith("history/")]
        self.routes = {
            "chronology": sorted(books, key=lambda r: order[r["phase"]]),
            "guided": [dict(self.by_id["history/" + stop["id"]], section=stop["section"],
                            remark=stop.get("remark", "")) for stop in self.catalog["course"]],
            "notes": [r for key, r in self.by_id.items() if key.startswith("note/")],
        }
        self.inventory = hashlib.sha256(json.dumps(
            [[r["id"], r["text"], r["sha256"]] for r in self.catalog["records"]],
            ensure_ascii=False, separators=(",", ":")).encode()).digest()
        self._read_text = lru_cache(maxsize=2)(self._decode)
        self._search = lru_cache(maxsize=32)(self._matches)

    def _add(self, key, record):
        if key in self.entries or record["phase"] not in self.phases:
            raise ValueError("Catalog contains a duplicate source or unknown phase")
        if Path(record["name"]).name != record["name"] or record["name"] in ("", ".", ".."):
            raise ValueError("Invalid catalog export name")
        self.entries[key] = record

    def _entry(self, key):
        r = self.entries[key]
        phase = self.phases[r["phase"]]
        return {"id": key, "title": r["title"], "kind": r["kind"], "name": r["name"],
                "phase": r["phase"], "phase_title": phase["title"], "date": phase.get("date", ""),
                "sha256": r["sha256"], "has_original": bool(r.get("asset")),
                "provenance": r.get("edition", "")}

    def _record(self, source_id):
        if not isinstance(source_id, str) or source_id not in self.entries:
            raise ValueError("Unknown library source")
        return self.entries[source_id]

    def _catalog_file(self, relative, directory):
        path = Path(relative)
        if len(path.parts) != 2 or path.parts[0] != directory:
            raise ValueError("Invalid catalog path")
        p = self.root / path
        if p.resolve(strict=True).parent != self.root / directory:
            raise ValueError("Catalog file is outside the admitted directory")
        return p

    def _decode(self, source_id):
        r = self._record(source_id)
        if "quote" in r:
            return r["quote"]
        with gzip.open(self._catalog_file(r["text"], "data"), "rb") as source:
            return _verified(source.read(), r["sha256"]).decode("utf-8")

    def browse(self, route="chronology", offset=0, limit=12):
        _page(offset, limit, 100)
        if route not in self.routes:
            raise ValueError("Choose chronology, guided or notes")
        return {**_slice(self.routes[route], offset, limit), "route": route}

    def read(self, source_id, offset=0, limit=1600):
        _page(offset, limit, 65536)
        self._record(source_id)
        text = self._read_text(source_id)
        return {**self.by_id[source_id], "text": text[offset:offset + limit],
                "source": SOURCE, "total": len(text), "offset": offset,
                "next": offset + limit if offset + limit < len(text) else None}

    def _matches(self, query):
        # Literal case-insensitive searching retains offsets in the original text.
        # The shared index folds ASCII in every four-character window. Restrict
        # ASCII queries to those same case pairs; Unicode queries use the full reader.
        flags = re.IGNORECASE | (re.ASCII if query.isascii() else 0)
        pattern = re.compile(re.escape(query), flags)
        count = len(self.catalog["records"])
        index = _word_index(self.root / "search-index.bin", self.inventory, count)
        candidates = _candidates(index, query)
        hits = []
        for row, (key, r) in enumerate(self.by_id.items()):
            title_match = bool(pattern.search(r["title"]) or pattern.search(r["name"]))
            if row < count and candidates is not None and not ((1 << row) & candidates) and not title_match:
                continue
            text = self._read_text(key)
            match = pattern.search(text)
            if title_match or match:
                pos = match.start() if match else 0
                start = max(0, pos - 75)
                hits.append((not title_match, {**r, "match_offset": pos, "excerpt_offset": start,
                                              "excerpt": text[start:pos + 200]}))
        hits.sort(key=lambda pair: pair[0])
        return [r for _, r in hits]

    def search(self, query, offset=0, limit=12):
        _page(offset, limit, 100)
        if not isinstance(query, str) or not 1 <= len(query.strip()) <= 180:
            raise ValueError("Enter a word or phrase of 1 to 180 characters")
        return {**_slice(self._search(query.strip()), offset, limit), "query": query.strip()}

    def file(self, source_id, original=False):
        if type(original) is not bool:
            raise ValueError("original must be a boolean")
        r = self._record(source_id)
        if original and r.get("asset"):
            raw = self._catalog_file(r["asset"], "files").read_bytes()
            return r["name"], _verified(raw, r["assetSha256"])
        name = r["name"] if not r.get("asset") else r["name"] + ".txt"
        return name, self._read_text(source_id).encode("utf-8")
