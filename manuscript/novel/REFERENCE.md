# Reference guide: how the novel gets finished

Written 26 Nov 2026, eighth logging chat, at CT's request ("a reference guide for doing this, policies, procedures,
whatever else you need"). It is the index to everything else, not a copy of it. When a rule here and a rule in a
linked file disagree, CT's words in the chat win, then the linked file, then this one.

The three endgame files: `GOALS.md` (what done is), `TODO.md` (what is next), `REFERENCE.md` (this file, how). Beside
them: `STORY-REPORT-2026-11-26.md` (the evaluation) and `NEXT-BUILD.md` (the structure and the gate for the next build).

## 1. Start of a session (in this order)

1. Both `CLAUDE.md` files (`_workbench` and this repository). Branch `claude/singularity-publication-build-kparqk` in
   both repos; push every commit there, whatever branch the chat was given. No pull requests.
2. `_workbench`: `STATE.md`, and the newest entry in `sessions/LOG.md`.
3. Here, all of each: `WRITING-INSTRUCTIONS.md` (how CT wants it written), `PLAN-CHAPTERS-20-TO-36.md` (what happens;
   sections 10 to 13 are the working plan for 27 to 36), `EDIT-LOGGING-PROCEDURE.md` (mechanics, "What is still open",
   "Where things stand"), `TODO.md` and the checkpoint files its first paragraph names, the accepted chapters in
   `drafts/`.
4. The tools: `manuscript/tools/book/build_book.py` and `ops.py`; `manuscript/tools/book/checks.py` and
   `verify.py`; `manuscript/tools/book/find_in_book.py`.
5. Read both Docs fresh with the Docs connector (the result is saved to a file; copy it and use it as READ.json):
   - v8, the book since 26 Nov: "StS v8 draft (Nov 26)", id `1nSA0h5SlWtlVVPUYdq5AEt5BPjKuew5tKJjw3lWfVk8`. It holds
     every edit, 1 to 223, without the 19 pictures. Run verify.py on it; expect rows 1 to 223 "accepted", nothing
     PARTIAL, and the newer edits (224 to 234 since 27 Nov; `TODO.md` has the current count) "not in the Doc" until CT clears them. Its locked twin is "StS v8 BACKUP (Nov
     26), do not edit" (`18gmZKWiUPyujRkRY_ZSh80ifdchZKtk8oPOpVuycOPM`).
   - v5, the base: "StS v5 draft (Nov 23)", id `1TyvxCS0y_FPXGllFo3vaO2AqyoCBrS-VWX9Aslmp0hA`. Run build_book.py on it;
     every row must pass. Work from its `book.txt`. (The build was build_book.py until 29 Nov; it is build_book.py now, and it writes book.txt.)
   - The old v6 Doc ("StS v6 draft (Nov 25)", `11nzQG2J-FciJ1XvU2LoPNTboL2N7pBVA0Dy-YCxqGuM`) is no longer the book.
     On it verify.py shows the nine old PARTIAL rows (19, 30, 125, 131, 135, 137, 182, 197, 201).
6. Tell CT in one line that you are ready, and the next edit number.

## 2. Where everything is

### Versions and names (29 Nov 2026)

CT, 29 Nov: "remove ambiguous naming, and use variables / constants to help keep track of version bumps and edit
correctly across versions." So no tool or file is named for a version any more, and the version lives in one place.

- **The version** is `"version"` in `publication/novel/build/book.json` (now `v11`). The PDF build has always read it
  there. `python3 manuscript/tools/book/version.py` prints it with the edit range, the next edit, the check rows, the
  base Doc and the next PDF's title. A version bump is CT's call; it is one command, `version.py bump v11`, and the
  build and every PDF title follow it.
- **Edit numbers are counted, never typed:** the last edit is the highest number in `ops.py`; the next is one more;
  the check rows are counted from `checks.py`. `version.py` and every build say them.
- **The base Doc** is "StS v5 draft (Nov 23)" (`version.py`: BASE_DOC_ID). Every build starts from it, whatever the
  version: the book is that Doc plus every logged edit. "v5" is that Doc's own name. Its fresh read is `BASE_READ.json`
  in the commands here.
- **A build writes** `book.txt`, `book.docx`, `book-read.json` and `build.json`. `build.json` is the stamp: the
  version, edits 1 to N, the next edit, the check rows, the base Doc's revision id, the word count and the text's
  sha256. Read it before saying which version or edit a file holds.
- **Drive titles** come from `version.py pdf-title` and `old_pdf_title`, with the folder ids in DRIVE_FOLDER and
  DRIVE_OLDER.

**Names before 29 Nov** (the dated records, checkpoints, drafts and `EDITS.md` keep the old names; read them with this):

