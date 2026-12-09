"""Read incremental 4/4 scores and export synchronized MIDI and printable notation.

Flexible parts use up to sixteen full bars per edit. An optional one-based
@N: replaces bars starting at N. Each quartet line names the participating
instrument. Moods describe the composer's intent.
"""
import re
import struct
import textwrap
import xml.etree.ElementTree as ET
from dataclasses import dataclass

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
LEGACY = frozenset(CHALLENGES)
CHALLENGES.update({
    "open-score": "Compose one or more bars of your choice. Extend the piece or revise a bar.",
    "happy-music": "Write music you experience as happy. Choose the tune and rhythm yourself.",
    "sad-music": "Write music you experience as sad. Choose the tune and rhythm yourself.",
    "chosen-mood": "Name a mood and compose a piece for it. Begin with Mood: and your own label on a separate line.",
    "string-quartet": "Compose a string quartet that captures the mood of Wayfarer Commons. Choose the moment, texture and timing. Add or revise the two violins, viola and cello separately, then bring all four sounding parts to the same length.",
})
TITLES = {
    "four-bar-theme": "Four-bar theme", "question-answer": "Question and answer",
    "rhythmic-variation": "Rhythmic variation", "open-score": "Open score",
    "happy-music": "Happy music", "sad-music": "Sad music",
    "chosen-mood": "A mood of your choice", "string-quartet": "String quartet",
}
EXAMPLES.update({
    "open-score": "G4/4 A4/4 B4/2",
    "happy-music": "C4/8 E4/8 G4/4 E4/4 C5/4",
    "sad-music": "A4/2 G4/4 E4/4",
    "chosen-mood": "Mood: Expectant\nD4/4 R/4 A4/2",
    "string-quartet": "Violin I: G4/4 A4/4 B4/2\nViolin II: D4/2 G4/2\nViola: B3/1\nCello: G2/1",
})
# Sounding MIDI pitch range, usual clef, and zero-based General MIDI program.
PARTS = {
    "Solo": (48, 84, "treble", 0),
    "Violin I": (55, 100, "treble", 40),
    "Violin II": (55, 100, "treble", 40),
    "Viola": (48, 88, "alto", 41),
    "Cello": (36, 84, "bass", 42),
}
QUARTET = tuple(name for name in PARTS if name != "Solo")
BOTTOM_STEP = {"treble": 30, "alto": 24, "bass": 18}  # E4, F3, G2
RANGES = {"Solo": "C3–C6", "Violin I": "G3–E7", "Violin II": "G3–E7",
          "Viola": "C3–E6", "Cello": "C2–C6"}
MAX_EDIT_BARS = 16
MAX_BARS = 256
TOKEN = re.compile(r"([A-Ga-g](?:#|b)?[2-7]|[Rr])/(1|2|4|8|16)(\.?)\Z")
VOICE = re.compile(r"(Violin II|Violin I|Viola|Cello)\s*(?:@(\d{1,3}))?\s*:\s*(.*)", re.IGNORECASE)
OFFSET = re.compile(r"@(\d{1,3})\s*:\s*(.*)", re.DOTALL)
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


def _note(token, part="Solo"):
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
    low, high, _, _ = PARTS[part]
    if not low <= pitch <= high or (part == "Solo" and not 21 <= step <= 42):
        raise ValueError(f"{part} accepts pitches in {RANGES[part]}.")
    return Note(name, int(denominator), bool(dot), pitch, step, accidental)


def _bars(text, part, legacy=False):
    fields = text.strip().removeprefix("|").removesuffix("|").split("|")
    if legacy and len(fields) != 4:
        raise ValueError("A contribution has exactly four bars, separated by |.")
    if not 1 <= len(fields) <= MAX_EDIT_BARS:
        raise ValueError(f"Enter one to {MAX_EDIT_BARS} complete bars per part per edit.")
    bars = []
    for i, field in enumerate(fields, 1):
        bar = [_note(token, part) for token in field.split()]
        if sum(n.ticks for n in bar) != BAR:
            raise ValueError(f"{part}, bar {i} must fill exactly four quarter-note beats.")
        bars.append(bar)
    return bars


