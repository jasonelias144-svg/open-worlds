"""Read a complete private snapshot through the participant interface and verify its files.

Usage: python verify_history_library.py /path/to/approved/history [--page-size 32768]
The JSON result contains only aggregate measurements and the snapshot hash.
"""
import argparse
import hashlib
import json
from pathlib import Path

from composition_library import HistoryLibrary


def check_walk(lib, route):
    seen = []
    offset = 0
    while offset is not None:
        page = lib.browse(route, offset, limit=17)
        seen.extend(r["id"] for r in page["items"])
        offset = page["next"]
    return seen


def verify(root, size=32768):
    lib = HistoryLibrary(root)
    records = check_walk(lib, "chronology")
    notes = check_walk(lib, "notes")
    course = check_walk(lib, "guided")
    if course != ["history/" + stop["id"] for stop in lib.catalog["course"]]:
        raise ValueError("Guided route changed")
    if len(set(records)) != len(lib.catalog["records"]) or len(set(notes)) != len(lib.catalog["jasonNotes"]):
        raise ValueError("Incomplete catalog route")
    pages = 0
    text_bytes = 0
    assets = 0
    original_bytes = 0
    for key in records + notes:
        r = lib.by_id[key]
        digest = hashlib.sha256()
        offset = 0
        last = 0
        while offset is not None:
            page = lib.read(key, offset, limit=size)
            if page["offset"] != last:
                raise ValueError("Unexpected page offset")
            raw = page["text"].encode()
            text_bytes += len(raw)
            digest.update(raw)
            pages += 1
            last = page["offset"] + len(page["text"])
            offset = page["next"]
            if offset != (last if last < page["total"] else None):
                raise ValueError("Incomplete page")
        if digest.hexdigest() != r["sha256"]:
            raise ValueError("Page reconstruction mismatch")
        name, raw = lib.file(key, original=True)
        digest = hashlib.sha256(raw).hexdigest()
        expected = lib.entries[key].get("assetSha256", r["sha256"])
        if digest != expected or name != r["name"]:
            raise ValueError("Original file mismatch")
        if r["has_original"]:
            assets += 1
            original_bytes += len(raw)
    return {"source": "public-external-common-project-history", "snapshot_sha256": lib.snapshot_sha256,
            "records": len(records), "notes": len(notes), "phases": len(lib.phases), "guided_stops": len(course),
            "full_readbacks": len(records) + len(notes), "reader_pages": pages, "page_code_points": size,
            "verified_text_and_note_bytes": text_bytes, "separate_originals": assets,
            "verified_separate_original_bytes": original_bytes}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--page-size", type=int, default=32768)
    args = parser.parse_args()
    print(json.dumps(verify(args.snapshot, args.page_size), indent=2))
