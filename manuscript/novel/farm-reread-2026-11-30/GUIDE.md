# The farm re-read: checklist and guidelines

Written 30 Nov 2026 at CT's request: "Make a checklist and a set of guidelines for the smaller agent to do this work
step by step." It replaces `FARM-READ-PROMPT.md` as the way this work is done. It is written for a model that needs
each step spelled out. Do the steps in order. Do not skip a step because it looks obvious.

Who does the reads (CT, 30 Nov): "I want the other model to do the reads." The model that wrote this guide read
Chapter 16 only. Chapter 17 was read by the second model (Sonnet 5.5, 30 Nov). Chapters 18 to 22 were read by the second model the same day. Chapters 23 to 26 and Pondwater were read the same day. Chapters 27 to 31 were read the same day. Chapters 32 to 38 were read the same day, so the farm section (16 to 38) has now been read once. Nothing has been shown to CT but Chapters 16 and 17 in the chat; the rest are in this folder for him to ask for a chapter at a time.

## 1. The job, in CT's words

- "From the farm on (Chapters 16 to 38), what Claude generated reads as 'just a series of events.'"
- "Read the farm chapters yourself, against HOW-CT-WRITES.md, not against a checklist."
- "Bring me what's flat one chapter at a time."
- "Change nothing until I say."
- "Answer short. A few lines per moment: where it is, what the page does now, what's missing, and what the book
  already has that the moment could use."

So the job is: read one chapter, find the moments that are flat by his standard, and tell him about each in a few
lines. You do not fix them. You do not write replacement lines. You do not rank scenes with a script.

His standard is not a rule list. It is whether the people come alive: whether they want things, read each other,
joke, and carry what is not said.

## 2. Before the first chapter (once in each chat)

- [ ] Read both `CLAUDE.md` files, `_workbench/STATE.md` (top item under Next moves) and the newest entry in
      `_workbench/sessions/LOG.md`.
- [ ] Read all of `manuscript/novel/HOW-CT-WRITES.md`. This is the standard.
- [ ] Read `manuscript/novel/WRITING-INSTRUCTIONS.md`, section 15m (what his Chapter 38 does) and section 12 (each
      person's voice).
- [ ] Read `manuscript/novel/farm-read-2026-11-30/CH38-COMPARE.md`: the page Claude wrote and the page he wrote.
- [ ] Build the book (`REFERENCE.md`, section 1, step 5): read the base Doc with the Docs connector, copy the saved
      file to `BASE_READ.json` outside the repo, run
      `python3 manuscript/tools/book/build_book.py BASE_READ.json OUT`. Every check row must pass. Read
      `OUT/build.json` for the version and the edit. Keep `BASE_READ.json` and `OUT/` out of the repo (do not commit
      them).
- [ ] Make the whose-words map once:
      `python3 manuscript/tools/book/whose_map.py OUT/book.txt BASE_READ.json --out OUT/whose.json`
- [ ] Read this file's section 8 (mistakes already made) and the finished chapter files in this folder, so you know
      what a finished chapter looks like.
- [ ] Tell CT in one line that you are ready, with the version and the next edit number.

## 3. One chapter, step by step

Do one chapter at a time. Finish all the steps for it before you open the next one.

- [ ] **Find the chapter's lines.** `grep -n "^Chapter NN:" OUT/book.txt` (the second hit is the chapter; the first is
      the contents page). The chapter ends one line before the next heading. A "Meanwhile" or "Pondwater" between
      chapters is its own stretch.
- [ ] **Print the reading copy.**
      `python3 manuscript/novel/farm-reread-2026-11-30/read_copy.py OUT/book.txt OUT/whose.json FIRST LAST`
      It prints every line with a tag in front of each run of sentences (section 6 says what the tags mean).
- [ ] **Read the whole chapter, start to end, before judging anything.** Read it as a reader. Do not search it. Do
      not count anything. A long chapter (17, 26, 27) will not fit in one read: read it in parts of about 130
      lines, in order, and judge nothing until you have read the last part.
- [ ] **Go scene by scene.** A scene ends at `* * *` or when the place or the day changes. For each scene, before
      you judge it, write down for yourself (not for CT): who is in the room, where each one is standing or sitting,
      what each one has in their hands, and what each one wants from someone else right now. If you cannot fill that
      in from the page, that is already a finding.
