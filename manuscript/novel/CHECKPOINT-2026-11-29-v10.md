# Checkpoint, 29 Nov 2026: V10 is built at edit 494; the next chat reads it for cuts

Written at the close of the chat that ran 28 and 29 Nov (the final review, CT's read of V9, the spreadsheet pass, his
rulings on the open questions, V10). The prompt for the next chat is `CUT-READ-PROMPT.md`.

## Where the book stands

- **Edits 1 to 494 are logged. The next edit is 495.** `make_v6.py` on a fresh read of the v5 Doc: 1,059 replacements
  for edits 87 to 494, all 495 check rows pass (measured 29 Nov). Edits 224 to 494 are in GitHub only; neither Doc was
  changed.
- **The PDF CT has is V10:** "StS v10 large print CURRENT (29 Nov, edits 1 to 494).pdf"
  (`1OBFfavNvINgDamgXYtFXerjYsI2HL1JR`) in "StS Publication Files", with "StS V10: before and after (29 Nov, edits 366
  to 494)" (`1ejnFPZEbKRZe7tDVY3TSaMtBirWxCkzIFVpF5sIHg58`; repo copy `v10-before-and-after-2026-11-29.md`, 167
  changes). The V9 PDF is marked OLD in "Older builds".
- **Size (measured from the built text and the builds, 29 Nov):** about 119,947 words; V9 was 111,133. Large print is
  858 pages, over KDP's 828-page limit for 6 by 9, so it was built with `--over-limit-ok` as a reading copy. Regular
  print is 409 pages, about $5.91 a copy by the build's KDP formula.
- **Where it grew since V9 (words, counted by chapter):** Ch 26 +2,423 (now 7,344), Ch 27 +1,371, Ch 17 +1,157 (now
  7,670, the longest), Ch 39 +702, Ch 25 +562, Ch 15 +507, Ch 18 +460, Ch 19 +435, Ch 8 +321.
- **Checks:** `final_check.py gate` READY; `sheets_agree.py` 0 hard disagreements; the scene sheet has 135 rows (row
  135 is Grace's room, edit 489, at book order 82); the map covers 134 scenes through edit 494.

## What this chat did after the V9 read

1. The spreadsheet pass, edits 435 to 466 (CT's beats: the birthday and the Telecaster, the harvest fire, the bonfire,
   the Bear Flag reunion, Go, Ruby's conference kitchen, Marta the treasurer and more), every sheet rebuilt, and the
   rising and falling action map (`rising-falling-2026-11-29.csv`).
2. CT's rulings on about fifty open questions, edits 467 to 488. All of them, in his words:
   `CT-RULINGS-2026-11-29.md`. The big ones: Reuben's company is the buyer of Ma's farm and is named RVH Land, LLC;
   the route runs on Wednesdays; every restaurant line about price has a source; Lou is a veteran.
3. A sheet of the scenes where people work a problem out on the page: `problem-scenes-2026-11-29.csv` (32 of the 95
   scenes from Chapter 16 on; Claude's count from the scene sheet).
4. Pictures of the story for CT: `pictures-2026-11-29/`.
5. On "Yes, you should write them": his six held pieces, edits 489 to 494 (Grace's room over the laundromat, the bed
   scene's "four or five months" and the play fight, the Claypot tease, Grace's quad, the animals at arrival, grocery
   money for every household). Then V10.
6. Lessons from all of it: `WRITING-INSTRUCTIONS.md`, section 15i.

## Next, in CT's words (29 Nov)

"I want you to read through it and help determine what we can cut."

That read is the next chat's job. Nothing has been cut and no candidate list exists yet.

## Still open

- **Reuben's company.** CT ruled the LLC is one company and there is no contradiction. The page still has Bidwell's
  "I have eleven companies up there", his reader's "A man named Vance", Devendra's "The three letters. RVH. That was
  us." and Reuben's surprise in Chapter 33, with no line joining them. Raise it only if he does.
- **Drive is six edits behind GitHub.** Both Google Sheets (scene sheet and the 16 story-check tabs), the edit list
  mirror and the map sheet are at edit 488. GitHub is at 494 and has scene 135 in every sheet.
- **Not done for V10:** the pronoun pass on the later chapters; a whole read of Chapter 37 in place.
- **The map's scores** were given at edit 463; scenes changed since then were patched, not scored again.
  The desires, senses and layer-two sheets were patched the same way. The character folders are stale.
- **Large print** does not fit KDP's limit. Regular print does.
- **Parked by CT:** the free sample (it lacks edits 323, 349, 350, 351, 366, 367, 369, 459, 464, 467, 474, 479, 485,
  486, 488, 491), the pronoun pass in Chapters 0 to 10, edits 224 to 494 into a Google Doc, the print price and
  edition, the ISBN ("I'll get there"), the merge to `main` ("no").
- **Drive housekeeping:** he said yes to marking the v6 and v7 Docs "OLD:" at close-out; not done. Duplicate builds
  are not trashed until he says "trash them".
- Check rows 90 and 267 each carry a number used twice. Harmless; do not renumber.

## Slips in this stretch, so they are not repeated

- A commit of edit 473 went up with a check row failing, because the build was piped and the pipe's exit status hid
  it. Write the build's output to a file, test the file, then commit.
- `runchecks.sh` hid "no longer match" lines, so two sheet quotes went stale after edits 476 and 480. It shows them
  now. A blanket replace to fix the quotes then changed two ops rows; never run a replace across `ops.py`.
- A narrowing script left a check row with broken syntax. Run the build after every change to `checks.py`.
- CT's own question was logged as a line of the book (edit 456, undone in 460). A question from him is a question.
- Numbered question lists lost him ("I don't know what you're talking about"). Say each thing plainly with its line.
- Ideas offered to fill a gap (clients for Grace, labels on the jars) were turned down as filler. Start from a problem
  on the page.
- Ruby's sandwich lines were put in the wrong order; Lou was given "Small damn world"; tickling was written where he
  wanted a play fight. Keep his order, his speaker, his action.

## Ids

| What | Id |
|---|---|
| v5 Doc, the base (read fresh; never edited) | `1TyvxCS0y_FPXGllFo3vaO2AqyoCBrS-VWX9Aslmp0hA` |
| Drive folder "StS Publication Files" | `1QmqU-MsDcqfh1sC5Q_DsGeqcdyf_kLB_` |
| "Older builds" | `12CbC-hEUy_5rArVtz8v393rc_ciV9Ltv` |
| V10 large print PDF | `1OBFfavNvINgDamgXYtFXerjYsI2HL1JR` |
| V10 before and after | `1ejnFPZEbKRZe7tDVY3TSaMtBirWxCkzIFVpF5sIHg58` |
| Scene sheet (at 488) | `13hXnHxprSx-IGW_-TOFzeJFHIpzWyicHx_NtTgaya7o` |
| Story checks workbook (at 488) | `11zW0LizfKqEXEmFIrTQ5MpeuW7rLtg9C5mrqm1zjsf8` |
| Edit list mirror, 1 to 488 | `1XCyh_smTFjfrtraACmCbfDfl0_2I7TdeV4R_bSATEwA` |
| Map sheet, 1 to 488 | `1Rjm26E81PlgfBPcKU9AYD3LICyjim71VMLuYZVeuUmY` |
| Problem scenes sheet | `1zFejDGjaLeWzrpsUSfVVUXtbUOXjYGcFtWPu9ACUX98` |
