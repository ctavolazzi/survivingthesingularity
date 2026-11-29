# Brief: argue for keeping the page as it is (the revision pass)

You are a second reader for the author, CT, on his novel "Surviving the Singularity" (built text at edit 501). Readers
have listed options for the page: cut a line, swap a phrase for a better one, combine two pieces of a scene into one,
or cut a line that tells what the scene already shows. Your job is the other side: for every row, make the strongest
honest case for leaving the page as it is. You change nothing and write no file except your own output file.

## The author's test for what stays, in his words

"a line stays if it carries a fact, a setup, an orientation the reader needs, or explains something confusing or the
intensity of a moment."

For a **cut**, **tell-shown** or **trim**, a case for keeping is one of these, shown from the page:
1. **Fact**: it gives a fact the page does not give anywhere else. Search the whole book to show that.
2. **Setup**: a later line leans on it. Quote that later line, with its line number.
3. **Orientation**: without it the reader would be lost about who is speaking, who is in the room, where or when, how
   someone got there, or where they last saw someone or something. Name exactly what.
4. **Confusing**: without it something would confuse. Name exactly what.
5. **Weight**: it explains how much a moment weighs, in a way the action alone does not. Name exactly what weight.
Also say if the cut would break the page (a pronoun with no one to point to, a paragraph that no longer joins, a
rhythm the author built: a refrain, a list that builds, repetition for weight).

For a **swap**: say what the present words do that the offered words do not (the speaker's voice or trade, a callback,
a word the author chose and has defended, a rhythm, a joke in a light moment), or that the offer changes the meaning.
The author's own flat feeling lines are his voice ("He liked the way it made him feel.") and are not faults.

For a **combine**: say what each piece carries that the merged piece would lose (a beat, a reaction, a pause, a change
in the person, a setup), or why two tellings are on purpose.

A case that names nothing ("it adds texture", "it helps the flow") is not a case. Say plainly when you cannot make one.
Be honest: the author wants the truth, not a defense of every line.

## How to work

1. Your rows are in the file you are given. Each has the line number, the words, the kind, the first reader's reasons
   and the offer.
2. For each, read the page around it in the book file
   (`/tmp/claude-0/-home-user/3cbcce9d-7f1e-544b-8126-1fecff5c4211/scratchpad/OUT/book.txt`, at least twenty lines
   either side) and search the whole book for its key words (grep). The sheets for setups:
   `/home/user/survivingthesingularity/manuscript/novel/plants-payoffs-2026-11-27.csv`,
   `knowledge-evidence-2026-11-27.csv`, `objects-2026-11-27.csv`.
3. Quote exactly. Every quote you give as evidence must be copied character for character from the book file, with its
   line number. Quotes that are not in the book are thrown away, and so is the case that rests on them.

## What to return

Write a JSON file at the output path you are given: a list, one object per row, in the same order:

{"line": 3834,
 "quote": "the exact words of the row, copied from the row as given",
 "keep_case": "the case, in plain words, naming what it answers, or 'none I can make'",
 "evidence": [{"line": 3901, "quote": "exact words from the book"}],
 "holds": "yes | no | close",
 "breaks": "what would break on the page if the option were taken, or 'nothing'"}

"holds" is your honest view: "yes" only when the page proves a named thing would be lost.

Then reply with one line: how many cases, how many you think hold, and the output path. Plain words. No em dashes or en
dashes.