| Was | Is |
|---|---|
| `manuscript/tools/edits-v6/` | `manuscript/tools/book/` |
| `manuscript/tools/edits-v6/make_v6.py` | `manuscript/tools/book/build_book.py` |
| `manuscript/tools/edits-v5/checks.py`, `verify.py` | `manuscript/tools/book/checks.py`, `verify.py` |
| `OUT/v6.txt`, `v6.docx`, `v6-read.json` | `OUT/book.txt`, `book.docx`, `book-read.json` (and `build.json`, new) |
| `V5_READ.json` | `BASE_READ.json` (the same thing: a read of the v5 Doc) |
| `manuscript/novel/VERSION` (v0.12) | `manuscript/novel/REPO-COPY-VERSION`: the 19 Nov method's copy, not the book's version |
| "Line in v6.txt" (a column in `knowledge-evidence-2026-11-27.csv`) | kept for now: the sheet is also in Drive, so the header changes only with a Drive sync |

The old tool folders hold a signpost that exits with the new command. The state before the change is on the branch
`backup/2026-11-29-before-renaming` in both repositories.


| What | Where |
|---|---|
| Where things stand right now (29 Nov, V10 at edit 494) and the prompt for the next chat | `CHECKPOINT-2026-11-29-v10.md`; `CUT-READ-PROMPT.md` |
| CT's rulings of 29 Nov on the open questions, in his words | `CT-RULINGS-2026-11-29.md` |
| The PDF CT has now | "StS v11 large print CURRENT (30 Nov, edits 1 to 578, the continuity rulings and the one list).pdf" (`11yDYY4wfL_WvTAPJ2dxAf8V_l1_VJRvr`), 870 pages; change list "StS V11: before and after (30 Nov, edits 502 to 578)" (`1jK0BtY-ciDNDxv9b9iL25rbG_ncjsNTXZG9UI_09nIs`, repo copy `v11-before-and-after-2026-11-30.md`). The V10 and V9 rows below are the ones before it |
| The PDF before that (V10) | "StS v10 large print CURRENT (29 Nov, edits 1 to 494).pdf" (`1OBFfavNvINgDamgXYtFXerjYsI2HL1JR`); change list "StS V10: before and after" (`1ejnFPZEbKRZe7tDVY3TSaMtBirWxCkzIFVpF5sIHg58`, repo copy `v10-before-and-after-2026-11-29.md`). The V9 row below is the one before it |
| Weighing where a new scene goes, or how a stretch should feel: the evidence from the sheets, then five paths to write out before choosing | `python3 manuscript/tools/book/design_paths.py --ch NN OUT/book.txt [--promise "a phrase"]` (29 Nov; `WRITING-INSTRUCTIONS.md`, 15j) |
| Choosing between written-out options once the evidence is gathered: gates, weighted scores with evidence, and what the result turns on | `python3 manuscript/tools/book/decide.py manuscript/novel/decisions/FOLDER` (three CSVs in the folder: options, criteria, scores; it writes `report.md` there). First run: `decisions/2026-11-29-ch17-sunday/` |
| Any stretch of the book broken into its pieces as a spreadsheet: a scene by beats, a chapter by scenes, a part or the whole book by chapters, or every scene one person is in | `python3 manuscript/tools/book/pieces.py OUT/book.txt --ch NN` (also `--scene 17.3`, `--act 2`, `--book`, `--person Grace`, `--lines A-B`, `--by beat`). Writes `manuscript/novel/pieces/NAME.csv` and `NAME-notes.csv` (the judged columns and, for beats, the cuts; kept between runs). Worked example: `pieces/ch17-second-sunday.csv` |
| Which Google Sheet in Drive is which, what each holds, and how to bring one up to date and prove it | `sheets-bridge.json` (registry), `SHEETS-BRIDGE.md` (the same as a page), `manuscript/tools/book/sheets_bridge.py` (29 Nov). Start with `status` |
| Where things stand now (edit 501, 29 Nov), and the write-up of the chat that added the second Sunday | `EDIT-LOGGING-PROCEDURE.md`, "Where things stand (edit 501)"; Claude Doc and Drive Doc "StS: the Chapter 17 Sunday chat (29 Nov)" |
| Rising and falling action, a 1 to 10 score for each scene's start and end | `rising-falling-2026-11-29.csv` and `.xlsx` (scores are Claude's reading, given at edit 463) |
| The scenes where people work a problem out on the page | `problem-scenes-2026-11-29.csv` and `.xlsx`, made by `manuscript/tools/book/problem_scenes.py` |
| Pictures of the story made for CT (29 Nov) | `pictures-2026-11-29/` |
| The book as it stands (every logged edit applied) | build_book.py's `OUT/book.txt` (rebuilt each session from the v5 read) |
| Each edit: who said what, Book now, Change to | `EDITS.md` (summary) and `drafts/chapter-NN.md` (full text, CT's words in bold) |
| Edit status against the Doc | `EDITS-status.md` (written by verify.py) |
| Who knows what, and when (the secrets) | `knowledge-sheet-2026-11-27.md` and its three CSVs; Google Sheet "Surviving the Singularity: story checks" (`11zW0LizfKqEXEmFIrTQ5MpeuW7rLtg9C5mrqm1zjsf8`; which tab is which file, and the edit it holds, are in `sheets-bridge.json`). Rebuilt by `knowledge.py` |
| When every scene happens, and what a calendar can test | `calendar-2026-11-27.md` and its two CSVs; Google Sheet `11zW0LizfKqEXEmFIrTQ5MpeuW7rLtg9C5mrqm1zjsf8`. Rebuilt by `story_checks.py calendar` |
| Who talks to whom, how much, and the sense words in each scene (layer one, rough) | `conversations-2026-11-27.md` and its three CSVs; Google Sheet `11zW0LizfKqEXEmFIrTQ5MpeuW7rLtg9C5mrqm1zjsf8`. Rebuilt by `story_checks.py conversations` |
| What each person wants, when we meet them and by the end; what each person is after in each scene | `desires-2026-11-27.md` and its CSVs (characters, scenes); tabs in the story checks workbook (`11zW0LizfKqEXEmFIrTQ5MpeuW7rLtg9C5mrqm1zjsf8`). Rebuilt by `story_checks.py desires` |
| The conversations that matter: what each wants from the other, what changes, what it sets up or pays off (layer two) | `conversations-layer-two-2026-11-27.csv` (notes in `desires-2026-11-27.md`); workbook tab. Rebuilt by `story_checks.py conversations2` |
| Every money figure on the page, and whether the money adds up | `money-2026-11-27.md` and its two CSVs; workbook tabs. Rebuilt by `story_checks.py money` |
| Where each object is, every time it appears (the amp, the pot, the notebooks, the Telecaster, the tape, the hose, the receipt, the checks, the arms) | `objects-2026-11-27.md` and its CSV; workbook tab. Rebuilt by `story_checks.py objects` |
| The senses, scene by scene: every sound, touch, smell and taste line on the page, the strongest things seen, food eaten with no taste given, and whose words each smell and taste line is | `senses-2026-11-27.csv` (data: `senses-data-2026-11-27.json`, seven readers, all 128 scenes at edit 292, every quote checked by the script); workbook tab "Senses". Rebuilt by `story_checks.py senses`. An inventory, not a score; it replaces `smell-table-2026-11-27.md` as the place to look, and that table's open rows are still CT's to rule on |
| Everything set up, and where it pays off or "never" | `plants-payoffs-2026-11-27.md` and its CSV; workbook tab. Rebuilt by `story_checks.py plants` |
| What happens in each chapter | `PLAN-CHAPTERS-20-TO-36.md`, sections 6 and 11 (11 wins for 27 to 36) |
| Arcs, quarrels, the chain of cause | the plan, section 10 |
| Every open question and its decision | the plan, section 12; anything still CT's is in `TODO.md`, section 1 |
| Ending lines waiting on CT | the plan, section 13 |
| The evaluation of the whole story | `STORY-REPORT-2026-11-26.md` |
| The next build: the book in order, what it is made of, its gate | `NEXT-BUILD.md` |
| What the ending depends on | the plan, section 7 |
| How CT writes, each character's voice | `WRITING-INSTRUCTIONS.md`, sections 5 and 12 |
| Character notes | `characters/<name>/` (gathered by `manuscript/tools/book.py cast`) |
| Which Doc is the book | `BRIDGE.md` (generated: `node scripts/sts-bridge.mjs export md`) |
| The PDF CT has | "StS v9 large print CURRENT (28 Nov, edits 1 to 365, the final review).pdf" (`1w1951hqLXB5Q3S3YNt4sEwd65GTkFYU_`), made 28 Nov in the final review chat; the change list beside it is "StS V9: before and after (28 Nov, edits 323 to 365)" (`1SfFQiUXdS1dIUs9kmDG-xgFg0X8VlJXS0ltQwu9ypf0`). Both in Drive folder "StS Publication Files" (`1QmqU-MsDcqfh1sC5Q_DsGeqcdyf_kLB_`); older builds in `12CbC-hEUy_5rArVtz8v393rc_ciV9Ltv`. Edits 366 on are not in it; V10 is next (`CHECKPOINT-2026-11-28-final-review.md`) |
| The Doc of Chapters 0 to 5 | "StS v9 draft, Chapters 0 to 5 (Nov 27, edits 1 to 270)" (`1EIYyOWtzeRjW6S_XO510lOZ3gnIX7Fts3uOLO7_OcY0`), made on CT's ask from `build_book.py ... --no-pictures`, cut after Chapter 5 (front matter, contents to Ch 5); checked word for word against the built book. A reading copy, not the manuscript; edits still go in GitHub |
| The Doc of Chapters 0 to 11 | "StS v9 draft, Chapters 0 to 11 (Nov 27, edits 1 to 283)" (`1izsflJitkJ08R04aA7vfGnDRQ7dTqmzgUmXYjVlLEsE`), made the same way, through Chapter 11 (both Bidwell "Meanwhile" sections are inside it); checked word for word. A reading copy |
| The PDF of Chapters 0 to 11 | "StS large print, Chapters 0 to 11 (27 Nov, edits 1 to 287).pdf" (`1l31NmLl0HxKGL2lpffz2mtVj-iL90U0U`) in "StS Publication Files", on CT's ask: the build_book.py --no-pictures .docx cut after Chapter 11, then `build.py ... --only large --skip-edit-gate`; 166 pages, every build check passes |
| The free sample PDF, Chapters 0 to 10 | Large print, 151 pages, edits 1 to 291, every build check passes (27 Nov, fifteenth chat, CT: "Recompose the 0-11 PDF ... Before chapter 11"). The build_book.py --no-pictures .docx cut before the Chapter 11 heading (the second Meanwhile stays in) and its Contents entries from Chapter 11 on, then `build.py ... --only large --skip-edit-gate`. On the sites, replacing the 0 to 11 file another chat put up the same day: survivingthesingularity `static/downloads/Surviving-the-Singularity-Chapters-0-10.pdf`, linked from /sample (`main` 5c0c68b9); thecoffeejesus.com/book-sample/ (CT: "call it book-sample"), since 27 Nov a page of its own (`main` 6a520ee): an opening where the cover breaks the glass, then the title page, Contents and the chapters as text, with Send, Save and "PDF only" in its bar; the PDF is `studio/files/book-sample.pdf`. The page's words are `studio/book-sample-chapters.md` there, made by `manuscript/tools/book/sample_md.py OUT/book.docx --before 11` here (21,187 words, the PDF's cut); remake both together. Linked from the homepage ("Read a sample") and the "Can I read some first?" answer. The old 0-11 files are still on both sites, unlinked (CT, 27 Nov, sixteenth chat: take them down; blocked by that session's permission check, not done). Since 27 Nov the homepage cover on thecoffeejesus.com opens onto Chapter 0 through the toast, then "Read the full sample": its words are `studio/book-sample.md` there, the same stretch copied from `book-sample-chapters.md`; recopy it when the sample is remade |
| Drive copy of the edit list | "StS edit list, edits 1 to N (mirror of GitHub)"; its current id is in `EDIT-LOGGING-PROCEDURE.md`, step 10 |
| Build settings (copyright page, cover) | `publication/novel/build/book.json`; build steps in `publication/README.md` |

## 3. Policies (CT's standing rules)

- **Nothing goes into the Google Docs** until CT clears it. Log in GitHub only. (v8 was made on his word, 26 Nov.)
- **His words go in word for word** and are marked his. Smooth only what dictation broke. Mark what Claude worded.
  His notes that aren't for the page never go in the text.
- **Flag every fact Claude invents**, in the report for that chapter.
- **Good, not short.** CT, 26 Nov: "I don't care how long it gets I want it to be good." Cut summary, repeated
  lessons and filler because they are weak, never to hit a count. Still report words in and out so he can see it.
- **Push back on** continuity errors, contradictions, logistics that can't happen and anything that confuses the
  reader. **Not** on his taste or a decision he has made.
- **A question from CT gets an answer, not an action.** Answer first, short. "Think about" and "let's figure out" mean
  plan with him.
- **"Just do it."** Write the chapter, check it, log it, push it, report in a few lines, start the next. Don't fish for
  approval at each step.
- **A correction replaces the edit in place** when the edit isn't in the Doc, and the lesson goes into
  `WRITING-INSTRUCTIONS.md` in the same turn.
- **Read before you claim.** To say whether something is true of the book, read the chapters it covers (use
  `find_in_book.py` to find them), not one grepped line. CT, 26 Nov: "you're just giving me what you think I want ...
  actually read the book ... give me a real answer."
- **No em dashes**, anywhere.
- **Code before tokens.** Grep `book.txt` and the saved reads; a reader (subagent) is for judgment and sweeps, and every
  quote a reader returns gets grep-checked.
- **Make a PDF only when CT asks.** Refresh the Drive mirror of the edit list once, at the end of a session.
- **Ma's calls** are Sunday at 9:40 in the morning; exactly one is at night (Ch 13). He does not go home before
  Chapter 37.

## 4. Procedures

### 4.1 One chapter, start to finish

1. Read the chapter whole in `book.txt` (`find_in_book.py OUT/book.txt chapters` gives the line numbers), its rows in
   the plan (sections 10 and 11), and `WRITING-INSTRUCTIONS.md` sections 5 to 12.
2. Read the lines in other chapters it depends on or feeds (the plan's sections 7 and 12.3; grep for names, objects,
   dates). Check the knowledge sheet (`knowledge-sheet-2026-11-27.md`) for every secret the new lines touch: who
   knows it by then, and who must still not know.
3. Search the book for each new key phrase (`find_in_book.py OUT/book.txt find "phrase"`) so nothing repeats.
4. Write the changes as ops rows in `manuscript/tools/book/ops.py`, above the `ITALIC` list, under a comment line
   `# NNN, Ch NN: what (drafts/chapter-NN.md)`. A find must appear exactly once; a `(start, end)` pair replaces a span.
   In a replacement, a newline starts a paragraph, an empty line is a scene break, `*...*` is italic. Check the span
   for italics first (verify.py can't see them; a replaced span loses them unless wrapped in `*...*`).
5. Add a check row to `manuscript/tools/book/checks.py`: words that must be there, words that must be gone. Use
   only gone-words that are in the Doc now or came in through a logged edit; never a line that is already in the Doc
   as a must-have (both of those make the row show PARTIAL).
6. Run `python3 manuscript/tools/book/build_book.py BASE_READ.json OUT --no-docx`. If an earlier row fails because this
   edit changed its words, narrow that row or update it to the new words; never delete it.
7. Run the checklist in `WRITING-INSTRUCTIONS.md`, section 13, on the new text in `OUT/book.txt`: openers counted, no
   mirrored lines, no counting pattern, no day names that only mark time, messages in italics, numbers in words, who
   is speaking, everyone introduced.
8. Count words in and out (difflib over the old and new `book.txt`) and the chapter's total against its target.
9. Write `drafts/chapter-NN.md`: a short header (sources, words), each change as Book now and Change to (CT's words in
   bold), the facts Claude invented, what touches another chapter. The scratchpad script used on 26 Nov builds the
   Book now and Change to blocks from the ops rows; it is easy to rewrite.
10. Add the edit to `EDITS.md`, above the line "Corrected in place, 26 Nov ...", with the number, a bold title, a few
    lines of what changed and whose words, and "Logged only; not in the v8 Doc yet."
11. Run `python3 manuscript/tools/book/verify.py DOC_READ.json --table manuscript/novel/EDITS-status.md`. The
    PARTIAL list must not grow.
12. Tick the chapter in `TODO.md`. Commit (one change, plain message), push to the branch.
13. Report to CT in a few lines: what changed, every invented fact, what touches another chapter, the words. Then the
    next chapter.

### 4.2 A correction from CT

Change what he named and keep the rest. Edit the edit's ops rows in place (a correction to an edit not in the Doc
replaces it), update its check row and `drafts/` file, add the lesson to `WRITING-INSTRUCTIONS.md` (section 16 table,
and the rule it belongs under), rebuild, verify, commit, push, report in a line or two.

### 4.3 A continuity fix in a logged chapter

Same as 4.2. If the text came in through an edit, change that edit's ops row. If it is the book's old text, add a row
under the edit number it belongs with. Record it at the foot of that chapter's `drafts/` file and in `EDITS.md`.

### 4.4 Checking a claim against the book (a blurb, a synopsis, a plan)

Write the claims to a JSON file (see `manuscript/tools/book/claims-instagram-synopsis.json`), run
`find_in_book.py OUT/book.txt claims FILE.json`, then read the chapters the hits are in. Answer claim by claim: true,
not true (with the line that says otherwise), or not in the book.

### 4.5 Large print PDF (only when CT asks)

`EDIT-LOGGING-PROCEDURE.md`, "Making the large print PDF".

### 4.6 The final copy (only on CT's go)

Ask which way: a new Google Doc from build_book.py's .docx (without `--no-docx`; a fresh v5 read, since picture links
expire), or the logged edits as suggestions in the v6 Doc. Then update `src/lib/data/novel/instances.json`, run
`node scripts/sts-bridge.mjs export md > manuscript/novel/BRIDGE.md`, and remake the Drive bridge page. Name the copy
for what it is ("v7" is taken by a frozen side copy).

