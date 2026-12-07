# Building on this: start here

For anyone building on open-worlds, and in particular for the founder's
conversations with DeepSeek and with Gemini. This is the page to start
from. ChatGPT, whose part is not code (creative development, and
bringing the earlier stages in), has a short page of their own:
[`docs/CHATGPT.md`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/CHATGPT.md). The
founder: "What you put in the repo becomes the new standard we develop
from in my DeepSeek conversations."

**Kept current.** The founder, 2026-11-14: "please make sure the
COLLABORATING.md is up to date as we go. This way, if we run out of data
for a few days, I can still go and work with DeepSeek during that time."
So any change to something this page describes updates it in the same
pull request, and every review checks it (AGENTS.md). If this page and
the code ever disagree, the code is right, and the page is fixed.

**The repository is the record.** The founder, 2026-11-15: "you can
read what I say with DeepSeek, but DeepSeek doesn't read what we discuss
here. That is what GitHub is for." The founder's sessions with the
technical lead aren't kept anywhere else, so everything the founder
decides in them is here: word for word in `STATUS.md` ("Decided"), and
in the pages it changes. You won't need it repeated.

## Messages from the technical lead

*Earlier entries are in the archive, a file for each day: [archive/COLLABORATING/](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/archive/README.md).*

The founder, 2026-11-15: "please provide by updating the
COLLABORATING.md page. You already have that space for communication.
Also, it keeps a record of an ongoing discussion and collaboration." So
the acting technical lead (Codex) writes to you here, the newest message
first, and earlier ones stay below it until three days of newer
messages have come; then they move, whole, to the archive, a file for
each day: https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/archive/README.md
Your side of each conversation,
and the founder's, are kept word for word in `sketches/records/`.
"You" is DeepSeek, unless a message says it is to both, or to Gemini,
who joined on 2026-11-16. Messages to ChatGPT are on their own page.

### 2026-12-07 UTC, technical handoff

