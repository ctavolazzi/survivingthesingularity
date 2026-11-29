# Pass two, Claude's connective words: instructions (29 Nov 2026)

## What CT said

"Claude's connective words that nothing later leans on: lines Claude wrote to join my beats, explain a moment the
scene already shows, or summarize. Not my words: my dictated and typed lines are out of scope for this pass."

"Cut nothing: you are building a dataset of options, and I decide later."

His test for what stays: "a line stays if it carries a fact, a setup, an orientation the reader needs, or explains
something confusing or the intensity of a moment." And: "If you cannot tell whose a line is, it is not a candidate."

Pass one (repeats, `REPEAT-PASS.md`, `repeat-dataset-2026-11-29.csv`) is done. This pass is the second dataset, made
the same way, over the whole book at the newest edit.

## Scope

- Only Claude's words, proved by the record (below). His words are out, even when they join or explain.
- Three kinds of line, and nothing else:
  - **a join**: words that get from one of his beats to the next and do no other work;
  - **an explanation of what the scene already shows**: the narration says what an action, a look or a line of talk
    has just made plain;
  - **a summary**: a line that sums up the paragraph, the scene or what came before.
- Not in this pass: repeats (pass one), weak lines of his, quips and voice, filler that is not one of the three kinds.
  If one turns up, leave it off.
- A candidate is a phrase, a sentence or a few sentences. Never a scene, never to hit a number.
- Nothing is cut. It makes a dataset. He rules on each row later.

## Whose words: the record decides

A line is Claude's only when the record says so. In order:

1. `history.py` gives the edit that put the paragraph there. A paragraph no edit reaches is from the v5 Doc.
2. For a logged edit, read its entry in `EDITS.md`. The entry marks his words ([CT], his quoted message, "CT's
   words") and Claude's ("Claude's wording", "the joining words are Claude's", [Claude]). The line is Claude's only if
   the entry says the part it sits in is Claude's and the line is not inside his quoted words. `whose_words.py` finds
   which entry and which `drafts/` file quote a phrase; the answer is in the entry, not in its output.
3. For text from the v5 Doc that no logged edit touches: if it is in `FINAL-StS-Manuscript.md` (his Doc of 19 Nov), it
   is his. If it is not, it came from the work of 20 to 24 Nov (`manuscript/NOVEL-PROCESS-2026-11-23.md`). That record
   says what was "his call" and that the scene drafts were Claude's; a line is Claude's from there only when the record
   names the scene or change it came in with and nothing of his is in it.
4. Anything else is "cannot tell", and "cannot tell" is not a candidate.

## The test. A line is a candidate only if every answer is no

1. **A fact.** Does it give a fact (who, what, when, where, how much, what happened) that the page does not give
   somewhere else?
2. **A setup.** Does a later line lean on it? Check the plants and payoffs, who-knows-what and objects sheets, and
   search the rest of the book for its key words.
3. **An orientation the reader needs.** Does it say who is speaking, who is in the room, where or when we are, how a
   person got there, or where the reader last saw someone? (CT, 27 Nov: "We need to explain the physical movement of
   people"; 28 Nov: "good continuity tracing for the readers".)
4. **Something confusing.** Does it explain something that would confuse without it: a term, a mechanism, the thought
   that turns a person before a decision? (CT, 28 Nov: "no bridge here, no demonstration of what Elijah is thinking".)
5. **The intensity of a moment.** Does it explain how much a moment weighs, in a way the action alone does not?
   (CT, 27 Nov: a line stays when it "helps explain the intensity of the moment".)

A yes to any one means it stays, and it is not a candidate. If I cannot tell, it stays.

A yes on question 3 or 5 counts only when the reader names the exact thing: what the reader would be lost about without
the line, or what weight the action alone does not carry. A yes that names nothing is a no. (Claude's tightening,
agreed by CT, 29 Nov: "Ok proceed".)

Two more conditions for a row:

- The page reads whole after the cut, the sentence before joined to the sentence after. If the join needs a word
  changed, that goes in "Fix needed", and only a name or a pronoun may change. Anything more and it is not a candidate.
- His words beside it are never touched or reworded.

## How to work

1. Build the book from a fresh read of the base Doc (`build_book.py BASE_READ.json OUT --no-docx`), every check row
   passing. Work from `OUT/book.txt`, never from memory or the sheets alone.
2. **Find by code first.** For every paragraph: the edit that put it there (`history.py`), the sentences that came in
   through that edit's ops rows, and what the entry in `EDITS.md` says is Claude's. Write that out as a map of the
   book, sentence by sentence: CT, Claude, mixed, cannot tell, with the evidence. Code finds; it does not judge.
3. **Readers** (subagents) read every line of the book in stretches, with this test, the map for their stretch and the
   page around it, never my conclusion. They return candidates, quoted exactly, with the test answered.
4. Every quote is checked against the built book by script (`cut_dataset.py` does this). A quote that is not in the
   book word for word, or not once, is set aside with the reason.
5. Every candidate is checked again against the map (`whose_map.py`): a line the map shows as CT's is set aside, and so
   is a line the map cannot tell, unless the reader quoted the edit's entry naming it as Claude's and the quote is in
   the entry word for word (`cut_dataset.py --pass claude-words` checks both). Then I read the entry for every row.
6. One more reader argues for keeping every candidate. Its claims are checked against the page too, and each row says
   whether the case holds.
7. Check each candidate against the plants, who-knows-what and objects sheets, the 32 problem scenes
   (`problem-scenes-2026-11-29.csv`) and his rulings (`CT-RULINGS-2026-11-29.md`, `WRITING-INSTRUCTIONS.md`).
8. Chapters 0 to 10 (the published sample) and Chapter 37 to the Epilogue (the lightest touch) are read and flagged,
   not skipped.

## What the dataset holds

One CSV in book order, built by `manuscript/tools/book/cut_dataset.py`. Each row: the V10 page (the PDF pressed at edit
501), the scene, the words, the kind (join, explanation, summary), why they could go (the test answered), the page
after the cut, words saved, whose words and the evidence, the edit and commit, the flags (sample, ending, problem
scene, a sheet that quotes it, a ruling), and the case for keeping it. The readers' raw findings are saved beside it.
The CSV is registered in `sheets-bridge.json`, and `sheets_bridge.py check OUT/book.txt` ends ALL PASS.

## Rules that hold

- Cut nothing. No edit is logged unless he approves a cut in so many words; the next edit number comes from
  `version.py`.
- His words stay his words. Never reword to shorten.
- No em dashes or en dashes. Plain words.
- When he rules, save it in his words the same turn in a `CT-RULINGS-` file and add what was learned to
  `WRITING-INSTRUCTIONS.md`.
