# The repeat pass: instructions (29 Nov 2026)

## What CT said

"I think we should start with the first thing only, looking for things said twice, but ONLY if it's things that are
repeated without adding any new value. For example, if something is said twice, but the second time it's with a shift
in a new perspective, or if it's intentionally repeated for punch and the weight of the impact of the repeated
phrasing, or other storytelling reasons, then repetition should stay for now. BUT if it's something that's just
repeated without adding any new value?? that's a candidate for a cut."

His goal for the session: "cutting things intelligently and strategically, so that there's just generally a tighter
story that's more pleasant to read", with the characters "still full-bodied" and the book keeping its character.

## Scope

- This pass looks for one thing: something said twice where the second telling adds nothing.
- It does not look for filler, drag, weak lines, Claude's connective words or his own lines that nothing leans on.
  Those are later passes. If one turns up, leave it off the list.
- Nothing is cut in this pass. It makes a list of candidates. He rules on each.

## The test, in order. A repeat is a candidate only if it fails every question

1. Does the second telling give a new fact? (who, when, how much, what happened next)
2. Is it a new perspective? (another person says it, or the same person says it after something has changed him)
3. Is it repeated for punch or weight? (a refrain, a list that builds, an echo meant to land: "really important to
   me" four times; the Chapter 14 "He'd been" run; "He went to bed crying, and he woke up crying")
4. Is it a callback or a payoff? (the plants sheet shows the first telling as a setup and the second as its answer)
5. Is it the person? (a habit of speech or a gesture that is theirs: Ruby shrugs, Curtis and capitalism, Lou's
   "my man")
6. Does the reader need the reminder? (the thing was last seen many chapters ago and a later scene depends on it;
   CT: "good continuity tracing for the readers")
7. Does it explain something confusing or the intensity of a moment? (CT keeps those)

A yes to any one means it stays, and it does not go on the list. If I cannot tell, it stays.

## What counts as a repeat

- The same fact told twice in narration (the farm shown on the walk, then listed again at the truck).
- A person introduced twice.
- The same instruction, warning or lesson given twice by the same person in the same way.
- One beat written two or three ways in a row ("a scene from a movie", "What is even happening", "I must be dreaming").
- Summary of something a scene on the page also shows.
- The same lesson across chapters, told the same way with nothing changed ("never the same lesson twice").

## How to work

1. Work from the built text at the newest edit (`build_book.py`, every check row passing). Never from memory or the sheets
   alone.
2. Find by code first: repeated phrases and sentences (`habits.py repeats`, `find_in_book.py`), people named and
   described more than once, the lessons already known to recur (never take a handout, the Sunday call, helper's
   heart, keep it secret, Lou's, Marta's, Priya's). Code finds; it does not judge.
3. Use the history (CT, 29 Nov: "let's use commits to help decide what to cut as we review the text like this
   systematically"). Run `python3 manuscript/tools/book/history.py OUT/book.txt --ch N [--to M]`. It says, for each
   paragraph, the newest logged edit in it and the commit that logged it, and it pairs paragraphs that share their
   rare words, marking LATER where the second telling came in with a later edit. What the history tells me:
   - A telling added by a later edit next to one the page already had (a moved line, a new scene) is the likeliest
     repeat: nothing took the first one out. Edit 495's second Sunday is the example (the farm told on the walk, then
     again in the view).
   - A line reworked by many edits is one CT has worked on. That is a reason to read it with care, not to cut it.
   - The commit message and the `EDITS.md` entry say why the line went in (a fix for a gap, a setup for a later
     scene, his dictation). If it went in to set something up, check the payoff before calling it a repeat.
   - The date matters for the sheets: a line newer than the sheet's edit may not be in the sheet yet.
4. Read both tellings in place, with the page around each. Run the test.
5. When one of the two must go, name which one and why. Keep the telling that is his words, that sits in a scene
   (over summary), and that later pages lean on. Check the plants, who-knows-what and objects sheets, the 32 problem
   scenes and his rulings before calling anything safe.
6. Mark whose words each telling is (`whose_words.py`, then read the entry in `EDITS.md`). His words can be on the
   list, marked his, never reworded to shorten.
7. Readers (subagents) for judgment only: give them the two passages and his test, never my conclusion. Have one
   argue for keeping each candidate. Check every quote against the built book.
8. Order: Chapter 17 first, then 18 to 26, then the rest of the book. Chapters 0 to 10 (the sample) and 37 to the
   Epilogue get flagged, not skipped.

## What to bring him

One list in book order. For each candidate, said plainly so he never has to look up a number:

- where the first telling is and where the second is (chapter, and the words that start each);
- both tellings quoted side by side;
- which one I would cut and the one reason;
- whose words each is, and the edit and commit that put each telling there;
- how many words it saves;
- how the page reads after, with the sentence before and the sentence after joined.

Then the total in words. Then stop. Answer first, short. One question at a time.

## Rules that hold

- Cut nothing until he says which. When he approves one, log it as its own edit by the procedure.
- Never a scene. Never to hit a number.
- No em dashes or en dashes. Plain words.
- When he rules, save it in his words the same turn and add what was learned to `WRITING-INSTRUCTIONS.md`.
