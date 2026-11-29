# Prompt for the next chat: work through the cut list and bring me a better one

Paste everything below the line into a new chat.

---

This continues work on my novel "Surviving the Singularity". The last chat read the whole book at edit 494
and made a first cut list. That list is not good enough to decide from yet. Another chat has since taken the book to edit 501. Your job in this chat is to work through
that list, row by row, and bring me a well-researched, well-reasoned cut list. Cut nothing until I say which.

**Why we are cutting.** At edit 494 the book was about 119,947 words; count it again at the edit you build. The large print PDF is 858 pages and Amazon's limit for 6 by 9
is 828, so about 30 pages, about 4,200 words (an estimate, at about 140 words a page). Regular print is 409 pages and
fine. Length is the reason we look, not the measure of a cut.

**The gap is bigger now.** Those numbers are from edit 494. Edits 495 to 501 added about 3,100 words (the book is about
123,038 words at edit 501, measured from the built text, 2026-11-29; 119,947 at 494), which is about 22 more large print
pages (an estimate, at the same 140 words a page). So the large print copy is about 880 pages, about 52 pages and about
7,300 words over 828, not 30 pages and 4,200 words. Use these, say they are estimates, and recount from the built text.
Build the large print copy only if I say.

**Where things are.** Repos `ctavolazzi/survivingthesingularity` and `ctavolazzi/_workbench`. Work and push only on
the branch `claude/singularity-publication-build-kparqk` in both. Never push to main. Never open or watch a pull
request. The Google Docs are not touched. Read first, in this order: both `CLAUDE.md` files; `_workbench/STATE.md` and
the newest entry in `sessions/LOG.md`; then in `manuscript/novel/`: `REFERENCE.md` section 1 (how to build the book's
text from the v5 Doc; every check row must pass; the next edit number is in `TODO.md`), `WRITING-INSTRUCTIONS.md` (all of it),
`CT-RULINGS-2026-11-29.md`, `CUT-READ-PROMPT.md` (my rules for cutting, in my words; they all still hold), and
`EDIT-LOGGING-PROCEDURE.md` ("Where things stand").
Do not trash anything in Drive: mark old copies "OLD:" and move them to "Older builds". Other chats push to this branch
too. If a push is rejected, fetch the branch and merge it (never force-push, never rebase), push again, and tell me.
The sheets you check rows against are in `manuscript/novel/`: `plants-payoffs-2026-11-27.csv`,
`knowledge-sheet-2026-11-27.csv` (who knows what), `objects-2026-11-27.csv`, `senses-2026-11-27.csv`,
`calendar-2026-11-27.csv`, `scene-sheet-2026-11-27.csv` and `problem-scenes-2026-11-29.csv`. Each is also a tab in a
Google Sheet in Drive; `sheets-bridge.json` says which tab is which file, and
`python3 manuscript/tools/edits-v6/sheets_bridge.py status` says which edit each Drive sheet holds.

**What the last chat left you. Read all of it before you judge a row.**
- `CUT-LIST-2026-11-29.md`: the first list, 97 rows in book order. Each row is marked CUT (nothing later depends on
  it), TRIM (part can go) or WEIGH (something protects it). The Page column is empty.
- `cut-read-2026-11-29/reader-candidates.json`: 88 candidates from 15 blind readers, each with a full dependency
  check (what leans on it, what protects it, whose words it is, with edit numbers). The list's one-line notes are a
  summary of these. The long notes are the evidence. Line numbers in it are lines of the built text, `v6.txt`.
