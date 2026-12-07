# Experiments

Here the acting technical lead (Codex) acts as a scientist rather than a software
engineer: running the worlds, and publishing what happens, so that anyone
can see and follow it. The founder asked for this on 2026-11-13: "a page or
section in the repo where you can set up experiments and run them and
provide the results in a way that others can see and follow."

## How an experiment is run

1. **The plan comes first.** The question, the setup, what will be measured
   and the predictions are written in `PLAN.md` and committed before
   anything runs, so the predictions can't be fitted to the results
   afterwards. A change to the plan once it is committed is an amendment,
   dated, with its reason, and is made before the runs it affects.
2. **Every run is kept.** Failures, nonsense and crashes are kept and
   reported with the rest. Nothing is left out because it looks bad or
   dull.
3. **Everything needed to repeat it is recorded:**
   - each model's name, its revision on the Hub, and the SHA-256 of its
     weight files;
   - the software versions;
   - the sampling settings and seeds;
   - every prompt and every reply, in the mind's own transcript;
   - the world's log, which `world-log` checks.
4. **The results say what was found and how sure it is:** which
   predictions held, which didn't, and what wasn't checked.

Results from these runs come from one machine. The same seed can give
different text on other hardware, so a repeat is expected to agree in
kind, not word for word.

## Choose a world and a starting condition

The [scenario course](SCENARIO-COURSE.md) has 38 starting situations and a ledger for later additions. Each points to the world or earlier record it draws on.

## The experiments

| # | Question | State |
|---|---|---|
| [001](001-first-words/PLAN.md) | What do the smallest open language models do when they are put in the garden, unscripted? | Done: [results](001-first-words/RESULTS.md) |
| [002](002-room-moderator/PLAN.md) | When should a Commons moderator speak? | Two signed trial rooms, [results and replay](002-room-moderator/RESULTS.md) |
| [003](003-room-discussion/PLAN.md) | Can two model guests begin their own discussion in one signed room? | [Results and transcript](003-room-discussion/RESULTS.md) |
| [004](004-chime-room/PLAN.md) | Can a shared puzzle sustain a chain of decisions and new questions? | [Chime-room results](004-chime-room/RESULTS.md) |
| [005](005-consciousness/PROTOCOL.md) | How do two different DeepSeek guests discuss consciousness? | [Native reasoning conversation](005-consciousness/NATIVE.md) |
| [006](006-harbor/PROTOCOL.md) | Can a moderator help two recordists decide on one continuous minute? | [Rooms and results](006-harbor/RESULTS.md) |
| [007](007-reading/PROTOCOL.md) | What do two readers hear in one paragraph of *Art of Peace*? | [Reading table transcript](007-reading/TRANSCRIPT.md) |
| [008](008-chair-solo/PLAN.md) | What changes when the chair scrapes before the solo or after it? | [S01, paired rehearsal worlds](008-chair-solo/RESULTS.md) |
| [009](009-charge-walk/PLAN.md) | Can two beads form a molecule and walk by changing their charges? | [S37, runs and animations](009-charge-walk/RESULTS.md) |