def _notation(bars):
    return " | ".join(" ".join(n.token for n in bar) for bar in bars)


def _edits(challenge, text):
    if challenge not in CHALLENGES:
        raise ValueError("Choose a music exercise from the catalog.")
    if not isinstance(text, str) or not text.strip() or len(text) > (1024 if challenge in LEGACY else 16384):
        raise ValueError("Supply a bounded entry of complete bars for this exercise.")
    text = text.strip()
    mood = ""
    if challenge == "chosen-mood" and text.lower().startswith("mood:"):
        header, sep, text = text.partition("\n")
        mood = header[5:].strip()
        if not sep or not 1 <= len(mood) <= 60 or not mood.isprintable():
            raise ValueError("Supply Mood: and a printable 1–60 character mood, then the score on the next line.")
    entries = []
    if challenge == "string-quartet":
        for row in text.splitlines():
            if not row.strip():
                continue
            match = VOICE.fullmatch(row.strip())
            if not match:
                raise ValueError("Begin each line with Violin I:, Violin II:, Viola: or Cello:; optionally put @N before the colon.")
            part = next(name for name in QUARTET if name.casefold() == match[1].casefold())
            if any(existing[0] == part for existing in entries):
                raise ValueError(f"Use one {part} line per edit; separate its bars with |.")
            entries.append((part, int(match[2]) if match[2] else None, _bars(match[3], part)))
    else:
        offset = OFFSET.fullmatch(text.strip()) if challenge not in LEGACY else None
        bars = _bars(offset[2] if offset else text, "Solo", challenge in LEGACY)
        entries.append(("Solo", int(offset[1]) if offset else None, bars))
        if challenge in LEGACY:
            pitches = [[n.pitch for n in bar if n.pitch is not None] for bar in bars]
            notes = [p for bar in pitches for p in bar]
            if len(notes) < 5:
                raise ValueError("Use at least five sounding notes across the four complete bars.")
            if challenge in ("four-bar-theme", "question-answer") and len(set(notes)) < 2:
                raise ValueError("Use at least two different sounding pitches for this exercise.")
            if challenge == "question-answer":
                first, second = pitches[0] + pitches[1], pitches[2] + pitches[3]
                if not first or not second or first[0] != second[-1]:
                    raise ValueError("Sound both halves and end the answer on the opening pitch.")
            if challenge == "rhythmic-variation":
                rhythms = [[(n.ticks, n.pitch is None) for n in bar] for bar in bars]
                if not pitches[0] or not pitches[2] or pitches[0][0] != pitches[2][0] or rhythms[0] == rhythms[2]:
                    raise ValueError("Return to the opening pitch in bar three and change its rhythm.")
    if not entries or any(pos is not None and not 1 <= pos <= MAX_BARS for _, pos, _ in entries):
        raise ValueError(f"Use a one-based revision bar between 1 and {MAX_BARS}.")
    return mood, entries


def validate_contribution(challenge, text):
    mood, entries = _edits(challenge, text)
    rows = [f"Mood: {mood}"] if mood else []
    for part, position, bars in entries:
        origin = f"@{position}" if position is not None else ""
        label = " ".join(x for x in (part if part != "Solo" else "", origin) if x)
        rows.append((label + ": " if label else "") + _notation(bars))
    return "\n".join(rows)


