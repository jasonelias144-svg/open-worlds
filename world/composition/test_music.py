import io
import struct
import unittest
from xml.etree import ElementTree as ET

import composition_music as music


def read_midi(data):
    """Independent format-0 reader; event positions are absolute ticks."""
    source = io.BytesIO(data)
    magic, size, kind, tracks, ppq = struct.unpack(">4sIHHH", source.read(14))
    assert (magic, size, kind, tracks) == (b"MThd", 6, 0, 1)
    magic, size = struct.unpack(">4sI", source.read(8))
    assert magic == b"MTrk"
    stream = io.BytesIO(source.read(size))
    assert source.read() == b""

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

    events, metadata, tick = [], {}, 0
    while stream.tell() < size:
        tick += size_vlq()
        opcode = byte()
        if opcode == 0xff:
            key = byte()
            metadata[key] = stream.read(size_vlq())
            if key == 0x2f:
                assert metadata[key] == b"" and stream.tell() == size
                return ppq, events, metadata, tick
        elif opcode == 0xc0:
            byte()
        elif opcode in (0x80, 0x90):
            events.append((tick, opcode, byte(), byte()))
        else:
            raise AssertionError(f"Unexpected MIDI opcode {opcode}")
    raise AssertionError("End of track missing")


class CompositionMusicTests(unittest.TestCase):
    def test_every_catalog_example_can_complete(self):
        self.assertEqual(music.CHALLENGES.keys(), music.EXAMPLES.keys())
        for slug, example in music.EXAMPLES.items():
            with self.subTest(slug=slug):
                self.assertEqual(music.validate_contribution(slug, example), example)
                rendered = music.render("The Quartet", [example])
                self.assertEqual(read_midi(rendered["mid"])[3], 7680)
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

    def test_title_and_tempo_validation(self):
        for title, tempo in [("", 96), ("Line\x00break", 96), ("Too quick", 301)]:
            with self.assertRaises(ValueError):
                music.render(title, [music.EXAMPLES["four-bar-theme"]], tempo)


if __name__ == "__main__":
    unittest.main()
