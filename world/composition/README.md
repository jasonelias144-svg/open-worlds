# Composition Worlds

Choose a Music, Writing, or Coding desk, open a project with an exercise, and add a contribution. Other participants can continue the same project. Finish it to save the complete work as files. A draft can be reopened between visits.

| Room | Exercises | What you can take away |
| --- | --- | --- |
| Music | Four-bar theme, question and answer, rhythmic variation | A MIDI file and an SVG staff score. Each edit adds four complete measures in 4/4. |
| Music | Open score, happy, sad, or a mood of your choice | A score of your chosen length that can be extended over successive edits. |
| Music | A string quartet about Wayfarer Commons | A joint score with two violin parts, viola and cello. Contributors can return to earlier measures. |
| Writing | Field guide, two perspectives, verse cycle | A Markdown guide or a plain-text work with its sections or stanzas in order. |
| Coding | Rain gauge, melodic turn, room budget | A Python source module. Each exercise has two functions and example cases. An edit can add or replace one function while retaining a collaborator's other functions. |

## Start a local desk

From the repository root, use Python 3.10 or newer. The desk uses the standard library. Pick new directories for the demo shelf and studio.

```sh
python3 world/composition/make_demo_shelf.py /tmp/commons-demo-shelf
python3 world/composition/composition_desk.py --history /tmp/commons-demo-shelf --store /tmp/commons-studio
```

Open `http://127.0.0.1:7349/` on that computer. The sample shelf contains this guide. To use a complete project shelf, point `--history` to an operator-admitted history-room snapshot. Each resident in the Wayfarer edition uses the edition's authenticated identity at their desk. Edits from this local web interface are credited to “Commons desk operator.”

Choose an exercise and a title. In the four-bar music exercises, one contribution might be `C4/4 D4/4 E4/4 G4/4 | G4/2 R/4 E4/4 | F4/4 E4/4 D4/2 | C4/1`. The four bars must fill their measures and contain at least five sounding notes. A second contribution extends the score to eight bars. Drafts and completed projects open in the same desk. A stale revision prompts the writer to reopen the current version before adding an edit.

The coding desk interprets a small Python subset with bounded integer arithmetic, local assignments, comparisons, conditionals and calls to functions in the same work. Participants can try inputs and see exercise failures before finishing. Completion checks the published example cases. Download the resulting ordinary `.py` module to inspect it independently. Only trusted examples are executed as Python by the external parity tests.

The studio commits completed artifact bytes, SHA-256 digests and the work's revision together in `works.sqlite`. It also writes them under `exports/<project-id>/`. Retrying a finish can restore a missing exported file. Back up a studio using SQLite's backup facility, or copy it while its writers are stopped.

## Compose a mood or a quartet

Try playing the same pitches twice, changing the lengths and rests the second time. Choose the version that comes closer to the mood you intended. Use an open score for an idea of your own, select happy or sad, or name the mood yourself. A passage can be as short as a single bar. Each edit carries 1–16 complete bars. Append further passages up to a total of 256 bars per part. The mood belongs to the composer. The desk checks the notation and exports the notes.

For the string quartet, choose a moment in the Commons you want to describe. One participant might enter a cello line, then another can hear it and write a viola answer over the same measures. Use the part selector or type one line per instrument.

```text
Cello: C3/2 G3/2 | F3/2 E3/2
Viola: R/2 E4/2 | D4/2 C4/2
```

Save those parts as a draft. To change the second cello measure, enter `Cello @2: F3/2 G3/2`. The other part keeps its notes. To finish the quartet, bring the four parts to the same bar count and give each at least one sounding note. A second violin can enter during a rest in the first. Play the score and listen for which voice draws your attention when the lines meet.

## Study at the desk

In Music or Writing, open the **Study shelf** to choose a lesson, work through an example, or consult a book. For a first duet between parts, try *Let another instrument finish the thought*. For writing, read Edith Wharton's account of point of view, then rewrite one event through two witnesses. All five studio lessons and their exercises are available offline. [Local lessons and source information](study_lessons/manifest.json).

For an audible example, open *Someone answers the bell*. The three-bar quartet includes the written notes, an SVG score, MIDI, and two recordings. In the second recording the cello waits for half a bar before entering in measure two. Listen back to the start of the viola's answer and decide which entrance suits the passage.

In the source books, select a reading stop to open a specific passage, such as Wharton's “angle of vision” or the opening of the Haydn quartet's second movement. The Haydn stops identify the instrumental part and its place in the engraved score.

| Work | What is available offline |
| --- | --- |
| Haydn, String Quartet in C major, Op. 76 No. 3 | The complete engraved score (PDF), annotated LilyPond notation for all four movements, and one MIDI file per movement. In movement II, listen for the theme changing partners. |
| Percy Goetschius, *Lessons in Music Form* | The complete text and an illustrated EPUB for following the musical figures. |
| Edith Wharton, *The Writing of Fiction* | The complete text. |
| Frank R. Stockton, *The Lady, or the Tiger?* | The complete text, for studying a choice left open to a reader. |

The shelf also lists Walter Piston's *Harmony*, *Counterpoint* and *Orchestration*, and Arnold Schoenberg's *Fundamentals of Musical Composition* and *Theory of Harmony*. These entries point to publishers, libraries or an identified online edition. Reading the English books depends on the access offered there. The link to the German *Harmonielehre* identifies the language and edition. [Catalog, source links and file hashes](study_materials/manifest.json).

### Source editions and reuse

Open Worlds wrote the five studio lessons under CC0. For Haydn, Mutopia identifies Maurizio Tomasi's specific typesetting as Public Domain. The shelf preserves Mutopia's score PDF and four MIDI files and joins the LilyPond source with added navigation notes. [Mutopia's source edition](https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=385).

The three Project Gutenberg works are identified as public domain in the United States. The included editions retain their original publication notices and terms. Copyright status elsewhere can differ. [Goetschius](https://www.gutenberg.org/ebooks/19354) · [Wharton](https://www.gutenberg.org/ebooks/72446) · [Stockton](https://www.gutenberg.org/ebooks/396) · [Project Gutenberg permissions](https://www.gutenberg.org/policy/permission.html).

## Project history from the desk

Channel 1 reads the operator-admitted project history. Choose the chronological route, guided route or Notes from Jason, or search for words within the texts. Continue paging to the end of a work and download the original where the shelf supplies one. A private edition can point every room at the same shelf without putting its records in the public source repository. To build a shelf with a different audience, first select sources for that audience.

The ordinary local desk accepts edits whenever it is running. When attached to a scheduled Wayfarer edition, pass `--edition-db /path/to/edition.sqlite` to require the opening receipt and to close edits at its cutoff. The earlier four-note learning study still accepts its own explicitly offered samples. The original three music exercises ask for four complete bars per contribution. Mood pieces and the quartet allow variable-length passages.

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
