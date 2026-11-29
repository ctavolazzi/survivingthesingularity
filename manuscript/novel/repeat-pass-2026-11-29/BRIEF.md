# Brief: find what is said twice with nothing new (one stretch of a novel)

You are reading one stretch of the novel "Surviving the Singularity" (built text at edit 501) for the author, CT. You
find candidates. You cut nothing and change no file except your own output file.

## The author's rule, in his words

"looking for things said twice, but ONLY if it's things that are repeated without adding any new value. For example,
if something is said twice, but the second time it's with a shift in a new perspective, or if it's intentionally
repeated for punch and the weight of the impact of the repeated phrasing, or other storytelling reasons, then
repetition should stay for now. BUT if it's something that's just repeated without adding any new value?? that's a
candidate for a cut."

## The test. A repeat is a candidate ONLY if every answer is no

1. Does the second telling give a new fact (who, when, how much, what happened next)?
2. Is it a new perspective (another person says it, or the same person after something changed them, or told to a new
   listener who needs it)?
3. Is it repeated for punch or weight (a refrain, a list that builds, an echo meant to land)?
4. Is it a callback or a payoff (the first telling sets up, the second answers)?
5. Is it the person (a habit of speech or gesture that is theirs)?
6. Does the reader need the reminder (last seen many chapters back, and something here depends on it)?
7. Does it explain something confusing, or the intensity of a moment?
If you cannot tell, it is NOT a candidate.

## What counts as a repeat

- The same fact told twice in narration. A person introduced twice. The same instruction, warning or lesson given twice
  by the same person the same way. One beat written two or three ways in a row. Narration that summarizes what a scene
  on the page also shows. A lesson told again in a later chapter with nothing changed.
- The first telling may be anywhere in the book, before or after your stretch. Search the whole book file with grep.
- Never a whole scene. A candidate is a phrase, a sentence or a few sentences.

## Calibration (already judged, Chapters 17 to 26; do not list these)

Candidates:
- Ch 17: in the view of the whole farm, ", and the long warehouse with its whole bunch of AC units. Curtis had clearly
  spent a lot of effort on climate control" (he walked through that warehouse forty lines earlier).
- Ch 17: "It felt like a scene from a movie, but at this point Elijah had experienced enough of those that this really
  didn't faze him." (the next two lines, "What is even happening" and "I must be dreaming", make the same beat, and
  better).
- Ch 18: the opening recap of facts Chapter 17 had just shown (Denny's forty trucks, Curtis's twenty-one years of quotes,
  Marta's Luddites, Priya's two hundred votes).
- Ch 21: "Nobody had to ask where that line came from." (Denny said no six lines earlier).
Kept, because a reason above applies:
- The Sunday phone calls to his mother, which repeat "The aide held the phone by his mother's ear. He could hear the
  radio." chapter after chapter: a refrain, and each call carries one new thing.
- "For a week and a half he had kept his head down over a broom and a pump." It repeats a phrase, but it gives the
  reason for the next sentence.
- A list in a character's mouth that recaps scenes, when the author asked for that list.
- Elijah telling Grace something the reader already knows: a new listener.

## How to work

1. Read every line of your stretch in the book file, in order. Not the pairs file alone.
2. The pairs file is a hint from code: paragraphs that share rare words, with the edit that put each there. Read both
   paragraphs of a pair before judging. Most pairs are not repeats.
3. For each candidate, search the whole book for every other telling, and read the page around each.
4. Whose words: run `python3 /home/user/sts-live/manuscript/tools/book/whose_words.py BASE_READ.json "a phrase from it"`
   from `/home/user/sts-live`, then read the entry it names in `/home/user/sts-live/manuscript/novel/EDITS.md` (an
   entry says which words are CT's and which are Claude's). Also check `/home/user/sts-live/manuscript/novel/FINAL-StS-Manuscript.md`
   (CT's own manuscript of 19 Nov): text found there is his. Answer "CT", "Claude", "mixed (say which part)" or
   "cannot tell". Never guess "CT".
5. Quote exactly. Every quote you return must be copied character for character from the book file (straight quotes,
   no em dashes). A quote that is not in the book is thrown away.

## What to return

Write a JSON file at the output path you are given: a list of objects, one per candidate, in book order:

{"chapter": "Chapter 7: You're Early",
 "line": 512,                                  # the book file's line number of the words to cut
 "cut": "exact words to cut",                  # verbatim; the smallest span that removes the repeat
 "first_line": 498,
 "first": "exact words of the other telling",  # verbatim, the telling that stays
 "kind": "fact twice | introduced twice | lesson twice | one beat several ways | summary of a scene | lesson again later",
 "why": "one plain sentence: what the second telling adds (nothing) and which test answers you checked",
 "after": "the sentence before and the sentence after, joined, as the page would read with the cut (verbatim except the cut)",
 "fix": "anything that must change so the page still reads (a pronoun, a name), or empty",
 "whose": "CT | Claude | mixed: ... | cannot tell",
 "whose_evidence": "edit number and what its EDITS.md entry says, or 'in FINAL-StS-Manuscript.md'",
 "strength": "clear | weak"}

Then reply with one line: how many candidates, and the output path. Use plain words. No em dashes or en dashes.
