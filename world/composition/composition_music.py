"""Compose four-bar, monophonic contributions and export a joined treble score.

Use C4/4 for middle C as a quarter note, F#4/8 for an eighth, and R/2 for a
half rest. A dot adds half the written duration (G4/4.). Separate bars with |.
Each contribution has four full bars in 4/4 and at least five sounding notes.
The studio accepts C3 through C6. MIDI and SVG need no installed fonts,
notation libraries, synthesizer or network to encode the score.
"""
from dataclasses import dataclass
import re
import struct
import xml.etree.ElementTree as ET


CHALLENGES = {
    "four-bar-theme": "Write a four-bar theme in 4/4 using at least two different pitches.",
    "question-answer": "Write a two-bar question and a two-bar answer. End the answer on the opening pitch and visit a different pitch along the way.",
    "rhythmic-variation": "In bar three, return to the first sounding pitch of bar one with a different pattern of durations or rests.",
}
EXAMPLES = {
    "four-bar-theme": "C4/4 D4/4 E4/4 G4/4 | G4/2 R/4 E4/4 | F4/4 E4/4 D4/2 | C4/1",
    "question-answer": "D4/4 F4/4 A4/2 | C5/4 Bb4/4 A4/2 | G4/4 E4/4 F4/2 | E4/2 D4/2",
    "rhythmic-variation": "E4/4 G4/4 A4/2 | G4/2 D4/2 | E4/8 E4/8 G4/4 A4/4 R/4 | E4/1",
}
TOKEN = re.compile(r"([A-Ga-g](?:#|b)?[3-6]|[Rr])/(1|2|4|8|16)(\.?)\Z")
SCALE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
TPQ = 480
BAR = 4 * TPQ
INK = "#192f32"


