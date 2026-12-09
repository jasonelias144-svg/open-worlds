import io
import struct
import unittest
from xml.etree import ElementTree as ET

import composition_music as music


def read_tracks(data):
    """Decode the produced SMF using only the documented chunk/event grammar."""
    source = io.BytesIO(data)
    magic, size, kind, count, ppq = struct.unpack(">4sIHHH", source.read(14))
    assert magic == b"MThd" and size == 6
    tracks = []
    for _ in range(count):
        magic, size = struct.unpack(">4sI", source.read(8))
        assert magic == b"MTrk"
        tracks.append(read_track(io.BytesIO(source.read(size)), size))
    assert not source.read()
    return kind, ppq, tracks


def read_track(stream, size):
    def byte():
        return stream.read(1)[0]

    def size_vlq():
        value = 0
        for _ in range(4):
            current = byte()
            value = (value << 7) + (current & 127)
            if current < 128:
                return value
        raise AssertionError("Malformed MIDI delta")

    events, metadata, programs, tick = [], {}, [], 0
    while stream.tell() < size:
        tick += size_vlq()
        opcode = byte()
        if opcode == 0xff:
            key = byte()
            metadata[key] = stream.read(size_vlq())
            if key == 0x2f:
                assert metadata[key] == b"" and stream.tell() == size
                return events, metadata, programs, tick
        elif opcode & 0xf0 == 0xc0:
            programs.append((tick, opcode & 15, byte()))
        elif opcode & 0xf0 in (0x80, 0x90):
            events.append((tick, opcode, byte(), byte()))
        else:
            raise AssertionError(f"Unexpected MIDI opcode {opcode}")
    raise AssertionError("End of track missing")


def read_midi(data):
    kind, ppq, tracks = read_tracks(data)
    assert kind == 0 and len(tracks) == 1
    events, metadata, _programs, tick = tracks[0]
    return ppq, events, metadata, tick


