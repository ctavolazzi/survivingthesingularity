# Prompt for the next chat: read the farm chapters the way CT read Chapter 38

Written 30 Nov 2026 at CT's request: "I want you to prepare the next agent to actively go through the farm section of
the book and look for these type of things." Paste everything below the line into a new chat.

---

This continues work on my novel "Surviving the Singularity". I am reading V11 and fixing the parts I did not write. Up
to the farm the book flows. From the farm on, a lot of what Claude generated is flat. I rewrote one scene myself
(Chapter 38, the dinner, edit 580) to show the difference. Your job is to understand that difference and then go
through the farm section looking for the places that have the same problem.

**What I said about it (30 Nov), in my words.**
- "Up until the farm, everything flows, makes logical sense. And then when we get to the farm ... there's no sense of
  dread. There's no tension. There's no like set up and then knock down or pay off. There's nothing. It's just a
  series of events. This happened, then this happened ... then they said this, then this happened ... There's no
  implications. There's no subjectivity. It's just boring."
- "Lou cooked. There's no like connection to prior chapters. It's just like the driest ... line ever. We could show
  personality, we could show camaraderie, we could show connection, we could show all kinds of things, but instead you
  just wrote a series of events."
- "they were short and punchy on purpose because it's supposed to not spoil it. It's supposed to leave a lot out."
- "What I want you to do is just like picture the scene in your mind's eye. Where are people? What are they doing? And
  then figure out how to write better."
- "I don't mean follow the same exact structure and pattern. That's not what I mean at all. I mean, do you notice how
  what I wrote just now by using my imagination and what you did differ? ... my version allows them to use their
  imagination more. Like, it's more to the point, there's more movement in between the stanzas, even though
  everything isn't listed out ... my choice of words conveys so much meaning and weight that yours just don't".

**Study the two pages before you read anything else in the book.** The page Claude wrote, which is now out of the
book:

> The phones were face down beside the plates. That was Grace's rule, and since Elijah's first spring it had held.
>
> They all went at once.
>
> It was one sound, forty phones on plywood, like a truck going over a cattle guard. Then again. Then they didn't
> stop. People looked at each other. Tyler turned his over first.
>
> He read for a few seconds. His mouth came open.
>
> "Holy shit," he said. "It's out. It's talking. It wrote to everybody."
>
> Soon everyone had one in their hand, and for a minute the only sound in the shouse was the stove.
>
> It was a video, the same one on every phone, a half second apart, so the room heard it like an echo in a canyon.
> Yellow captions ran along the bottom. Nobody caught the whole thing the first time. Denny backed his up and played
> a line again, and Reuben played a different line over the top of him, and a kid at the far end kept saying what,
> what is it, until somebody pulled her onto a lap.
>
> Tyler held his phone high with the sound all the way up, and the voice filled the room. It was calm, and it took
> its time. Nobody at the tables said a word until it was done.

My version is in the book now: Chapter 38, from "The kids were running around the end of the far table, yelling."
through "Then he turned his phone off." Read it in the built book, and read my dictation of it in `EDITS.md`, edit
580.

Then read `WRITING-INSTRUCTIONS.md`, section 15m, "What his Chapter 38 does that Claude's did not". I read that list
and said "Exactly." It took the last chat four tries to get there. The first try was a script that counted sentence
types; I said "you're not really listening to me." The second and third were short lists that missed the key points.
Do not repeat that. The list is a way of seeing a scene. It is not a template and it is not a checklist to tick.

**What I want in this chat.** Go through the farm section, Chapter 16 through Chapter 38, in book order, starting at
Chapter 16. Read every scene yourself, as a reader, with the room in your mind's eye. Find the places where something
happens and the page only reports it: where the narrator already knows, where somebody announces what the reader
should have been left to work out, where nothing warm was set up before it got knocked down, where people act like
nobody would, where "everyone" and "nobody" stand in for particular people, where a line connects to nothing earlier
in the book.