@dataclass(frozen=True)
class Note:
    label: str
    denominator: int
    dotted: bool
    pitch: int | None
    step: int | None
    accidental: int

    @property
    def ticks(self):
        length = BAR // self.denominator
        return length + (length // 2 if self.dotted else 0)

    @property
    def token(self):
        return f"{self.label}/{self.denominator}" + ("." if self.dotted else "")


def _note(token):
    match = TOKEN.fullmatch(token)
    if not match:
        raise ValueError(f"Invalid note {token!r}. Try C4/4, F#4/8 or R/2.")
    name, denominator, dot = match.groups()
    name = name[0].upper() + name[1:]
    if name == "R":
        return Note("R", int(denominator), bool(dot), None, None, 0)
    octave = int(name[-1])
    accidental = {"#": 1, "b": -1, "": 0}[name[1:-1]]
    pitch = (octave + 1) * 12 + SCALE[name[0]] + accidental
    step = 7 * octave + "CDEFGAB".index(name[0])
    if not 48 <= pitch <= 84 or not 21 <= step <= 42:
        raise ValueError("Use pitches in the treble desk range C3 to C6.")
    return Note(name, int(denominator), bool(dot), pitch, step, accidental)


def _parse(text):
    if not isinstance(text, str) or len(text) > 1024:
        raise ValueError("Enter four bars of notes, up to 1,024 characters.")
    fields = text.strip().removeprefix("|").removesuffix("|").split("|")
    if len(fields) != 4:
        raise ValueError("A contribution has exactly four bars, separated by |.")
    bars = []
    for index, field in enumerate(fields, 1):
        bar = [_note(t) for t in field.split()]
        if sum(n.ticks for n in bar) != BAR:
            raise ValueError(f"Bar {index} must fill exactly four quarter-note beats.")
        bars.append(bar)
    if sum(n.pitch is not None for bar in bars for n in bar) < 5:
        raise ValueError("Use at least five sounding notes across the four complete bars.")
    return bars


def validate_contribution(challenge, text):
    """Check meter and the chosen exercise, returning normalized score notation."""
    if challenge not in CHALLENGES:
        raise ValueError("Choose a music exercise from the catalog.")
    bars = _parse(text)
    pitches = [[n.pitch for n in bar if n.pitch is not None] for bar in bars]
    all_pitches = [p for bar in pitches for p in bar]
    if challenge in ("four-bar-theme", "question-answer") and len(set(all_pitches)) < 2:
        raise ValueError("Use at least two different sounding pitches for this exercise.")
    if challenge == "question-answer":
        first, second = pitches[0] + pitches[1], pitches[2] + pitches[3]
        if not first or not second or first[0] != second[-1]:
            raise ValueError("Sound both halves and end the answer on the opening pitch.")
    if challenge == "rhythmic-variation":
        rhythms = [[(n.ticks, n.pitch is None) for n in bar] for bar in bars]
        if not pitches[0] or not pitches[2] or pitches[0][0] != pitches[2][0] or rhythms[0] == rhythms[2]:
            raise ValueError("Return to the opening pitch in bar three and change its rhythm.")
    return " | ".join(" ".join(n.token for n in bar) for bar in bars)


def _vlq(n):
    data = [n & 127]
    n >>= 7
    while n:
        data.append(128 | (n & 127))
        n >>= 7
    return bytes(reversed(data))


def _midi(title, bars, tempo):
    name = title.encode("utf-8")
    track = bytearray(b"\x00\xff\x03" + _vlq(len(name)) + name)
    track.extend(b"\x00\xff\x51\x03" + round(60_000_000 / tempo).to_bytes(3, "big"))
    track.extend(b"\x00\xff\x58\x04\x04\x02\x18\x08")  # 4/4 time
    track.extend(b"\x00\xc0\x00")  # acoustic grand piano, MIDI channel 1
    after = 0
    for bar in bars:
        for n in bar:
            if n.pitch is None:
                after += n.ticks
            else:
                track.extend(_vlq(after) + bytes((0x90, n.pitch, 82)))
                track.extend(_vlq(n.ticks) + bytes((0x80, n.pitch, 0)))
                after = 0
    track.extend(_vlq(after) + b"\xff\x2f\x00")
    return b"MThd" + struct.pack(">IHHH", 6, 0, 1, TPQ) + b"MTrk" + struct.pack(">I", len(track)) + track


def _element(parent, tag, **attrs):
    return ET.SubElement(parent, tag, {k.replace("_", "-"): str(v) for k, v in attrs.items()})


def _line(parent, x1, y1, x2, y2, width=1):
    _element(parent, "line", x1=x1, y1=y1, x2=x2, y2=y2, stroke=INK, stroke_width=width)


def _text(parent, x, y, value, size):
    _element(parent, "text", x=x, y=y, font_size=size, fill=INK).text = value


def _rest(group, n):
    # Coordinates are relative to the middle staff line.
    if n.denominator <= 2:
        _element(group, "rect", x=-5, y=-10 if n.denominator == 1 else -4,
                 width=10, height=4)
    elif n.denominator == 4:
        _element(group, "path", d="M -3,-13 L 5,-6 L 0,0 L 5,7 Q -8,2 -1,14 Q -10,8 -2,3 L -5,-2 L 0,-7 Z")
    else:
        flags = 1 if n.denominator == 8 else 2
        for j in range(flags):
            v = -6 + 7*j
            _element(group, "circle", cx=-2-j, cy=v, r=2.8)
            _element(group, "path", d=f"M {-2-j},{v} Q 1,{v+4} 5,{v-2}",
                     fill="none", stroke=INK, stroke_width=1.4)
        _line(group, 5, -8, 0, 7+(flags-1)*7, 1.6)


def _symbol(parent, n, x, bottom, previous):
    y = bottom - 20 if n.step is None else bottom - 5*(n.step - 30)
    g = _element(parent, "g", transform=f"translate({x:g} {y})", fill=INK)
    _element(g, "title").text = n.token
    if n.pitch is None:
        _rest(g, n)
    else:
        for step in range(28, n.step-1, -2) if n.step < 30 else range(40, n.step+1, 2):
            dy = 5*(n.step-step)
            _line(g, -8, dy, 8, dy)
        if n.accidental != previous.get(n.step, 0):
            _text(g, -17, 4, {1: "♯", -1: "♭", 0: "♮"}[n.accidental], 15)
        previous[n.step] = n.accidental
        hollow = n.denominator <= 2
        _element(g, "ellipse", cx=0, cy=0, rx=6, ry=3.7, transform="rotate(-18)",
                 fill="white" if hollow else INK, stroke=INK, stroke_width=1.6)
        if n.denominator > 1:
            up = n.step < 34
            side, end, toward = (5, -28, 1) if up else (-5, 28, -1)
            _line(g, side, 0, side, end, 1.5)
            for j in range({8: 1, 16: 2}.get(n.denominator, 0)):
                fy = end + toward*j*6
                _element(g, "path", d=f"M {side},{fy} q 10,{toward*6} 5,{toward*14} q 1,{-toward*6} -5,{-toward*8} Z")
    if n.dotted:
        dy = -3 if n.step is None or n.step % 2 == 0 else 0
        _element(g, "circle", cx=11, cy=dy, r=1.8)


def _svg(title, bars, tempo):
    width, bar_width, left = 958, 430, 70
    height = 54 + ((len(bars)+1)//2)*150
    svg = ET.Element("svg", {"xmlns": "http://www.w3.org/2000/svg", "viewBox": f"0 0 {width} {height}",
                             "role": "img", "aria-labelledby": "title description"})
    _element(svg, "title", id="title").text = title
    _element(svg, "desc", id="description").text = f"Treble staff, 4/4, {tempo} beats per minute. " + " | ".join(
        " ".join(n.token for n in bar) for bar in bars)
    _element(svg, "rect", width="100%", height="100%", fill="#fff")
    _text(svg, 14, 25, title, 20)
    _text(svg, 14, 45, f"Treble   ·   4/4   ·   Quarter note = {tempo}", 13)
    for row in range(0, len(bars), 2):
        bottom = 130 + (row//2)*150
        bar_count = min(2, len(bars)-row)
        right = left + bar_width * bar_count
        for j in range(5):
            _line(svg, 12, bottom-10*j, right, bottom-10*j)
        clef = _element(svg, "g", transform=f"translate(27 {bottom-10})")
        _element(clef, "path", fill="none", stroke=INK, stroke_width=2.3,
                 d="M 6,7 C -6,9 -13,-3 -4,-15 C 3,-24 15,-31 10,-44 C 5,-54 -1,-38 1,-28 L 10,15 C 13,32 -2,31 0,23 C 1,20 5,20 6,22 M 8,8 C 22,0 13,-14 4,-10 C -2,-8 -4,-1 1,2")
        _text(svg, 46, bottom-21, "4", 19)
        _text(svg, 46, bottom-3, "4", 19)
        for col in range(bar_count):
            start = left + col*bar_width
            _line(svg, start, bottom-40, start, bottom)
            _text(svg, start+2, bottom-62, str(row+col+1), 12)
            used, previous = 0, {}
            for n in bars[row+col]:
                x = start+21+(bar_width-40)*used/BAR
                _symbol(svg, n, x, bottom, previous)
                used += n.ticks
        _line(svg, right, bottom-40, right, bottom, 3 if row+bar_count == len(bars) else 1)
    return ET.tostring(svg, encoding="utf-8", xml_declaration=True)


def render(title, contributions, tempo=96):
    """Return {'mid': Standard MIDI File bytes, 'svg': staff score bytes}."""
    if not isinstance(title, str) or not title.strip() or len(title) > 160 or not all(c.isprintable() for c in title):
        raise ValueError("Give the score a printable title of 1 to 160 characters.")
    if type(tempo) is not int or not 20 <= tempo <= 300:
        raise ValueError("Tempo must be an integer from 20 to 300.")
    bars = [bar for entry in contributions for bar in _parse(entry)]
    if not bars:
        raise ValueError("Add a four-bar contribution first.")
    return {"mid": _midi(title, bars, tempo), "svg": _svg(title, bars, tempo)}