### 4.7 End of a session

1. `TODO.md`: boxes ticked, the next edit and chapter at the top, the "Done" line for this session.
2. `EDIT-LOGGING-PROCEDURE.md`: "What is still open" and "Where things stand".
3. `WRITING-INSTRUCTIONS.md`: any new lesson from CT's corrections.
4. `_workbench`: `STATE.md` (Next moves, item 0) and a new entry at the top of `sessions/LOG.md`.
4a. The sheets in Drive, if an edit changed anything a sheet shows: run the generators (the "Rebuilt by" commands in
   section 2), then `python3 manuscript/tools/book/sheets_bridge.py status`. For each workbook it says is behind,
   follow the recipe in the top of `sheets_bridge.py` (stage, upload, copies, plan, verify, record: nothing is typed,
   and `verify` compares every cell). `check OUT/book.txt` must end ALL PASS (it runs every generator again, about 5 seconds; `--no-regen` skips that).
5. The Drive mirror of the edit list, once: upload `EDITS.md` as text/plain (a file reference, not typed) titled
   "StS edit list, edits 1 to N (mirror of GitHub)"; rename the old one with "OLD:" in front and put a pointer to the new one
   at its top; write the new id into `EDIT-LOGGING-PROCEDURE.md` (step 10) and `EDITS.md`.
