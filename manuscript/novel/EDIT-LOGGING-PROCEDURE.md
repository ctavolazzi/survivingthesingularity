# How to log CT's edits (the procedure)

Written 2026-11-25 from the chat where CT read v5 and dictated edits 1 to 128, and kept up to date by every logging
chat since (seven by 26 Nov). Read all of it before logging the next edit: it is the whole method, and "Where things
stand" near the end says exactly where the book is.

**Since 26 Nov the work is also writing, not only logging.** Before writing any line for the book, read
`WRITING-INSTRUCTIONS.md` (how CT wants it written) and `PLAN-CHAPTERS-20-TO-36.md` (what happens). This file is the
mechanics: how an edit is logged and checked, and where things stand.

## What CT is doing
CT reads the v5 manuscript and dictates changes by voice. Claude logs them. Claude does not change the Google Doc
unless CT clears it (a change goes in only as a suggestion). CT's standing words: "I just want you to log the edits."
"Stop asking for permission. You can just do it." "Don't push back. Don't overthink. Just roll with the punches."
Then, the same day: "you're welcome to push back when there's continuity errors, when there's conflict that makes
the story more confusing ... contradictions, problems, things that'll confuse the reader ... I encourage it."

## When to push back, and when not to
Push back on: continuity errors, contradictions, logistics that can't happen (who is in the room, who is driving),
anything that makes the story more confusing, and anything that brings back a problem already edited out.
Don't push back on: his taste, his word choices, his style, or a decision he has already made. Log those as given.

## Sort every message into one of four kinds
1. **An edit**: text for the page. Log it.
2. **Context**: why, or what the reader should feel ("for our notes," "I don't want you to put this in," "context
   for you"). Log it under the edit as "Context from CT, NOT for the page." Never put it in the page text.
3. **A correction to an edit**: the newest wording wins. Replace it in place. Git history keeps the older versions.
4. **A question or "think it through"**: answer in chat. Build and log nothing until he settles it.

## Procedure for each edit
1. Find the passage in build_book.py's `book.txt` (every logged edit applied; grep it, don't read the whole file), so
   "Book now" is quoted exactly as the book stands now. Not from the raw Doc: it lacks every edit not put in yet.
2. Write it in `EDITS.md` with the next number: where, "Book now," "Change to."
3. Use CT's words word for word. Mark anything Claude worded ("Claude's wording"). Smooth only dictation breaks.
   Never rewrite what he did not ask to rewrite ("merge, don't rewrite").