class CompositionMusicTests(unittest.TestCase):
    def test_every_catalog_example_can_complete(self):
        self.assertEqual(music.CHALLENGES.keys(), music.EXAMPLES.keys())
        for slug, example in music.EXAMPLES.items():
            with self.subTest(slug=slug):
                self.assertEqual(music.validate_contribution(slug, example), example)
                state = music.assess(slug, [example])
                self.assertTrue(state["complete"])
                rendered = music.render("The Quartet", [example], challenge=slug, complete=True)
                kind, ppq, tracks = read_tracks(rendered["mid"])
                self.assertEqual(ppq, 480)
                self.assertEqual(kind, int(slug == "string-quartet"))
                self.assertTrue(all(t[3] == (7680 if slug in music.LEGACY else 1920) for t in tracks))
                ET.fromstring(rendered["svg"])

    def test_meter_and_challenge_failures(self):
        malformed = ["C4/1", "C4/4 | C4/1 | C4/1 | C4/1", "C4/1. | D4/1 | D4/1 | D4/1",
                     "C4/3 | C4/1 | C4/1 | C4/1", "A8/1 | C4/1 | C4/1 | C4/1"]
        for text in malformed + ["R/1 | R/1 | R/1 | R/1", "C4/1 | D4/1 | E4/1 | F4/1"]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                music.validate_contribution("four-bar-theme", text)
        with self.assertRaises(ValueError):
            music.validate_contribution("question-answer", "C4/4 D4/4 E4/2 | D4/1 | E4/1 | F4/1")
        with self.assertRaises(ValueError):
            music.validate_contribution("rhythmic-variation", "C4/2 E4/2 | D4/1 | C4/2 F4/2 | F4/1")

    def test_two_contributions_have_eight_exact_bars_and_timed_notes(self):
        phrase = music.validate_contribution(
            "four-bar-theme", " | r/2 c4/4. d4/8 | f#4/2 a4/4 g4/4 | f4/2 r/2 | r/1 | ")
        self.assertEqual(phrase, "R/2 C4/4. D4/8 | F#4/2 A4/4 G4/4 | F4/2 R/2 | R/1")
        files = music.render("Q & A", [phrase, "Bb4/2 C5/2 | A4/2 E4/2 | G4/1 | R/1"], tempo=120)
        ppq, events, metadata, end = read_midi(files["mid"])
        self.assertEqual(ppq, 480)
        self.assertEqual(metadata[0x03], b"Q & A")
        self.assertEqual(metadata[0x58], bytes((4, 2, 24, 8)))
        self.assertEqual(int.from_bytes(metadata[0x51], "big"), 500000)
        self.assertEqual(end, 15360)
        self.assertEqual([(t, p) for t, status, p, vel in events if status == 0x90 and vel],
                         [(960, 60), (1680, 62), (1920, 66), (2880, 69), (3360, 67), (3840, 65),
                          (7680, 70), (8640, 72), (9600, 69), (10560, 64), (11520, 67)])
        self.assertEqual([(t, p) for t, status, p, _ in events if status == 0x80],
                         [(1680, 60), (1920, 62), (2880, 66), (3360, 69), (3840, 67), (4800, 65),
                          (8640, 70), (9600, 72), (10560, 69), (11520, 64), (13440, 67)])
        tree = ET.fromstring(files["svg"])
        tags = {"s": "http://www.w3.org/2000/svg"}
        self.assertEqual(tree.find("s:title", tags).text, "Q & A")
        desc = tree.find("s:desc", tags).text
        self.assertEqual(desc.count("|"), 7)
        self.assertIn("Bb4/2", desc)
        self.assertEqual(len(tree.findall(".//s:ellipse", tags)), 11)

    def test_accidentals_reset_at_barline_and_cancel_inside_bar(self):
        phrase = "F#4/4 F#4/4 F4/2 | F#4/1 | F4/1 | F4/1"
        tree = ET.fromstring(music.render("Change", [phrase])["svg"])
        labels = [v.text for v in tree.iter("{http://www.w3.org/2000/svg}text")]
        self.assertEqual(labels.count("♯"), 2)
        self.assertEqual(labels.count("♮"), 1)

    def test_open_score_appends_and_revises_middle_bars(self):
        entries = ["C4/1 | D4/1 | G4/1", "@2: E4/1", "@4: A4/1", "B4/1"]
        self.assertEqual(music.assess("open-score", entries), {
            "bars": 5, "parts": {"Solo": 5}, "mood": "", "complete": True, "issues": []})
        self.assertEqual(music.notation_by_part("open-score", entries), {"Solo": "C4/1 | E4/1 | G4/1 | A4/1 | B4/1"})
        self.assertEqual(music.validate_contribution("open-score", "@02:  e4/1"), "@2: E4/1")
        events = read_midi(music.render("Changing", entries, challenge="open-score")["mid"])[1]
        self.assertEqual([p for _, op, p, _ in events if op == 0x90], [60, 64, 67, 69, 71])
        self.assertEqual(music.assess("chosen-mood", [])["parts"], {"Solo": 0})
        for slug in ("happy-music", "sad-music", "chosen-mood"):
            self.assertFalse(music.assess(slug, [])["complete"])
        self.assertEqual(music.assess("chosen-mood", ["Mood: Curious & hopeful\nC4/1", "F4/1"])["mood"],
                         "Curious & hopeful")
        for slug, edits in [
            ("open-score", ["@0: C4/1"]), ("open-score", ["@2: C4/1"]),
            ("chosen-mood", ["G4/1"]), ("chosen-mood", ["Mood: Sunny\nG4/1", "Mood: Dark\nD4/1"]),
            ("open-score", [" | ".join(["C4/1"] * 17)]),
            ("open-score", [" | ".join(["C4/1"] * 16)] * 16 + ["C4/1"]),
        ]:
            with self.subTest(slug=slug, edits=edits[-1:]), self.assertRaises(ValueError):
                music.assess(slug, edits)

    def test_original_unnamed_api_accepts_existing_long_four_bar_pieces(self):
        original = music.EXAMPLES["four-bar-theme"]
        bodies = [original] * 65
        expected = music.render("Long suite", bodies, challenge="four-bar-theme")["mid"]
        self.assertEqual(music.render("Long suite", bodies)["mid"], expected)
        with self.assertRaises(ValueError):
            music.assess("open-score", bodies)

    def test_quartet_tracks_align_and_revisions_preserve_other_parts(self):
        entries = ["violin i: G3/1 | A3/1", "Cello: C2/1", "Cello @1: D2/1",
                   "Viola: R/2 C4/2", "Violin II: D4/1 | R/1"]
        state = music.assess("string-quartet", entries)
        self.assertEqual(state["parts"], {"Violin I": 2, "Violin II": 2, "Viola": 1, "Cello": 1})
        self.assertFalse(state["complete"])
        self.assertTrue(state["issues"])
        draft = music.render("In progress", entries, challenge="string-quartet")
        with self.assertRaises(ValueError):
            music.render("Premature", entries, challenge="string-quartet", complete=True)
        self.assertIn("Unwritten", draft["svg"].decode())
        completed = entries + ["Viola: D4/1\nCello @2: G2/1"]
        close = music.render("Finished", completed, 120, challenge="string-quartet", complete=True)
        self.assertTrue(music.assess("string-quartet", completed)["complete"])
        for data in (draft, close):
            kind, ppq, tracks = read_tracks(data["mid"])
            self.assertEqual((kind, ppq, len(tracks)), (1, 480, 5))
            self.assertTrue(all(t[3] == 3840 for t in tracks))
            self.assertEqual(tracks[0][0], [])
            self.assertEqual(tracks[0][1][0x58], bytes((4, 2, 24, 8)))
            for ch, (events, meta, progs, _end) in enumerate(tracks[1:]):
                self.assertEqual(meta[3].decode(), ["Violin I", "Violin II", "Viola", "Cello"][ch])
                self.assertEqual(progs, [(0, ch, [40, 40, 41, 42][ch])])
                self.assertTrue(all((status & 15) == ch for _, status, _, _ in events))
                starts = [(t, p) for t, op, p, _ in events if op >> 4 == 9]
                ends = [(t, p) for t, op, p, _ in events if op >> 4 == 8]
                self.assertEqual(len(starts), len(ends))
                self.assertTrue(all(p == q and b > a for (a,p),(b,q) in zip(starts, ends)))
                expected = [[(0,55),(1920,57)], [(0,62)], [(960,60)], [(0,38)]][ch]
                if data is close and ch in (2, 3):
                    expected.append((1920, [62,43][ch-2]))
                self.assertEqual(starts, expected)
        self.assertEqual(int.from_bytes(read_tracks(close["mid"])[2][0][1][0x51], "big"), 500000)
        self.assertNotIn("Unwritten", close["svg"].decode())

    def test_quartet_range_incomplete_and_artifact_pagination(self):
        for body in ["Violin I: F#3/1", "Viola: F6/1", "Cello: B1/1", "Violin I: F7/1",
                     "Piano: C4/1", "Violin II: D4/1\nViolin II: A4/1", "Cello @2: C3/1"]:
            with self.subTest(body=body), self.assertRaises(ValueError):
                music.assess("string-quartet", [body])
        self.assertFalse(music.assess("string-quartet", ["Violin I: G3/1"])["complete"])
        self.assertFalse(music.assess("string-quartet", [music.EXAMPLES["string-quartet"], "Cello @1: R/1"])["complete"])
        parts = ["Violin I: E7/1", "Violin II: F#4/4 F4/4 Bb4/2", "Viola: E6/1", "Cello: C2/1"]
        files = music.render("High & low", parts*5, challenge="string-quartet", complete=True)
        self.assertEqual(set(files), {"mid","svg","page-001.svg","page-002.svg"})
        ns = "{http://www.w3.org/2000/svg}"
        for key, measure_count in (("svg",5),("page-001.svg",4),("page-002.svg",1)):
            svg = ET.fromstring(files[key])
            marks = [x.text for x in svg.iter(ns+"text")]
            self.assertEqual(len([x for x in marks if x.startswith("Bar ")]), measure_count)
            for sign in ["♯", "♮", "♭"]:
                self.assertEqual(marks.count(sign), measure_count)
            clefs = [x.text for x in svg.iter(ns+"title")]
            for label in ("Treble clef", "Alto clef", "Bass clef"):
                self.assertIn(label, clefs)
        self.assertIn("Bars 5–5 of 5", files["page-002.svg"].decode())
        solo = music.render("Nine", [" | ".join(["F4/1"]*9)], challenge="open-score")
        self.assertIn("page-002.svg", solo)

    def test_title_and_tempo_validation(self):
        for title, tempo in [("", 96), ("Line\x00break", 96), ("Too quick", 301)]:
            with self.assertRaises(ValueError):
                music.render(title, [music.EXAMPLES["four-bar-theme"]], tempo)


if __name__ == "__main__":
    unittest.main()