6. Commit and push both repos.

## 5. Tools

| Command | What it does |
|---|---|
| `python3 manuscript/tools/book/build_book.py BASE_READ.json OUT [--no-docx]` | The v5 Doc with its suggestions accepted, then every ops row, then every check row. Writes `book.txt`, `book-read.json`, and the .docx without `--no-docx` |
| `python3 manuscript/tools/book/verify.py READ.json [--table FILE]` | Where each edit stands in a Doc |
| `python3 manuscript/tools/book/find_in_book.py OUT/book.txt chapters` | Chapter list with line numbers and word counts |
| `... find_in_book.py OUT/book.txt find "regex" ["regex"] [--ch 27-36]` | Every line matching all the regexes, with its chapter |
| `... find_in_book.py OUT/book.txt claims FILE.json` | Evidence for each claim in a list |
| `python3 manuscript/tools/book/final_check.py run OUT/book.txt BASE_READ.json` | The final-pass checker (28 Nov, on CT's ask): everything he caught by eye, found by code. Eight checks: he (runs of the same person at the front of sentences, and steps with no feeling in them), opener, word, speaker, title, habit, phrase, mechanics. Writes `final-check-sheet.csv`. Its docstring has CT's words for each check |
| `... final_check.py batch OUT/book.txt BASE_READ.json --check he [--worst]` | The next open findings in context, each sentence tagged and with whose words it is |
| `... final_check.py mark ID --verdict changed --edit N` (or kept, his, on-purpose, wrong, with `--note`) | Records a verdict in `final-check-ledger.csv` |
| `... final_check.py gate OUT/book.txt` | READY only when every finding has a verdict: the door the V9 PDF goes through |
| `... final_check.py titles OUT/book.txt`, `... pdf FILE.pdf`, `... selftest` | Every chapter title against its chapter; scene-break indents in a built PDF (also in the build's own checks); the checker proved on CT's own examples |
| `python3 manuscript/tools/book/habits.py sheet OUT/book.txt BASE_READ.json` (also piles, batch, deal, use, count, repeats) | The eight counted habits and the moves that vary them (`HABITS-PASS.md`) |
| `python3 manuscript/tools/book/story_report.py OUT/book.txt` | Measures the story: length and talk by chapter, who is on the page, where each thread opens and closes, tics, smells, scenes with only women, long speeches, numbers that must agree |
| `python3 manuscript/tools/book/build_gate.py OUT/book.txt [--todo TODO.md]` | What must be gone and what must be there before the next build (`build-gate.json`), and the unticked boxes |
| `python3 manuscript/tools/book/openers.py OUT/book.txt [--ch 20-36]` | The sentence-opening checker: runs of sentences that open with the same word, runs of pronoun-or-name openers, paragraphs one opener dominates |
| `python3 manuscript/tools/book/version.py` (also `bump vN`, `pdf-title "what is new"`) | The version (from book.json), the edits, the next edit, the check rows, the base Doc, the file names and the next PDF title, in one place (29 Nov) |
| `python3 manuscript/tools/book/history.py OUT/book.txt --ch N [--to M] [--pairs-only]` | The history behind the page (29 Nov, CT: "let's use commits to help decide what to cut"): the newest logged edit in each paragraph and the commit that logged it, and the paragraphs that share their rare words, marked LATER where the second telling came in later. For the repeat pass (`REPEAT-PASS.md`). It finds; it does not judge |
| `python3 manuscript/tools/book/whose_words.py BASE_READ.json "phrase" ["phrase"]` | Where a line came from: the v5 Doc, an ops row, which edit in `EDITS.md` quotes it, which `drafts/` files. Run it before calling a line CT's or Claude's |
| `python3 manuscript/tools/book/knowledge.py OUT/book.txt manuscript/novel --date YYYY-MM-DD` | The knowledge sheet: who knows, suspects or has wrong each of 35 secrets, by chapter and by phase. Its `FACTS` list is the only hand-written part; a quote no longer in the book stops the run |
| `python3 manuscript/tools/book/story_checks.py calendar OUT/book.txt manuscript/novel --date YYYY-MM-DD` | The calendar: a date for each of the 137 scenes, the time words on the page, and 28 checks (weekdays, intervals, ages). It stops if the scene count changes or a quoted line is gone. Money, objects, plants and payoffs, and the senses are to be added as further commands |
| `python3 manuscript/tools/book/story_checks.py desires OUT/book.txt manuscript/novel` | The desires sheet: one row per person (the script finds the first line naming them; the wants are Claude's reading, each with its line) and one per scene (fourteen readers' pass, from `desires-scenes-data-2026-11-27.json`) |
| `... story_checks.py conversations2 OUT/book.txt manuscript/novel` | Layer two of the conversation map: 22 conversations, what each wants, what changes, the line it pays off |
| `... story_checks.py money OUT/book.txt manuscript/novel` | Every money figure on the page (counted) and 12 checks with the lines they rest on |
| `... story_checks.py objects OUT/book.txt manuscript/novel` | Where each object is at every sighting, sorted into book order by the script |
| `... story_checks.py plants OUT/book.txt manuscript/novel` | Every question in the scene sheet's "Opens a question" column with a verdict and the line that pays it; for "never", the words searched and the hits. A sheet question with no verdict stops the run |
| `python3 manuscript/tools/book/sheets_bridge.py status [--strict]` | The sheets bridge (29 Nov, CT: "a code bridge ... carefully and thoroughly connected and up to date"). Each Google Sheet in Drive against the newest edit in `ops.py`: current or behind by N. Registry: `sheets-bridge.json` (every workbook's Drive id, every tab's gid and the file that makes it, the edit it holds); the same as a page: `SHEETS-BRIDGE.md` |
| `... sheets_bridge.py check OUT/book.txt [--no-regen]` | No Google call; build OUT/book.txt at the newest edit first. The registry is whole (every spreadsheet file under `manuscript/novel` is a Drive tab or says why not); every HYPERLINK in the map and the problems sheet opens the row it names (`links --fix`); every `line N` beside a quoted line holds that line in the built book (`pointers --fix`); every CSV agrees with its xlsx twin (`twins --fix`); the problems sheet's "N of the M scenes" is true; `sheets_agree.py` and the scene sheet check pass; the hand-kept "Numbers to check" tab names real scenes that hold its quotes; every Drive workbook holds the newest edit and the source files it was verified from; the notes (procedure, TODO, STATE, LOG) agree on the edit; and every generator, run again into a copy, writes the file in the repo byte for byte. It prints a note, not a failure, for the map's "Worst: line" and "End: line" numbers, which come from an older build |
| `... sheets_bridge.py stage KEY OUTDIR`, `copies`, `plan`, `verify KEY READ.json`, `record` | Bringing one workbook up to date without typing a cell: stage the upload file, create it in Drive as a Sheet, copy its tabs in, send the one `update_spreadsheet` call `plan` prints, read the workbook back with `get_spreadsheet`, and `verify` it cell by cell (formulas, links, title, tab ids); `record` writes the edit into the registry only after a pass. The map is uploaded whole as a new Sheet and the old one retitled OLD: and moved to Older builds |
| `python3 manuscript/tools/book/sheets_agree.py OUT/book.txt manuscript/novel [--map CSV]` | Checks the sheets against each other and the book: scene counts, order, opening lines, quotes. 0 hard disagreements is the pass |
| `python3 manuscript/tools/book/problem_scenes.py OUT/book.txt CSV XLSX` | Writes the problem-scenes sheet |
| `python3 publication/novel/build/build.py OUT/book.docx --only large --skip-edit-gate --over-limit-ok` | The large print PDF as a reading copy when it is over KDP's page limit (`--only print` for regular print) |
| `python3 manuscript/tools/book.py cast` | Rebuilds the character folders |
| `node scripts/sts-bridge.mjs status` | Which Doc is CURRENT |

## 6. Pitfalls learned

- The newest checkpoint is `CHECKPOINT-2026-11-28-final-review.md` (the final review, V9, CT's read of V9, and what V10 needs). Before it: `CHECKPOINT-2026-11-28-final-pass.md`. Older: `CHECKPOINT-2026-11-27-smell.md` (the end of the smell chat; the prompt for the taste
  pass). Before it: `CHECKPOINT-2026-11-27-eleventh.md` (what is open with CT, and the prompt for the smell
  pass). **That prompt has been run** (the smell chat, 27 Nov: edits 235 and 236); don't run it again. Where the
  smell pass stands is in `TODO.md` section 3 and `smell-table-2026-11-27.md`. The other chat of 26 Nov left `CHECKPOINT-2026-11-26-riemann-praether.md`.
- Learned in the smell chat (27 Nov):
  - A new chat is given its own branch (that one got `claude/hello-azhytd`) and `main`'s `BRIDGE.md` and
    `WORKBOARD.md` still say v4. Both are stale. This branch, its `instances.json` and the Drive page "sts-bridge: read
    this first" are right. Ask CT before pushing to this branch if the chat was told to push somewhere else; he said
    yes ("that's the main branch we've been working on").
  - A Docs read comes back as a 1.5 MB file under the session's `tool-results` folder, wrapped in `{"content": ...}`.
    Copy it as it is; build_book.py and verify.py read it that way. The book is about 106,000 words (140,000 tokens), so
    it can be read whole in the chat from `OUT/book.txt` in chunks of about 400 lines.
  - Say whose words a line is only after `whose_words.py` and the record. The perfume line in Chapter 8 was called
    CT's wording, then "the flat one he named"; both were wrong (edit 45: his beats and dialogue, Claude's narration).
  - When CT describes the job in the chat, that is the job, even when a prompt file says it differently. He asked for
    "a pass over all the scenes to determine which ones need to have their smell described"; the file said to start
    with the truck.
  - A list of candidates gets cut before he sees it. The first answer gave eight scenes that "need" a smell; two did
    (his). Mark the rest as optional or drop them.
- Learned in the story sheets chat (fourteenth, 27 Nov):
  - The scene sheet numbers its own rows, and its row 59 is a cut scene ("(cut)"), so from scene 59 on its "#" is one
    more than the scene's place in the book. `story_checks.py`'s `Book` class reads the sheet's numbers; use it.
  - A tab too big to type into a call (the scenes tab is 128 KB) goes up by file reference: upload the CSV to Drive as a
    Sheet (`create_file` with `sha256:<hash>:<path>`), copy its tab into the workbook (`copy_sheet_to_another_spreadsheet`),
    rename the tab, and title the staging file "OLD: staging copy". Nothing is typed, so nothing is mistyped.
  - The scene sheet's "Opens a question" and "Closes a question" columns word the same question differently: matching
    them by script found 9 of 126. The pairings in `PLANTS` are read, not matched.
- Two chats can log on this branch at once. Fetch it and read TODO.md's "Next edit" before numbering; fetch again
  before every commit, and merge (never force-push). On 27 Nov both chats had taken 229 and 230.
- The scene sheet (27 Nov): one row per scene with date, place, whose scene, who is on the page, what turns, threads,
  questions and numbers. Google Sheet id `13hXnHxprSx-IGW_-TOFzeJFHIpzWyicHx_NtTgaya7o`; copy in `scene-sheet-2026-11-27.csv`. It is a snapshot of
  edits 1 to 233, filled by readers; check a cell on the page before relying on it.
- When the current copy changes in the bridge map, two site tests name it and must change too:
  `tests/unit/novel-bridge.test.mjs` and `tests/unit/novel-doc-edit.test.mjs` (they kept "build guard" red from v8's
  making until the tenth chat). Run `npm run test:release` after any change to `instances.json`.
- A polish pass (edit 227): readers return candidates, every quote is machine-matched, and each is read on the page and
  checked for whose words it is before anything changes. Of 50 candidates, 20 were changed. CT's dictated lines, the
  done chapters, the ending and the fire were left; repetition on purpose and quips in light moments are not faults.
- A check row's must-have that a later edit rewrites makes build_book.py fail on the older row; take that string out of
  the older row (rows 172 and 204 were narrowed this way for edits 226 and 227).

- A check row's must-have that is already in the Doc, or a gone-word that never was, makes verify.py show PARTIAL.
  Exactly: a row reads "not in the Doc" only if every gone-word is still in the Doc being checked (v8 from 26 Nov). A gone-word that came in
  through a logged edit (so is not in the Doc) makes PARTIAL; leave it out of the row (learned 26 Nov, edit 222).
- The same find string can sit in two ops rows (an old row and a correction). Change the newest one, and check
  `s.count()` before any scripted replace.
- An ops row's text and its check row must be changed together.
- A replaced span loses italics unless the replacement wraps them in `*...*`.
- Day names, "the way", "He knew", "Then he" chains and mirrored lines creep back in; count them before logging.
- A plan written from grepped lines missed facts the chapters had (Ray quit drinking, Chapter 5). Read the chapter.
- Readers are good at sweeps and bad at judgment calls about CT's taste. Grep every quote they return.
- Count words from `book.txt` with `story_report.py`, never from a file with line numbers in it (the first targets
  were 1,500 words off for that reason).
- An edit that is in the Doc is never changed in place. Add a new row that finds its words and replaces them.
- The Drive connector refuses any call over about 3.1 MB of files. The .docx with its 19 pictures is 5.6 MB, so v8
  was made with `build_book.py ... --no-pictures` (CT's choice, 26 Nov). The PDF (0.9 MB) and the edit list fit.
- A shell heredoc that is not quoted runs anything in backticks (`build_book.py` vanished from a record this way on 26 Nov).
  Quote the heredoc ('EOF').