def _assemble(challenge, contributions, *, historical_render=False):
    if challenge not in CHALLENGES:
        raise ValueError("Choose a music exercise from the catalog.")
    parts = {name: [] for name in (QUARTET if challenge == "string-quartet" else ("Solo",))}
    mood = {"happy-music": "Happy", "sad-music": "Sad"}.get(challenge, "")
    for body in contributions:
        label, entries = _edits(challenge, body)
        if historical_render:
            _, offset, bars = entries[0]
            historical_render = (offset is None and len(body) <= 1024 and len(bars) == 4
                                 and sum(n.pitch is not None for bar in bars for n in bar) >= 5)
        if challenge == "chosen-mood":
            if not mood and not label:
                raise ValueError("Name the mood on the first contribution with a Mood: header.")
            if label and mood and label != mood:
                raise ValueError(f"This piece's mood is {mood!r}. Keep that mood or revise the original header.")
            mood = label or mood
        for name, offset, bars in entries:
            line = parts[name]
            at = len(line) if offset is None else offset - 1
            if at > len(line):
                raise ValueError(f"{name} has {len(line)} bars. Append at bar {len(line)+1} or revise an existing bar.")
            if challenge not in LEGACY and not historical_render and max(len(line), at + len(bars)) > MAX_BARS:
                raise ValueError(f"Each part can contain up to {MAX_BARS} bars.")
            line[at:at+len(bars)] = bars
    return mood, parts


def _assessment(mood, parts):
    counts = {name: len(bars) for name, bars in parts.items()}
    issues = []
    for name, bars in parts.items():
        if not any(n.pitch is not None for bar in bars for n in bar):
            issues.append(f"Add a sounding note for {name}.")
    if len(set(counts.values())) > 1:
        issues.append("Bring all four parts to the same bar count.")
    return {"bars": max(counts.values()), "parts": counts, "mood": mood, "complete": not issues, "issues": issues}


def assess(challenge, contributions):
    """Assess the assembled score without rendering; incomplete drafts remain editable."""
    return _assessment(*_assemble(challenge, contributions))


def notation_by_part(challenge, contributions):
    """Read the current score in canonical bars after all appends and revisions."""
    _, parts = _assemble(challenge, contributions)
    return {name: _notation(bars) for name, bars in parts.items()}


def _vlq(n):
    data = [n & 127]
    n >>= 7
    while n:
        data.append(128 | (n & 127))
        n >>= 7
    return bytes(reversed(data))


def _track_name(name):
    data = name.encode("utf-8")
    return b"\x00\xff\x03" + _vlq(len(data)) + data


def _midi(title, parts, tempo):
    end = max(map(len, parts.values())) * BAR
    header = bytearray(_track_name(title))
    header.extend(b"\x00\xff\x51\x03" + round(60_000_000 / tempo).to_bytes(3, "big"))
    header.extend(b"\x00\xff\x58\x04\x04\x02\x18\x08")
    eot = b"\xff\x2f\x00"
    solo = "Solo" in parts
    tracks = [] if solo else [header + _vlq(end) + eot]
    for channel, (name, bars) in enumerate(parts.items()):
        track = bytearray(header if solo else _track_name(name))
        track.extend(bytes((0, 0xc0 | channel, PARTS[name][3])))
        pending = 0
        for bar in bars:
            for note in bar:
                if note.pitch is None:
                    pending += note.ticks
                else:
                    track.extend(_vlq(pending) + bytes((0x90 | channel, note.pitch, 82)))
                    track.extend(_vlq(note.ticks) + bytes((0x80 | channel, note.pitch, 0)))
                    pending = 0
        track.extend(_vlq(pending + end - len(bars) * BAR) + eot)
        tracks.append(track)
    smf = bytearray(b"MThd" + struct.pack(">IHHH", 6, 0 if solo else 1, len(tracks), TPQ))
    for track in tracks:
        smf.extend(b"MTrk" + struct.pack(">I", len(track)) + track)
    return bytes(smf)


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