4. When CT restates a line inside one message ("the truth. Was reality. So ... something that resembled
   consensus"), the restatement is his correction while dictating. Keep the last version, drop the first; don't
   log both and don't flag it as a repeat.
5. Fix dictation errors silently when the meaning is plain (Blue = Lou, Martha = Marta). When a fix would change
   the meaning ("bleed out" vs "bug-out"), log it as he said it and ask one short question.
6. If something he asks cannot work in the book as it stands (Grace is only on speaker, Curtis is driving), say
   it in one line, give one recommendation, and wait. Once he decides, log his decision without arguing.
7. Add a check row to `manuscript/tools/book/checks.py` (words that must be in the book, words that must be
   gone; `[break]` means a scene break) and a find and replace row to `manuscript/tools/book/ops.py` (above the
   ITALIC list). See "The tools" below for what a row can do.
8. Run `python3 manuscript/tools/book/build_book.py BASE_READ.json OUT --no-docx`: every row must pass. Then
   `python3 manuscript/tools/book/verify.py DOC_READ.json --table manuscript/novel/EDITS-status.md` for the status
   table (new edits show "not in the Doc", which is right until CT says to put them in).
9. Commit (one change, plain message) and push to `claude/singularity-publication-build-kparqk` (CT, 25 Nov:
   "Push to kparqk, like the procedure says"), whatever branch the chat itself was given.
10. Do NOT update the Drive copy after each edit (CT, 25 Nov: it costs tokens). Refresh "StS edit list, edits 1 to N
   (mirror of GitHub)" (id 1cpyEGNIY9Lm8mqU-2GDed-pCD8Qhi8Mq5tfvwf9GbFY, edits 1 to 578, made 30 Nov, in "StS Publication Files"; https://docs.google.com/document/d/1cpyEGNIY9Lm8mqU-2GDed-pCD8Qhi8Mq5tfvwf9GbFY; the 501, 488, 466, 385, 348, 347 and 295 copies are "OLD:") once, at the end of the session. Upload EDITS.md as text/plain: a markdown upload turns the edit numbers into an auto-numbered list (27 Nov).
   It is remade from a text file (the connector cannot replace a Doc's text without retyping it), so the id
   changes each time: the newest one is here, and the old copy gets "OLD:" in its title and a pointer at the top.
11. Reply in two or three lines: the number, what it says, anything of Claude's wording, one open question at most.

## Things that have gone wrong before
- Rewriting when he said smooth ("you're overdoing it"). Adding things he didn't ask for.
- Putting his context into the page text.
- Check numbers colliding (the follow-ups row was once 90).
- An unquoted heredoc with backticks ran the build. Use quoted heredocs ('EOF').
- Two chats logged on the same branch at once (26 and 27 Nov) and both took edits 229 and 230. Fetch the branch and read
  TODO.md's "Next edit" before numbering, and fetch again before every commit; merge, never force-push.
- A broken check row was committed and pushed (26 Nov, e9862f96; fixed in b992f584). A script that edits several
  files stopped on an assert after changing two of them, and the shell line went on to commit and push because its
  steps were joined with `;`. Join the build, the commit and the push with `&&`, so nothing is committed unless
  build_book.py has just passed.
- Counts drifting: the Totals line must match the latest verify run.
- A later edit that changes words of an earlier one breaks the earlier check row. Narrow the earlier row to the words
  that still hold (row 113 for edit 183) or update it to the new words (row 137 for edit 182); never delete it.
- An edit that replaces a whole section (185, the Author's Note) leaves the older rows nothing to find. Their "where"
  says "replaced by 185" and their "must be there" list is empty; keep any "must be gone" words.
- A find that covers italic text gets retyped, and the paragraph it touches can lose its heading style (edit 184 first
  turned the title into body text, because "A Solarpunk Novel" is italic). Keep finds off italics where you can, and
  after a structural edit open the .docx and check the styles of the paragraphs it touched.
- The build adds pages of its own (copyright, and until 26 Nov "About the Author" after the last line). After a build,
  look at the first and last pages of the PDF, not only the checks.
- Naming: CT got lost between v5 and v6 names (26 Nov: "The naming system is confusing me"). Name things for what they
  are now: the edit list is `EDITS.md`; the PDF to read has CURRENT, the date and the edit range in its title; old
  copies say "OLD:" and go in "Older builds". Don't leave an old version number on something current.
- Tokens: CT asked (26 Nov) "Are you trying to conserve tokens when you can?" Use code: grep `book.txt` and the saved
  Doc reads instead of reading them; ask Drive for `excludeContentSnippets` and small pages; don't print big JSON.

## The tools
- `manuscript/tools/book/build_book.py BASE_READ.json OUT [--no-docx]`: the v5 Doc with its suggestions accepted, then
  every row of `ops.py`, then every check row. Writes `OUT/book.txt`, `OUT/book-read.json` and (without `--no-docx`)
  `OUT/book.docx` with the 19 pictures. It never calls Google.
- An `ops.py` row is (edit number, find, replace). The find must appear exactly once. In the replacement a newline
  starts a paragraph, an empty line is a scene break, `*...*` is italic, and at the start of a paragraph `§H1 ` makes
  it a heading and `§C ` centers it. A find of `""` inserts at the very start of the book (edit 184); a find of
  `(start, end)` replaces the span from the one start to the first end after it (edit 185). The build gives any line
  before the title a page of its own; nothing uses that now (CT: the title page comes first).
- `ITALIC` in `ops.py`: lines that must be italic end to end (verify.py cannot see italics).
- `manuscript/tools/book/verify.py READ.json`: where each edit stands in a Doc (accepted, suggested, not in the
  Doc, PARTIAL).
- `manuscript/tools/edits-v7/make_v7.py`: remakes the separate v7 copy (v6 through edit 171 plus `ops_v7.py`). Leave
  it alone unless CT asks about v7.

## Making the large print PDF (only when CT asks)
1. In a fresh container: `pip install -r publication/novel/build/requirements.txt` and `mkdir -p publication/novel/work`.
2. `python3 manuscript/tools/book/build_book.py BASE_READ.json OUT --no-pictures` (BASE_READ.json is a fresh read of
   the base Doc, `version.py`: BASE_DOC_ID) (the large print has no pictures;
   `--no-pictures` drops the picture-only paragraphs so none prints as a scene break, and needs no picture links, which
   expire in a read).
3. `python3 publication/novel/build/build.py OUT/book.docx --only large --skip-edit-gate` (add `--over-limit-ok` while the
   large print is over KDP's 828 pages: 870 at edit 578). Every check in
   `publication/novel/output/CHECKS.md` must pass. The PDF has no pictures (`include_pictures: false` in book.json)
   and no About the Author page (`about_author_in_book: false`, so "Recognize Your Power" is the last line).
4. Look at the first and last pages (`pdftotext -f 1 -l 5`, and the last five).
5. Upload to the Drive folder "StS Publication Files" (`version.py`: DRIVE_FOLDER) with the title
   `python3 manuscript/tools/book/version.py pdf-title "what is new"` prints, for example "StS v10 large print CURRENT
   (29 Nov, edits 1 to 501, the Chapter 17 second Sunday).pdf". Rename the one it replaces to the title
   `version.old_pdf_title(N, NEW_ID)` gives ("OLD: StS v10 large print (edits 1 to N) (newer: NEW_ID).pdf") and move it
   to "Older builds" (DRIVE_OLDER). Give CT the link. The version in the title comes from book.json; never type it.

## Final-pass checks (CT's standing list)
- Every call to his mother: after the stroke, Elijah calls Sunday 9:40 in the MORNING. Exactly one call is at night
  (shows she is confused, not alarming). See the end of edit 122 in `EDITS.md` for the list.
- Day-of-week tics: "Tuesday" appears 31 times. Cut the ones that only mark time (see after edit 125).
- Sentences that all open with "He" (or another pronoun). See "Asked for the future" below.

## Asked for the future (CT, 25 Nov): a checker for sentence openings
CT, after edits 131 to 133 (Chapter 19, where most sentences in Elijah's silence opened with "He"): "Instead of
starting everything with a pronoun, you gotta vary the sentence structure, bro." Then: "This is something that I want
you to more or less just scan the book for. Instead of me like manually fixing this every time, there's an opportunity
for us to create a new bit of code, a checker or something that will just scan the book for those instances and fix
them. We don't need to do it now, but I do want you to update whatever document we're using to drive the editing
process. And I want it to show that this is something that I'm asking you to do in the future."

Not built yet. When CT says go:
- Write a checker in `manuscript/tools/` that reads a fresh read of the Doc and lists every paragraph where too many
  sentences open with the same pronoun, chapter by chapter.
- Fix each one the way edit 133 was done: change only the openings and joins; every fact, name and line of dialogue
  stays. Each fix is logged as an edit with a check row, like any other, and goes into the Doc only as a suggestion.
- Known so far: Chapter 14, where 50 of 193 sentences open with "He" (the eight changes given in chat and never
  logged, in "Places to look at" in `EDITS.md`), and the other runs listed there.
- Until then, vary the openings in every line Claude writes for an edit.

## Short lines out of context (CT, 25 Nov)
"Short sentences like that can be confusing if taken out of context. So we need to add a little bit of redundancy in
those moments, but not every time. It's kind of like dealer's choice here." Example: edit 134, "Marta hadn't said a
word either, not since Grace walked Patricia down the line." Claude's judgment where; not every short line.

## Writing a beat for CT (learned 26 Nov, edit 188, the laugh)
Three tries before CT took one: the first echoed his own phrase from another chapter, the second was "really dry",
the third "a little too much". What the one he took does:
- Before writing, grep book.txt for the key word and its cousins (laugh, chuckle), so the new line doesn't repeat a
  construction the book already has.
- Show the thing happening in two or three small steps (snort, laugh, it gets away from him). Not one flat
  statement, and not a pile of detail (ribs, blurry road, a summary of his life).
- One beat, one short run of sentences. Don't explain why it matters; the reader has the chapter for that.
- Leave room for CT's line. He added the feeling himself ("All his pent-up pain started rolling out of his lungs at
  once."). Claude writes the action plainly; the sentence that names the emotion is his to give.
- Offer one version, sized in the middle. If he says dry, add one step, not five.
- No beat-counting pattern: "He read it twice. Then he wrote back." (edit 196). CT: "Don't do the pattern." The book
  already leans on reading or watching a thing a counted number of times, and on a short fact followed by "Then he
  ...". Go straight to the action.
- Prose tics measured in the book (26 Nov, build_book.py's book.txt, 93,742 words; counts by script): "the way you/a/she
  ..." similes 76; "He knew" / "he didn't know" 69; X, Y, and Z lists 73; runs of three or more very short sentences
  63; "looked at him/her/it" 59; "for a while" / "a long time" 50; "didn't say anything" / "said nothing" 39; "nodded" /
  "shrugged" 29; "That was all/it/the ..." closers 28; "He" opens 16% of sentences. In anything Claude writes: no
  filter words where the thing itself can be shown (knew, thought, saw, watched, felt, realized, noticed); no leading
  words that walk the reader step by step (then, so, soon, suddenly); body beats only when the next few lines don't
  already have one; don't end a paragraph by summing it up ("That was all there was."); vary sentence length, and
  never three clipped sentences where one would do. From fiction line-editing guides (filter words, leading words,
  repeated gestures, sentence rhythm) and Wikipedia's "Signs of AI writing" (summary closers, commentary).
- Measure openings before showing CT a draft (26 Nov, Ch 25 draft 1: "You're still overusing pronouns and not varying
  the sentence structure."). Count the first words of the narration's sentences; no one opener (He, She, a name)
  should carry a run, and swapping "She" for "Grace" ten times is the same problem.
- Fixing openings with tricks is the same failure (Ch 25 draft 2; CT: "I've told you to change this a dozen times and
  you keep doing it ... We just looked up information about signs of AI writing"). Draft 2 traded pronouns for
  inversions ("Off she went," "Around she turned again"), quips that close a paragraph ("The corner of her mouth
  didn't get the message," "Her face did what it wanted anyway"), stacked fragments ("Gas down, gas back, food: that
  much he had. A tow, no."), "like a man who ... the way he said it would," and lines built to be quoted ("The money
  for the room by the window was the room by the window"). Draft 3 is plain: a subject, a verb, the concrete thing,
  varied lengths.
- The middle path (CT, 26 Nov, after Ch 25 draft 3): "I do like the quips, though. They are welcome ... wearing his shirt
  is good. You're changing too much. You're doing too much. Find the middle path ... this is better, but it's lost some
  of its charm ... Little jokes at the end of the paragraph, the corner of her mouth didn't get the message. That's
  great. I love that. But not when it cheapens the emotional weight of the scenes. When it adds levity, sure. When it
  feels literary, absolutely. But not at the cost of the message." Agreed in full: vary sentences by what they're
  about, not by tricks; cut the extras. So a quip, an inversion or a dry closing line is welcome where it adds levity
  or reads literary, one at a time; never in a heavy moment (shame, grief, the truck stop, the fire), and never as a
  way to dodge a pronoun.
- One idea per sentence. Ch 20 draft 1 packed the boxes, the AI board, the secret, the missing heat test and a joke into
  one sentence ("Every one of those boxes had Elijah's board inside it, the one an Iowa company's machine had laid out
  at midnight, and nobody had tested a single one in July yet, because it was May."). CT: "What the fuck is that,
  bro?" A quip has to be funny on its own and sit at the end of something light, not ride on the back of a clause.
- Plain is not flat. Seed what is coming (CT, 26 Nov, on "It hadn't been very hot yet."): "This is foreshadowing, right?
  Like you're seeding, we're planting ideas, we're writing, we're doing the work of creating a story. We're not just
  laying out a sequence of events. We are writing." A short line that points at what's coming stays; cutting tics must
  not cut the story's setups.
  Then: "But we can combine them together, right? It was still a cool spring. It hadn't been very hot yet ... you
  know what to do, so just do it." When a correction cuts something, keep what was good in the old line and build on
  it. Write the first draft as the craft, not as the safe version.
- Make it clear. A line that leaves the reader asking "what kind?" gets the word that answers it (CT, 26 Nov, on
  Priya's "I still get letters": "we don't know what kind of letters they are. It's not clear. You need to make
  things clear ... Stop hedging. Stop hesitating. Stop fishing for what I want, and just do it."). Read each new line
  as a stranger would before showing it, and finish the work without asking permission at each step.
- Don't bring back a problem already fixed. The mirrored contrast line ("It's not X. It's Y."; "They can. They just
  won't."; Claude's own "He's on this side of the fence. His friends aren't.", 26 Nov) was edited out in 119 and 174.
  CT: "I don't want you to introduce like previous problems that we've already overcome ... We've already established
  that we can do better than this." Before showing any line, check it against every lesson in this file and in
  EDITS.md (the "He" openings, the "Tuesday" tics, the 9:40 calls, naming who "he" is).

## The narration is hybrid (CT, 25 Nov)
CT, planning the Chapter 19 rework: "whose feelings? Elijah's and his observations of others. BUT ... we have a
hybrid narration style going on here." The book sits on Elijah's shoulder, and above him is a storyteller who knows
more than he does ("Although Elijah was quite unaware of it," edit 106), leaves him for a scene (the kitchen
trailer in Chapter 17, Bidwell, Chapter 38), goes into other heads (Tyler in Chapter 26) and talks to the reader
("Most people never do, at moments like that," edit 100). In anything Claude writes for an edit: feelings are
Elijah's, other people's come through what he sees them do, and the storyteller can tell the reader, briefly, what
Elijah cannot know.

## What is still open (27 Nov, end of the eleventh logging chat)
**The endgame runs from `REFERENCE.md` (how), `GOALS.md` (what done is), `TODO.md` (what is next).** The prompt for
the next chat (the smell pass) and the grouped list of what is CT's are in `CHECKPOINT-2026-11-27-eleventh.md`. In
short, what is still CT's:
- From the eleventh chat: three of his lines the finishing pass left alone (Ruby's "four thousand" in Ch 8, "Grace
  printed your cover page" in Ch 17, "signed right under her" in the Epilogue); two numbers that may not hold (Elijah
  36 to 37 in two months, Ch 15 and 20; the route's "ran out in June" in October 2026, Ch 27); Rosa's "heart of a
  helper" (Ch 27) and Lou's "Your heart is in the right place." (Ch 35); edits 224 to 233 into the Doc.
- From the other chat's list (`CHECKPOINT-2026-11-26-riemann-praether.md`): "wingnut" three times, "taken aback"
  twice, Praether's ordnance threat that never pays off.
- Carried over: edit 226's held line; Grace's winter away; the five polish-pass lines; the gas cap (Ch 25); "Marta had
  heard it as a murder" (Ch 39); the "Creator Fund" line; the 19 empty paragraphs in the v8 Doc; the thin places; the
  Instagram synopsis; "OLD:" on the v6 and v7 Docs; Drive's duplicate builds; the site's private reader and
  compendium; the merge to `main`; the ISBN and the release build.
- **The taste pass is next** (CT, 27 Nov), in its own chat; the prompt is in `CHECKPOINT-2026-11-27-smell.md`.
- The smell pass (27 Nov, the smell chat): his two places are logged (edits 235 and 236). Still his to rule on, in
  the last column of `smell-table-2026-11-27.md`: a smell for the cooked plugs (Ch 21) and for Priya's two pits
  (Ch 26), which need the smell from him; woodsmoke reaching Grace at the door before the gate story (Ch 24, one
  line); and Elijah telling Grace what the Thanksgiving coats bring back (Ch 27, a short exchange, new material).
  Also his: the corrected wording of edit 235 (logged before he saw it, shown to him after; he has not ruled on it), and Claude's invented details in both edits
  (`drafts/edit-235-236-smell.md`).
- From the close of the Riemann and Praether chat (27 Nov; `CHECKPOINT-2026-11-26-riemann-praether.md`, first
  section): the smell pass prompt was run once there (clean spin-up, nothing shown or logged, next edit still 234), and
  one idea of Claude's is with CT unanswered (a line at the gate in Chapter 36 that picks up Grace's "put humans first"
  promise from Chapter 27). That section also holds his words about what the Riemann scene is for, the answer to his
  question about the stakes, and the source links.
- From edit 234: one question held for him (should the fight at the fire in Chapter 36 name the three years he hid
  the arms from her), and his lines from edits 220 and 230 that came out, kept in
  `drafts/edit-234-grace-doesnt-know.md` in case he wants them placed elsewhere.

## v6 (25 Nov)
Edits 1 to 138 are all in v6: the Google Doc "StS v6 draft (Nov 25)", the CURRENT copy in the bridge map, made by
`manuscript/tools/book/build_book.py` (see "Applied" in `EDITS.md`). CT reads v6 in the large print PDF
and makes his final edits there. The next edit is 139. Log it the same way (number, where, "Book now," "Change
to"), add a check row in `checks.py` and a find and replace row in `manuscript/tools/book/ops.py`, and check it
against a fresh read of the v6 Doc. The v5 Doc stays as it is.

## Where things stand (edit 606, 19 Dec)

- **The book is V11 at edit 606**, 123,774 words (measured from the built text), all 607 check rows passing; next edit
  607. Edit 581: Grace's cyberdeck (Ch 27). Edits 582 to 605: Claude's cuts from the farm re-read. Edit 606: Marta and
  Elijah in the kitchen trailer (Ch 27). The book now has 138 scenes: two new ones in Chapter 27, and Chapter 38 is
  three scenes since edit 580.
- **Brought up to edit 606 in GitHub on 19 Dec:** the scene sheet (rows 136 to 139 are new), the story checks (calendar,
  conversations, desires, money, objects, plants, senses, knowledge), the problems sheet and the character arcs sheet.
  `scene_sheet.py check` passes on structure, words and openings.
- **The map, later on 19 Dec** (`rising-falling-2026-11-29`, GitHub only): rows for scenes 136 to 139, scene 125
  rewritten for the dinner up to the video (139 keeps the scores 125 had), scene 126 without the phone, the Curve and
  its chart run to 138 scenes, links and `Line` pointers at edit 606. The six new or changed scores are one reader's,
  by the rule on the map's last tab, with no second reader: CT has not seen them. The Gaps tab was not recounted.
- **Not done:** the Chapter 17 Sunday sheet; all five workbooks in
  Drive (each still holds edit 578); `verify.py` and `EDITS-status.md` for 579 to 606; the Drive mirror of the edit
  list; the free sample. Edit 606 is not in the Doc or the PDFs.

## Where things stand (edit 580, 30 Nov, late)

- **The book is V11 at edit 580**, 123,250 words (measured from the built text), all 581 check rows passing; next edit
  581. Edit 579: the job hunt in Chapter 11. Edit 580: the Chapter 38 dinner in CT's own version, Elijah's phone moved
  from Chapter 39. A build change: the contents page leaves the Meanwhile scenes off.
- **The PDFs CT has** (Drive, "StS Publication Files", CURRENT): "StS v11 complete PDF CURRENT, letter size with front
  and back cover (30 Nov, edits 1 to 580, the Chapter 38 dinner).pdf" (`1V0qxk3viTOHu6WO1-640131V0n-YwwzK`, 357 pages)
  and "StS v11 large print CURRENT (30 Nov, edits 1 to 580, the Chapter 38 dinner).pdf"
  (`1yRJ61PGJXhpDPQEEq8iGj-nNfXL3WgRd`, 872 pages). When an edit goes in, rebuild both, upload as CURRENT and rename the
  old ones "OLD:" in the same turn (CT: "I specifically asked you to change it in Google Drive."). Buyers still get the
  edit-578 PDF until CT says.
- **Not done:** `verify.py` and `EDITS-status.md` for 579 and 580; the Drive mirror of the edit list (at 578); the sheets
  (the scene sheet's Chapter 38 and 39 rows); the free sample.
- **Next:** read the farm chapters (16 to 38) against `HOW-CT-WRITES.md` and bring CT what is flat, a chapter at a time.

## Where things stand (edit 578, V11 pressed, 30 Nov)

- **The book is V11 at edit 578**, 122,984 words (measured from the built text), all 579 check rows passing; next edit
  579. `final_check.py gate`: READY. The version is `v11` in `publication/novel/build/book.json`.
- **The PDF CT has:** "StS v11 large print CURRENT (30 Nov, edits 1 to 578, the continuity rulings and the one
  list).pdf" (`11yDYY4wfL_WvTAPJ2dxAf8V_l1_VJRvr`), 870 pages, every build check passing, still 42 over KDP's 828.
  Beside it: "StS V11: before and after (30 Nov, edits 502 to 578)" (`1jK0BtY-ciDNDxv9b9iL25rbG_ncjsNTXZG9UI_09nIs`;
  repo copy `v11-before-and-after-2026-11-30.md`). The V10 PDF is "OLD:" in Older builds.
- **What went in this session.** Edits 502 to 506, CT's rulings on the continuity slips, one at a time: the first forty
  acres is Calder ground on a ninety-nine-year lease from the start (Ch 17, 21, 23; no month to month; Chapter 23's
  danger is a new owner's lawyers reading the lease); Curtis's dragon line (Ch 26); the first Friday dinner is "the
  Friday after Lou asked him" (Ch 17); his first two weeks, with the Ochoas, Yvonne and Wren named (Ch 17); Rosa's
  wrist (Ch 29). Then edits 507 to 578: 72 changes from one list, `V11-BATCH-2026-11-30.md`, which put all 305 dataset
  rows, the 7 tell-not-show spots, the last two slips and the eight Sunday-chat questions in front of him with a pick
  for each (CT: "let's do all of them in a batch"; "I agree with almost all of these"). Six he struck stay as he wrote
  them ("the awkward phrasing on those is the point"). His words: `CT-RULINGS-2026-11-29-v11.md`. Lessons:
  `WRITING-INSTRUCTIONS.md`, 15l.
- **The datasets are ruled.** Every row of `revision-dataset-2026-11-29.csv` and `show-tell-gaps-2026-11-29.csv` has
  his call in its last column (66 rows taken, 239 left; 5 beats added, 2 gaps left).
- **Sheets.** Every sheet in GitHub and every Drive workbook holds edit 578 (`sheets_bridge.py status`: 0 of 5 behind;
  each verified cell by cell). The map is a new Sheet (`1AbTNwBDLzqKUkYFh0pIG_Miqj39CZSZqiu0Q-T62ch8`); the old one is
  "OLD:" in Older builds. The Drive edit list mirror is at 578 (step 10 above).
- **Open, for CT:** (1) since edit 504 the first Friday dinner is 21 March 2025, so the ride to Rosa's "A few days
  later" and Elijah's "I've been eating your food for a month" there pull apart by about a week (the calendar sheet
  says so); one of the two phrases wants a word from him. (2) The free sample (Ch 0 to 10) must be remade: 18 of the
  batch's changes are in it, on top of edits 474 to 491. (3) The large print is 870 pages, 42 over the limit; the
  dataset is spent, so the length is in the scenes, not the lines. (4) Two tell-not-show spots were left for him
  (Curtis's off-color jokes; "the trauma of recent events").
- **How the batch was logged**, for the next time: `v11-batch/picks.py` (the picks), `make_list.py` (the list he
  reads), `log_batch.py` (one edit per approved pick: ops row, check row, `EDITS.md` entry), `before_after.py` (the
  change list with PDF pages). An older check row that quotes changed words is updated to the new words, never
  deleted (25 were).

## Where things stand (edit 501, pass three done, 29 Nov, late)

- **The book is unchanged at edit 501**, all 502 check rows passing; next edit 502. No edit logged.
- **Pass three, the revision pass, is a dataset** (CT: "streamlining scenes by combining things together to reduce
  overhead when it's possible, relevant, and worth doing"; "let's also do a \"show don't tell\" check"):
  `revision-dataset-2026-11-29.csv`, 305 options in book order (combine, swap, cut, tell-shown, trim), about 2,777
  words; 68 found by both readers; passes one and two and the 29 Nov cut list folded in. `show-tell-gaps-2026-11-29.csv`:
  7 places told and not shown. 58 rows set aside where the case for keeping held. Built by
  `manuscript/tools/book/revision_dataset.py`; rules in `REVISION-PASS.md`; 34 readers' findings and four keep readers'
  cases in `revision-pass-2026-11-29/`. Both CSVs registered in `sheets-bridge.json`; `sheets_bridge.py check` ALL PASS.
- Two continuity slips in Chapter 38 found by the readers are listed in `TODO.md`, not fixed.

## Where things stand (edit 501, pass two done, 29 Nov, night)

- **The book is unchanged at edit 501.** A fresh read of the base Doc built it with all 502 check rows passing (123,038
  words; `build.json` sha256 75a484b8...). Next edit 502. No edit was logged.
- **Pass two, Claude's connective words, is a dataset** (CT: "Cut nothing: you are building a dataset of options, and I
  decide later"): `claude-words-dataset-2026-11-29.csv`, 19 candidates, 152 words, about 1.1 large print pages; one
  more set aside as a setup. Test and method: `CLAUDE-WORDS-PASS.md`; readers' findings, the record check of each row,
  the case for keeping each and the set-aside row: `claude-words-pass-2026-11-29/`. Registered in `sheets-bridge.json`
  (repo only); `sheets_bridge.py check` ends ALL PASS.
- **Whose words, by code:** `manuscript/tools/book/whose_map.py` labels every sentence CT, Claude or cannot tell from the
  record (EDITS.md marks, the drafts' bold, his 19 Nov Doc, his dictation, his scenes of 26 and 27 Nov); `whose_map.py
  entry N` prints one entry. Two of its faults were found by readers and fixed (a note naming both of them, edit 196;
  old text an edit carried along, edit 214).
- **Page numbers** come from a local rebuild of the edit-501 large print PDF (874 pages, the same count as the Drive
  copy, 7 bytes apart in size); the Drive PDF was not downloaded, and nothing was uploaded.
- **Waiting for a later pass, listed in `TODO.md`, not fixed:** the forty acres, Curtis and the CEO, Lou's Friday
  invitation, Rosa's wrist, "more times than he could count", the eight questions, Gaelen or Galen.

## Where things stand (edit 501, V10 pressed, 29 Nov, evening)

- **The PDF CT has is V10 at edit 501**, pressed on his word ("Press the v10 PDF before you rename anything"):
  "StS v10 large print CURRENT (29 Nov, edits 1 to 501, the Chapter 17 second Sunday).pdf"
  (`1TLotLAs6ve87xSPLzYxVwBgdlkayCHB0`) in "StS Publication Files". The edit-494 copy is now "OLD: StS v10 large print
  (29 Nov, edits 1 to 494) (newer: 1TLotLAs6ve87xSPLzYxVwBgdlkayCHB0).pdf" in "Older builds".
- **Measured by the build, 29 Nov:** 874 pages (46 over KDP's 828 for 6 x 9, so `--over-limit-ok`, a reading copy),
  123,019 words, 56 sections, 87 scene breaks; every check in `publication/novel/output/CHECKS.md` passes, the text
  matching the manuscript letter for letter. All 502 check rows pass; next edit 502.
- No before-and-after list was made for edits 495 to 501; the Chapter 17 Sunday write-up in Drive lists them.
- The repeat pass is under way (`REPEAT-PASS.md`, `REPEAT-LIST-2026-11-29.md`): four candidates in Chapters 17 to 26,
  about 88 words, nothing cut. Page numbers in that list can now come from this PDF.

## Where things stand (edit 501, 29 Nov, the Chapter 17 Sunday chat)
- **Edits 1 to 501 are logged; 224 to 501 are in GitHub only.** build_book.py on the v5 read: all 502 check rows pass.
  `final_check.py gate`: READY. `sheets_agree.py`: 0 hard disagreements. **The next edit is 502.**
- Edits 495 to 501 came from a second chat beside the cut read: the second Sunday in Chapter 17 (495 to 498, rebuilt
  as "One each"), the rover known before Elijah came (499, Ch 26), "Groans" (500, Ch 34), four line fixes (501).
  The write-up: Claude Doc "StS: the Chapter 17 Sunday chat (29 Nov)" and its Drive copy in "StS Publication Files".
- **Every sheet in GitHub is at edit 501:** the scene sheet (scene 45 is now the second Sunday and stands before 44,
  the first Friday dinner), the calendar, conversations, desires, layer two, money, objects, plants, senses, who knows
  what, problem scenes, character arcs, the map (its line numbers moved to the new book; scene 45's scores kept from
  the truck scene, patched, not scored again), and the final check.
- **Every Drive sheet is at edit 501 (29 Nov, the sheets bridge chat), verified cell by cell (`sheets_bridge.py
  verify`: 0 cells differ in all five).** The scene sheet, the story checks workbook and the problems sheet were
  brought up in place (same ids and gids). The map was remade whole, twice (a chart and cross-tab formulas cannot be
  copied tab by tab; the second time because the pointer check found 39 stale `line N` numbers in its Storylines and
  People tabs): it is `1R_fw8d2Gdob87GNXjGzIYOohcrhh68g5zQPBfAFeHDc`; the 488 map and the first 501 map are "OLD:" in
  Older builds, each with a pointer in its title. The Chapter 17 Sunday sheet was already current. Staging files, left,
  not trashed, in Older builds: "OLD: staging copy (... at edit 501)". The edit list mirror is at edit 501. The PDF CT
  has is V10 (edit 494). Neither manuscript Doc was changed.
- **The sheets bridge (new, 29 Nov, CT: "a code bridge ... carefully and thoroughly connected and up to date").**
  `manuscript/novel/sheets-bridge.json` (every workbook's Drive id, every tab's gid and the file that makes it, the edit
  it holds and the hash of each source file it was verified from), `manuscript/tools/book/sheets_bridge.py`
  (`status`, `check`, `links`, `pointers`, `twins`, `stage`, `copies`, `plan`, `verify`, `record`, `export`, `selftest`)
  and `SHEETS-BRIDGE.md` (the registry as a page). It never calls Google; Claude does the Drive calls and saves each
  result to a file. Two independent readers went through it and their bugs are fixed. What it found the first time it
  ran, all fixed: the map's Desires links for scenes 44 and 45 opened the wrong rows (the second Sunday moved 45 ahead
  of 44); the "Numbers to check" tab named scenes by the numbering from before edits 237 to 240 and quoted a line edit
  299 had changed (now `numbers-to-check-2026-11-29.csv`); the three knowledge tabs in Drive had been trimmed by hand at
  488 (the 501 CSVs have no doubled facts); 39 `line N` pointers in the map's Storylines and People tabs; the problems
  sheet's "of the 95 scenes" (94 live scenes; the typed 95 counted the cut row; now counted); the character arcs xlsx
  five scenes behind its CSV. `check OUT/book.txt` ends ALL PASS at edit 501.
- **Left, said plainly (the bridge prints it as a note):** the map's Scenes tab has a "Worst: line" and an "End: line"
  for each scene, line numbers from an older build: 96 and 113 of 134 are outside or not at the end of their own scene.
  No tool reads them and the old line was not recorded, so nothing here can move them to the right place. CT's call:
  recompute them (the End line is the scene's last line; the Worst line would be a reader's pass) or drop the two
  columns. Also open: `scene_sheet.py check` lists scene 107's empty Threads cell, ten names a scene never uses, and
  two numbers it does not hold; those lists have always been for a reader.
- New tools: `design_paths.py`, `decide.py`, `pieces.py` (`REFERENCE.md`).

## Where things stand (V10, 29 Nov)
- **Edits 1 to 494 are logged; 224 to 494 are in GitHub only.** build_book.py on the v5 read: 1,059 replacements, all 495
  check rows pass. `final_check.py gate`: READY. **The next edit is 495.**
- **The PDF CT has is V10, at edit 494:** "StS v10 large print CURRENT (29 Nov, edits 1 to 494).pdf"
  (`1OBFfavNvINgDamgXYtFXerjYsI2HL1JR`), 858 pages, with "StS V10: before and after (29 Nov, edits 366 to 494)"
  (`1ejnFPZEbKRZe7tDVY3TSaMtBirWxCkzIFVpF5sIHg58`).
- Drive's sheets, the edit list mirror and the map are at edit 488.
- Next: a read of the whole book for what can be cut (`CUT-READ-PROMPT.md`). Everything else:
  `CHECKPOINT-2026-11-29-v10.md`.

## Where things stand (the final review, V9 and CT's read of V9, 28 Nov)
- **Edits 349 to 385 are logged in GitHub only.** build_book.py on the v5 read: 878 replacements, all 386 check rows
  pass. `final_check.py gate`: READY. Then edit 386 (Ch 15, CT's words, after the close; 879 replacements, 387 rows; not in Drive's copies). Then edit 387 (Ch 15, the last line in italics, "know a good mechanic"). Then edit 388 (Ch 16, "Mr. Spreadsheet"). Then edit 389 (Ch 16, Marta's "Three" as a question). Then edit 390 (Ch 16, Grace's skin). Then edit 391 (Ch 16, "You actually came through."). Then edit 392 (Ch 17, "the situation in about six lines"). Then edit 393 (Ch 17, "What, you want something to be wrong?"). Then edit 394 (Ch 17, why he lies about the arms). Then edit 395 (Ch 17, "She dropped the subject."). Then edit 396 (Ch 17, the hardware store and the flatbed to Praether's). Then edit 397 (Ch 17, the crates to the barn on the flatbed). Then edit 398 (Ch 17, Lou's "ol' servant's heart"). Then edit 399 (Ch 17, the Sunday calls said plainly). Then edit 400 (Ch 17, "One of those Sundays"). Then edit 401 (Ch 17, "You can't force a flower to bloom"). Then edit 402 (Ch 17, Lou's nephew and the tower computer). Then edit 403 (Ch 17, "a bullshit horse ranch"). Then edit 404 (Ch 17, "Who raised the horses? We did."). Then edit 405 (Ch 17, Grace's aside about Curtis, "unusual people"). Then edit 406 (Ch 17, Lou tries to cut the tension). Then edit 407 (Ch 17, seconds and crosstalk). Then edit 408 (Ch 17, "feeling full, with the light of this new community"). Then edit 409 (Ch 17, "Perhaps a new perfume?"). Then edit 410 (Ch 17, "The following Tuesday" out). Then edit 411 (Ch 17, Curtis and Rosa, "a bajillion robots"). Then edit 412 (Ch 17, "Was there another shoe at play?"). Then edit 413 (Ch 17, Curtis's thing about capitalism). Then edit 414 (Ch 17, "I hate billionaires", the two in his phone). Then edit 415 (Ch 17, Curtis's capitalism set up at the dinner). Then edit 416 (Ch 17, "before capitalism kills us all!"). Then edit 417 (Ch 18 opens with him settling in). Then edit 418 (Ch 17, what the kitchen is and how the food is paid for). Then edit 419 (Ch 17, "talent" for one "knack"). Then edit 420 (Ch 17 and 18, Marta and the Sunday call). Then edit 421 (Ch 18, "She just helped me"). Then edit 422 (Ch 18, the jar note). Then edit 423 (Ch 18, Marta on the call with his mother). Then edit 424 (Ch 18, Grace fills a jar again). Then edit 425 (Ch 18, the pot placed first). Then edit 426 (Ch 19, "Mr. Spreadsheet" again). Then edit 427 (Ch 19, something tangible). Then edit 428 (Ch 19, "a helper's heart"). Then edit 429 (Ch 19, "haven't clocked about myself"). Then edit 430 (Ch 36, his hiding is the same mistake). Then edit 431 (the old man's horse line, and its repeat in Ch 35). Then edit 432 (Ch 15, the horse and Coca-Cola; what he carries to the email). Then edit 433 (Ch 17 and 19, the order is Curtis's doing). Then edit 434 (Ch 15, the truck thought shown, not said). Then edit 435 (Ch 26, a new scene: his birthday and the Telecaster; Ch 36, 37 and 39 follow). Then edit 436 (Ch 36, the uncle's guitar at the bonfire). Then edit 437 (Ch 27, the Telecaster plugged in; Grace and Marta listen). Then edit 438 (Ch 36, the bonfire played out). Then edit 439 (Ch 36, Grace asks about the trip). Then edit 440 (Ch 36, her head on his shoulder). Then edit 441 (Ch 27, a new scene: the harvest fire of October 2026; Ch 36's fire trimmed). Then edit 442 (Lou and Bidwell no longer related; a new Meanwhile after Ch 37). Then edit 443 (Ch 26 and 27, three of Claude's lines tightened). Then edit 444 (Ch 15, why he doesn't call anyone). Then edit 445 (Ch 39, the reunion at the Bear Flag; Ch 15, David's plate). Then edit 446 (Ch 39, "give 'em a seat"). Then edit 447 (Ch 39, the tide pools named; David's later lines trimmed). Then edit 448 (Ch 39, "You really haven't seen this?"). Then edit 449 (Ch 17, "give people time to come around"). Then edit 450 (Ch 27, what the arms are worth). Then edit 451 (Ch 19 and 26, the flat wound strings planted). Then edit 452 (Ch 15, the loan and the book in the truck). Then edit 453 (Ch 17 and 37, who paid off the storage unit). Then edit 454 (Ch 39, the phone off and on: the unknown number, and Wes). Then edit 455 (Ch 38 and 39, the machine's words first heard in the bar). Then edit 456 (Ch 38, "Run where? Run how?"). Then edit 457 (Ch 39, the old-timer and the Go board). Then edit 458 (Ch 25, a new scene: Grace at the fence, "I'm kind of hoping you stay"). Then edit 459 (Ch 0, 7 and 39, the old guys' game, unnamed until the end). Then edit 460 (Ch 38, edit 456 reversed). Then edit 461 (Ch 38, "It wants to run for office."). Then edit 462 (Ch 38 and 39, the table's questions; "While they bickered"). Then edit 463 (Epilogue, the Telecaster needs the amp). Then edit 464 (Ch 8, Ruby and the conference kitchen). Then edit 465 (Marta is the treasurer). Then edit 466 (Ch 34, "Let's order one"). Then edit 467 (Ch 8, black truffles). Then edit 468 (Ch 26, "she thought she'd made it clearer"). Then edit 469 (Ch 13 and 29, a line each: why the buyer drove up, why Reuben has the deed). Then edit 470 (Ch 33, "Small damn world" and "That's my company"). Then edit 471 (Ch 33, he comes back with a copy of the deed). Then edit 472 (the LLC named: RVH Land, LLC). Then edit 473 (Ch 33, "The H is Harlan"). Then edit 474 (Ch 1, the realtors drank on Thursdays). Then edit 475 (Ch 11, the Creator Fund dries up). Then edit 476 (Ch 36, "didn't know if he had helped her"). Then edit 477 (Ch 36, "Why did you pretend to be poor?"). Then edit 478 (Ch 34, Tyler looks at the floor). Then edit 479 (Ch 0, "He did not like"). Then edit 480 (the route moves to Wednesdays). Then edit 481 (Ch 15, "just hang out with us for a while"). Then edit 482 (Ch 39, "the way people get the first time" cut). Then edit 483 (Ch 39, Gaelen). Then edit 484 (Ch 17, "Ah, the damn VA"). Then edit 485 (Ch 8, accosted by the air). Then edit 486 (Ch 8, "more than my rent back home"). Then edit 487 (Ch 33, "Small damn world," Frank said). Then edit 488 (Ch 8, the order of the plates exchange). Then edit 489 (Ch 26, a new scene: Grace's room, June 2026). Then edit 490 (Ch 27, "four or five months" and "Why are men?"). Then edit 491 (Ch 19, the Claypot tease; Ch 6, "at Claypot"). Then edit 492 (Ch 20 and 26, Grace's quad). Then edit 493 (Ch 16, the smell and sound of animals). Then edit 494 (Ch 17, 26, 31, grocery store money for every household). **The next edit is 495.** Record: `CHECKPOINT-2026-11-28-final-review.md`.
- Every item of `cover-to-cover-read-2026-11-28.md` (the read's 16 and the audit's 17) has CT's ruling beside it; so do
  the coats and the two lines of edit 296.
- **The PDF CT has is V9, at edit 365:** "StS v9 large print CURRENT (28 Nov, edits 1 to 365, the final review).pdf"
  (`1w1951hqLXB5Q3S3YNt4sEwd65GTkFYU_`), with "StS V9: before and after (28 Nov, edits 323 to 365)"
  (`1SfFQiUXdS1dIUs9kmDG-xgFg0X8VlJXS0ltQwu9ypf0`). He read it through page 266 and gave edits 366 to 385, which are
  not in a PDF. **V10 is next, on his go**; its steps are in the checkpoint.
- Build changes since V9: the first paragraph after a heading is indented (`css/common.css`, `css/epub.css`, and the
  "First Paragraph" style in `build.py`).
- The pronoun pass he asked to have extrapolated to the other chapters is not done (Chapter 13 is; edit 373).
- **Drive was at edit 466 (29 Nov, the spreadsheet pass):** the scene sheet's "Scenes" tab and all 16 story-check tabs
  (same ids and gid links, both workbooks retitled "(edits 1 to 466)", brought up by the staging-file method and read
  back: last rows and new rows 130 and 134 match the CSVs); the edit list mirror "StS edit list, edits 1 to 466 (mirror
  of GitHub)" (`11c4J4YJLcgqCuEb6AcNpyswwUltLoalWEI6QjZ5DF98`), the 385 copy "OLD:" with a pointer at its top; and the
  map, "Surviving the Singularity: rising and falling action (edits 1 to 466)"
  (`1yv120ADxvF2FUvkKrfk2NBe9sx1N9seypafgLj1jMQk`, from `rising-falling-2026-11-29.xlsx`: the Curve chart, each scene's #
  linking to its row in the scene sheet and to its Desires row). Staging file left in Drive, not trashed: "OLD: staging
  copy (story sheets at edit 466, 29 Nov)" (`1lFqNnXBzUOeffJa18DZBkekDc6XLm2glPgfEOWlZ2O4`). Neither manuscript Doc was
  changed.
- **V10 is built, at edit 494 (29 Nov, on CT's go: "I want you to work on compiling the V10 of the manuscript", and "Yes, you
  should write them" for his six held pieces, edits 489 to 494).** Large print, 858 pages, every build check passing
  (measured by the build). It is over KDP's 828-page limit for the 6 x 9 trim, so it is a reading copy: `build.py` has a
  new flag, `--over-limit-ok`, that builds it anyway with the widest gutter and prints a warning. In Drive: "StS v10
  large print CURRENT (29 Nov, edits 1 to 494).pdf" (`1OBFfavNvINgDamgXYtFXerjYsI2HL1JR`) and "StS V10: before and after
  (29 Nov, edits 366 to 494)" (`1ejnFPZEbKRZe7tDVY3TSaMtBirWxCkzIFVpF5sIHg58`, from `v10-before-and-after-2026-11-29.md`:
  167 changes, made by building the book at commit `251d0b3` and diffing by paragraph; edit numbers matched by script).
  The V9 PDF is "OLD:" in "Older builds". Not done for V10: the pronoun pass for the other chapters, and a whole read
  of Chapter 37 in place. Neither manuscript Doc was changed.
- **Drive is at edit 488 (29 Nov, later the same chat):** the scene sheet's "Scenes" tab and all 16 story-check tabs (same
  ids and gid links, both workbooks retitled "(edits 1 to 488)", by the staging-file method, read back); the edit list
  mirror "StS edit list, edits 1 to 488 (mirror of GitHub)" (`1XCyh_smTFjfrtraACmCbfDfl0_2I7TdeV4R_bSATEwA`), the 466
  copy "OLD:" with a pointer; the map, "Surviving the Singularity: rising and falling action (edits 1 to 488)"
  (`1Rjm26E81PlgfBPcKU9AYD3LICyjim71VMLuYZVeuUmY`), the 466 one "OLD:"; and a new sheet, "Surviving the Singularity:
  problems worked out on the page (edits 1 to 488)" (`1zFejDGjaLeWzrpsUSfVVUXtbUOXjYGcFtWPu9ACUX98`). Staging file left,
  not trashed: "OLD: staging copy (story sheets at edit 488, 29 Nov)" (`1lSyjvnbwJACVBFKgB12rzcZeS0McHlVWFkkCQzHMhf4`) and "OLD: staging copy (who knows what at edit 488, 29 Nov)" (`1dqn3odGadLWSzx69pEbwhL6drwxoYbhrJlCX7AO7jEA`), used for the three knowledge tabs after four doubled facts were removed.
  Neither manuscript Doc was changed.
- **Drive was at edit 385 (28 Nov):** the scene sheet's "Scenes" tab and the 14 story-check tabs that changed (same ids, both
  retitled "(edits 1 to 385)", brought up by the staging-file method and read back), and the edit list mirror "StS edit
  list, edits 1 to 385 (mirror of GitHub)" (`1JWFIq1TRihTO1rV7a-neDu_iFT7wZNKTjiIW3rN6_4Y`); the 348 copy is "OLD:" with
  a pointer at its top. Staging files left in Drive, not trashed: "OLD: staging copy (story sheets at edit 371, 28
  Nov)" (`1yhS7X19_Wu5rhlVNv0t9kBZAIPNmimxkoSZrgRA-3Eo`) and "... at edit 385 ..." (`1_9-lutZQmxtzBAdnL7U4HlHQEuGHJAnYmq1xyxooa0A`).
  The V9 PDF in Drive is at edit 365. Neither manuscript Doc was changed.
- `verify.py` was not run in this chat (no read of the v8 Doc was made); `EDITS-status.md` is as the last chat left it.

## Where things stand (the final pass, 28 Nov, the same chat)
- **Edits 328 to 347 are logged in GitHub only** (the final pass, 37 changes, Chapters 11 to 39). build_book.py on the
  fresh v5 read: 801 replacements, all 348 check rows pass. `final_check.py gate`: READY (every finding has a verdict
  in `final-check-ledger.csv`). Then edit 348 (Ch 17, CT's words: the barn's smell); 802 replacements, all 349 check rows pass, gate still READY. **The next edit is 349.** Record: `CHECKPOINT-2026-11-28-final-pass.md`.
- The cover-to-cover read (seven readers and a checker for each, plus a spelling and punctuation sweep) found no clear
  errors and 16 things for CT: `cover-to-cover-read-2026-11-28.md`. Nothing in the book changed.
- The scene sheet audit's section A is applied (`SCENE-SHEET-AUDIT-2026-11-27.md`, under section A).
- **Drive is at edit 348:** the scene sheet's "Scenes" tab and all 16 story-check tabs (same ids, retitled "(edits 1 to
  348)"; each compared with its CSV at 347, 0 cells differ, then the three cells edit 348 changed written and read back),
  and the edit list mirror (step 10's id, checked against EDITS.md word for word). The
  staging file is "OLD: staging copy (story sheets at edit 347, 28 Nov)" (`1NqnPrwH72VvbcYZzj3rQwpg1OxBjy30iY6cW3Lnf13I`).
  Neither Doc was changed.
- Release check, nothing released: the paperback PDF (383 pages), the Kindle ebook (epubcheck 0 errors, 0 warnings) and
  the Word file pass every check on the edit-347 text, built with `--no-pictures` (the picture links in the saved v5
  read have expired). The Word build's italics failure is fixed (commit 6d03ae3f). The site checks passed earlier on
  28 Nov and no site file has changed since.
- The V9 PDF waits on CT's word. **The next chat's prompt is `FINAL-REVIEW-PROMPT.md`:** the final editorial review (the read's list, the audit items, the coats, two flagged lines in edit 296), then V9 on his go.

## Where things stand (end of the seventeenth chat, 27 Nov)
- **Edits 296 to 300 are logged in GitHub only** (the shouse scene in Chapter 21 and its three follow-ons; Lou's hands
  in Chapter 35, CT's words). build_book.py on a fresh v5 read: 711 replacements, all 301 check rows pass. **The next edit
  is 301.**
- CT, 27 Nov, asked whether Claude had been heavy-handed where a thing could be implied. Claude searched for narration
  that explains a moment and showed him six lines. He kept five as they are and reworded one (edit 300). His test, in
  his words: a line that explains "something that's maybe a little bit confusing" stays, and so does one that "helps
  explain the intensity of the moment". Do not cut an explaining line on Claude's taste alone.
- The scene sheet CSV has the new scene as row 130 (in book order after row 54; rows are not renumbered when a scene is
  added, because the other sheets cite row numbers). `story_checks.py`'s WHEN list is keyed by book order, so a new
  scene means renumbering it from that point; the senses and desires data files each need an entry for the new row.
- CT, 27 Nov: the four questions the plants sheet called "never" stay open. Every other open continuity item has a
  status in `CHECKPOINT-2026-11-27-seventeenth.md`.
- Drive was not updated: the edit list mirror and the Google Sheet stop at edit 295. Neither Doc was changed.
- **The habits pass is done** (28 Nov): edits 301 to 322 (and 297 corrected in place), every check row passing (323).
  The PDF CT reviews: "StS v8 large print CURRENT (28 Nov, edits 1 to 322, the habits pass).pdf" (`1SS145ExuGZIvprNmiIKC-brau1aSOx8D`). Then edit 323 (Ch 0, CT's "Folks with no margin"), not in that PDF, and edit 324 (Ch 11, CT's words: who asks Gus). Edit 325 (Ch 12, CT: his state of mind in the truck). Edit 326 (Ch 12: the shower itself). Edit 327 (Ch 12: "Figures"), and 326 corrected in place. **The next edit is 328.** The final pass is next: `FINAL-PASS-PROMPT.md`.
- **The final-pass checker is built** (`manuscript/tools/book/final_check.py`, 28 Nov): 318 findings open at edit
  326, none judged. The final pass works them to `gate` READY, then the V9 PDF on CT's word (`FINAL-PASS-PROMPT.md`).
- verify.py on the v8 Doc shows 5 PARTIAL, all expected: 66, 197, 222 and 223, because the habits pass updated their check
  rows to its new words and v8 still has the old ones; and 306, because "Lou said he would cover" was already in v8
  before edit 234 changed it. They clear when the edits go into a Doc.

## Where things stand (end of the eleventh logging chat, 27 Nov)
- **The book is the Google Doc "StS v8 draft (Nov 26)"** (CURRENT in the bridge map): the v5 Doc with its suggestions
  accepted plus edits 1 to 223, without pictures. Its locked backup: "StS v8 BACKUP (Nov 26), do not edit". Neither was
  changed in the eleventh chat or the Riemann and Praether chat.
- **Edits 224 to 233 are logged in GitHub only.** Tenth chat: 224 to 227. Riemann and Praether chat: 229 (the Riemann
  dinner, Ch 27) and 230 (Praether's terms and Lou at the barn, Ch 17, 18). Eleventh chat: 228 (Lou's entrance, Ch 16),
  231 (Grace's talk about the bed, Ch 17), 232 (Rosa makes Thanksgiving 2026, her grace and the ladle, Ch 27, 38), 233
  (the finishing pass, 31 line fixes). verify.py on a v8 read shows 223 "accepted" and 224 to 233 "not in the Doc",
  nothing PARTIAL. **The next edit is 234.**
- build_book.py on a fresh v5 read passes all 233 rows (591 replacements). 103,443 words in the chapters
  (`story_report.py`). build_gate.py: NOT READY, 8 open boxes in `TODO.md`.
- **The scene sheet:** "Surviving the Singularity: scene sheet (edits 1 to 233)", a Google Sheet in CT's Drive, id
  `13hXnHxprSx-IGW_-TOFzeJFHIpzWyicHx_NtTgaya7o` (https://docs.google.com/spreadsheets/d/13hXnHxprSx-IGW_-TOFzeJFHIpzWyicHx_NtTgaya7o/edit). One row per scene (138),
  with a "Numbers to check" tab. A full copy is in this folder: `scene-sheet-2026-11-27.csv`.
- **The PDF CT reads** is still "StS v8 large print CURRENT (26 Nov, edits 1 to 223, the continuity pass).pdf"
  (https://drive.google.com/file/d/1B0nwZM5XXGxfeEjRAjyl0bICQNxsHtGp/view). It does not have edits 224 to 233.
- The Drive copy of the edit list is "StS edit list, edits 1 to 233 (mirror of GitHub)" (step 10); the 1 to 227 copy,
  and a markdown upload that renumbered the edits, are "OLD:" with the new id in their titles.
- The bridge map, BRIDGE.md and the Drive bridge page still say v8, which is right.
- Checked again on 27 Nov at the close of the Riemann and Praether chat, on fresh reads of both Docs: the same counts
  (233 rows pass, 591 replacements; 223 accepted, 224 to 233 not in the Doc, nothing PARTIAL).
- **Since then, edit 234 (27 Nov, the Riemann chat, CT's dictation):** Grace doesn't know about the arms until the
  table finds out (Ch 17, 18, 34, 35, 36). build_book.py now passes **234 rows (608 replacements)**; verify.py on v8 shows
  223 accepted and **224 to 234 not in the Doc**, nothing PARTIAL; 103,503 words. **The next edit is 235.** The lines
  above this one describe the end of the eleventh chat and are one edit behind.
- The Drive copy of the edit list is still "edits 1 to 233": edit 234 and the context notes added under 229 and 230
  on 27 Nov are not in it. Refresh it at the end of the next session (step 10).
- **Since then, edits 235 and 236 (27 Nov, the smell chat, CT's words from `WRITING-INSTRUCTIONS.md` 7a):** the smell
  of the truck (Ch 15) and the smell of the high-dollar party (Ch 9). On fresh reads of both Docs that day,
  build_book.py passes **236 rows (611 replacements)**; verify.py on v8 shows 223 accepted and **224 to 236 not in the
  Doc**, nothing PARTIAL; 103,647 words; build_gate.py NOT READY, 10 open boxes once the taste pass box was added at the close. **The next edit is 237.** Neither Doc
  was changed. The Drive copy of the edit list was refreshed at the end of the smell chat, on CT's word: "StS edit
  list, edits 1 to 236 (mirror of GitHub)", id `1iMTDBkZeVOphVySnKMBNRHNZO2stZrsaUYi7VgRcZXc`, uploaded as text/plain and checked against `EDITS.md` (the
  same text, edit numbers intact). The 1 to 233 copy is "OLD:" with the new id in its title and a pointer at its
  top. The scene sheet (Sheet and CSV) was not changed: rows 29
  and 48 are 100 and 48 words short, and its title still says edits 1 to 233. **The knowledge sheet** (who knows
  what, and when; CT asked for it at the close of the smell chat): `knowledge-sheet-2026-11-27.md` and three CSVs
  here, built by `manuscript/tools/book/knowledge.py`, and in Drive as the Google Sheet "Surviving the
  Singularity: who knows what (edits 1 to 236)", id `11zW0LizfKqEXEmFIrTQ5MpeuW7rLtg9C5mrqm1zjsf8`
  (https://docs.google.com/spreadsheets/d/11zW0LizfKqEXEmFIrTQ5MpeuW7rLtg9C5mrqm1zjsf8/edit), three tabs. A backup of this branch as it stood
  before the smell chat is the branch `backup/book-branch-2026-11-27`, in both repos.
- **Then edit 237 (27 Nov, the same chat, CT's dictation):** Miles Renner on the big screen, a new scene in Chapter
  26. build_book.py passes **237 rows (612 replacements)**; verify.py on v8 shows 223 accepted and **224 to 237 not in
  the Doc**; 104,129 words; 138 scenes. **The next edit is 238.** The Drive copy of the edit list (edits 1 to 236)
  does not have it. The scene sheet (137 rows) does not have the new scene, so `scene_sheet.py check` will report a
  structure difference until a row is added.
- **Then edits 238 and 239 (27 Nov, the same chat, CT's dictation):** Lou and Grace at the fence with cider, and
  Grace leaving for the winter, the two new scenes that open Chapter 26. build_book.py passes **239 rows (614
  replacements)**; verify.py on v8 shows 223 accepted and **224 to 239 not in the Doc**; 104,647 words; 140 scenes.
  **The next edit is 240.** "Grace's winter away" is settled. Still his, from the same dictation and not written:
  Grace's Hinge profile and "maybe I'll be a spinstress after all", and the coworkers exchange for the night they
  get together (`next-version-scenes-2026-11-26.md`, section 6).
- **Then edit 240 (27 Nov, the same chat, CT's dictation):** "Pondwater" ends on the near kiss; a new scene in
  Chapter 27 has the weeks after and the pillow talk; one sentence is out of the fire in Chapter 36. build_book.py passes
  **240 rows (618 replacements)**; verify.py on v8 shows 223 accepted and **224 to 240 not in the Doc**; 104,974
  words; 142 scenes. **The next edit is 241.** Edits 237 to 240 have not been read in place, in order: that is the
  first job of the next chat.
- **Drive, brought up to edit 240 at the close of the smell chat (27 Nov), on CT's word.** Each was remade as a new
  file (the connector cannot replace a file's contents), so the ids changed; the old copies are titled "OLD:" with
  the new id. **The ids on this page and in `REFERENCE.md` are the new ones**, even where an older sentence around
  them describes an earlier state.
  - The scene sheet: "Surviving the Singularity: scene sheet (edits 1 to 240)", `13hXnHxprSx-IGW_-TOFzeJFHIpzWyicHx_NtTgaya7o`. 143 rows: the 142 scenes
    of the book plus the cut row 59. Five rows are new (the cider, the goodbye, Miles Renner, the weeks and the
    pillow talk, Marta in the shop), the second "Pondwater" row is rewritten, and every word count is recounted.
    `scene_sheet.py check` passes on structure, words and opening lines. Row numbers after 85 moved up; older notes
    that cite a row number (the audit files) use the old numbering.
  - The story checks, one workbook, eight tabs: "Surviving the Singularity: story checks (edits 1 to 240)",
    `11zW0LizfKqEXEmFIrTQ5MpeuW7rLtg9C5mrqm1zjsf8` (who knows what, knows by phase, evidence; the calendar and its checks; conversations by scene,
    pairs, lines by chapter).
  - (After that, edit 242: Grace smells better than anyone, Chapter 17 and "Pondwater". 242 rows pass, 621
    replacements, 224 to 242 not in the Doc, 105,307 words, next edit 243. The scene sheet and the story checks in
    Drive were updated cell by cell; the edit list in Drive was remade.)
  - (After this, edit 241 was logged: Chapter 33, "She had never said it boldly to his face." 241 rows pass, 619
    replacements, 224 to 241 not in the Doc, 104,977 words, next edit 242. The edit list in Drive was remade with it; the scene sheet and the story checks were built at edit 240, and edit 241 changes one sentence that neither depends on.)
  - The edit list: "StS edit list, edits 1 to 242 (mirror of GitHub)", `1iMTDBkZeVOphVySnKMBNRHNZO2stZrsaUYi7VgRcZXc`.

- **Since then (27 Nov, thirteenth to fifteenth chats):** edits 243 to 291 are logged in GitHub only; `TODO.md`'s
  "Next edit" line is the current count (**292** at the close of the fifteenth chat, every check row passing, 223
  accepted in v8, nothing PARTIAL, 128 scenes). The Drive copies of the scene sheet and story checks were at edit 245
  until the sixteenth chat (next lines); the Drive edit list was last remade at 242. The free sample (Chapters 0 to 10 at edit 291)
  is in `REFERENCE.md`, section 2.
- **Sixteenth chat (27 Nov), at the close:** edits 292 to 295, all check rows passing (296 rows), 223 accepted in v8,
  224 to 295 not in the Doc, nothing PARTIAL, 128 scenes. **Next edit: 296.** 292 (Ch 27, "Once they started they just
  never stopped talking ...", CT's words; the third sentence Claude's, CT: "Keep it."), 293 (Ch 27, "Rosa's cooking",
  CT's words), 294 (Ch 13, the barn's hay smell) and 295 (Ch 36, the old fence's smoke), Claude's lines on CT's "Yes log
  both". The senses pass is done: `senses-2026-11-27.md` (the calls), `senses-2026-11-27.csv` and the "Senses" tab,
  `story_checks.py senses`. Drive at edit 295, same ids: the scene sheet and all 16 story-check tabs (Senses is new;
  the rest were brought up in place from edit 245 this chat). The Drive edit list remade at 295 (step 10's id); the
  242 copy is "OLD:". Staging files in Drive, titled "OLD: staging copy ...", were left, not trashed. CT has not sent a
  Chapter 11 fix yet: his read of Chapter 11 is still the next job.
- **Sixteenth chat (27 Nov):** edit 292 (Ch 27, "Once they started they just never stopped talking ...", CT's words);
  next edit 293. **Drive brought to edit 292 in place, on CT's word ("just bring it all up to date. But don't change
  things that don't need it"), same ids:** the scene sheet's "Scenes" tab (`13hXnHxprSx-IGW_-TOFzeJFHIpzWyicHx_NtTgaya7o`,
  now titled "... scene sheet (edits 1 to 292)", 128 scenes plus the cut row) and all 15 tabs of the story checks
  workbook (`11zW0LizfKqEXEmFIrTQ5MpeuW7rLtg9C5mrqm1zjsf8`, now "... story checks (edits 1 to 292)"). Every tab was
  compared with its CSV here after the update: 0 cells differ. The scene sheet's "Numbers to check" tab is hand-written
  and was left alone (its scene numbers are the ones from before edits 237 to 240, as its own header says).
  How, so nothing is typed and the tabs keep their ids and formatting: build one .xlsx from the CSVs, upload it to
  Drive as a Sheet by file reference, `copy_sheet_to_another_spreadsheet` each tab into the workbook, then one
  `update_spreadsheet` call that clears the old tab's values, `copyPaste`s the copy over it as values and deletes the
  copy. The staging file is "OLD: staging copy (story sheets at edit 292, 27 Nov)" (`1NOGmviClC5YgYhf-BZwe9GW_P1inMQ7v1JUUnBwwE_4`).

## One branch, and what to check before the final pass (27 Nov, close of the sixth logging chat)
- **The one branch for the novel is `claude/singularity-publication-build-kparqk`**, in both repos (the book repo and
  _workbench). Every chat logs there, whatever branch it was given. Checked 27 Nov: no other branch in either repo
  holds newer novel edits. One side branch, `claude/surviving-singularity-curtis-scene-kjesg6`, held notes and drafts
  for three scenes (Curtis and the robot OS, Elijah's birthday, Priya's ankle) that were never brought over; the file
  is now here as `next-version-scenes-2026-11-26.md`. Nothing in it is logged as an edit. Ask CT whether any of it
  goes in. The birthday draft bears on the age question below.
- Before starting: `git fetch` and `git pull --ff-only` on that branch in both repos, since several chats push to it.
- **The scene sheet was checked against the book built with edits 1 to 234** (27 Nov): every scene lines up, every
  word count matches, every number and weekday listed is in its scene, the dated days fall on the right weekdays,
  and the Google Sheet matches `scene-sheet-2026-11-27.csv` cell for cell. Rows 52, 53, 126 and 128 were brought up
  to edit 234. Not re-read: the "What happens" and "What turns" summaries outside those rows.
- **Left for CT from that check:** Elijah is 36 in early March 2025 and 37 in May (no birthday on the page); in
  October 2026 the narration says the last grant "ran out in June" while the scene means the coming June; these
  questions are opened in the sheet and never marked closed (some may be answered on the page): will Elijah ever
  call Ruby, what Grace and Curtis agreed on, whose name Grace wrote on her hand, what he said to Grace the night
  of the tea, what happened at Mrs. Delgado's, who helped him that first spring, who the Sacramento LLC is. Row
  138's word count covers the Epilogue, About This Book and the Afterword, not the Appendix or Thank You. The
  Sheet's title still says "edits 1 to 233".
- **A second, full read of the scene sheet (27 Nov, later, the Curtis-scene chat):** six readers checked every cell
  of all 137 live rows against the book built with edits 1 to 234 (including the Sunday lien sale), and every finding
  was checked on the page. 30 cells were fixed, in the repo copy and in the Google Sheet, and the two match cell for
  cell. The fixes: who is on the page (Ma by voicemail in row 47, Patricia by phone in 89, Marta in 71 and 99, the
  machine in 134 and 137, Grace on the stream in 137, the lamp in 133; Reuben out of 120), number phrases quoted as
  written (40, 52, 61), dates and places (15, 16, 17, 24, 26, 46, 77, 92, 121), what turns (53, 101), row 60 is scene 1
  of Chapter 18 now that row 59 is cut, and row 138 covers only the Epilogue (290 words; the back matter came out of its
  cells). Three new rows on the Sheet's "Numbers to check" tab (not in the repo copy, which holds only "Scenes"): how
  long Reuben has had the deed (Ch 29, "a year and a half"), "Took you a month" (Ch 24, about seven weeks by the book's
  dates), and "Three years" said in October 2027 (Ch 34, 35; two years and seven months; the narration says "going on
  three years"). For CT, not changed.
- **Thirteen more cells for the scene sheet, rows 1 to 24**, each with the line from the page that proves it:
  `scene-sheet-fixes-rows-1-24.md` (from the tenth chat; not applied, so the CSV and the Google Sheet stay in step).
- **Unchecked since the sixth chat changed the build code** (a page for a line before the title, no About the
  Author page): the paperback, ebook and docx builds, and the site's own tests after the edit list was renamed
  `EDITS.md`. Run them before a release.


## Four things in the book for CT, from a third check of the scene sheet (27 Nov, the fifth logging chat)
Found by four readers against the book built with edits 1 to 234 and confirmed on the page in that build's book.txt.
Not yet in the lists above. For CT; nothing changed. (The sheet fixes this check found were already made by the
second full read above; the "four thousand" replies and the Sunday lien sale are already recorded.)
- **Who sent Ma the video.** Ch 6: Elijah sends the link to her chat, and she writes at 6:10, "I watched it. You look
  thin." Ch 7: "I watched your video," she said. "The Hollis girl sent it to me." Both can be true, but the page
  doesn't say so.
- **The squash.** Ch 34, scene 1: Lou says "the squash has to come in this week" and Curtis pulls the first wagon.
  Two weeks or more later, at the October meeting: "The winter squash had to come in," and the next morning rows of
  squash still sit in the field.
- **Phones face up.** Ch 38: Patricia's "phone was face up. For the first time anybody could remember." Weeks earlier,
  Ch 34: "Lupe Ochoa had her phone face up on the plywood, which nobody did at that table." The Ch 38 line can mean
  Patricia's phone; the reader may hear "anybody's".
- **Melody's visits.** Ch 37: "A Saturday in April. One in May. Two in August. The last one was three weeks ago." Three
  weeks before early November is October, which the list leaves out.

## Which copy is the most current (CT, 26 Nov)
"I want the v6 that I'm reading in large print to be the most current version." Everything goes into v6, including
anything first made for v7 (edits 184 to 186). v7 is a frozen side copy; nothing goes into it unless CT asks. The next
version of the book (CT hopes the last) will be made from v6 with every logged edit: when he says go, the logged
edits go into the v6 Doc as suggestions (see "Later, when CT says go"), or a new Doc is made from build_book.py's .docx
the way v6 was made from v5. Ask him which before doing either, then add the new copy to the bridge map.

## v7 (26 Nov): a separate copy
CT: "keep v7 as a totally new, totally separate thing ... I want to keep working on v6." The Google Doc "StS v7
draft (Nov 26)" is v6 through edit 171 plus the v7-only changes in `manuscript/tools/edits-v7/ops_v7.py`
(Dedication, Thank You, "Recognize Your Power" first and last; v6 has its own versions of these). Record: `manuscript/novel/V7-CHANGES.md`. New edits
go into v6 as before, from 172; v7 does not follow them unless CT asks.
Since 26 Nov the same v7 changes are also in v6 (edits 184 to 186); the v7 Doc itself is unchanged.

## Later, when CT says go
Apply 87 onward to the Doc as suggestions, re-read, run verify. CT accepts the suggestions. Run
`build.sh` (the gate stops it until every edit is in), then refresh the Drive uploads.

## Readers' notes on the book text, for the final pass (27 Nov, from the chat of edits 217 to 220)

Two readers checked Chapters 0 to 9 and 16 to 21 against edit 234's build. No hard contradiction. The scene sheet
fixes they found are covered by the sheet's full read (commit f644636e). Tensions in the text, each quoted and
grep-checked; none is fixed, each is CT's to rule on:
- Ch 6 and 8: "By Friday it was four thousand replies" (October 2023) and Ruby in February 2024, after "Fifty million
  views": "Because there's four thousand of them and one of you. And tomorrow it'll be eight thousand."
- Ch 8: "He hadn't known he was a speaker until a young man with a tablet took him there." and later "A seat on the
  four o'clock panel, because someone's flight from Austin had been canceled."
- Ch 17 and 19: Curtis's tractor story, "the laptop says twelve hundred dollars and a week. I knew it was two dollars
  of hose.", and Elijah's truck: "A dealership had quoted him twelve hundred dollars and a week." An echo, or a
  leftover.
- Ch 17 and 19: Tyler sent Elijah to Praether's with "a couple of big crates", and he is on the farm every build
  weekend, so a fourth person could connect the arms to the barn.
- Ch 19: an April order, most of a month on the first design, a redesign, three build weekends and a field week, all
  done in time for "The forty units shipped in May" and a week of laying tape still in May. It only fits if the order
  came in the first days of April.
- Ch 17 and 19: Grace's offer came "in her message on his page"; Tyler "had found Elijah's email for Grace".
Chapters 10 to 15 and 22 to the Epilogue were not re-read by this chat; its readers stopped at a usage limit.

## The site branch from the first novel chat (27 Nov)
`claude/manuscript-review-sts-updates-gu5849` rebuilt the site from the 17 Nov draft of the novel. Its book text is
superseded by v8 plus edits 224 to 234 on this branch. Do not merge it as is. Parts that may be worth porting after the
final pass: the legal pages and fiction notice (`src/lib/bookNotice.js`), the refund and license lines in
`src/lib/offer.js`, the EPUB and download builder (`scripts/build_novel_downloads.py`), and the hope copy
(`src/lib/stance.js`). The scene sheet audit that chat ran on 27 Nov found nothing that the full read above and the
four items above do not already cover.
