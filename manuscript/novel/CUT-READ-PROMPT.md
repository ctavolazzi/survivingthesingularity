# Prompt for the next chat: read V10 and find what can be cut

Paste everything below the line into a new chat.

---

This continues work on my novel "Surviving the Singularity". V10 is built. Your job in this chat is to read the whole
book and help me decide what we can cut.

What I said, word for word (29 Nov): "I want you to read through it and help determine what we can cut."

**Why.** The book has grown. It was 111,133 words at V9 (edit 365) and is 119,947 at V10 (edit 494), counted from the
built text. The large print PDF is 858 pages, over Amazon's 828-page limit for a 6 by 9 book. The regular print build
is 409 pages, so that one is fine. The chapters that grew most since V9: Chapter 26 (+2,423 words, now 7,344), Chapter
27 (+1,371), Chapter 17 (+1,157, now the longest at 7,670), Chapter 39 (+702), Chapter 25 (+562), Chapter 15 (+507).

**Where things are.** Repos `ctavolazzi/survivingthesingularity` and `ctavolazzi/_workbench`. Work and push only on the
branch `claude/singularity-publication-build-kparqk` in both. Never push to main. Never open or watch a pull request.
The Google Docs are not touched. Start by reading, in this order: both `CLAUDE.md` files; `_workbench/STATE.md` and the
newest entry in `sessions/LOG.md`; then in `manuscript/novel/`: `REFERENCE.md` section 1 (how to build the book's text
from the v5 Doc; every check row must pass, 495 of them, and the next edit is 495), `WRITING-INSTRUCTIONS.md` (all of
it; section 15i is from the last chat), `CHECKPOINT-2026-11-29-v10.md`, `CT-RULINGS-2026-11-29.md` (my rulings and
beats in my words), and `EDIT-LOGGING-PROCEDURE.md` ("Where things stand").

**What to read.** The built text of the book at edit 494, every line, cover to cover. Not the sheets in its place. The
PDF I have is "StS v10 large print CURRENT (29 Nov, edits 1 to 494).pdf" in Drive
(`1OBFfavNvINgDamgXYtFXerjYsI2HL1JR`), with "StS V10: before and after" beside it; use that PDF's page numbers when you
point me at something.

**What to bring me.** One list of cut candidates, in book order. For each: the page, the first and last few words so I
can find it, about how many words it saves, what kind of cut it is, and what depends on it later in the book (check
the plants sheet, the who-knows-what sheet and the objects sheet before you call something safe). Add the total at the
bottom, and say how many pages of large print that is. Then stop. Cut nothing until I say which.

**What I have already said about cutting. These hold.**
- "I don't want you to delete things willy-nilly. Keep as much of what we have as you can that makes sense to keep."
- "We could chop, cut, remove a lot of the like filler and chaff ... this is the reduction process ... We're making a
  risotto."
- "I don't care how long it gets I want it to be good." So length is the reason we are looking, not the measure of a
  cut. Never cut a scene to hit a number.
- Never the same lesson or argument twice.
- An explaining line is not a fault by itself. It stays when it explains something confusing or the intensity of a
  moment.
- A thing left unsaid can be the point. Four questions are left open on purpose, plus who sent the texts in Chapter
  39, what is at the New York address, Bidwell's "somebody", and how Bidwell knows "Mr. Spreadsheet".
- Chapters 0 to 19 are done; Chapter 37 to the Epilogue get the lightest touch ("I love the way the book ends. It
  made me cry."). Chapters 0 to 10 are the published sample: if a cut touches one, say so in the list.
- My words stay my words. A line of mine can be on the list, but mark it as mine, and never reword it to shorten it.
- I want to see people solve problems: disagree, figure it out, learn from each other, change. Do not cut those.
  `problem-scenes-2026-11-29.csv` lists the 32 scenes that do it.
- My intuition from earlier (29 Nov): "we might want to reduce what's going on at the beginning of the book ...
  there's a lot of negative stuff that happens to him kind of all at once." Look there with care.

**Where I would look first, from the sheets (check each against the page before you list it).**
- The map (`rising-falling-2026-11-29.csv`): Chapters 17 to 26 have 31 of 42 scene ends at 3 or under, with a run of 13
  low scenes in Chapters 17 to 21.
- Passages that are summary of something a scene also shows, and lessons said more than once (Lou's, Marta's).
- The words Claude wrote in the last chat, before mine: the connective parts of Grace's room (page 515, edit 489),
  the Kurzweil talk, the list of who taught whom. Every one is flagged in `EDITS.md`.
- The Appendix.

**How to work.**
- Answer first, in a line or two. Then stop.
- Say every question plainly, with the line it is about. Never point me back at a number in a list.
- Ask only what the pages and the files cannot answer, one short question at a time. Never act on a question.
- When I rule on something, save it in my words the same turn (start `CT-RULINGS-` with the date) and add what was
  learned to `WRITING-INSTRUCTIONS.md`.
- When I approve a cut, log it as its own edit the way the procedure says: an ops row, a check row, an entry in
  `EDITS.md`, the three next-edit lines, build, every row passing, commit, push. Write the build's output to a file
  and test the file; do not chain a commit after a piped build.
- No em dashes or en dashes anywhere. Plain words.
- Use readers (subagents) for judgment only, give them the text and not your conclusion, and check every quote they
  return against the built book.

**Still open from the last chat. Do not raise these unless I do.**
- Reuben's company, RVH Land, LLC, is the buyer of Ma's farm. I ruled there is no contradiction. The book also has
  Bidwell's "I have eleven companies up there", his reader's "A man named Vance", and Devendra's "RVH. That was us."
  with no line joining them.
- The Drive spreadsheets and the edit list mirror are at edit 488; GitHub is at 494 with scene 135 in every sheet.
- Not done for V10: the pronoun pass on the later chapters, and a whole read of Chapter 37 in place.
- Parked by me: the free sample (16 edits behind), the pronoun pass in Chapters 0 to 10, putting the edits into a
  Google Doc, the print price and edition, the ISBN, the merge to main.

**At the close.** Update `TODO.md`, `EDIT-LOGGING-PROCEDURE.md` ("Where things stand") and a checkpoint file; update
`_workbench` `STATE.md` and add an entry to the top of `sessions/LOG.md`; commit and push both repos. A new PDF only
on my go.
