# Prompt for the next chat: continue the could-cut dataset

Paste everything below the line into a new chat.

---

This continues work on my novel "Surviving the Singularity". The last chat pressed V10 at edit 501 and made a dataset of things we COULD cut. Continue that process. Cut nothing: you are building a dataset of options, and I decide later.

**Where things are.** Repos `ctavolazzi/survivingthesingularity` and `ctavolazzi/_workbench`. Work and push only on the branch `claude/singularity-publication-build-kparqk` in both. Never push to main. Never open or watch a pull request. The Google Docs are not touched. Do not trash anything in Drive. Other chats push to this branch: if a push is rejected, fetch and merge (never force-push, never rebase), push again, and tell me.

**Read first, in this order.** Both `CLAUDE.md` files; `_workbench/STATE.md` and the newest entry in `sessions/LOG.md`; then in `manuscript/novel/`: `REFERENCE.md` (section 1, and "Versions and names": the tools were renamed on 29 Nov, so old notes say `edits-v6`, `make_v6.py` and `v6.txt`), `WRITING-INSTRUCTIONS.md` (all of it), `CT-RULINGS-2026-11-29.md`, `CUT-READ-PROMPT.md` (my rules for cutting), `REPEAT-PASS.md` (how the first pass was run) and `repeat-dataset-2026-11-29.csv` (its result).

**Build the book before anything else.** Read the base Doc fresh ("StS v5 draft (Nov 23)", id in `manuscript/tools/book/version.py`), run `python3 manuscript/tools/book/build_book.py BASE_READ.json OUT --no-docx`, and confirm every check row passes. `python3 manuscript/tools/book/version.py` says the version, the last edit and the next edit. Work from `OUT/book.txt`, never from memory or the sheets alone.

**What is done.**
- V10 is pressed at edit 501: "StS v10 large print CURRENT (29 Nov, edits 1 to 501, the Chapter 17 second Sunday).pdf" in Drive (`1TLotLAs6ve87xSPLzYxVwBgdlkayCHB0`), 874 pages. Page numbers in the datasets are that PDF's.
- Pass one, repeats (things said twice with nothing new), is done for the whole book: 26 candidates, 326 words, about 2.3 large print pages. I ruled "None" on cutting for now. Repetition is not where the book's length is.

**What I want in this chat: pass two, as a second dataset.** Claude's connective words that nothing later leans on: lines Claude wrote to join my beats, explain a moment the scene already shows, or summarize. Not my words: my dictated and typed lines are out of scope for this pass. Same method as pass one:
1. Write the pass's instructions first, as `manuscript/novel/CLAUDE-WORDS-PASS.md`, modeled on `REPEAT-PASS.md`, with a clear test for what stays (a line stays if it carries a fact, a setup, an orientation the reader needs, or explains something confusing or the intensity of a moment). Show me the test in a few lines before running it.
2. Find by code first. `EDITS.md` marks which words are Claude's in each entry; `whose_words.py` traces a phrase; `history.py` gives each paragraph's edit and commit. If you cannot tell whose a line is, it is not a candidate.
3. Readers (subagents) read every line of the book in stretches, with the test and never your conclusion. Check every quote against the built book by script. Then one more reader argues for keeping every candidate; check that reader's claims against the page too.
4. Check each candidate against the plants, who-knows-what and objects sheets, the 32 problem scenes (`problem-scenes-2026-11-29.csv`) and my rulings.
5. Build the dataset with `manuscript/tools/book/cut_dataset.py` (extend it if the pass needs a new column): one CSV in book order, each row with the V10 page, scene, the words, why they could go, the page after the cut, words saved, the edit and commit, the flags, and the case for keeping it. Save the readers' raw findings beside it, register the CSV in `sheets-bridge.json`, and make `sheets_bridge.py check OUT/book.txt` end ALL PASS.

**Rules that hold.**
- Cut nothing. No edit is logged unless I approve a cut in so many words; the next edit number comes from `version.py`.
- Never a scene. Never to hit a number. Chapters 0 to 10 are the published sample and Chapter 37 to the Epilogue get the lightest touch: flag rows there.
- My words stay my words. Never reword to shorten.
- Answer first, in a line or two, then stop. One short question at a time, said plainly with the line it is about. Never act on a question. No em dashes or en dashes. Plain words.
- When I rule, save it in my words the same turn in a `CT-RULINGS-` file and add what was learned to `WRITING-INSTRUCTIONS.md`.

**Also waiting, for a later pass. List, do not fix, unless I say.** The continuity slips the last chat's readers found: the first forty acres owned in Chapter 17 but leased in Chapters 20, 21 and 23; Curtis hating billionaires in Chapter 17 and defending a CEO in Chapter 26; Lou's Friday invitation on 16 March against the first dinner on 28 March; Rosa's wrist "better" in Chapter 29 and in a brace in Chapter 30; the lecture watched "more times than he could count" against about thirty. Plus the eight questions in the Drive Doc "StS: the Chapter 17 Sunday chat (29 Nov)" and Gaelen or Galen.

**At the close.** Update `TODO.md`, `EDIT-LOGGING-PROCEDURE.md` ("Where things stand") and `_workbench` `STATE.md` and `sessions/LOG.md` (top entry); commit and push both repos. A new PDF only on my go.

Start by telling me in one line that you are ready, the version and the next edit number. Then show me the test for pass two and wait.