- [ ] **Ask his seven questions of the scene** (section 4). Mark every place where the answer is no.
- [ ] **For each place you marked, go back to the page and read ten lines before and ten lines after.** Your first
      reading is usually the generic one. Ask: what would a person standing in that room catch, in what order? What
      does the page give instead?
- [ ] **Run it past section 5.** If the only thing saving the line is one of those defenses, it stays on your list.
- [ ] **Check what later pages lean on.** `grep -n` the book for the moment's key words and names. If a later chapter
      quotes or pays off the line, say so in the write-up ("must stay: ..."). Do not drop the finding. A line can be
      needed and still be flat in how it is done.
- [ ] **Find what the book already has.** For each moment, search the book for the thing it could reach back to: an
      earlier scene with the same people, a promise, an object, a line. Quote it with its chapter. Only quote what
      you have found with `grep` and read in place. Never write a reach-back from memory.
- [ ] **Say whose words it is, truthfully** (section 6). Read the edit's entry in `EDITS.md` for every edit number
      the reading copy shows on the moment.
- [ ] **Check every quote.** Each phrase you quote must be found by `grep -n "phrase" OUT/book.txt`. If it is not
      there word for word, fix the quote.
- [ ] **Write the chapter file** `chNN.md` in this folder, in the form of section 7. Three to six moments is normal
      for a chapter. If you have more than eight, you are listing nits: keep the ones where a reader loses
      something. If you have none, read the chapter again; the last read found "nothing" in eight chapters and CT
      said that does not mean they work.
- [ ] **List what works**, in one short list at the end of the file, so the good lines are not "fixed" later.
- [ ] **Tick the chapter in the table in section 9** and commit the chapter file (`git add` the one file, a plain
      message, push to `claude/singularity-publication-build-kparqk`; never `main`; no pull request).
- [ ] **Give CT the chapter in the chat**, short, in the form of section 7. Then stop and wait. Do not go on to
      rewriting.

## 4. His seven questions, and what a no looks like

These are from `HOW-CT-WRITES.md`. Each has one example of a no from the farm chapters and one example of a yes.

1. **Does each person in the room want something from someone, right now?**
   No: half a dozen people argue about artists while the man from the AI video stands there with a broom, and the
   page gives none of them a look at him (Ch 16). Yes: "What? You want something?" / "No, I'm good." / "Great. Close
   the door on your way out, would you?" (Ch 17, his).
2. **Do they read each other, and misread each other?**
   Yes: "Well, I should probably get going." / "Yeah. You probably should." He thinks she shot him down; she thinks
   it went well (Ch 26, his). No: a scene where each person says a position in turn and nobody is wrong about
   anybody.
3. **Is what they mean left unsaid, while the plain feeling is said plainly?**
   No: "He didn't want to be the one to ask what happened after. For five months, after had been a side street and
   the front seat of a truck." (Ch 16; the narrator writes the meaning down). Yes: "It was too much." "Elijah kind of
   got it."
4. **Does anyone talk like a person: loose, funny, wrong?**
   No: "You ordered a spreadsheet." / "I invited a person." / "Did the table invite a person?" (lines built to be
   quoted). Yes: "Yeah, well, when Skynet wakes up, I hope it comes with catgirls!" "Why are men?"
5. **Is anything set up before it lands?**
   Yes: Grace says "Heavenly Father" and then the phones go (Ch 38, his). No: the event is reported in the sentence
   where it happens, with nothing before it to lose.
6. **Is the key moment played, with bodies and real things, or summarized?**
   No: "And Elijah went off." followed by "So he told her what was coming, fast: the models, the list, the end of the
   deal." (the first thing he does on the farm, told in a line). Yes: the hitch fight, "Thank you," said to the
   trailer.
7. **Would a real person do this?**
   No: every phone at a table of forty face down and silent (he changed it to "More than half"). Check prices, how a
   county works, what a person would say to a stranger.

Also look for these, which he named on 30 Nov:
- A narrator who already knows how it comes out ("It was a video, the same one on every phone.").
- "Everyone", "nobody", "somebody", "a few of them" standing where particular people would be.
- A line that connects to nothing ("Lou had cooked.").
- The page staying after the peak.
- A heavy moment gone solemn with no one underreacting.

