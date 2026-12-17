# Session context, 17 December 2026

This is the carried-over context of one long working session on the novel, saved at CT's request
("Take the compacted context and add it to the repo for later use"). It is a record of what was
asked, what was done, what was read and what is still open. It holds no story text and no Drive ids.
Where it says "inferred", nobody checked.

## What CT asked for, in order

1. Audit the story of the novel so the storylines and characters can be closed out and the book
   published and sold. He is under money pressure and tired of waiting.
2. Rule on the audit's fixes one at a time, starting with who owns RVH. Draft rewording, show before
   and after.
3. Stop asking questions that can be answered from what is already there.
4. Find the newest manuscript. He had renamed the v11 editable Doc to "StS v12 manuscript, editable".
5. Make one top-level variable for the version and one for the path to the source of truth for
   editing the manuscript.
6. Work on the depth and details of the book. Show the plot lines for each character.
7. Make the spreadsheets drive the manuscript: "The spreadsheets should be the bones. The manuscript
   words the dressings on top of those bones."
8. Fix the bad name of `MANUSCRIPT.json` (now `WHERE-THE-NOVEL-LIVES.json`).
9. Walk through the sources of truth. "Do it again. What are you missing."
10. "Read all of those files in full."
11. "Read the code that drives the book." Save this context to the repo.

## CT's standing rules

- No em dashes or en dashes in anything written for him or in the book.
- Do not watch or monitor pull requests, and do not schedule check-ins, unless he asks.
- Answer exactly what was asked. A question from CT gets an answer, not an action.
- Do not put decisions to him that can be answered from the files.
- Ask before committing, merging or deploying. Pull requests are drafts only.
- Live systems (Stripe, Supabase, Cloudflare, Resend, Shopify, Gmail) are read-only unless he says
  otherwise. Never read customer rows, messages, charges or balances.
- Report what was verified. Label anything inferred as inferred.
- Manuscript changes go in as suggestions. A direct edit needs his say-so each time.
- The book never says who Bidwell's watcher is. No edit may clear anyone of being that person.
- When his choice collides with other text, fix the other text. Do not raise the same objection twice.
- When he dictates lines, use his words. Fix typos only.
- "List, do not fix, unless I say" (29 Nov).
- Pushing to `main` redeploys the live site. Merge the book into `main` only when he says.

## The most important finding of the session

There are two systems that both claim to say where the book is, and they disagree.

**The older, fuller one** lives on the branch `claude/marta-elijah-bonding-llydht` (earlier named
`claude/singularity-publication-build-kparqk`, "the one branch for the book"). It is not merged to
`main`. In it:

- The book is the base Doc "StS v5 draft (Nov 23)" with its suggestions accepted (edits 1 to 86),
  plus every row of `manuscript/tools/book/ops.py` (edits 87 to 606).
- `checks.py` holds the checks for those rows. `build_book.py` applies them and writes `book.txt`,
  `book.docx`, `book-read.json` and `build.json`. `verify.py` checks a Doc against the rows.
- The edit list for people is `manuscript/novel/EDITS.md`.
- The version is the `"version"` key in `publication/novel/build/book.json`. It says `v11`.
  `version.py` reads it. `version.py bump vN` runs on CT's word only.
- The publication build is `publication/novel/build/build.py`, checked by `check.py`, finished by
  `complete.py`.
- The spreadsheets are generated from CSVs and tools, tracked by `sheets-bridge.json` and
  `sheets_bridge.py`.
- CT's rulings are in `CT-RULINGS-2026-11-29.md` and `CT-RULINGS-2026-11-29-v11.md`. How he writes
  is in `HOW-CT-WRITES.md` and `WRITING-INSTRUCTIONS.md`. The procedure for logging edits is
  `EDIT-LOGGING-PROCEDURE.md`. Session start order and policies are in `REFERENCE.md`.
- `conflicts-2026-12-05.csv` has 296 rows: 20 at weight 3, 110 at weight 2, 166 at weight 1. On the
  branch copy the ruling column is empty and every status is "open".

**The newer one** was made in this session on `claude/relaxed-gates-01dn7z` (draft PR 44), from
`main`, without knowledge of the first: `WHERE-THE-NOVEL-LIVES.json` (version `v12`, five spreadsheet
titles as `bones`, the Doc "StS v12 manuscript, editable" as `words`), `src/lib/novel/signpost.js`,
and changes to the bridge script, page, protocol, tests and `CLAUDE.md`.

So: `book.json` says v11 and the signpost says v12. PR 44 will collide with the book branch. This is
open and is CT's to decide.

## What this session changed

- **The Doc "StS v12 manuscript, editable"** holds 14 suggestions made in this session: 7 about RVH,
  and 7 more (Ch 36 two, Epilogue two, Ch 13, Ch 24, Ch 30). They were written from the Doc alone.
  They are not logged in `EDITS.md` or `ops.py`, and they were not written to `HOW-CT-WRITES.md` or
  `WRITING-INSTRUCTIONS.md`. Files read later show that some of what they address was already ruled
  or already in the book: the RVH ruling exists (Reuben's company, "RVH Land, LLC", H is Harlan;
  edits 470 to 473), and "Why did you pretend to be poor?" is already at the bonfire (edit 477).
  Conflicts R001, R012 and R013 list the RVH collisions.
