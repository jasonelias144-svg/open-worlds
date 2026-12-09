"""Create a one-record local shelf from the public operator guide."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path


def create_shelf(root):
    root.mkdir(mode=0o700, parents=True, exist_ok=False)
    (root / "data").mkdir()
    guide = Path(__file__).with_name("README.md").read_bytes()
    (root / "data" / "guide.gz").write_bytes(gzip.compress(guide, mtime=0))
    catalog = {
        "phases": [{"id": "desk", "title": "Composition desk"}],
        "records": [{"id": "guide", "title": "Composition Worlds operator guide",
                     "kind": "Guide", "phase": "desk", "name": "README.md",
                     "text": "data/guide.gz", "sha256": hashlib.sha256(guide).hexdigest()}],
        "course": [{"id": "guide", "section": "Starting at the desk"}],
        "jasonNotes": []
    }
    raw = json.dumps(catalog, ensure_ascii=False).encode("utf-8")
    (root / "catalog.json").write_bytes(raw)
    (root / "catalog.sha256").write_text(hashlib.sha256(raw).hexdigest() + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("new_directory", type=Path)
    create_shelf(parser.parse_args().new_directory)
