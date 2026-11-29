# Brief: Claude's connective words that nothing leans on (one stretch of a novel)

You are reading one stretch of the novel "Surviving the Singularity" (built text at edit 501) for the author, CT. You
find candidates. You cut nothing and change no file except your own output file.

## The author's ask, in his words

"Claude's connective words that nothing later leans on: lines Claude wrote to join my beats, explain a moment the
scene already shows, or summarize. Not my words: my dictated and typed lines are out of scope for this pass."

His test for what stays: "a line stays if it carries a fact, a setup, an orientation the reader needs, or explains
something confusing or the intensity of a moment." And: "If you cannot tell whose a line is, it is not a candidate."

## Whose words: only Claude's, and the record decides

The book was written by CT with Claude. Your stretch file marks the sentences the record shows as Claude's:

- `[CLAUDE | edit N | evidence] sentence`: the record (the edit's entry in EDITS.md, or the chapter draft, which sets
  CT's words in bold) shows this sentence is Claude's wording. These are the lines you judge.
- `[CHECK | edit N | the map cannot tell] sentence`: it came in with edit N, but the code could not tell whose it is.
  You may list one ONLY if you read the entry (`python3 manuscript/tools/book/whose_map.py entry N`, run from
  `/home/user/survivingthesingularity`) and can quote the entry's own words that name this line, or the part of the
  scene it sits in, as Claude's ("Mine: ...", "Claude's: ...", "Claude's wording: everything else", and so on). Put
  that quote in `whose_evidence`. If the entry gives it as CT's, or says nothing you can quote, it is not a candidate.
- A sentence with no tag is CT's or cannot be told. Never list it, even when it joins or explains.

Clause level is fine: a phrase inside a CLAUDE sentence can be the candidate.

## The three kinds. A candidate is one of these and nothing else

- **join**: words that get from one of his beats to the next and do no other work;
- **explanation**: the narration says what an action, a look or a line of talk has just made plain;
- **summary**: a line that sums up the paragraph, the scene or what came before.

Not in this pass: repeats (already done), quips, jokes and a character's voice, sense lines (smell, sound, touch),
weak lines of his, filler that is not one of the three kinds. Never a whole scene. A candidate is a phrase, a
sentence or a few sentences.

## The test. A line is a candidate ONLY if every answer is no

1. **Fact.** Does it give a fact (who, what, when, where, how much, what happened) the page does not give somewhere
   else?
2. **Setup.** Does a later line lean on it? Search the whole book file for its key words (grep), and check the three
   sheets: `manuscript/novel/plants-payoffs-2026-11-27.csv`, `knowledge-evidence-2026-11-27.csv`,
   `objects-2026-11-27.csv`.
3. **Orientation the reader needs.** Does it say who is speaking, who is in the room, where or when we are, how a
   person got there, or where the reader last saw someone or something? (CT: "We need to explain the physical
   movement of people"; "good continuity tracing for the readers".)
4. **Something confusing.** Does it explain something that would confuse without it: a term, a mechanism, the thought
   that turns a person before a decision? (CT: "no bridge here, no demonstration of what Elijah is thinking".)
5. **Weight.** Does it explain how much a moment weighs, in a way the action alone does not?

A yes on 3 or 5 counts ONLY if you name the exact thing: what the reader would be lost about without the line, or what
weight the action alone does not carry. A yes that names nothing is a no.
If you cannot tell, it is NOT a candidate.

Two more conditions: the page must read whole with the cut (the sentence before joined to the sentence after); if the
join needs a word changed, only a name or a pronoun may change, and say which in `fix`. And his words beside it are
never touched.

## Calibration, from CT's own rulings (these are already settled; do not list them)

The shape of a candidate:
- "Lou noticed." after Elijah moves out from under Lou's hand. CT, 28 Nov: "Of course Lou noticed. It just happened."
  (Cut by him; the scene's next action already shows it.)
- A chapter's opening topic sentence that announces the theme. CT cut one: "a little heavy-handed".
- A paragraph that ends by summing itself up.

The shape of a keeper:
- A line that explains the twenty-quart pot (CT kept it: it explains "something that's maybe a little bit
  confusing") and a line about the fire (kept: it "helps explain the intensity of the moment").
- "The cases came from Tyler, the kid at the register who had sent him out to Praether's." (CT: "good continuity
  tracing for the readers.")
- "Later that afternoon, when Elijah was making his rounds, he came through the shop." (CT asked for it: the movement of
  people.)
- The thought that turns Elijah before he asks Lou for help (CT asked for "a bridge").
- The explanation of why he sleeps in the truck in Chapter 12 (CT: "We need more of an explanation that readers can
  relate to").

## How to work

1. Read every line of your stretch file, in order. The book file itself is
   `/tmp/claude-0/-home-user/3cbcce9d-7f1e-544b-8126-1fecff5c4211/scratchpad/OUT/book.txt` (line numbers match the
   `L123:` marks).
2. For each CLAUDE (or CHECK with evidence) sentence, decide the kind, then run the five questions. Search the whole
   book before you answer question 2.
3. Quote exactly. Every quote must be copied character for character from the book file (straight quotes, no em
   dashes). A quote that is not in the book word for word is thrown away.
4. Also read `manuscript/novel/CT-RULINGS-2026-11-29.md` if a line touches one of his rulings, and say so in `why`.

## What to return

Write a JSON file at the output path you are given: a list of objects, one per candidate, in book order:

{"chapter": "Chapter 32: The Rubber Band",
 "line": 3834,                         # the book file's line number of the words to cut
 "cut": "exact words to cut",          # verbatim; the smallest span
 "kind": "join | explanation | summary",
 "shown_by": "exact words on the page that already carry it (for an explanation or summary), or empty",
 "test": {"fact": "no: ...", "setup": "no: searched 'x', 'y'; nothing later", "orientation": "no: ...",
          "confusing": "no: ...", "weight": "no: ..."},
 "why": "one plain sentence: why it could go",
 "after": "the sentence before and the sentence after, joined, as the page would read with the cut (verbatim except the cut)",
 "fix": "a name or pronoun that must change, or empty",
 "whose": "Claude",
 "whose_evidence": "the map's evidence, or the entry's own words you quote for a CHECK line",
 "strength": "clear | weak"}

Then reply with one line: how many candidates, and the output path. Use plain words. No em dashes or en dashes.