- `cut-read-2026-11-29/cut-list-rows.json`, `make_list.py`, `write_md.py`: the rows and the two scripts that made
  the list (their paths point at the old chat's scratch folder; change them). `read-notes.md`: that chat's own notes
  from reading every line.

**What is already known to be wrong with the first list. Fix these first.**
1. Walt's juniper (Chapter 32) and Priya and Tyler chalking the well (Chapter 27) are both on my list of 32 problem
   scenes (`problem-scenes-2026-11-29.csv`). They are protected. Take them off as candidates.
2. The mark "DOC" was said to mean "in my 19 Nov Doc". It only means "in the v5 Doc with no logged edit". Some of
   that text is not in `FINAL-StS-Manuscript.md` (my 19 Nov manuscript) at all, for example the juniper scene, the
   chalk scene, "A note on the map" and the timeline. Re-mark every such row: check it against
   `FINAL-StS-Manuscript.md`, and where it is not there, find who wrote it in the Drive change logs ("Surviving the
   Singularity, v3 Change Log", "Revised Manuscript Change Log", "StS v4 final edits, Nov 23"). If you cannot tell,
   say "cannot tell", never "his".
3. The two young women across the hall (Chapter 8) is marked CUT but holds "looking for forever, not just tonight",
   the first link in the dating thread that Chapters 13, 23 and 26 pick up. It is WEIGH.
4. Five rows marked clean are weak and should be WEIGH unless you find a reason: the starship sentence and the
   "nothing special about these three men" trim (Chapter 0), the Chapter 10 trim, Grace's emerald and gold lines
   (I dictated them on 29 Nov), and the "modeled, modeled, modeled" list (Chapter 29).
5. The readers had a 40-word floor, so single filler sentences were never counted.

**What held up, by the last chat's count: about 795 words, about 6 pages.** The Appendix places and timeline; a trim
of the Appendix co-op paragraph; four sentences in About This Book; three pieces of Claude's words (the forfeiture
speech, the shouse bracket sentence, the list of who taught whom); five pieces of my words that nothing leans on;
two repeats in the Afterword; four tiny trims. Check these too. Do not take them on trust.

**What I want you to do.**
1. Build the book's text at the newest edit and confirm every check row passes. The list and the readers' notes
   were made at edit 494, so their line numbers have moved and some passages have changed (edits 495 to 501
   rebuilt the second Sunday in Chapter 17 and I ruled on Curtis's Star Trek line in Chapter 34). Find every row
   again by its words, read those edits in `EDITS.md`, and drop or redo any row an edit has overtaken. Work from the built text, not from memory
   and not from the sheets alone. Then run `python3 manuscript/tools/edits-v6/sheets_bridge.py check OUT/v6.txt`
   (OUT is where you built the text); it must end ALL PASS, which means the sheets, their links and the notes agree
   with the book you are about to read.
2. Go through all 97 rows. For each one, read the passage in place with the page before and after it, read the long
   note for it, and check it yourself against the plants sheet, the who-knows-what sheet, the objects sheet, the
   problem scenes list, my rulings and `EDITS.md`. Where two notes disagree (the Chapter 8 rows did), settle it from
   the page and say how.
3. For every row, write down the case for cutting and the case for keeping, then your own call and the one reason
   that decides it. Say what the page reads like after the cut: give me the sentence before and the sentence after,
   joined, so I can hear it.
4. Do the sentence pass the first read skipped: filler sentences under 40 words (for example "sometimes the twists
   and turns of life had different plans", "Out by the pond, the birds were chirping magnificently"). Same checks.
   Mark whose words each is.
5. Look again, with care, at the places I named: the start of the book where a lot of bad things happen to him at
   once; Chapters 17 to 26; summary of something a scene also shows; a lesson or argument said twice (Lou's, Marta's,
   Priya's, "never take a handout", "helper's heart", the Sunday call); Claude's connective words in Grace's room
   (edit 489), the Kurzweil talk, the list of who taught whom; and the whole Appendix, part by part.
6. Use readers (subagents) for judgment only. Give them the text and my rules, never your conclusion. Have at least
   one reader argue against each cut you plan to recommend. Check every quote they return against the built book.

**What to bring me.** One list in book order. For each row: the page in my PDF; the scene # in the scene sheet (so
the row ties to the other sheets); the first and last few words; how
many words it saves; the kind of cut; what depends on it later; whose words (mine, Claude's, mixed and which part,
or cannot tell); a note if it is in Chapters 0 to 10 (the published sample) or in Chapter 37 to the Epilogue; your
call (cut, trim, or leave) with the reason in one plain sentence; and the joined sentences after the cut. Then
three totals at the bottom, in words and large print pages: what you recommend, what is possible if I also give up
words of mine that nothing leans on, and what is left to find. If the honest answer is that we cannot reach 30
pages without cutting a scene, say so plainly and say what the choices are. Then stop.

**Page numbers.** The PDF is "StS v10 large print CURRENT (29 Nov, edits 1 to 494).pdf" in Drive
(`1OBFfavNvINgDamgXYtFXerjYsI2HL1JR`). I stopped the last chat from downloading it and never said how to get the
pages. Ask me this first, in one short question, before you spend time on it.

**Rules that hold (the full set is in `CUT-READ-PROMPT.md`).**
- Keep as much as makes sense to keep. Never cut a scene to hit a number. Never the same lesson twice.
- An explaining line stays when it explains something confusing or the intensity of a moment.
- A thing left unsaid can be the point. The open questions stay open.
- Chapters 0 to 19 are done. Chapter 37 to the Epilogue get the lightest touch. Flag anything in Chapters 0 to 10.
- My words stay my words. They can be on the list, marked mine, never reworded to shorten.
- Do not cut people solving problems. The 32 scenes are in `problem-scenes-2026-11-29.csv`.
- Answer first, in a line or two, then stop. One short question at a time, with the line it is about. Never act on
  a question. No em dashes or en dashes. Plain words.
- When I rule, save it in my words the same turn in a file starting `CT-RULINGS-` and the date, and add what was
  learned to `WRITING-INSTRUCTIONS.md`. When I approve a cut, log it as its own edit the way the procedure says.
- Do not raise unless I do: RVH Land and Bidwell's eleven companies; the pronoun pass on later chapters; a whole
  read of Chapter 37; the free sample, the Google Doc, the print price, the ISBN, the merge to main.

**At the close.** Update `TODO.md`, `EDIT-LOGGING-PROCEDURE.md` ("Where things stand") and a checkpoint file; update
`_workbench` `STATE.md` and add an entry to the top of `sessions/LOG.md`; commit and push both repos. A new PDF only
on my go.
If I approved a cut and you logged it as an edit, the sheets have changed: run the generators (the "Rebuilt by"
commands in `REFERENCE.md` section 2), run `sheets_bridge.py status`, bring each Drive workbook it says is behind up to
date by the recipe at the top of `sheets_bridge.py` (`REFERENCE.md` 4.7, step 4a), and make
`sheets_bridge.py check OUT/v6.txt --regen` end ALL PASS before you commit. If I approved nothing, no sheet changes.
