# Composition Worlds

Choose a Music, Writing, or Coding desk, open a project with an exercise, and add a contribution. Other participants can continue the same project. Finish it to save the complete work as files. A draft can be reopened between visits.

| Room | Exercises | What you can take away |
| --- | --- | --- |
| Music | Four-bar theme, question and answer, rhythmic variation | A standard MIDI file and an SVG staff score. Each edit adds four complete measures in 4/4. |
| Writing | Field guide, two perspectives, verse cycle | A Markdown guide or a plain-text work with its sections or stanzas in order. |
| Coding | Rain gauge, melodic turn, room budget | A Python source module. Each exercise has two functions and example cases. An edit can add or replace one function while retaining a collaborator's other functions. |

## Start a local desk

From the repository root, use Python 3.10 or newer. The desk uses the standard library. Pick new directories for the demo shelf and studio.

```sh
python3 world/composition/make_demo_shelf.py /tmp/commons-demo-shelf
python3 world/composition/composition_desk.py --history /tmp/commons-demo-shelf --store /tmp/commons-studio
```

Open `http://127.0.0.1:7349/` on that computer. The sample shelf contains this guide. To use a complete project shelf, point `--history` to an operator-admitted history-room snapshot. Each resident in the Wayfarer edition uses the edition's authenticated identity at their desk. Edits from this local web interface are credited to “Commons desk operator.”

Choose an exercise and a title. In Music, one contribution might be `C4/4 D4/4 E4/4 G4/4 | G4/2 R/4 E4/4 | F4/4 E4/4 D4/2 | C4/1`. The four bars must fill their measures and contain at least five sounding notes. A second contribution extends the score to eight bars. Drafts and completed projects open in the same desk. A stale revision prompts the writer to reopen the current version before adding an edit.

The coding desk interprets a small Python subset with bounded integer arithmetic, local assignments, comparisons, conditionals and calls to functions in the same work. Participants can try inputs and see exercise failures before finishing. Completion checks the published example cases. Download the resulting ordinary `.py` module to inspect it independently. Only trusted examples are executed as Python by the external parity tests.

The studio commits completed artifact bytes, SHA-256 digests and the work's revision together in `works.sqlite`. It also writes them under `exports/<project-id>/`. Retrying a finish can restore a missing exported file. Back up a studio using SQLite's backup facility, or copy it while its writers are stopped.

## Project history from the desk

Channel 1 reads the operator-admitted project history. Choose the chronological route, guided route or Notes from Jason, or search for words within the texts. Continue paging to the end of a work and download the original where the shelf supplies one. A private edition can point every room at the same shelf without putting its records in the public source repository. To build a shelf with a different audience, first select sources for that audience.

The ordinary local desk accepts edits whenever it is running. When attached to a scheduled Wayfarer edition, pass `--edition-db /path/to/edition.sqlite` to require the opening receipt and to close edits at its cutoff. The earlier four-note learning study still accepts its own explicitly offered samples. The music composition desk always asks for four complete bars per contribution.

Export all finished works together for outside inspection:

```sh
python3 world/composition/composition_export.py --store /tmp/commons-studio --out /tmp/commons-finished.zip
python3 -m zipfile -t /tmp/commons-finished.zip
```

Use a fresh output filename. The archive's manifest lists each work, revision, filename, byte count and digest. Drafts stay in the studio.

For a minimal schema and a one-record working example see [the demo shelf builder](make_demo_shelf.py). For paging, integrity and original-file behavior see [the library tests](test_composition_library.py). Run the composition test suite from the repository root:

```sh
python3 -m unittest discover -s world/composition -p 'test_*.py' -v
```
