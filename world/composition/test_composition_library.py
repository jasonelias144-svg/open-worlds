import gzip
import hashlib
import json
import tempfile
import struct
import unittest
from pathlib import Path

from composition_library import HistoryLibrary


class HistoryLibraryTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for name in ["data", "files"]:
            (self.root / name).mkdir()
        self.text = "\ufeffFirst 𝄞 note.\r\n" + "A" * 5001 + "Across the final bar.\n"
        raw = self.text.encode()
        self.asset = b"an original fixture"
        self.record = {"id": "song", "name": "score.pdf", "phase": "early", "title": "Reading a score",
                       "kind": "Score", "text": "data/score.bin", "sha256": hashlib.sha256(raw).hexdigest(),
                       "asset": "files/score.pdf", "assetSha256": hashlib.sha256(self.asset).hexdigest()}
        self.catalog = {"phases": [{"id": "early", "title": "Beginnings"}],
                        "course": [{"id": "song", "section": "Opening", "remark": ""},
                                   {"id": "song", "section": "Return", "remark": ""}],
                        "records": [self.record], "jasonNotes": [
                            {"id": "note", "title": "A marginal note", "quote": "A shared observation.",
                             "phases": ["early"]}]}
        self.textfile = self.root / self.record["text"]
        self.textfile.write_bytes(gzip.compress(raw))
        (self.root / self.record["asset"]).write_bytes(self.asset)
        (self.root / "files/not-catalogued.txt").write_text("not part of the edition")
        self.library = self.open()

    def open(self):
        raw = json.dumps(self.catalog).encode()
        (self.root / "catalog.json").write_bytes(raw)
        (self.root / "catalog.sha256").write_text(hashlib.sha256(raw).hexdigest())
        return HistoryLibrary(self.root)

    def test_full_search_unicode_pages_and_binary_export(self):
        result = self.library.search("the FINAL bar.")
        hit, = result["items"]
        self.assertEqual(self.text[hit["match_offset"]:][:13], "the final bar")
        page = self.library.read(hit["id"], limit=247)
        text = page["text"]
        while page["next"] is not None:
            page = self.library.read(hit["id"], page["next"], 247)
            text += page["text"]
        self.assertEqual(text, self.text)
        self.assertEqual(self.library.file(hit["id"], original=True), ("score.pdf", self.asset))
        self.assertEqual(self.library.file(hit["id"]), ("score.pdf.txt", self.text.encode()))

    def test_catalog_scope_and_distinct_routes(self):
        self.assertEqual(self.library.browse()["total"], 1)
        self.assertEqual(self.library.browse("guided")["total"], 2)
        self.assertEqual(self.library.browse("guided", 1)["items"][0]["section"], "Return")
        self.assertEqual(self.library.read("note/note")["text"], "A shared observation.")
        self.assertEqual(self.library.search("not part of the edition")["total"], 0)
        for key in ("files/not-catalogued.txt", "../catalog.json", "history/not-catalogued"):
            with self.assertRaises(ValueError):
                self.library.file(key, True)
        for offset, limit in ((-1, 2), (0, 65537), (True, 2)):
            with self.assertRaises(ValueError):
                self.library.read("history/song", offset, limit)

    def test_index_and_plain_reader_agree_and_reject_mismatch(self):
        # Generate the edition's index layout for one small source.
        text = self.text.lower()
        codes = set()
        for i in range(len(text) - 3):
            word = text[i:i + 4]
            if not word.isascii() or "\n" in word or "\r" in word:
                continue
            a, b, c, d = map(ord, word)
            codes.add(a << 21 | b << 14 | c << 7 | d)
        codes = sorted(codes)
        body = b"".join(struct.pack("<I", c) for c in codes) + b"\1" * len(codes)
        index = (b"HIST4G1\x00" + struct.pack("<II", 1, len(codes)) + self.library.inventory
                 + hashlib.sha256(body).digest() + body)
        queries = ("the final bar", "a shared observation", "𝄞", "impossible")
        expected = [self.library.search(q) for q in queries]
        (self.root / "search-index.bin").write_bytes(gzip.compress(index))
        # Snapshot paths are immutable in production. Drop the cached absence from
        # this temporary test that created its index in the same directory.
        from composition_library import _word_index
        _word_index.cache_clear()
        self.library = self.open()
        self.assertEqual([self.library.search(q) for q in queries], expected)
        (self.root / "search-index.bin").write_bytes(gzip.compress(index[:-1]))
        _word_index.cache_clear()
        with self.assertRaisesRegex(ValueError, "different edition|damaged"):
            self.open().search("final bar")

    def test_detect_corruption_before_read(self):
        self.textfile.write_bytes(gzip.compress(b"altered"))
        with self.assertRaisesRegex(ValueError, "integrity"):
            self.library.read("history/song")
        self.record["text"] = "../catalog.json"
        with self.assertRaisesRegex(ValueError, "catalog path"):
            self.open().read("history/song")
        self.record["text"] = "data/score.bin"
        self.textfile.unlink()
        self.textfile.symlink_to(self.root / "catalog.json")
        with self.assertRaisesRegex(ValueError, "outside"):
            self.open().file("history/song")


if __name__ == "__main__":
    unittest.main()
