# Pass three, the revision pass: instructions (29 Nov 2026)

## What CT said

On the second pass's whose-words gate: "we don't really need it know whose words they are, we need to know if we can
safely cut it or not."

"As we're doing this pass, let's also do a \"show don't tell\" check with in the larger context of what we're working
on."

"I'm fine adding words or more importantly subbing words out, removing ineffective phrases and replacing them, or better
yet, streamlining scenes by combining things together to reduce overhead when it's possible, relevant, and worth
doing."

On the plan (five kinds of option, two readers a stretch, nothing changed in the book): "Yes".

## What the pass brings him

Options, never changes. Five kinds, in his order of preference:

1. **combine**: two beats, paragraphs or exchanges in a scene that do the same job and could be one. The row names both
   and says what the merged piece must still carry. Never two scenes into one unless both are short and in one place
   and time, and never a problem scene's working out (`problem-scenes-2026-11-29.csv`).
2. **swap**: a phrase that is not working (clever where plain would do, vague, a stock phrase, a judging word with no
   judge, a line built to be quoted, a "the way" habit). The row says what is wrong and offers one replacement. Where
   the record says the line is his, the offer is his to approve or write, and the row says so.
3. **cut**: a line that is safe to remove: it fails every question of the test below, and the page reads whole without
   it.
4. **tell-shown**: the narration tells a feeling, a trait or a relationship that the scene already shows. A cut, with the
   showing line named.
5. **tell-gap**: the narration tells it and nothing on the page shows it. Not a cut. The row says what is missing (a
   beat, in a few plain words), not the prose. CT: "We need to show those parts of her. We can't just list them."

## The test for a cut (from passes one and two). A line is safe to cut only if every answer is no

1. **Fact.** Does it give a fact (who, what, when, where, how much, what happened) the page does not give elsewhere?
2. **Setup.** Does a later line lean on it? Search the whole book, and the plants, who-knows-what and objects sheets.
3. **Orientation.** Does the reader need it to know who is speaking, who is in the room, where or when we are, how a
   person got there, or where they last saw someone or something?
4. **Confusing.** Does it explain something that would confuse without it (a term, a mechanism, the thought that turns
   a person before a decision)?
5. **Weight.** Does it explain how much a moment weighs, in a way the action alone does not?

A yes on 3 or 5 counts only when the reader names the exact thing. If I cannot tell, it stays.

## What stays, from his rulings (not options)

- His flat feeling lines are his voice: "He liked the way it made him feel." "It was too much." Not a tell fault.
- Repetition for weight (the Chapter 14 "He'd been" run; "really important to me"), a person's habit (Ruby shrugs),
  and a scene's small ordinary action that carries the mood (the walk to buy cigarettes, Chapter 13).
- A line that explains something confusing or the intensity of a moment (the twenty-quart pot, the fire); the
  continuity tracing he asked for; the bridge before a decision; the truck psychology in Chapter 12.
- Four questions left open on purpose, who sent the texts in Chapter 39, what is at the New York address, Bidwell's
  "somebody" and how he knows "Mr. Spreadsheet".
- Never a whole scene. Never to hit a number. Chapters 0 to 10 (the published sample) and Chapter 37 to the end (the
  lightest touch) are read and flagged.

## How to work

1. Build the book from a fresh read of the base Doc, every check row passing. Work from `OUT/book.txt`.
2. Seventeen stretches of about 7,000 words, cut at chapter breaks (Chapter 17 at its scene break). Two readers read
   each stretch apart, from the plain text (no tags from the whose-words map), with this file's test and the brief.
3. Every quote is checked by script against the built book (`manuscript/tools/book/revision_dataset.py`). Rows the two readers of a
   stretch both found are marked "both readers".
4. Whose words: `whose_map.py` labels each row where the record can tell. It is information, not a gate.
5. The rows of passes one and two (`repeat-dataset-2026-11-29.csv`, `claude-words-dataset-2026-11-29.csv`) and the CUT
   and TRIM rows of the 29 Nov cut list (`CUT-LIST-2026-11-29.md`, made at edit 494, re-found in the edit-501 text) are
   folded in, duplicates removed.
6. More readers argue to keep every new row; their quotes are checked against the page too.
7. Each row is checked against the sheets, the 32 problem scenes and his rulings.

## What comes out

- `revision-dataset-2026-11-29.csv`: every option in book order (combine, swap, cut, tell-shown), with its V10 page,
  scene, the words, the second piece where there is one, what is wrong, the offer, words saved, whose words where the
  record says, the flags, both readers or one, and the case for keeping it.
- `show-tell-gaps-2026-11-29.csv`: the tell-gap rows, in book order.
- The readers' raw findings in `revision-pass-2026-11-29/`. Both CSVs registered in `sheets-bridge.json`;
  `sheets_bridge.py check OUT/book.txt` ends ALL PASS.

## Rules that hold

Nothing changes in the book. No edit is logged unless he approves one in so many words; the next edit comes from
`version.py`. His words stay his words. No em dashes or en dashes. When he rules, his words are saved the same turn in a
`CT-RULINGS-` file and the lesson goes in `WRITING-INSTRUCTIONS.md`.