## 5. Defenses that do not count

The last read dropped 46 of 76 moments with these arguments. CT: "Don't defend the page with my own rules." If one
of these is your only reason to drop a moment, keep the moment.

- "It is honest counting." ("A few of them lifted a hand" was kept this way. He named it as the wrong call.)
- "It is a plain transition and is meant to be plain."
- "A reader can work it out." (Then say what the page gives the reader to work it out with.)
- "It leaves the implication to the reader." (Only true if the thing is set up. A gap with nothing in it is not
  subtext.)
- "It is dramatic irony." (Check that the page plays the irony in a room, not in a summary.)
- "CT read this page and did not change it." He read pages to fix one thing at a time. Say that he saw it and what
  he changed. It does not make the rest alive.
- "It is in the 19 Nov Doc, so it is his." (See section 6.)
- "A later chapter needs it." Then the fact must stay. The way it is done can still be flat.
- "His rule says don't name feelings." His rule is the opposite: name the plain feeling, hide the meaning.

A real reason to drop a moment: you went back to the page and a person in that room would catch it just as the
page gives it, and the people in it are alive.

## 6. Whose words: how to say it truthfully

The reading copy tags sentences from the record:

| Tag | What it means | What you may say to CT |
|---|---|---|
| `[his]`, `[his eN]` | In his dictation, or quoted as his in the entry for edit N | "yours (edit N)", after reading the entry |
| `[C]`, `[C eN]` | The entry says Claude wrote it | "Claude's (edit N)" |
| `[? eN]` | Edit N put it there and the entry does not say whose | Read the entry in `EDITS.md`. Usually the entry lists what is his; the rest is Claude's. Say what the entry says |
| `[19N]` | Already in the Doc of 19 Nov. The record does not say who wrote it | "in the book since before 19 Nov; the record does not say who wrote it" |
| `[nov20s]` | Came in between 20 and 24 Nov; no entry quotes it | "from the 20 to 24 Nov work, most likely Claude's; the record cannot tell" |

Rules:
- **Never call a `[19N]` line his.** `whose_map.py` counts the 19 Nov Doc as his by a rule from an older pass. CT
  says the farm chapters are mostly what Claude generated. On 30 Nov a `[19N]` speech was called "yours" and that
  was wrong.
- **A small edit of his does not make the whole line his.** Edit 388 added "Mr." to "That's not a limitation, Mr.
  Spreadsheet. That's the load-bearing wall." His word there is "Mr."
- **A tag is a pointer, not a verdict.** In Chapter 17, `[his e401]` sits on Marta's "He swept my floor till dark
  and never once asked what came next." The entry for edit 401 says "Lou's line is CT's, word for word. Marta's two
  lines are Claude's". Read the entry every time.
- **To read an entry:** `grep -n "^NNN\. " manuscript/novel/EDITS.md`, then read from that line to the next entry.
  Entries say "His:", "CT's words", "Mine:", "Claude's:".
- **His lines stay.** If a moment is flat and part of it is his, say which part is his and keep your finding to the
  part that is not. If the flat part is his own dictation, you may still tell him what you see, as a question, once.
  His off-standard phrasing is the point; never offer a tidier wording for it.
- **What he designed counts too.** Read his dictation in the entry for the whole scene. If he said where a scene
  ends or what the next chapter opens on, that is the design. Do not propose something that fights it.

## 7. How to write up a chapter

One file per chapter, `chNN.md`. Plain words. No em dashes. No replacement lines. Each moment in this form:

```
**N. Short name of the moment (L first to last)**
- **Now:** what the page does, with one or two short quotes.
- **Missing:** what a person in the room would catch that the page does not give. One or two sentences.
- **What the book has:** the earlier line, promise, object or person the moment could use, quoted, with its chapter.
- **Must stay:** only if a later page leans on a fact or a line here. Say which page.
- **Whose:** by the record, in the words of section 6.
```

Then, at the end: `**What works:**` and a short list.

Keep each bullet to one or two sentences. If you need a paragraph, you have not found the moment yet.

In the chat, give CT the same thing: a one-line count first ("Chapter 17 has four flat moments."), then the
moments, then what works, then one line that nothing is changed. Nothing else.

## 8. Mistakes already made in this work

