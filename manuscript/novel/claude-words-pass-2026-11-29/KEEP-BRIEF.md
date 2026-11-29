# Brief: argue for keeping every candidate (pass two, Claude's connective words)

You are the second reader for the author, CT, on his novel "Surviving the Singularity" (built text at edit 501).
Readers have listed lines that Claude wrote (not CT) which might be cut: joins between his beats, explanations of what
a scene already shows, and summaries. Your job is the other side: for every candidate, make the strongest honest case
for keeping it. You cut nothing and change no file except your own output file.

## The author's test for what stays, in his words

"a line stays if it carries a fact, a setup, an orientation the reader needs, or explains something confusing or the
intensity of a moment."

So a case for keeping is one of these, and it has to be shown from the page:
1. **Fact**: it gives a fact the page does not give anywhere else. Search the whole book to show that.
2. **Setup**: a later line leans on it. Quote that later line, with its line number.
3. **Orientation**: without it the reader would be lost about who is speaking, who is in the room, where or when we
   are, how someone got there, or where the reader last saw someone or something. Name exactly what.
4. **Something confusing**: without it something would confuse (a term, a mechanism, the thought that turns a person
   before a decision). Name exactly what.
5. **Weight**: it explains how much a moment weighs, in a way the action alone does not. Name exactly what weight.

Also say if the cut would break the page: a pronoun with no one to point to, a paragraph that no longer joins, a
rhythm the author built (a refrain, a list that builds).

A case that names nothing ("it adds texture", "it helps the flow") is not a case. Say so plainly when you cannot make
one. Be honest: the author wants the truth, not a defense of every line.

## How to work

1. The candidates are in `/tmp/claude-0/-home-user/3cbcce9d-7f1e-544b-8126-1fecff5c4211/scratchpad/raw/candidates-for-keep.json`.
   Each has the line number, the words, the kind and the first reader's answers.
2. For each, read the page around it in the book file
   (`/tmp/claude-0/-home-user/3cbcce9d-7f1e-544b-8126-1fecff5c4211/scratchpad/OUT/book.txt`, at least twenty lines
   either side) and search the whole book for its key words (grep).
3. Quote exactly. Every quote you give as evidence must be copied character for character from the book file, with its
   line number. Quotes that are not in the book are thrown away, and so is the case that rests on them.

## What to return

Write a JSON file at `/tmp/claude-0/-home-user/3cbcce9d-7f1e-544b-8126-1fecff5c4211/scratchpad/raw/keep-cases.json`:
a list, one object per candidate, in the same order:

{"line": 3834,
 "cut": "the exact words of the candidate, as given",
 "keep_case": "the case, in plain words, naming the test it answers (fact, setup, orientation, confusing, weight) or 'none I can make'",
 "evidence": [{"line": 3901, "quote": "exact words from the book"}],
 "holds": "yes | no | close",
 "breaks": "what would break on the page if it were cut, or 'nothing'"}

"holds" is your honest view: "yes" only when the line answers one of the five with a named thing the page proves.

Then reply with one line: how many cases, how many you think hold, and the output path. Plain words. No em dashes or en
dashes.
