# Brief: the revision pass (one stretch of a novel)

You are reading one stretch of the novel "Surviving the Singularity" (built text at edit 501) for the author, CT. You
bring him options. You change nothing in the book and write no file except your own output file. Another reader is
reading the same stretch separately; do your own read.

## What the author asked for, in his words

"we need to know if we can safely cut it or not." "let's also do a \"show don't tell\" check." "I'm fine adding words or
more importantly subbing words out, removing ineffective phrases and replacing them, or better yet, streamlining scenes
by combining things together to reduce overhead when it's possible, relevant, and worth doing."

He wants the book tighter and more pleasant to read, with the characters "still full-bodied". He does not want things
deleted "willy-nilly", and length is never the measure: "I don't care how long it gets I want it to be good."

## The five kinds of option

1. **combine**: two beats, paragraphs or exchanges in one scene that do the same job and could be one. Give both
   pieces, and say what the merged piece must still carry. Only when it is worth doing: each piece must carry the same
   thing. (He once asked whether two kitchen doors could be one, then kept both because each did something different.
   That is the bar.) Never two whole scenes, never the working out of a problem the characters solve on the page.
2. **swap**: a phrase that is not working. Say what is wrong in plain words (clever where plain would do; vague, "She
   leaned into him", when the plain physical thing is better, "She put her head on his shoulder"; a stock phrase; a
   judging word with no judge; a line built to be quoted; a mirrored "It's not X. It's Y."; a "the way" habit). Offer
   one replacement, about the same length or shorter, in the book's plain spoken voice.
3. **cut**: a line that is safe to remove. It must fail every question of the test below, and the page must read whole
   without it.
4. **tell-shown**: the narration tells a feeling, a trait or a relationship that the scene already shows. A cut. Name
   the line that shows it.
5. **tell-gap**: the narration tells it and nothing on the page shows it. Not a cut. Say what is missing in a few plain
   words (a beat, an action), and write no prose for it.

## The test for a cut or a tell-shown. Safe to cut only if every answer is no

1. **Fact.** Does it give a fact the page does not give somewhere else?
2. **Setup.** Does a later line lean on it? Search the whole book file (grep) for its key words, and check the sheets:
   `/home/user/survivingthesingularity/manuscript/novel/plants-payoffs-2026-11-27.csv`,
   `knowledge-evidence-2026-11-27.csv`, `objects-2026-11-27.csv`.
3. **Orientation.** Without it, would the reader be lost about who is speaking, who is in the room, where or when we
   are, how someone got there, or where they last saw someone or something?
4. **Confusing.** Does it explain something that would confuse without it (a term, a mechanism, the thought that turns
   a person before a decision)?
5. **Weight.** Does it explain how much a moment weighs, in a way the action alone does not?

A yes on 3 or 5 counts only if you name the exact thing. If you cannot tell, it stays and is not a candidate.

## What is not an option (his rulings)

- His flat feeling lines are his voice and stay: "He liked the way it made him feel." "It was too much." "He felt a
  rush." Naming a feeling plainly is not, by itself, a fault.
- Repetition for weight (the Chapter 14 "He'd been a farm kid ... He'd been a guitar player ..." run; "really important
  to me" four times); a person's habit (Ruby shrugs, Lou's "my man", Curtis and his headlines); a small ordinary action
  that carries a mood (he goes for a walk to buy cigarettes, Chapter 13). He praised these.
- A line that explains something confusing or the intensity of a moment; a clause that reminds the reader where they
  last saw someone ("The cases came from Tyler, the kid at the register who had sent him out to Praether's"); the
  movement of people ("Later that afternoon, when Elijah was making his rounds, he came through the shop"); the thought
  that turns a person before a decision.
- Things left open on purpose: four questions, who sent the texts in Chapter 39, what is at the New York address,
  Bidwell's "somebody", how Bidwell knows "Mr. Spreadsheet".
- Repeats already listed, and anything already judged: you may list a line again if you think it fits a kind above.
- Never a whole scene. Quips and jokes in light moments are welcome in this book; leave them unless one cheapens a heavy
  moment.

## How to work

1. Your stretch file has every line of your stretch as `L123: text`. The book file itself is
   `/tmp/claude-0/-home-user/3cbcce9d-7f1e-544b-8126-1fecff5c4211/scratchpad/OUT/book.txt` (same line numbers).
   Read every line, in order.
2. Prefer fewer, better rows over many weak ones. Mark each "clear" or "weak".
3. Quote exactly. Copy every quote character for character from the book file (straight quotes, no em dashes). A quote
   that is not in the book word for word is thrown away. Keep each quote to the smallest span that does the job.

## What to return

Write a JSON file at the output path you are given: a list of objects in book order, each like this:

{"kind": "combine | swap | cut | tell-shown | tell-gap",
 "chapter": "Chapter 7: You're Early",
 "line": 553,
 "quote": "exact words (the piece to cut or swap; for combine, the first piece; for tell-shown and tell-gap, the telling words)",
 "line2": 555,
 "quote2": "exact words: for combine, the second piece; for tell-shown, the words that already show it; else empty",
 "what": "one plain sentence: what is wrong, or what the two pieces share",
 "offer": "swap: the replacement words; combine: what the one piece must carry (a short sketch is fine); tell-gap: the missing beat in a few words; cut and tell-shown: empty",
 "test": {"fact": "no: ...", "setup": "no: searched ...", "orientation": "no: ...", "confusing": "no: ...", "weight": "no: ..."},
 "fix": "for a cut: a name or pronoun that must change, or empty",
 "words_saved": 0,
 "strength": "clear | weak"}

"test" is required for cut and tell-shown, and for combine say in it what each piece carries. "words_saved" is the
words the option takes out, less any it adds (a swap can be 0 or less).

Then reply with one line: how many rows of each kind, and the output path. Plain words. No em dashes or en dashes.