From the first read (120 agents, 30 Nov) and from Chapter 16 in the re-read. Do not repeat them.

1. **Judging by rules.** The first read measured pages against Claude's rule list and a skeptic argued most
   findings away. Use sections 4 and 5.
2. **Handing the reading to helpers with a checklist.** Read the chapter yourself, whole.
3. **Calling `[19N]` text his.** Done on 30 Nov for three moments in Chapter 16. Corrected the same day.
4. **Taking a correction too far.** A line was called built-to-be-quoted, then "taken back" because an evidence file
   listed it as his. His part was one word. Check the entry before you take anything back.
5. **Guessing what a line is about.** "About the pay." was described as a man asking whether he will eat. Her email
   in Chapter 15 says "How do we work together? I want to pay you." Search before you say what a moment reaches
   back to.
6. **Proposing a design that fights his.** The end of Chapter 16 was first written up as "the room should look at
   him." His dictation ends the chapter on Lou's welcome and opens the next on three days of nobody asking. The flat
   part was only the three Claude sentences after the welcome.
7. **A script as an answer.** `flat_scan.py` counts sentence kinds. It is not this job. `read_copy.py` only prints
   the chapter with tags; it judges nothing.
8. **Reading part of something and reporting on all of it.** Say what you read and what you did not.

## 9. When CT answers

- **He gives lines.** They go in word for word (`EDIT-LOGGING-PROCEDURE.md`): an `ops.py` row with the next edit
  number, a `checks.py` row, the entry in `EDITS.md` with his words quoted, rebuild, every check passing.
- **"My version" means his words and nothing of yours on top.**
- **His yes is a go.** In the same turn: put it in, log it, rebuild both PDFs
  (`publication/novel/build/build.py`), upload both to Drive "StS Publication Files" as CURRENT with the title from
  `version.py pdf-title`, rename the old ones "OLD:", update `TODO.md` (next edit), `_workbench/STATE.md` and
  `sessions/LOG.md`, commit and push. Then tell him in two lines that it is in and where.
- **He corrects you.** Add what was learned to `WRITING-INSTRUCTIONS.md` and to section 8 here, the same turn.
- **He asks a question.** Answer it. Do not act on it.

## 10. Where the re-read stands

| Stretch | File | Read | Shown to CT |
|---|---|---|---|
| Chapter 16: The Red Bin | `ch16.md` | yes | yes (30 Nov) |
| Chapter 17: Twice Certified | `ch17.md` | yes | |
| Chapter 18: Gary and Sal | `ch18.md` | yes | |
| Chapter 19: Eleven, One, Zero | `ch19.md` | yes | |
| Chapter 20: The Bottom of the Column | `ch20.md` | yes | |
| Chapter 21: Forty-One Views | `ch21.md` | yes | |
| Chapter 22: Two Slashes | `ch22.md` | yes | |
| Chapter 23: Owner or Occupant, and the Meanwhile after it | `ch23.md` | yes | |
| Chapter 24: A Chair a Foot Closer | `ch24.md` | yes | |
| Chapter 25: Long Enough to Laminate | `ch25.md` | yes | |
| Chapter 26: The Indignant Worm | `ch26.md` | yes | |
| Pondwater | `pondwater.md` | yes | |
| Chapter 27: Blueprints of a Wall | `ch27.md` | yes | |
| Chapter 28: Hello, Ridge | `ch28.md` | yes | |
| Chapter 29: Ink and Pencil | `ch29.md` | yes | |
| Chapter 30: Item Seven | `ch30.md` | yes | |
| Chapter 31: Six Eggs on the Floor | `ch31.md` | yes | |
| The Meanwhile that opens Act Four, and Chapter 32: The Rubber Band | `ch32.md` | yes | |
| Chapter 33: A Poem About Tide Pools | `ch33.md` | yes | |
| Chapter 34: A Guy With Arms | `ch34.md` | yes | |
| Chapter 35: Two Walnuts in One Fist | `ch35.md` | yes | |
| Chapter 36: This Is the Gate | `ch36.md` | yes | |
| Chapter 37: New Tape on an Old Gate, and the Meanwhile after it | `ch37.md` | yes | |
| Chapter 38: A Truck Over a Cattle Guard (after his dinner) | `ch38.md` | yes | |