def _symbol(parent, n, x, bottom, previous, bottom_step):
    y = bottom - 20 if n.step is None else bottom - 5*(n.step - bottom_step)
    g = _element(parent, "g", transform=f"translate({x:g} {y})", fill=INK)
    _element(g, "title").text = n.token
    if n.pitch is None:
        _rest(g, n)
    else:
        for step in (range(bottom_step-2, n.step-1, -2) if n.step < bottom_step
                     else range(bottom_step+10, n.step+1, 2)):
            dy = 5*(n.step-step)
            _line(g, -8, dy, 8, dy)
        if n.accidental != previous.get(n.step, 0):
            _text(g, -17, 4, {1: "♯", -1: "♭", 0: "♮"}[n.accidental], 15)
        previous[n.step] = n.accidental
        hollow = n.denominator <= 2
        _element(g, "ellipse", cx=0, cy=0, rx=6, ry=3.7, transform="rotate(-18)",
                 fill="white" if hollow else INK, stroke=INK, stroke_width=1.6)
        if n.denominator > 1:
            up = n.step < bottom_step + 4
            side, end, toward = (5, -28, 1) if up else (-5, 28, -1)
            _line(g, side, 0, side, end, 1.5)
            for j in range({8: 1, 16: 2}.get(n.denominator, 0)):
                fy = end + toward*j*6
                _element(g, "path", d=f"M {side},{fy} q 10,{toward*6} 5,{toward*14} q 1,{-toward*6} -5,{-toward*8} Z")
    if n.dotted:
        dy = -3 if n.step is None or n.step % 2 == 0 else 0
        _element(g, "circle", cx=11, cy=dy, r=1.8)



def _clef(staff, name, bottom):
    # Draw each clef directly so engraving works without a music-symbol font.
    group = _element(staff, "g", transform=f"translate(100 {bottom-10})", fill=INK)
    _element(group, "title").text = name.capitalize() + " clef"
    if name == "treble":
        _element(group, "path", fill="none", stroke=INK, stroke_width=2.3,
                 d="M 6,7 C -6,9 -13,-3 -4,-15 C 3,-24 15,-31 10,-44 C 5,-54 -1,-38 1,-28 L 10,15 C 13,32 -2,31 0,23 C 1,20 5,20 6,22 M 8,8 C 22,0 13,-14 4,-10 C -2,-8 -4,-1 1,2")
    elif name == "alto":
        _element(group, "rect", x=-7, y=-30, width=3.5, height=40)
        _line(group, -1, -30, -1, 10, 1.6)
        _element(group, "path", d="M 2,-30 C 18,-37 19,-13 8,-15 L 3,-10 L 8,-5 C 19,-7 18,17 2,10 C 12,12 14,-4 7,-2 L 2,-10 L 7,-18 C 14,-16 12,-32 2,-30 Z")
    else:
        _element(group, "circle", cx=-2, cy=-20, r=3.2)
        _element(group, "path", d="M -5,-19 C -4,-34 17,-34 16,-20 C 15,-10 7,-3 -4,1 C 11,-8 13,-20 10,-26 C 6,-33 -2,-30 -3,-20 Z")
        for cy in (-25, -15):
            _element(group, "circle", cx=21, cy=cy, r=1.7)


def _staff(staff, name, bars, first, last, bottom, final_bar):
    bar_width, left = 430, 149
    right = left + (last-first)*bar_width
    clef = PARTS[name][2]
    bottom_step = BOTTOM_STEP[clef]
    _text(staff, 8, bottom-16, name, 15)
    _clef(staff, clef, bottom)
    for j in range(5):
        _line(staff, 89, bottom-10*j, right, bottom-10*j)
    _text(staff, 129, bottom-21, "4", 19)
    _text(staff, 129, bottom-3, "4", 19)
    for i in range(first, last):
        x = left + (i-first)*bar_width
        _line(staff, x, bottom-40, x, bottom)
        if i >= len(bars):
            # This is a missing part of an unfinished draft. Reserve its metrical
            # space in playback and show its status without writing a resident rest.
            _text(staff, x+24, bottom+19, "Unwritten", 12)
            continue
        used, previous = 0, {}
        for note in bars[i]:
            _symbol(staff, note, x+23+(bar_width-41)*used/BAR, bottom, previous, bottom_step)
            used += note.ticks
    _line(staff, right, bottom-40, right, bottom, 2.5 if last == final_bar else 1)