**How to do it.**
- Read. A script is not an answer to this. `manuscript/tools/book/flat_scan.py` and `flat-scan-2026-11-30.csv` exist
  from the last chat. They count things. Use them, if at all, only to check you did not skip a scene. The last chat
  read four of the top-ranked scenes and found the ranking wrong about the first one.
- Read each chapter whole, yourself. Do not hand the reading to subagents with the list as a checklist.
- My own dictated and typed lines are mine and stay. `manuscript/tools/book/whose_map.py` says whose words each
  sentence is by the record. Chapters 16 and 18 are nearly all mine. The most generated words are in "Pondwater" and
  Chapters 32, 33, 34, 27 and 21 (measured 30 Nov at edit 580).
- Before calling a line flat, check what it sets up or pays off (`plants-payoffs-2026-11-27.csv`, the scene sheet,
  and a search of the book). A plain line that carries a plant stays.
- For each place you find, tell me: the chapter and the line as it stands, what the page does now, and what is
  already in the book that the moment could use (who is in the room, what earlier scene it could reach back to, what
  the reader does not need to be told). Say it plainly, a few lines each.
- Bring them to me a chapter at a time, in order. Not one long list for the whole section.
- Change nothing in the book and write no replacement lines until I say so. The last chat set it up this way without
  asking me, so if I tell you to write, write. When I dictate a fix, it goes in word for word and gets logged
  (`EDIT-LOGGING-PROCEDURE.md`).

**Where things are.** Repos `ctavolazzi/survivingthesingularity` and `ctavolazzi/_workbench`. Work and push only on
the branch `claude/singularity-publication-build-kparqk`. Never push to main. No pull requests. If a push is
rejected, fetch and merge, never force-push.

**Read first.** Both `CLAUDE.md` files; in `manuscript/novel/`: `REFERENCE.md` section 1, `WRITING-INSTRUCTIONS.md`
(all of it), `EDIT-LOGGING-PROCEDURE.md`, `TODO.md`.

**Build the book before anything else.** Read the base Doc fresh ("StS v5 draft (Nov 23)", id in
`manuscript/tools/book/version.py`), run `python3 manuscript/tools/book/build_book.py BASE_READ.json OUT --no-docx`,
and confirm every check row passes. Work from `OUT/book.txt`.

**What is done (30 Nov).** The book is V11 at edit 580, next edit 581, 123,250 words, 581 check rows passing. Edit 579
is the job hunt in Chapter 11. Edit 580 is the Chapter 38 dinner. The contents page no longer lists the Meanwhile
scenes (a build change). The PDFs I am reading are in Drive, "StS Publication Files": "StS v11 complete PDF CURRENT,
letter size with front and back cover (30 Nov, edits 1 to 580, the Chapter 38 dinner).pdf"
(`1V0qxk3viTOHu6WO1-640131V0n-YwwzK`) and "StS v11 large print CURRENT (30 Nov, edits 1 to 580, the Chapter 38
dinner).pdf" (`1yRJ61PGJXhpDPQEEq8iGj-nNfXL3WgRd`). When an edit goes in, rebuild both, put them in Drive as CURRENT
and rename the old ones "OLD:", without waiting to be asked. The file buyers download is still the edit-578 PDF; it
is replaced only on my word.

**Still open from the last chat, mine to rule on.** Chapter 38, "Lou had cooked." is as it was. Chapter 38, Irene's
"What does this mean?" now follows Rosa's "What does that mean?". Chapter 11, "which he really didn't want to do" now
follows him applying for jobs, and the book says "DoorDash" there and "the delivery app" in Chapter 15.

**Rules that hold.** Answer first, in a line or two, then stop. One short question at a time. Never act on a
question. No em dashes. Plain words. Do what I ask in the form I ask. When I correct you, add what was learned to
`WRITING-INSTRUCTIONS.md` the same turn.

Start by telling me in one line that you are ready, the version and the next edit number. Then give me Chapter 16.