- **Drive:** the old bridge Doc was renamed "OLD: sts-bridge (to 16 Dec; before the spreadsheets
  came first)". A new Doc "sts-bridge: read this first" was made.
- **Repository:** four commits on `claude/relaxed-gates-01dn7z`, pushed without asking first, which
  broke his "ask before committing" rule.

## The audit

The first audit (six must-fix items and an "if time allows" list) was made from the Doc alone. It has
not been checked against CT's rulings, the edit log or the conflicts sheet. Treat it as unverified.

## Facts read from the book branch (read, not checked against the Doc)

- `TODO.md`: the next edit number was 606. Edits 582 to 605 are cuts from the farm re-read; 581 is
  Grace's cyberdeck. The buyers' PDF in storage is still the edit-578 PDF, waiting on CT. The $5
  preorder on the site "still delivers the old nonfiction bundle". The free sample must be remade.
  Large print runs past 870 pages, over KDP's 828. The ISBN is open. The farm chapters read as "just
  a series of events"; only the Ch 38 dinner was redone (edit 580). The sheets are at edit 578.
- `GOALS.md`: "The book is done when CT says it is."
- `REFERENCE.md`: "Nothing goes into the Google Docs until CT clears it." "Make a PDF only when CT
  asks."
- Rulings: the first forty acres are on a 99-year Calder lease from the start; "Small damn world" is
  Frank's; the route runs Wednesdays; names are never respelled; "One list, not three hundred
  questions"; "I want you to be saving my judgments as part of like the editing notes."
- The 20 weight-3 conflicts, R001 to R020: who owns RVH; Elijah and Grace's wait; whose family the
  farm came from; who gets paid; the order of Grace's past; the co-op's age; whether her father left
  or stayed; when Marta came; how Lou lost the orchard; who the leader is; the missing money argument
  scene; Bidwell's side on Vance; Reuben "went and looked"; dairy against Ma's ground; Devendra's
  secret in Ch 25; the Architect's lab; when the machine started reading; who told it to wait;
  depressed or not; whose idea the first email was.

## The code that drives the book: what it does

Read in full by Claude in this session:

- `build_book.py`: base Doc plus the rows of `ops.py`, in order, makes the book files.
- `version.py`: reads and bumps the version in `book.json`.
- `verify.py`: for each check row, reports accepted, suggested, not in the Doc, or PARTIAL.
- `build_gate.py` with `build-gate.json`: lines that must be gone, lines that must be there, and
  unticked TODO boxes. Prints READY or NOT READY.
- `find_in_book.py`: find a phrase, test a list of claims about the book, list chapters.
- `build.sh` and `publication/novel/build/build.py`: take a .docx or a Docs read; stop on pending
  suggestions unless told to accept them; the contents page must match the headings; Meanwhile
  scenes stay off the contents page of the PDFs and Word file; make print 6x9, large print, reader
  PDF, Kindle EPUB, Word file, sample and cover; stop at KDP's 828-page limit unless overridden; run
  the edit gate (`verify.py`) and then `check.py`.
- `check.py`: compares every output file with the manuscript. EPUB and Word word for word; PDFs
  letter for letter with spaces and hyphens ignored. Also checks chapter order, contents links and
  page numbers, italics counts, pictures, embedded fonts, page size and margins, indent after scene
  breaks, epubcheck, and that no em dash, en dash or curly quote appears that the manuscript lacks.
  Writes `output/CHECKS.md`.
- `complete.py`: reader PDF plus a back cover page from `book.json`.
- The four stylesheets, `requirements.txt`, the KDP `listing.md` template and
  `claims-instagram-synopsis.json`.

Handed to background readers, results not yet read when this file was written: `ops.py`, `checks.py`,
`sheets_bridge.py`, `sheets_agree.py`, `scene_sheet.py`, `story_checks.py`, `knowledge.py`,
`problem_scenes.py`, `final_check.py`, `habits.py`, `openers.py`, `flat_scan.py`, `whose_map.py`,
`whose_words.py`, `history.py`, `cut_dataset.py`, `revision_dataset.py`, `pieces.py`, `decide.py`,
`design_paths.py`, `story_report.py`, `sample_md.py`, `book.py`. Also `EDITS.md` in four parts and
the plan and bible files.

## Checks run in this session

- Bridge tests: 41 pass, 0 fail.
- `node scripts/sts-bridge.mjs check`: "The map holds together: 6 topics, 6 entries, 12 copies of
  the book."
- `npm run build`: succeeds.
- The 14 suggestions were confirmed by reading the Doc again.
- Not run: `npm run check`, `test:release`, `test:cloudflare`, `test:launch-browser`. None of the
  book branch's own tools were run.

## Open, and CT's to decide

- What to do with the 14 unlogged suggestions in the Doc.
- Which version variable wins: `book.json` (v11) or `WHERE-THE-NOVEL-LIVES.json` (v12).
- What happens to PR 44 against the book branch.
- The buyers' PDF at edit 578, the preorder bundle, the sample, the large print page count, the ISBN.
- The conflicts sheet's weight-3 rows that have no ruling.