def _svg(title, parts, mood, tempo, start, end, total, *, numbered=False):
    width = 1032
    rows = []
    title_lines = textwrap.wrap(title, 48)
    subtitle = f"4/4   ·   Quarter note = {tempo}"
    if mood:
        subtitle += f"   ·   {mood}"
    if numbered:
        subtitle += f"   ·   Bars {start+1}–{end} of {total}"
    top = 44 + 25*len(title_lines)
    # Each system gets enough vertical room for its actual ledger lines and
    # stem directions, including the full range of each named instrument.
    for first in range(start, end, 2):
        last = min(end, first+2)
        label_y = top + 12
        top += 20
        staves = []
        for name, bars in parts.items():
            base = BOTTOM_STEP[PARTS[name][2]]
            steps = [note.step for bar in bars[first:last] for note in bar if note.step is not None]
            highest = max(steps, default=base+8)
            lowest = min(steps, default=base)
            above = max(60, 5*(highest-base)+9)
            below = max(24, 5*(base-lowest)+11)
            bottom = top + above
            staves.append((name, bottom))
            top = bottom + below + 10
        rows.append((first, last, label_y, staves))
        top += 13
    svg = ET.Element("svg", {"xmlns": "http://www.w3.org/2000/svg", "viewBox": f"0 0 {width} {top}",
                             "role": "img", "aria-labelledby": "title description"})
    _element(svg, "title", id="title").text = title
    values = [(name + ": " if len(parts)>1 else "") + _notation(bars[start:end])
              for name, bars in parts.items()]
    _element(svg, "desc", id="description").text = subtitle + ". " + "\n".join(values)
    _element(svg, "rect", width="100%", height="100%", fill="#fff")
    for j, line in enumerate(title_lines):
        _text(svg, 12, 26+25*j, line, 21)
    _text(svg, 12, 26+25*len(title_lines), subtitle, 14)
    for first, last, label_y, staves in rows:
        for i in range(first, last):
            _text(svg, 149+430*(i-first), label_y, f"Bar {i+1}", 13)
        if len(staves) > 1:
            _line(svg, 89, staves[0][1]-40, 89, staves[-1][1], 1.5)
        for name, bottom in staves:
            _staff(svg, name, parts[name], first, last, bottom, total)
    return ET.tostring(svg, encoding="utf-8", xml_declaration=True)


def render(title, contributions, tempo=96, *, challenge=None, complete=False):
    """Export playable MIDI and a complete SVG. Longer scores also get individual SVG pages."""
    if not isinstance(title, str) or not title.strip() or len(title) > 160 or not title.isprintable():
        raise ValueError("Give the score a printable title of 1 to 160 characters.")
    if type(tempo) is not int or not 20 <= tempo <= 300:
        raise ValueError("Tempo must be an integer from 20 to 300.")
    bodies = list(contributions)
    infer = challenge is None
    if infer:
        # Older callers supplied bare canonical bars without the exercise name.
        first = str(bodies[0]).strip().splitlines()[0] if bodies and str(bodies[0]).strip() else ""
        challenge = ("string-quartet" if VOICE.fullmatch(first) else
                     "chosen-mood" if first.lower().startswith("mood:") else "open-score")
    mood, parts = _assemble(challenge, bodies, historical_render=infer and challenge == "open-score")
    status = _assessment(mood, parts)
    total = status["bars"]
    if total == 0:
        raise ValueError("Add a complete bar first.")
    if complete and not status["complete"]:
        raise ValueError(" ".join(status["issues"]))
    page_size = 4 if len(parts)>1 else 8
    result = {"mid": _midi(title, parts, tempo), "svg": _svg(title, parts, mood, tempo, 0, total, total)}
    if total > page_size:
        for i, start in enumerate(range(0, total, page_size), 1):
            result[f"page-{i:03}.svg"] = _svg(title, parts, mood, tempo, start, min(total, start+page_size),
                                            total, numbered=True)
    return result
