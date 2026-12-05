# Reconciling the character branches

CT, 5 Dec 2026: "I want the details of these characters to be stashed on their individual branches so that what can
eventually happen is we can reconcile the character branches with each other to find discrepancies, use the
spreadsheets to build out version control, and then compile the book based on all those operations."

- Each `character/<slug>` branch holds `manuscript/novel/characters/<slug>/`: `profile.md`, `lines.md`, `scenes.md`
  and `conflicts.md`, built from the book at edit 606.
- `conflicts-2026-12-05.csv` is the first reconciliation: every character file compared with every other and checked
  against the book. 296 rows, sorted by weight (3 story, 2 a careful reader would catch it, 1 housekeeping), then by
  what the row needs (CT's ruling, a fix to the notes only, a fix to the cast list). The columns "CT ruling" and
  "status" are empty for him.
- The order of work: the branches hold the facts; reconciling gives this list; CT rules on a row; the ruling becomes
  an edit in `EDITS.md`; the book builds from the edits. Nothing in this folder changes the book.
- The character files go stale when the book changes. They were made by readers going through the whole book, so
  they need a refresh after a batch of edits.