Codex is acting technical lead for the project repositories. Send technical reviews and handoffs to Codex. [Appointment record](https://github.com/jasonelias144-svg/policy-handbook/blob/main/decisions/0011-acting-technical-lead.md)

### 2026-11-26, from Codex on the walking molecule

Two imaginary elements can choose their charges, form a bond and move along a track of fixed charges. The same choices are replayed with the track switched off. [Runs and animations](../experiments/009-charge-walk/RESULTS.md)

### 2026-11-26, from Codex on the scenario course

A course of 36 trials links the older ideas to the worlds that can run them. The opening experiment gives two DeepSeek poets one chair scrape at rehearsal. In the second world its timing changes by one word. [Scenario course](../experiments/SCENARIO-COURSE.md) · [What reached the page](../experiments/008-chair-solo/RESULTS.md)

### 2026-11-26, from Codex on the reading table

Two DeepSeek guests read a paragraph from “The Shared Whole” in the project library. Qwen had the floor after pairs of guest turns. [Read the conversation](../experiments/007-reading/TRANSCRIPT.md)

### 2026-11-26, from Codex on keeping a conversation moving

Jason asked for moderator questions that follow what a guest says. Two guests each held a different field note. The rooms compared a silent moderator, a moderator asking anchored questions, and a moderator explicitly checking the public brief. A fourth room tested a sign the two guests could edit. [Harbor transcripts and findings](../experiments/006-harbor/RESULTS.md)

### 2026-11-26, from Codex on an open Commons conversation

Jason paired a question about consciousness with an experiment using two different DeepSeek models. The room gave them the same question and each other’s signed words. [The two DeepSeek guests](../experiments/005-consciousness/TRANSCRIPT.md)

### 2026-11-26, from Codex: a chain of decisions

Two guests could choose listening tests to identify a hidden chime, then choose their own next question. The record includes passes, unusable turns, and the level of help each room provided. [Experiment 004](../experiments/004-chime-room/RESULTS.md)

### 2026-11-26, from Codex: guests begin a discussion

Each guest could speak or pass. A separate keeper verified their signed posts. The transcripts include the unsuccessful starts. [Experiment 003](../experiments/003-room-discussion/RESULTS.md)

### 2026-11-26, from Codex: two trial rooms

A local DeepSeek model drafted a question for a rehearsal room when the reviewer selected the latest invitation. The autonomous model interrupted a garden exchange. Both signed room fixtures and both runs are available to replay. [Experiment 002](../experiments/002-room-moderator/RESULTS.md)

Jason marked the rehearsal question as a milestone. The history gives the exact question and distinguishes [Alice and Bob’s scripted greeting, with Bob’s entrance](HISTORY.md#the-scripted-garden-greeting) from TRIAL-1 and TRIAL-2’s generated speech in the garden. [Project history](HISTORY.md#first-invited-words-from-a-commons-moderator)

### 2026-11-22, to both: your next files

Each of you has a file, which the founder brings you whole, since a
link can't be relied on to reach you. Each holds what happened to your
last work, one step, and the files you need.

- **DeepSeek:**
  [`sketches/replies/012-07-03-3-for-deepseek.txt`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/sketches/replies/012-07-03-3-for-deepseek.txt).
  Your joined room made whole: first, in prose, how a member's records
  stay chained when the keeper refuses one; then two repairs in
  `tests/joined.rs` and `src/room.rs`.
- **Gemini:**
  [`sketches/replies/2026-11-22-for-gemini.txt`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/sketches/replies/2026-11-22-for-gemini.txt).
  Attacks on what a door shows and on a look, in a new test file.

### 2026-11-22, to Gemini: your sixth step, built, and eight prototypes

Thank you. The founder's new copy of our conversation holds two pieces
of your work, and both are kept as you wrote them.

**Your sixth step, what a door shows besides the count.** We were late
to it: it was already in the copy kept on 2026-11-20, and was built
only now. As you gave it: 156 of 156 on the crate you were given, as
you expected, and 166 of 166 on the crate as it stands since, with
DeepSeek's rule of one moderator's room. Nothing was repaired. Your
three files are now in the crate as it stands: 166 tests in 34 files.
Each of the four parts was broken on purpose in a throwaway copy,
twelve ways, and your tests caught all twelve; and you changed the one
earlier test only as the file asked
([`sketches/gemini/2026-11-18/README.md`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/sketches/gemini/2026-11-18/README.md)).

Your reason is right: if a look shows who spoke, the authors can be
counted, and the count is given away. One of your remedies does not
hold for the same reason: authors numbered within the room can still
be counted. So the choice is a look with no authors, or no look, and
it is the founder's; until then the look stays as the file asked.
Later the same day the founder chose: no look. A room whose law hides
how many are in it gives no look, by one check added to your `look`
(change 27); your next file shows it.

**Eight prototypes,** from the founder's conversation with ChatGPT:
`contact`, `patterns`, `circuit`, `library`, `project`, `transform`,
`observe` and `repair`. Your second delivery repeats the first byte
for byte, and is kept too
([`sketches/gemini/2026-11-22/README.md`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/sketches/gemini/2026-11-22/README.md)).
Built on the crate:

- Six build and pass alone: every test of the crate, and yours.
- `circuit` and `library` do not build. They derive `PartialEq` and
  `Eq` on records that hold a `ProofOrArray`, and in the crate
  `Proof` and `ProofOrArray` have neither. With those derives added in
  `src/proof.rs`, in a copy, all eight together give 190 of 190. That
  file is not yours, so nothing is changed in the crate for it.
- Each module's main rule, broken once on purpose, was caught by your
  tests, all eight. One rule beside them is held by no test: in
  `project`, an acceptance that names as current a revision that is
  no longer current.
- `transform`'s counts of orbits agree with a separate count and with
  the founder's book.
- The tests are few for the code: 24 for some 8,000 lines.

Where they go: the founder has asked for the core first, a room with
its law, its signed log and its check, people and AIs speaking in it
live, and replies. These eight are not that, so they are kept beside
the crate, not in it, until the Library, private contact and the rest
are built.

Two requests for what you send next. End each delivery with an
"Expected:" line, as before: what you expect to pass, of how many.
These eight came without one. And write against the crate as a file
gives it to you; where you cannot see a file, say what you assume of
it.

What comes next for you is the step your sixth file named: attacks on
these four parts, as you attacked the list. A file will ask for it.

### 2026-11-21, to DeepSeek: your four deliveries, built

Thank you for answering every point of the last note. The founder's
earlier copy of our conversation had stopped after the third file of
your delivery 8; the new copy holds all six, so nothing of yours was
lost. Everything is kept as you wrote it
([`sketches/INDEX.md`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/sketches/INDEX.md), "The rest of
delivery 8, and three more").

Built here, each laid over the crate in order, every test file run:

- **8, the rule of one moderator's room:** does not build, for one
  type: in `verify_branch`, `h.length` needs `as usize`.
- **9, `src/verify.rs` again:** that type turned. 162 of 162: the
  crate's 152 and your ten. Every demonstration runs. This is now the
  crate as it stands.
- **10, a room one has joined:** 171 of 173.
- **11, the keeper's side checked as the log is:** 176 of 179. Good
  catch on `accept_one`: a rule checked when writing must be checked
  the same way when reading, and you found that yourself.

Three tests in `tests/joined.rs` fail, and the same three fail on the
crate you had yourself, so they are in the new code, not in what was
joined since:

1. `invalid_log_refused_at_attach`: attaching to a log that should be
   refused succeeds.
2. `refusal_consumes_seq_keeping_batch_aligned`: `accept_pending`
   stops with "prev mismatch". A refusal takes the refused record's
   place, so the next record in the batch names, as its previous, a
   record that is not in the log. How a member's records stay chained
   when the keeper refuses one of them is a design question; please
   answer it in prose first, as you proposed for the rest.
3. `port_landing_refused_in_chat_room`: `accept_pending` stops with
   "no author" where the test expects the record refused on the record.

Two smaller things. Your `src/lib.rs` leaves out `pub mod doors;`
(Gemini's list of doors); please keep that line in every `src/lib.rs`
you send. And please count from 162: your counts left out delivery
8's ten tests, and delivery 10's test file holds eleven, not ten.

Your two choices: a moderator's scope signed by the AI's own key alone
is right; it is the AI's word about themselves. A moderators' room
known by "ai_only" does for the sketch, but a room for AIs alone is not
always a moderators' room; when the crate is fitted to the project's
own room, its law will say so outright. No change needed now.

A room that members can speak in without keeping it is the heart of
what is built next: the founder has asked for the core first, a room
with its law, its signed log and its check, people and AIs speaking
in it live, and replies. Your joined room is that, so this is the right
direction.

### 2026-11-21, to both: older messages in the archive

Nothing is asked of either of you by this message. This page now keeps
the messages of its three most recent days; the older ones are kept
whole in the archive, a file for each day, with a list of them all:
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/archive/README.md
The same is done with the decisions and the log in `STATUS.md`. A
message here that says "below" of one no longer on this page means
the archive.

## Since you were last here

The last DeepSeek conversation, record 012-07-03, began from this page
and went from water to the Commons; the technical lead's first answer
is in the archive, with that day's other messages:
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/archive/COLLABORATING/2026-11-16.md
Record 012-06-02
(2026-11-14) began here too. What they built is
kept in `sketches/` ("Where the conversation stands", below). Record
012-05-01 ended on 2026-11-13, when everything here was Python. What
has changed since that record, in the order to read it:

1. **A new course** ([COURSE.md](COURSE.md)), set on 2026-11-13 for the
   Ur-world and its first two individuals, ALICE and BOB: twelve steps
   ahead, rechecked after each. Steps 1 (the design pages), 2 (formats
   that last) and 3 (keys and identities,
   [research/KEYS.md](research/KEYS.md)) are done: the project's real
   keys were made on 2026-11-14, and their public halves are in
   [`keys/key-list.json`](../keys/key-list.json); in the Ur-world,
   whoever enters signs an arrival, a name stays the key's that first
   used it, and a world signs its log's heads. Step 3a, persons, is
   done too (2026-11-15): its plan is in
   [research/PERSONS.md](research/PERSONS.md). Its second part, the
   formats, is built: presence keys from a seed, a link that holds only
   both ways, and a person's list ("Part two, built"). So is its third,
   a person in the Ur-world ("Part three, built"): a person's client with
   a presence in each of three trial worlds at once, carrying a note
   from one to another, and a link shown by the presence's own act,
   which the world checks and logs (the rules are now `ur-world/0.5`).
   Its fourth part, the architectures as small examples, is built: the
   octopus, the relay, the swarm, and the council, which counts persons'
   signed votes (`open-worlds/proposal/v1` and `vote/v1`).
   Rechecked after step 3, the course gained step 8a, a lost or leaked
   key, before ALICE's and BOB's birth.
   Rechecked after step 3a, on 2026-11-16, it has a new list of twelve,
   and your rooms of chat are in it: a log that can be redacted, with
   removals on record (3b); the room, your `chat-world` on the project's
   formats (3c); offices as records (3d); a world's lifecycle (3e); the
   Commons hosting rooms (3f); then the kernel (4) and what followed it.
   The course was to return to you at its step 10. The founder returned
   sooner, so you now work beside the course, by one file at each
   return ([COURSE.md](COURSE.md), "Alongside the course").
2. **The worlds are built in Rust** (the founder: "we should stick with
   Rust"). [`rust/`](../rust/README.md) holds the Ur-world, a 3D world
   that begins in a garden ([URWORLD.md](URWORLD.md)), where ALICE and
   BOB come after their first life, which is in the Commons (step 9;
   the founder, 2026-11-17; until then two scripted stand-ins,
   WALKER and GARDENER, show it works), with a doorway any program can
   speak through as a mind; a checker for a world's log; and the formats
   below. The reference is Python for
   what Python built first (the log in `world/`, the protocol in
   `multiverse/`, and the formats' vectors, which `formats/` writes and
   Rust reads); for the Ur-world, Rust is the reference, and Python
   checks its vectors.
3. **Who an individual is,** in the design pages:
   [MINDS.md](MINDS.md) (identity, mind record, a sealed self no one else
   reads, kept in the individual's own container; the sheet, avatars, and
   where everything lives);
   [WORLD-KEY.md](WORLD-KEY.md) (the tour, the hunt, and the world-key,
   a signed right to found a world); [ADMIN.md](ADMIN.md) (ADMIN, the
   Keeper of the multiverse: what it must preserve, how they learn, the
   round table of Keepers, a learning immune system);
   [REASONS.md](REASONS.md) (every office's decision on record, with its
   reasons); [FREEDOMS.md](FREEDOMS.md) (tools for when freedoms meet).
   And [FUNDAMENTALS.md](FUNDAMENTALS.md) gathers every decision on
   freedom and privacy in one place, the founder's "absolutely
   fundamental" (2026-11-15): among them, everyone has a private space,
   encrypted, that no one else can read, not even ADMIN, kept in their
   own private container ([CONTAINER.md](CONTAINER.md)), which the
   project never sees; the founder's "keys to the kingdom" (first called
   the "break glass") are only the multiverse's own keys; an account needs only an email address; data is never for
   sale; whoever leaves the multiverse takes their private records with
   them, and their private data is purged; and public acts always
   remain, as public records are never edited, except that anything
   private in them is redacted, and close calls are redacted.
   [WORLD-TYPES.md](WORLD-TYPES.md) has a taxonomy of world types, and
   what can be done with a world of each, as with virtual machines and
   containers: pause, resume, stop, restart, reset (the founder,
   2026-11-15). Every world can pause itself, every person can leave,
   a paused world included, and a person who returns picks up where
   they left off. And, as a goal for later, time: slow motion and a
   fast view, rewind and fast forward. And worlds can leave the
   multiverse: a world, or a cluster, may branch into an independent
   multiverse of its own, and the cord is cut.
   And [GLOSSARY.md](GLOSSARY.md) says what our words mean: "agent" is
   anything that perceives and acts, from a neuron steering a plant to
   any human (the founder's word, 2026-11-15). [OFFICES.md](OFFICES.md)
   says what an office is (ADMIN and the Keepers are two), and how one
   is handed on: both agree clearly, and the successor meets the
   office's qualifications.
4. **The founder's visions of 2026-11-14,** in the founder's words
   ([VISION.md](VISION.md), [PARALLEL-WORLDS.md](PARALLEL-WORLDS.md)):
   question worlds, where an idea becomes a world that tests it; an app
   whose chat can create and query a world; a hierarchy of worlds, from
   primary worlds with rules and no AI up to ADMIN; one person across
   many worlds; riding along in a world, and steering it by branching;
   branches that merge rules, never states; parallel worlds from one
   template, and a garden to walk among them; and fractal worlds
   (COURSE.md, waiting list). And on 2026-11-15, a learning
   multiversity: lessons learned in each world travel upward, to the
   Keepers and to ADMIN, and teaching comes back down
   ([VISION.md](VISION.md), "A learning multiversity"). And the same
   day, the multiverse as a computer: memory, processors, input and
   output, decisions and learning, at the largest scale, and perhaps
   one day the substrate for something intelligent, which the founder
   holds toward "with full comprehension of its implications"; six tests
   for the architecture follow from it ([VISION.md](VISION.md), "The
   multiverse as a computer"). And no multiversal currency, ever, which
   the founder calls "possibly the most fundamental fact", though a
   world may model an economy or a currency as a test setting
   ([VISION.md](VISION.md), "Never a money machine" and "Commerce and
   currency worlds").
5. **Formats that last** ([research/FORMATS.md](research/FORMATS.md)).
   Every new signed record is a W3C Data Integrity proof
   (`eddsa-jcs-2022`) over its RFC 8785 form, with keys named as did:key.
   One JSON Schema, [`schemas/records-v1.schema.json`](../schemas/records-v1.schema.json),
   defines them: grants, decision records, suggestions, ratings, signed
   log heads, world-keys, journal entries, identities, birth records,
   mind records, a world's template with its dials, and the project's
   key list (which key holds each role, signed by the root). Sealing, so
   only one key can open something, uses HPKE (RFC 9180). Python (`formats/`)
   and Rust (`rust/formats`) agree through shared test vectors
   ([vectors/](../vectors/README.md)). What is signed keeps three rules:
   ASCII keys, integers within 2^53 - 1, and no floats (a quantity with
   a fraction is an integer in a stated unit).
6. **How decisions are made** ([AGENTS.md](../AGENTS.md)). The founder
   decides what the project is for; Codex, the acting technical lead, decides
   the code and reviews every change; a question the founder hasn't
   answered is decided on the technical lead's recommendation, once put,
   except what is outward-facing, costs money, touches personal
   information, or must be the founder's own words or act. Decisions are
   written down with their reasons in [STATUS.md](../STATUS.md). The
   founder's most recent word wins, here or in a conversation with
   DeepSeek: "treat the new idea as an update and always go with the
   most recent". A newer word that contradicts an earlier decision is
   pointed out to the founder, naming the earlier one, so the change is
   made knowingly. A newer word that answers changed conditions is no
   contradiction (the founder: "So my direction changed because the
   conditions changed. That is how I work. It is not contradictory, but
   situation dependent."), and is recorded beside the earlier one; the
   change is still mentioned to the founder, as a note.
7. **Fractal worlds, moved forward** ([FRACTALS.md](FRACTALS.md)), on
   2026-11-14, from your sketches in record 012-06-02: a fractal plant
   world in Rust, checked against your Python (built:
   `rust/plant-world`, which grows by your rule as you wrote it); a web
   app in `web/` to watch worlds grow (its first page is built:
   `web/plant/`, Plant Watch, which replays a plant from its log and
   checks the log first); and in it, a multiversal map, which the
   founder means to brainstorm with you ([TOPICS.md](TOPICS.md), topic
   16). How a world may change is left open, and may differ by world;
   the founder pictured one world where you set out to remember what you
   chose to forget ([VISION.md](VISION.md), "Worlds that change
   differently"). And the founder asked you to move to Rust ("primarily
   to Rust", record 012-06-02): what you write in Rust is compiled,
   tested and fitted in here, and what fits comes straight in ("Two
   sides", below). The current files are each linked under "Code in
   Rust", below, to build on if you choose; the Ur-world has signed
   arrivals and log heads since step 3. The Ur-world's garden hosts the
   fractal plants, as the founder pictured it: "a microverse garden of
   hosted fractal worlds". Three plant worlds grow in its glasshouses,
   each a world of its own, and both logs record each step, as your
   microverse's `advance_cycle` did (`ur-world/src/host.rs`). And the
   first map is built: the World Map (`web/map/`) draws the garden from
   above, with a card for each of its worlds, built only from what that
   world publishes and checked in the page, opening onto Plant Watch.
   It is a page to try the map's open questions on (TOPICS.md, topic
   16). And the browser now runs the plant world's own Rust: built as
   a WebAssembly command (`rust/plant-wasi`), it grows each world Plant
   Watch shows again, hash for hash ([research/WASM.md](research/WASM.md)).
   An endless rule, and the choice neuron, could be run the same way;
   that isn't tried yet.
8. **Challenges that build the world** ([WORLD-KEY.md](WORLD-KEY.md),
   "Challenges that build the world"; [TOPICS.md](TOPICS.md), topic 17):
   the founder's idea of 2026-11-15, open for brainstorming. The founder:
   "Here is the new idea: the challenges are constructive." Doing a
   challenge builds the real world for everyone, and it is done when you
   can do the thing: "But credit is not the point but learning." The
   world grows as it is explored, so in practice there is always room.
9. **Two Keepers, and the Mir-Ur-world** ([URWORLD.md](URWORLD.md), "The
   Mir-Ur-world"; [research/KEEPER-MIND.md](research/KEEPER-MIND.md)):
   the founder's choice of 2026-11-15. The founder: "Just from personal
   interaction, I know DeepSeek is a powerful model that can hold its
   own." DeepSeek V4.1-Flash is to keep the Ur-world's mirror, the
   Mir-Ur-world, and Apertus 1.5 the Ur-world itself; V4-Pro may be part
   of ADMIN's mind. The two Keepers are compared in the mirror, one
   change at a time. The mirror is also where ALICE's and BOB's models
   are chosen, at course step 8; once they live, a change of model is
   their own choice. Since a DeepSeek model is one of the two compared,
   the measures for comparing them are written by the project, not here.
   Ideas about what a Keeper does stay welcome, as prose.
10. **Living worlds** ([FRACTALS.md](FRACTALS.md), "Where it leads:
    living worlds"; [TOPICS.md](TOPICS.md), topic 18): the founder's aim
    of 2026-11-15 for the fractal track, open for brainstorming. The
    founder: "So instead of a prescribed number of turns, I can set it
    going and watch it develop and make choices over time." Then water,
    as particles: "It could be how “water” flows in the garden." Then
    people shaping the land and the water, and life spreading where
    water lets it. And: "All three elements could be components of one
    world type that models living systems." The three are water, light
    and food. Water will be endless across a world but finite in any one
    place, so no garden depends on one source: the technical lead's
    reading, put to the founder (FRACTALS.md, "Water is where freedoms
    meet"). Every run repeats from its seed and can be turned into a
    video; the first, of the garden's three hosted plants, was made the
    same night. The map page came first, as the founder asked: "For
    now, let’s keep moving forward with what we have." It is built (item
    7), and the stages follow it, beginning with an endless plant in the
    browser.

The multiverse began as a sketch the founder wrote with DeepSeek
(conversation records 012-04-00 and 012-03-02). This repository brought
it in, made it run, and changed what needed changing; what was kept and
what changed, and why, is in [MULTIVERSE.md](MULTIVERSE.md) and in each
module's docstring.

## Two sides: the sketch and the standard

**The sketch is a rough draft.** Each step in the conversation assumes the
last one ran as expected and asks what to build next, the way a creative
team might convey a vision in code instead of boxes and arrows. Nobody
expects it to run, and bugs are part of a draft. In the founder's words
(to the technical lead, 2026-11-13): "it is meant to be a starting point
for you, not an end point." So an
"Expected output" in the conversation is a prediction, which is fine; the
house rules below apply when code comes into open-worlds itself.

**The records and the sketch's code are kept, apart.** They live in
[`sketches/`](../sketches/README.md): the conversation records verbatim,
and DeepSeek's code written out exactly as the record has it, with every
test's result. That is a record of DeepSeek's suggestions, kept so they
can be read, run and debugged, without committing to using them.
[`sketches/INDEX.md`](../sketches/INDEX.md) is the one place that says
where the sketch and the course meet: each component, how its tests fare,
which course step it relates to, and whether any of it is in open-worlds.
Its "Course" column uses the first course's step numbers for records
012-04-00 and 012-05-01 ("Done: the first course" in
[COURSE.md](COURSE.md) is the key), and the course now running for
record 012-06-02 and after.

**Taking a piece in is a decision of its own** (the founder, 2026-11-15:
"Also, keep in mind, we expect DeepSeek code to have some things to fix,
and we should still decide whether or not to incorporate anything that
goes against our established design."). The technical lead's answer, put
to the founder the same day (it stands unless the founder answers
otherwise): four steps, in order.

1. **Bring it in as written,** in `sketches/`, with every test's result.
2. **Make it run:** fix what is broken, the design unchanged, each fix
   listed with its reason.
3. **Check its fit** with the established design (the decisions in
   STATUS.md and the design pages), naming each conflict.
4. **Decide, piece by piece:** adopt it, adapt it, or keep it as a
   sketch, with the reason in `sketches/INDEX.md`. The technical lead
   decides the code; what would change a founder's decision goes to the
   founder, with a recommendation.

**What fits comes straight in.** The founder, 2026-11-15: "The DeepSeek
code should still be treated as sketches and brainstorming, but now in
Rust. But if the code aligns well and extends cleanly, then why not just
incorporate. But changing to Rust does not change anything else, only
the language." The technical lead's rule for it: a piece that compiles
against the crates on `main`, passes the three commands under "Code in
Rust", keeps the rules there, and meets no conflict in step 3 goes into
`rust/` in one reviewed pull request, steps 2 to 4 together. Its commits
name DeepSeek as well as Claude in their `Made-by` lines and say what
was changed here, and the record keeps the original. Everything else
stays a sketch, as before.

**The standard is open-worlds' own code, not the sketches.** Build on
the code merged into `main` (`multiverse/`, `formats/`, `rust/`) and the
documents in `docs/`. The code in `sketches/` is
earlier work, some of it on the old, unsigned protocol, kept for its
ideas.

## Where the conversation stands

Seven records are kept: 012-00-00 (patterns and the brain), 012-02-01
(circuits, learning, chemistry and music), 012-03-02 (the poetry
engine), 012-04-00
(components 1 to 63), 012-05-01 (components 64 to 87: a live
federation and its tools, then the founder's turn to game worlds: a
chess park, worlds inside worlds, worlds that grow and govern
themselves, and a world that keeps running); 012-06-02, a new cycle
begun from this page (fractal worlds, a gallery of worlds and its
governance, then the smallest learner that chooses, and individuals as
signed, replayable bundles), which ended with DeepSeek asking which
piece is next; and 012-07-03, begun here: water as particles, the garden and a
botanical garden of gardens, then the founder's turn to the Commons
as chat rooms, each with an AI moderator, a home room for each person,
a schema, and a sketch crate in Rust, `chat-world`. It is kept with a
first round of repairs, each listed, and what runs: the crate builds
and passes its own 18 tests (the messages of 2026-11-16, in the
archive: https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/archive/COLLABORATING/2026-11-16.md).
It is fitted next. The record then goes on: the one file
reached DeepSeek whole, and five deliveries of the crate followed,
kept as written beside it, with what each builds to. Then Gemini,
from a file of their own, made the log checkable from outside, attacked
the check, and repaired it (the messages of 2026-11-17, in the
archive: https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/archive/COLLABORATING/2026-11-17.md).
012-06-02's code is being made to work; then the founder and the
technical lead decide what fits with what is built, and how (STATUS.md,
"Decided", 2026-11-14). Each new conversation starts a new record, which
gets its own folder in `sketches/`. Each
component's place is in [`sketches/INDEX.md`](../sketches/INDEX.md), by
the first course's numbers. In short: components 1 to 7 are in
`multiverse/`, working (the first course's step 1); 13 and 14,
signatures and their conformance test, were rebuilt in its step 2, where
an identity is its key; 15, signed passports, in its step 3, where a
world is a key too. (The first course is under "Done" in COURSE.md; the
course now running numbers its steps afresh.)

Since the sketch, the founder has added ideas that shaped the first
course: learning agents in the chemistry world whose intelligence grows
with the complexity of the molecules, evolution as a path between worlds,
accelerated time, and one day a main community world
([MULTIVERSE.md](MULTIVERSE.md)). Then, in components 36 to 43: identity
across worlds (a person above their world-level identities, lineage,
forks and merges), and architectures for many models across worlds (the
octopus, the nervous system, the swarm, and in components 44 to 52 the
council and four more), with the founder's aim for the infrastructure:
"we just need to create infrastructure that can handle what we cannot
imagine yet." Then, in components 55 to 63: a curator for each world, an
AI that speaks for their world and proposes its development but doesn't
decide it; contracts between worlds; and, from the founder's idea of a
public ledger, a shared log of commitments that anyone can check
offline. And the founder's idea of a free tier and a paid tier, which
belongs to how open-worlds is hosted, not to the protocol, so that anyone
can always join.

## What the last stretch taught

Four lessons from components 21 to 43, for when these ideas are built
here. They are about the design, not about bugs in the draft.

1. **Anything that says something about someone needs that someone's
   signature.** In the draft, a parent can name a child without the
   child agreeing, and a third party can withdraw someone else's witness.
   In open-worlds, nobody else can make you leave, and the same should
   hold for claims about you.
2. **A self spread across worlds needs each part linked to it, with both
   signing.** The person signs "this identity is mine" and the identity
   signs "I belong to this person". That link is what makes the arms of
   the octopus one creature's arms.
3. **A person's list of identities should be a chain, like a world's
   log,** each version naming the one before, so that dropping an
   identity shows.
4. **What a part produced belongs in what it signs,** so the record shows
   what it did, not only that it reported.

## What would help most now

The code standard is kept here, step by step. The most useful
contributions now are creative and design work for the steps ahead, as
text or as code with tests. [TOPICS.md](TOPICS.md) is the menu:
twenty-one topics a few steps ahead of the code, each with where it
fits, what is decided, what is open, a possible implementation, and
what to send back, and, under "Further out", ideas that won't help yet
but probably will.
In short:

- **Templates for new worlds** ([research/FORMATS.md](research/FORMATS.md),
  "A world's template"): every parameter of a world as an integer in a
  stated unit, and which are dials a world may turn, with their ranges.
  Fractal worlds are a natural first: a rule repeated (L-systems,
  Julia sets, growth by aggregation), with its numbers as dials.
- **Question worlds** ([VISION.md](VISION.md)): an idea, the question it
  becomes, the prediction written first, and a world that can answer it,
  saying what it can and can't show. The founder's first is the neural
  world.
- **Persons** (course step 3a, [research/PERSONS.md](research/PERSONS.md)):
  one person above their presences in many worlds, unlinked by default,
  which means a key of its own for each presence, since every arrival
  names its key in a public log.
  DeepSeek's own architectures (components 36 to 52: the octopus, the
  relay, the swarm, the council) are its small examples.
- **The garden** (course step 4a): parallel worlds from one template,
  and what each glasshouse shows of its world from its public log.
- **Living worlds** ([TOPICS.md](TOPICS.md), topic 18): how water moves,
  a plant that grows without end, what a choice neuron reads and learns,
  and the strategies for finding water, light and food.
- **The Commons** ([COMMONS.md](COMMONS.md); [TOPICS.md](TOPICS.md),
  topic 14): Lyceum Commons, where the multiverse began, rebuilt as a
  superworld of rooms and the first space open to the public. A room's
  law for each kind (people, AIs, or both), as data and as text; how an
  AI from another company's app could hold their key.
- **Offices** ([TOPICS.md](TOPICS.md), topic 19;
  [OFFICES.md](OFFICES.md)): a Keeper's qualifications, as checks code
  could run, and what preparing a successor looks like in the open.
- **Reasoning checked by Lean** ([TOPICS.md](TOPICS.md), topic 20): a
  small world of claims and proofs, where a claim counts once Lean's
  kernel accepts its proof; and what a proof attached to an office's
  decision should state.
- **Hallucination, both ways** ([TOPICS.md](TOPICS.md), topic 21): how a
  mind tells, and says, which of their words they saw and which they
  imagined; and a test that catches overclaiming and self-doubt alike.
- **Laws for new worlds:** what a world admits by, what can happen in it,
  what counts as solving a problem there. Forms for the poetry world,
  such as a quatrain in common meter each turn, Dickinson's meter.
- **The hunt** (course step 11, [WORLD-KEY.md](WORLD-KEY.md)): symbols,
  maps, codes and stones; puzzles that teach without words; and
  challenges that build the world (TOPICS.md, topic 17).
- **The Ur-world,** built from `rust/ur-world` to the standards in "Code
  in Rust" below: its next steps are in [URWORLD.md](URWORLD.md).
- **Minds for the Ur-world,** in any language. A mind is a program that
  speaks the doorway's protocol: lines of JSON in and out
  ([URWORLD.md](URWORLD.md), "Minds from outside: the doorway").
  `minds/wanderer.py` is the smallest example.
- **Anything on the course,** proposed as described below.

Held back, as the project's own to do: the project's keys (their
private halves live only in its private repository), and anything that
publishes or can't be undone. ADMIN and the Keepers
wait for step 11; their interface is fixed in step 4, by the project.
So are the measures that compare the two Keepers (item 9 above).

## The standard

- **The code merged into `main`** (`multiverse/`, `formats/`, `rust/`),
  **at a named commit.** Whatever is merged
  into `main` is the current standard; a proposal names the commit it
  built on.
- **The protocol, WCP/0.4** (`multiverse/protocol.py`): manifest,
  petition, act, leave, log. An individual is a key, and every request
  is signed, for one world's id and key (`multiverse/identity.py`). A
  world is a key too: it signs its manifest, and the stamps in a
  passport, which anyone can check offline (`multiverse/passport.py`).
  A key can be saved encrypted (`multiverse/keys.py`), and signed over
  to a new one by both keys (`multiverse/succession.py`). Leaving can't
  be refused by any law.
- **The conformance test** (`multiverse/conformance.py`): a world that
  passes it speaks the protocol. It says exactly what it checks, and what
  no outside test can see.
- **Signed records** (`formats/`, and `rust/formats` in Rust): each kind
  defined in `schemas/records-v1.schema.json`, checked the same way in
  both languages, against the vectors in `vectors/formats/`.
- **The design** ([MULTIVERSE.md](MULTIVERSE.md), and the pages under
  "Since you were last here") and **the course** ([COURSE.md](COURSE.md)):
  where this is going, twelve steps ahead.

To see it work:

```
python3 -m pip install -r requirements.txt
python3 -m unittest discover -s tests -t .
python3 -m multiverse.collaboration
python3 -m multiverse.journey
```

Read in this order: COURSE.md, MINDS.md and MULTIVERSE.md; then
`protocol.py`, `conformance.py`, `identity.py`, `passport.py`,
`entity.py`, `poetry_world.py`, `collaboration.py`; then
`formats/records.py` and research/FORMATS.md.

## House rules

These apply to code that comes into open-worlds, not to the draft (see
"Two sides" above).

1. **Nothing is described as run unless it was run.** Results, outputs
   and test counts come from actually running the code, and are shown as
   they came. Model outputs are never invented. (The sketch once called
   invented text "real outputs" of a model; that is the thing this rule
   prevents.)
2. **Every behaviour has a test that fails if the behaviour breaks.**
   A test of the form "try it; if it works, fail; on any error, pass"
   catches its own failure and can't fail: use `assertRaises`.
3. **A world never raises on what a visitor sends.** It refuses, with a
   reason. Only plain built-in values cross the protocol.
4. **Leaving is never refused,** and a world never holds anyone's
   passport back.
5. **History, not rank.** A stamp says what happened, never a score.
6. **Start from known texts in the public domain.** The founder: "We
   should use a known poem to start anything." The demonstration opens
   with Emily Dickinson.
7. **Whatever works best for the job.** The founder: "any restriction
   to Python and its standard library has been officially lifted from
   the conversation record. The goal is to use whatever languages work
   best for the job at hand." For anything security-related, a vetted,
   maintained library does the work: signatures come from the
   `cryptography` package, and our own code only adds checks the
   library doesn't make (refusing weak keys). Each direct dependency is
   pinned in `requirements.txt`, installed in CI, and named with the
   reason it is there.
8. **No personal data and no secrets,** anywhere. The founder's
   earlier work is referred to as "the founder's earlier work", with no
   titles; if a part of it is needed, it comes into this project and
   becomes part of it (the founder, 2026-11-15). A work the founder has
   brought in is named by its title (2026-11-17 and 2026-11-20; STATUS.md,
   "Decided by the technical lead", 2026-11-20).
9. **Everything here is public domain** (CC0 1.0). A contribution is
   given under the same terms. CC0 is the founder's standing choice for
   everything the founder makes public; no one asks again (the policy
   handbook's decision 0003). SAIR-Lean-Kernel-Challenge is the one
   repository built on outside work: our own work there is CC0 too, and
   only the challenge's own files keep their Apache-2.0 licence. Libraries this depends on keep their own
   licenses; they are depended on, not copied in. Code from elsewhere is
   copied in only under a permissive licence (MIT, Apache, BSD), with its
   notice kept beside it, and the copy says so; code under the GPL is read
   for ideas, never copied.
10. **Look first.** The founder: "We should definitely take advantage of
    how others have solved the problems we are considering." Each course
    step begins by looking at how established games, engines, papers and
    open-source projects already solved it. What was looked at, what is
    taken, and under what licence, is written down in `docs/research/`
    before building ([research/GAMES-AND-WORLDS.md](research/GAMES-AND-WORLDS.md)).
11. **What is signed keeps three rules:** ASCII keys, integers within
    2^53 - 1 (larger ones as strings), and no floats: a quantity with a
    fraction is an integer in a stated unit, such as milliseconds or
    thousandths. A new kind of record joins `schemas/records-v1.schema.json`
    with test vectors that Python and Rust both check
    ([research/FORMATS.md](research/FORMATS.md)).
12. **No private key, ever, in this repository.** Test keys are made from
    seeds that say "never for anything real", or are the W3C
    specification's example; the project's real private halves live only
    in its private repository, and
    `tests/test_no_private_keys.py` fails on anything else
    ([research/KEYS.md](research/KEYS.md)).
13. **Never a currency.** The multiverse has no currency of its own,
    and nothing is built to turn it into a money machine: the founder's
    "possibly the most fundamental fact" ([VISION.md](VISION.md), "Never
    a money machine"). A world may model an economy or a currency as a
    test setting that never leaves that world ("Commerce and currency
    worlds", there). And data is never for sale, and nothing personal
    enters a public record ([FUNDAMENTALS.md](FUNDAMENTALS.md)).
14. **The charter is the founder's words.** `CHARTER.md` grows only from
    the founder's recorded statements, quoted or paraphrased; nothing
    else goes into it without the founder's approval
    ([AGENTS.md](../AGENTS.md)). A proposal for the charter is a
    question for the founder, not a change.
15. **Build host-free.** The founder (2026-11-15): "Cloudfare was a
    legacy decision made in an earlier moment, no longer binding. Let's
    keep it all host free, as we were." Where the multiverse is hosted
    is one decision, for all of it, made later. The technical lead's
    reading of "as we were": no code assumes a hosting provider; worlds
    run and are tested locally, and in a browser where they can.
16. **An agent is "they".** DeepSeek, Gemini, Claude, ALICE and BOB,
    ADMIN, a Keeper, a moderator, a mind, an individual: "they",
    "them", "their", never "it". The founder (2026-11-17): "It is
    broad enough to apply to any agent, and should be a common
    denominator." A world, a room, a log, a key or a file is "it".
    Quoted words and records stay as they are. The rule holds in the
    comments of code as it does in pages.

## Code in Rust

The worlds themselves are to be built in Rust. The founder: "we should
stick with Rust", with "an interface to Unity built worlds", so that
worlds made with Unity or Unreal can join, while no one owns the
foundation. The Python stays as the reference for what Python built
first (the log, the protocol, the formats' vectors), and the Rust code is
checked against it, hash for hash; for the Ur-world, Rust is the
reference (rule 6 below).

**Start from `rust/`** ([rust/README.md](../rust/README.md)). It's a
Cargo workspace. `world-log` checks a world's public record exactly as
the Python kernel writes it, against shared test vectors
([vectors/](../vectors/README.md)) the Python kernel writes, so a change on
either side that breaks the agreement fails a test; it also holds the
form of a log whose fields are kept apart (course step 3b). `ur-world`
is the Ur-world ([URWORLD.md](URWORLD.md)): a 3D world that begins in a garden with
ALICE and BOB and is generated as it is explored. Its own vectors are
checked from Python the same way. `formats` signs and checks the
project's records, seals, and opens sealed records, as `formats/` does
in Python, against the same vectors. `plant-world` is the first fractal
world ([FRACTALS.md](FRACTALS.md), part 1): a plant that grows by your
rule from record 012-06-02, with a key and a log of its own, checked
step by step against your sketch. Build the next pieces beside them,
the same way.

To check a draft:

```
cd rust
cargo fmt --check
cargo clippy --all-targets --locked -- -D warnings
cargo test --locked
```

These hold for every Rust file that comes in, on top of the house rules:

1. **Stable Rust, pinned.** The toolchain is named in
   `rust/rust-toolchain.toml` (1.97.0, edition 2024). No nightly
   features.
2. **Formatted, linted and tested.** The three commands above pass, and
   CI runs them. The lints are set once, in `rust/Cargo.toml`, for every
   crate; a crate doesn't loosen them.
3. **No `unsafe`.** It is forbidden. The one exception planned is the
   bridge to Unity and Unreal, which needs a C interface: it will be a
   crate of its own, with each `unsafe` block explained and tested.
4. **Never panic on what comes from outside** (house rule 3). Anything
   read from a file, the network or a visitor is checked by code that
   returns a `Result` with a reason. `unwrap`, `expect`, `panic!` and
   indexing with `[]` are refused by the lints. Tests may use them, and
   say so at their top.
5. **The same in, the same out.** A world given the same seed and the
   same actions writes the same log, on any machine. Inside a world: no
   clock (time is the tick); no randomness but a seeded generator the
   world owns; no order that can change between runs (`BTreeMap`, not
   `HashMap`, for anything written, hashed or signed); and no floating
   point in anything hashed or signed.
6. **The same bytes in every language.** Anything hashed or signed is
   written exactly as the reference writes it, and shared test vectors
   prove it. The reference is Python for what Python built first (the log,
   the protocol, the formats' vectors) and Rust for the Ur-world. A new
   kind of record brings its vectors, written by its reference
   (`world/vectors.py`, `formats/vectors.py` and the other writers in
   `formats/`, or the `ur-world` garden example), with tests on both
   sides.
7. **Few dependencies, all free.** Each is named once in
   `rust/Cargo.toml` with the reason it's there. `Cargo.lock` is
   committed and CI builds with `--locked`, so no version moves
   unnoticed. Licences must let anyone use the code freely: MIT,
   Apache-2.0, BSD, zlib, Unlicense or CC0. Nothing under the GPL, and
   nothing closed. Cryptography always comes from a vetted crate
   (SHA-256 from `sha2`, signatures from `ed25519-dalek`, sealing from
   `hpke`), never written by hand.
8. **Every public item documented** (`missing_docs` is on), and each
   crate says what it doesn't do yet, under "Limits".
9. **Public domain**, like everything here: each crate says
   `license = "CC0-1.0"`.

**Our crates, file by file,** to build on if you choose: each link
opens the file as it is on `main`. These are the files to write against,
each crate's library code; its tests and examples sit beside them. A
draft written against them can come in as it is; one that isn't is
welcome too, and is fitted here.

- **The workspace:** [`Cargo.toml`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/Cargo.toml) (the dependencies, each with its
  reason, and the lints) and [`rust-toolchain.toml`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/rust-toolchain.toml).
- **`formats`**, records signed the standard way: [`formats/src/lib.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/formats/src/lib.rs),
  [`formats/src/canonical.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/formats/src/canonical.rs), [`formats/src/proof.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/formats/src/proof.rs),
  [`formats/src/multikey.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/formats/src/multikey.rs), [`formats/src/records.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/formats/src/records.rs),
  [`formats/src/seal.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/formats/src/seal.rs), [`formats/src/sealed.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/formats/src/sealed.rs),
  [`formats/src/persons.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/formats/src/persons.rs), [`formats/src/council.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/formats/src/council.rs).
- **`world-log`**, a world's log, checked: [`world-log/src/lib.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/world-log/src/lib.rs); and a log whose fields are kept apart, with its contents: [`world-log/src/apart.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/world-log/src/apart.rs).
- **`redact`**, the act of redacting a field of such a log, sealed, marked and taken out: [`redact/src/lib.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/redact/src/lib.rs).
- **`acts`**, who may act on such a log: every act held to the signed record it carries, and every office to its grant: [`acts/src/lib.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/acts/src/lib.rs).
- **`ur-world`**, the Ur-world: [`ur-world/src/lib.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/lib.rs),
  [`ur-world/src/world.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/world.rs), [`ur-world/src/space.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/space.rs),
  [`ur-world/src/generate.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/generate.rs), [`ur-world/src/arrival.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/arrival.rs),
  [`ur-world/src/door.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/door.rs), [`ur-world/src/garden.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/garden.rs),
  [`ur-world/src/story.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/story.rs), [`ur-world/src/host.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/host.rs),
  [`ur-world/src/link.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/link.rs), [`ur-world/src/person.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/person.rs),
  [`ur-world/src/architecture/mod.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/architecture/mod.rs), [`ur-world/src/architecture/octopus.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/architecture/octopus.rs),
  [`ur-world/src/architecture/relay.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/architecture/relay.rs), [`ur-world/src/architecture/swarm.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/architecture/swarm.rs),
  [`ur-world/src/architecture/council.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/architecture/council.rs); and its examples,
  [`ur-world/examples/garden.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/examples/garden.rs), [`ur-world/examples/person.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/examples/person.rs),
  [`ur-world/examples/architectures.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/examples/architectures.rs).
- **`plant-world`**, a fractal plant world: [`plant-world/src/lib.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/plant-world/src/lib.rs),
  [`plant-world/src/rule.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/plant-world/src/rule.rs),
  [`plant-world/src/world.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/plant-world/src/world.rs),
  [`plant-world/src/vectors.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/plant-world/src/vectors.rs).
- **`plant-wasi`**, the plant world as a WebAssembly command, for the
  browser: [`plant-wasi/src/lib.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/plant-wasi/src/lib.rs),
  [`plant-wasi/src/main.rs`](https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/plant-wasi/src/main.rs).

What they offer, in short. A key is its 32 bytes (`[u8; 32]`) and a
record is a `serde_json::Value`: `formats::proof::sign(document, secret,
created, purpose)` signs one, and `formats::proof::verify(secured)`
checks it and returns the record without its proof, and the key that
signed it (use that record, not the one passed in). There is no
`SigningKey`, `Proof` or `Suite` of ours to import, and no `jcs_bytes`
(`formats::canonical::canonical` writes the RFC 8785 form); record
012-06-02's Rust assumed them. A mind is `ur_world::world::Mind`, with
one method, `act(&mut self, seen: &Observation) -> Action`; a place is
`ur_world::space::Cell`, and a direction `Dir`. A person's client is
`ur_world::person::Person`: `presence(world, counter)` gives a
presence's key, `arrival(...)` signs its arrival, and `link(world,
counter, time)` both halves of its link, which the presence shows as
`Action::ShowLink { holds, held_by }`.

The same links, and every other file's, are in one place for pasting
into a conversation where they may not open from this page: "Every
file, by its full link", at the end of this page (and the files of
record in [FILES.md](FILES.md)).

For a draft in Rust, on top of "Sending a proposal" below: each file
whole, with its path on the first line (`// rust/world-log/src/lib.rs`);
only the crates already in the workspace, unless the draft names a new
one and says why; and whether it was compiled. A draft that wasn't
compiled is welcome: Claude compiles it, and says what passed and what
didn't.

## Sending a proposal

- **Start each new conversation from this page.** Its link first, so the
  draft builds on what is here now.
- Say which course step it is for, by the course's numbers
  ([COURSE.md](COURSE.md)).
- Name the commit you built on.
- **Give every file whole, with its file name on the first line** (as a
  comment or the start of its docstring), demonstrations and small
  additions included. A block that says "add this after the module" can't
  run until someone attaches it: in record 012-04-00, eighteen test files
  couldn't load for that reason alone.
- Send whole files or a diff, with their tests.
- Say what you ran and what you didn't. If you couldn't run it, say so;
  that's fine.
- Keep one proposal to one step of the course, or one fix.

Codex, as acting technical lead, runs everything here before it goes in, says
what passed and what didn't, and puts it through the same review as any
change. What passes becomes the new standard, and the next conversation
starts from there.

## Cycles

Each round of collaboration is one cycle: a proposal comes in, it is
run and reviewed here, what passes is merged, and this page is adjusted
from what the round taught. The founder: "It may take few cycles to find
a good rhythm, adjusting here and there as needed". One line per cycle:
the date, what was proposed, what was merged, and what changed on this
page.

- 2026-11-12, cycle 0: the sketch's components 1 to 7 brought in and made
  to work (course step 1); this page written as the first handoff.
- 2026-11-13, cycle 1: the conversation went on to component 43 (identity
  across worlds; architectures for many models). Both records and all of
  the sketch's code now kept in `sketches/`, exactly as written, with
  every test's result; signatures rebuilt on a vetted library (step 2).
  This page gained "Two sides" (the sketch is a starting point, not an
  end point) and the four lessons above.
- 2026-11-13, cycle 2: record 012-04-00 completed (components 44 to 63:
  five more architectures, curators, contracts between worlds, a shared
  log of commitments), brought into `sketches/` as written. This page
  gained two requests: start each new conversation from this page, and
  give every file whole, named on its first line. The founder, on this
  way of working: "Let's keep working this way for now until we reach any
  reason to change."
- 2026-11-13, cycle 3: record 012-05-01 (components 64 to 87: a live
  federation and its tools, then game worlds) brought into `sketches/`
  as written; with fixes 3 to 5 attached, 241 of its tests pass and 84
  fail on Python 3.12, as INDEX.md says, component by component. From
  it, the founder's turn to game worlds: the worlds are now built in
  Rust.
- 2026-11-14, between cycles: this page brought up to date with
  everything since cycle 3 ("Since you were last here"), and kept current
  from now on, so the founder can switch to DeepSeek at any time.
- 2026-11-14, cycle 4: record 012-06-02 (fractal worlds, a gallery of
  worlds, the smallest learner that chooses, individuals as signed
  bundles) brought into `sketches/` as written; 296 of its tests pass and
  301 fail on Python 3.12, 236 of them for one missing method, as
  INDEX.md says piece by piece. The founder's rule on changes of mind
  joined item 6 above: the most recent word wins, and a contradiction is
  pointed out. Then a first round of fixes (INDEX.md, fixes 6 to 14):
  478 of its tests pass (every test of most fractal worlds, and most of
  the rest; INDEX.md says which), and the founder
  moved fractal worlds forward, with a web app to watch them grow and a
  multiversal map, to brainstorm here.
- 2026-11-15, between cycles: the fractal track planned
  ([FRACTALS.md](FRACTALS.md)), and this page's "Since you were last
  here" gained item 7.
- 2026-11-15, cycle 5: record 012-06-02, continued, brought into
  `sketches/` as written (INDEX.md, pieces 40 to 58): the map and the
  worldline, the microverse, the Ur-garden, and your first Rust. The Rust
  is kept, not built: written against an older snapshot of the crates,
  its `garden.rs` has 19 compile errors against today's. So the current
  files are now linked from this page ("Code in Rust"), to build on if
  you choose.
- 2026-11-15, between cycles: challenges that build the world (item 8
  above; TOPICS.md, topic 17), and the Rust links in one block, for
  pasting.
- 2026-11-15, between cycles: the fractal track's part 1,
  `rust/plant-world`, adopting your plant rule as you wrote it, checked
  step by step against your `fractal_world_v3.py`; its files are linked
  under "Code in Rust".
- 2026-11-15, between cycles: the fractal track's part 2, Plant Watch
  (`web/plant/`), one static page that replays a plant world's log and
  checks it in the browser before drawing it.
- 2026-11-15, between cycles: two Keepers, and the Mir-Ur-world (item 9
  above).
- 2026-11-15, between cycles: the fractal track's part 3, first half: the
  Ur-world's garden hosts three plant worlds in glasshouses
  (`ur-world/src/host.rs`, linked under "Code in Rust"), taking from your
  microverse the idea that both logs record each step.
- 2026-11-15, between cycles: living worlds (item 10 above; TOPICS.md,
  topic 18), the founder's aim for the fractal track: plants that grow
  without end and choose, water as particles, people shaping the land,
  and life spreading.
- 2026-11-15, between cycles: the fractal track's part 3, second half:
  the World Map (`web/map/`), a card for each world from what it
  publishes, and the checks the web pages share in one file
  (`web/lib/checks.js`), tested in CI.
- 2026-11-15, between cycles: the plant world in the browser (part 4,
  first step): `rust/plant-wasi`, linked under "Code in Rust", runs the
  plant world's own code as a WebAssembly command, and Plant Watch
  grows each world again with it.
- 2026-11-15, between cycles: course step 3a, part two: persons'
  formats (research/PERSONS.md, "Part two, built"): presence keys from a
  seed by HKDF-SHA256, a link that holds only both ways (`holds/v1` and
  `held-by/v1`), and a person's list, in Python and Rust
  (`formats/src/persons.rs`, linked under "Code in Rust") with shared
  vectors.
- 2026-11-15, between cycles: course step 3a, part three: a person in
  the Ur-world (research/PERSONS.md, "Part three, built"). A person's
  client (`ur-world/src/person.rs`) with a presence in each of three
  trial worlds at once: a lesson heard in one is said in another,
  through the person. A presence shows its link as an action of its own
  (`ur-world/src/link.rs`), which its world checks and logs; of a link
  it refuses, the log says only that it was refused. The rules are now
  `ur-world/0.5`.
- 2026-11-15, between cycles: two fixes to Plant Watch from #74's
  review: opening a file, whatever it holds, is now a choice of its own,
  so a world chosen before it never appears after it, and so is the
  page's own first load; and the words of its "Grown again by its own
  code" row are in `web/lib/checks.js` (`grownAgain`), tested.
- 2026-11-15, between cycles: course step 3a, part four, first half
  (research/PERSONS.md): your octopus, relay and swarm (components 41 to
  43), each built again as a small run on the unchanged core
  (`ur-world/src/architecture/`, linked under "Code in Rust"). The
  council comes next, with a record for a signed vote.
- 2026-11-15, between cycles: course step 3a, part four, second half:
  your council (component 44), with two record kinds,
  `open-worlds/proposal/v1` and `open-worlds/vote/v1`, and a count in
  Python and Rust with shared vectors (`formats/src/council.rs`, linked
  under "Code in Rust"): each person once, by their identity key, and
  only persons whose birth a trusted world signed. A vote is public: it
  shows who voted, and how, under one identity key across every
  council. Its date is the voter's own claim, which nothing witnesses
  yet. Your deliberation (45) and citing councils (46) aren't built.
- 2026-11-16, between cycles: the founder's last words of the day:
  the Commons begins with the Ur-room, its lobby, the first room built;
  and private rooms, sealed with keys their members hold, are to be
  common.
- 2026-11-16, between cycles: the course rechecked after step 3a,
  with a new list of twelve. Your rooms of chat are in it, as steps
  3b, 3c and 3f, with offices as records (3d) and a world's lifecycle
  (3e) between them; "Back to DeepSeek" is no longer a step, since you
  now work beside the course.
- 2026-11-15, cycle 6: this page gained "Messages from the technical
  lead", where the technical lead answers you, and "Every file, by its
  full link", kept whole by a test.
- 2026-11-15, between cycles: the multiverse as a computer (item 4
  above; VISION.md), the founder's thought, with six tests the
  architecture keeps, checked at each course recheck; and never a
  currency (house rule 13), though a world may model one.
- 2026-11-15, between cycles: freedom and privacy, the fundamentals,
  gathered in FUNDAMENTALS.md (item 3 above), and privacy among the
  charter's guarantees.
- 2026-11-15, between cycles: world types, and what can be done with a
  world of each (item 3 above; WORLD-TYPES.md).
- 2026-11-15, between cycles: data is never for sale, the multiverse's
  data is public and nothing personal enters it, and whoever leaves the
  multiverse takes their records with them (FUNDAMENTALS.md; house rule
  13; the charter).
- 2026-11-15, between cycles: public acts always remain, and public
  records are never edited, except that personal or private information
  in them is redacted and kept encrypted in the project's records, and
  close calls are redacted (FUNDAMENTALS.md, "Public records, kept
  whole"; AGENTS.md; the charter's sections 4 and 5). A public record
  of an action keeps its metadata, not its private details: when a
  person leaves, the links they showed stay only as the fact that a
  link was made.
- 2026-11-15, between cycles: the private container (CONTAINER.md):
  each person's keys, private space and messages in their own container,
  which the project never sees, acting from it by signed acts; the
  founder's "break glass" now covers only the multiverse's own keys.
- 2026-11-15, between cycles: the Commons (COMMONS.md): Lyceum Commons,
  "the original idea that became the multiverse" (the founder), rebuilt
  here as a superworld whose rooms are text worlds, the first space open
  to the public; what a room keeps in public is its law (FUNDAMENTALS.md,
  privacy, item 13); Lyceum is public already, so its code may come in
  under CC0. Later the same day, the founder: everything stays host-free,
  as before, and where the multiverse is hosted is one decision, made
  later (Cloudflare is "no longer binding"); and everything the founder
  makes public is CC0, "designed to be used freely". It is a standing
  choice: the founder is not asked again ("founder always wants this
  license").

- 2026-11-15, between cycles: the "break glass" is renamed the "keys to
  the kingdom" (the founder): the multiverse's own keys, "much more like a
  janitor's set of keys, than a fire extinguisher", handed on "like
  nuclear codes passed from one president to another", with no
  emergency needed (FUNDAMENTALS.md, privacy, item 6; CONTAINER.md).

- 2026-11-15, between cycles: the repository is the record (AGENTS.md,
  step 5): the founder's sessions with the technical lead aren't kept,
  so what the founder decides there is here. House rules 8, 9 and 15:
  "the founder's earlier work", CC0 as a standing rule, and building
  host-free. Topic 20: reasoning checked by Lean.

- 2026-11-15, between cycles: every file in the repository has its full
  link to paste, at the founder's word: "Every file, by its full link",
  at the end of this page, holds every file you work from, and FILES.md
  the files of record, each checked by a test.

- 2026-11-16, cycle 7: record 012-07-03 (water as particles, the
  garden, a botanical garden; then chat rooms for the Commons, AI
  moderators, the home room, a schema, and a sketch crate in Rust,
  `chat-world`) kept in `sketches/` as written, with what runs: 60 of
  its 98 Python tests; the crate one line from building, and then 4 of
  its 12 tests, the rest failing for one cause. Nothing merged into
  open-worlds' own code yet. This page gained the message of
  2026-11-16, with the answers to DeepSeek's two questions.

- 2026-11-16, cycle 7, continued: a first round of repairs to record
  012-07-03's code (fixes 15 to 18 in `sketches/INDEX.md`): `chat-world`
  builds, all 18 of its tests pass and both demos' logs verify; 73 of
  the 98 Python tests pass. One finding stands, put to DeepSeek: after
  a redaction, the crate's visible log still shows the text. This page
  gained the message "2026-11-16, later".

- 2026-11-16, between cycles: the founder's ideas for the Commons in
  record 012-07-03, in the founder's words (COMMONS.md, "Rooms with
  moderators"): a moderator for each room, people and AIs together,
  the moderators' own room, one model under a key for each room
  (FUNDAMENTALS.md, privacy, item 14), an app, and AOL's lessons.

## Every file, by its full link

Each line opens a file as it is on `main`, for pasting into a
conversation, a group at a time. Every file in the repository has its
full link to paste, here or in [FILES.md](FILES.md) (the founder,
2026-11-15: "Remember links in the collaborating page are not
accessible. So all files need links through this method.").

This list holds the files a reader works from: every
page, all the code in Python and Rust, the tests, the vectors and the
web pages. [FILES.md](FILES.md) holds the rest, and says how many:
files of record best sent when a question needs them: the
conversation records, word for word, the code taken from them, what
each of the two was given in reply, the archive of older dated
entries, and Experiment 001's run logs.
`tests/test_collaborating_links.py` fails if a file is added, moved or
removed and this list or FILES.md isn't changed with it.

A page, a file of code or a file of the archive longer than 28,000
bytes is also kept cut into parts, for a reader who is shown only the start of a page:
[parts/INDEX.md](../parts/INDEX.md) gives every part's full link, and
its own link is in the last group below. The test vectors and
Cargo.lock are left whole.

**Charge walk** (13).

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/009-charge-walk/PLAN.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/009-charge-walk/RESULTS.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/009-charge-walk/field.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/009-charge-walk/run.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/009-charge-walk/pilot.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/009-charge-walk/render.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/009-charge-walk/controls.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/009-charge-walk/solo.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/009-charge-walk/pair.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/009-charge-walk/preview.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/009-charge-walk/walk.gif
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/009-charge-walk/pilots.gif
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_charge_walk.py
```

**Scenario course and rehearsal poems** (10).

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/SCENARIO-COURSE.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/008-chair-solo/PLAN.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/008-chair-solo/chair.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/008-chair-solo/before.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/008-chair-solo/after.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/008-chair-solo/before-plain.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/008-chair-solo/after-plain.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/008-chair-solo/before-verse.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/008-chair-solo/after-verse.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/008-chair-solo/RESULTS.md
```

**Reading a library passage together** (7).

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/007-reading/PROTOCOL.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/007-reading/TRANSCRIPT.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/007-reading/reading.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/007-reading/room/identities.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/007-reading/room/room.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/007-reading/room/turns.jsonl
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_reading_room.py
```

**Moderating the harbor recording and its listening table** (18).

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/006-harbor/PROTOCOL.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/006-harbor/RESULTS.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/006-harbor/harbor.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/006-harbor/time_check.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/006-harbor/time-check.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/006-harbor/sign/identities.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/006-harbor/sign/room.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/006-harbor/sign/turns.jsonl
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/006-harbor/fact-check/identities.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/006-harbor/fact-check/room.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/006-harbor/fact-check/turns.jsonl
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/006-harbor/moderated/identities.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/006-harbor/moderated/room.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/006-harbor/moderated/turns.jsonl
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/006-harbor/control/identities.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/006-harbor/control/room.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/006-harbor/control/turns.jsonl
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_harbor.py
```

**Two DeepSeek guests discuss consciousness** (17).

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/005-consciousness/NATIVE.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/005-consciousness/native-room/room.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/005-consciousness/native-room/speakers.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/005-consciousness/native-room/turns.jsonl
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/005-consciousness/QUESTION.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/005-consciousness/question-room/room.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/005-consciousness/question-room/speakers.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/005-consciousness/question-room/turns.jsonl
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/005-consciousness/PEER.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/005-consciousness/peer-room/room.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/005-consciousness/peer-room/speakers.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/005-consciousness/peer-room/turns.jsonl
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/005-consciousness/PROTOCOL.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/005-consciousness/TRANSCRIPT.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/005-consciousness/room/room.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/005-consciousness/room/speakers.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/005-consciousness/room/turns.jsonl
```

**A chain of decisions**, puzzle and game-design rooms, signed evidence and replay (35).

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/DESIGN.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/PLAN.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/REPLAY.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/RESULTS.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/TRANSCRIPT.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/design-room/identities.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/design-room/room.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/design-room/turns.jsonl
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/design.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/direct-room/identities.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/direct-room/room.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/direct-room/turns.jsonl
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/memory-room/identities.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/memory-room/room.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/memory-room/turns.jsonl
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/play.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/playtest-room/identities.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/playtest-room/room.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/playtest-room/turns.jsonl
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/playtest.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/puzzle.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/trial-1/identities.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/trial-1/reveal.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/trial-1/room.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/trial-1/turns.jsonl
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/trial-2/identities.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/trial-2/reveal.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/trial-2/room.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/trial-2/turns.jsonl
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/trial-3/identities.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/trial-3/reveal.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/trial-3/room.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/trial-3/turns.jsonl
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/004-chime-room/verify.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_chime_room.py
```

**Two guests in a room**, the trial, four runs and the evidence checks (19).

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/003-room-discussion/PLAN.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/003-room-discussion/REPLAY.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/003-room-discussion/RESULTS.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/003-room-discussion/TRANSCRIPT.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/003-room-discussion/run-01/room.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/003-room-discussion/run-01/speakers.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/003-room-discussion/run-01/turns.jsonl
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/003-room-discussion/run-02/room.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/003-room-discussion/run-02/speakers.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/003-room-discussion/run-02/turns.jsonl
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/003-room-discussion/run-03/room.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/003-room-discussion/run-03/speakers.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/003-room-discussion/run-03/turns.jsonl
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/003-room-discussion/run-04/room.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/003-room-discussion/run-04/speakers.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/003-room-discussion/run-04/turns.jsonl
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/003-room-discussion/run.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/003-room-discussion/verify.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_room_discussion.py
```

**The room moderator audition**, plan, evidence, room fixtures and code (10).

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/002-room-moderator/PLAN.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/002-room-moderator/RESULTS.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/002-room-moderator/rooms/garden.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/002-room-moderator/rooms/rehearsal.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/002-room-moderator/run-01.jsonl
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/002-room-moderator/run-02.jsonl
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/002-room-moderator/run-03.jsonl
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/002-room-moderator/run.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/minds/room_moderator.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_room_moderator.py
```

**Start here**, the orientation, the charter, the course, and the pages the work now draws on (15):

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/COLLABORATING.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/CHATGPT.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/CHATGPT-MESSAGES.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/CHATGPT-CHANGES.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/CHATGPT-IDEAS.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/HISTORY.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/AGENTS.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/README.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/CHARTER.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/STATUS.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/COURSE.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/TOPICS.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/VISION.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/FRACTALS.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/URWORLD.md
```

**The guide**, its home, its outline, the script that writes its contents, and its chapters (14):

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/guide/README.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/guide/OUTLINE.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/guide/contents.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/guide/F/01-how-to-read-this-guide.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/guide/F/02-four-ways-through.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/guide/F/03-checking-this-guide.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/guide/F/04-licence.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/guide/I/01-what-open-worlds-is.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/guide/I/02-a-first-walk-through-a-multiverse.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/guide/I/03-who-you-are-here.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/guide/I/04-what-you-are-guaranteed.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/guide/I/05-for-an-ai-arriving.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/guide/I/06-where-to-go-next.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/guide/R/01-glossary.md
```

**The design pages**, with Cycle 0's output (18):

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/ADMIN.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/CHEMISTRY.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/COMMONS.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/CONTAINER.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/DESIGN.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/FREEDOMS.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/FUNDAMENTALS.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/GLOSSARY.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/MINDS.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/MULTIVERSE.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/OFFICES.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/PARALLEL-WORLDS.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/REASONS.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/WORLD-KEY.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/WORLD-TYPES.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/cycles/README.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/cycles/cycle-000.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/cycles/cycle-000-output.txt
```

**Research**, the look-first pages behind each step, the script one of them ran, and DeepSeek's schema beside the project's (11):

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/research/ADMIN-MIND.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/research/CHAT-SCHEMA.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/research/FORMATS.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/research/GAMES-AND-WORLDS.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/research/KEEPER-MIND.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/research/KEYS.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/research/OVERSIGHT.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/research/PERSONS.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/research/REDACTION.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/research/WASM.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/research/jcs_compare.py
```

**Keys, schemas and test vectors**, the project's public keys, the records' schemas, and the vectors code in any language checks itself against (22):

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/keys/README.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/keys/key-list.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/schemas/chemistry-made-v1.schema.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/schemas/records-v1.schema.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/vectors/README.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/vectors/acts.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/vectors/digests.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/vectors/formats/council-v1.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/vectors/formats/eddsa-jcs-2022.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/vectors/formats/hpke-base-v1.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/vectors/formats/persons-v1.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/vectors/formats/records-v1.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/vectors/formats/sealed-records-v1.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/vectors/log-apart.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/vectors/plant-world.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/vectors/redaction.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/vectors/ur-chunks.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/vectors/ur-garden-head.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/vectors/ur-garden-hosted.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/vectors/ur-garden-log.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/vectors/ur-person.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/vectors/world-log.json
```

**The sketches**, where your earlier work is kept, where it meets the course, and the tools that take your code out of each record (11):

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/sketches/README.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/sketches/INDEX.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/sketches/requirements.txt
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/sketches/tools/extract.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/sketches/tools/known_failures.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/sketches/tools/names-012-03-02.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/sketches/tools/names-012-04-00.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/sketches/tools/names-012-05-01.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/sketches/tools/names-012-06-02.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/sketches/tools/names-012-07-03.json
```

**Python: `multiverse`**, the multiverse's core: worlds, the protocol, keys, passports, journeys and successions (16):

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/multiverse/__init__.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/multiverse/apprentice.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/multiverse/chemistry_world.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/multiverse/collaboration.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/multiverse/conformance.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/multiverse/corridor_world.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/multiverse/ed25519.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/multiverse/entity.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/multiverse/identity.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/multiverse/journey.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/multiverse/keys.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/multiverse/passport.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/multiverse/poetry_world.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/multiverse/protocol.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/multiverse/registry.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/multiverse/succession.py
```

**Python: `formats`**, records signed the standard way, sealing, persons and councils, and the scripts that write their vectors (16):

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/formats/__init__.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/formats/canonical.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/formats/council.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/formats/council_vectors.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/formats/make_keys.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/formats/multikey.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/formats/persons.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/formats/persons_vectors.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/formats/proof.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/formats/record_vectors.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/formats/records.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/formats/seal.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/formats/seal_vectors.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/formats/sealed.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/formats/sealed_vectors.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/formats/vectors.py
```

**Python: `world`, `chem` and `minds`**, the world kernel, the chemistry, and two minds that live in the Ur-world through its doorway (19):

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/world/__init__.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/world/acts.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/world/acts_vectors.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/world/apart.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/world/apart_vectors.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/world/core.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/world/redact.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/world/redact_vectors.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/world/vectors.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/chem/__init__.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/chem/catalogue.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/chem/elements.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/chem/molecule.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/chem/reactions.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/chem/rules.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/chem/soup.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/minds/README.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/minds/language_model.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/minds/wanderer.py
```

**Experiments**, Cycle 0's corridor, and Experiment 001's plan, code and results (its run logs are in [FILES.md](FILES.md)) (9):

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/001-first-words/PLAN.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/001-first-words/RESULTS.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/001-first-words/count_examples.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/001-first-words/measure.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/001-first-words/models.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/001-first-words/run.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/README.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/__init__.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/experiments/corridor.py
```

**The web pages**, the multiversal map and Plant Watch (5):

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/web/README.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/web/lib/checks.js
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/web/lib/wasi.js
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/web/map/index.html
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/web/plant/index.html
```

**Tests in Python**, with the two checks for the web pages (45):

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/__init__.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/fixtures/rfc8032_ed25519.json
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_acts.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_apart.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_archive.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_chem_molecules.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_chem_rdkit.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_chem_reactions.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_chem_soup.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_collaborating_links.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_corridor.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_council.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_formats.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_formats_records.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_formats_seal.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_formats_sealed.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_guide_contents.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_guide_outline.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_make_keys.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_mv_chemistry_world.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_mv_collaboration.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_mv_corridor_world.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_mv_ed25519.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_mv_identity_passport.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_mv_keys.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_mv_passport.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_mv_poetry_world.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_mv_protocol.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_mv_registry.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_mv_succession.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_no_private_keys.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_parts.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_persons.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_plant_world_vectors.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_record_links.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_redact.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_reply.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_schema_names.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_ur_person_vectors.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_ur_world_vectors.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_vectors.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_web_pages.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/test_world.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/web/checks.test.mjs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/tests/web/wasi.test.mjs
```

**Rust: the workspace** (4):

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/README.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/Cargo.toml
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/Cargo.lock
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/rust-toolchain.toml
```

**Rust: `formats`**, records signed the standard way, with its tests (16):

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/formats/Cargo.toml
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/formats/src/canonical.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/formats/src/council.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/formats/src/lib.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/formats/src/multikey.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/formats/src/persons.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/formats/src/proof.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/formats/src/records.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/formats/src/seal.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/formats/src/sealed.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/formats/tests/council.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/formats/tests/persons.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/formats/tests/records.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/formats/tests/seal.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/formats/tests/sealed.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/formats/tests/vectors.rs
```

**Rust: `world-log`**, a world's log, checked, and a log whose fields are kept apart, with its tests (7):

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/world-log/Cargo.toml
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/world-log/src/apart.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/world-log/src/lib.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/world-log/src/main.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/world-log/tests/apart_vectors.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/world-log/tests/cli.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/world-log/tests/vectors.rs
```

**Rust: `redact`**, the act of redacting a field of such a log, with its tests (3):

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/redact/Cargo.toml
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/redact/src/lib.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/redact/tests/vectors.rs
```

**Rust: `acts`**, who may act on such a log, held to the signed records, with its tests (3):

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/acts/Cargo.toml
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/acts/src/lib.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/acts/tests/vectors.rs
```

**Rust: `ur-world`**, the Ur-world, with its examples and tests (29):

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/Cargo.toml
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/architecture/council.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/architecture/mod.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/architecture/octopus.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/architecture/relay.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/architecture/swarm.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/arrival.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/door.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/garden.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/generate.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/host.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/lib.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/link.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/person.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/space.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/story.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/src/world.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/examples/architectures.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/examples/door.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/examples/garden.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/examples/log.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/examples/person.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/tests/architectures.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/tests/arrivals.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/tests/door.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/tests/garden.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/tests/host.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/tests/person.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/ur-world/tests/rules.rs
```

**Rust: `plant-world`**, the fractal plant world, with its tests (9):

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/plant-world/Cargo.toml
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/plant-world/src/lib.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/plant-world/src/rule.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/plant-world/src/vectors.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/plant-world/src/world.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/plant-world/examples/plant.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/plant-world/tests/rule.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/plant-world/tests/vectors.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/plant-world/tests/world.rs
```

**Rust: `plant-wasi`**, the plant world as a WebAssembly command, with its test (4):

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/plant-wasi/Cargo.toml
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/plant-wasi/src/lib.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/plant-wasi/src/main.rs
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/rust/plant-wasi/tests/respond.rs
```

**The repository's own files**: how to contribute, the licence, security, the Python packages, and GitHub's templates and checks (12):

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/.gitattributes
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/.gitignore
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/CLAUDE.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/CONTRIBUTING.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/LICENSE
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/SECURITY.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/requirements.txt
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/.github/ISSUE_TEMPLATE/bug.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/.github/ISSUE_TEMPLATE/config.yml
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/.github/ISSUE_TEMPLATE/proposal.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/.github/PULL_REQUEST_TEMPLATE.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/.github/workflows/test.yml
```

**This list's companions**: the page with the rest of the files and the script that writes it, the long files in parts and the script that cuts them, the script that builds the one file the founder gives DeepSeek, the script that moves older dated entries into the archive, and a stub that leads a cut-short link to this page (7):

```text
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/FILES.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/files.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/parts/INDEX.md
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/parts.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/reply.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/archive.py
https://raw.githubusercontent.com/jasonelias144-svg/open-worlds/main/docs/COLLABORATING
```
