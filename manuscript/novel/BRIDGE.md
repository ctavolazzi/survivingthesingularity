# sts-bridge: read this first

The bridge is the one place that says where the novel lives: which spreadsheets are the bones of the story, which Doc holds the words, where every other copy is, and how a chat changes the words without breaking them. Any chat, on any surface, starts here.

Recorded on 2026-12-16. This page is written by `node scripts/sts-bridge.mjs export md`. Do not edit it by hand:
change `src/lib/data/novel/instances.json` or `bridge-protocol.json` and export again.

## The bones: read these first

These spreadsheets decide what the story is. The Doc below holds the words on top of them. Where the
two disagree, the Doc is what changes. Never answer about the story from the Doc alone.

- **StS character conflicts to reconcile (5 Dec, the book at edit 606)** (a Google Sheet). Every place two records disagree about a character, with a column for the author's ruling. A row he has ruled on is settled: never raise it as open.
- **Surviving the Singularity: rising and falling action (edits 1 to 578)** (a Google Sheet). The storylines (where each opens, climbs, peaks, eases and ends), each person (wants, hides, clashes, arc), the scene scores and the gaps.
- **Surviving the Singularity: scene sheet (edits 1 to 578)** (a Google Sheet). Every scene in order: when, where, whose scene, what happens, what turns, the questions it opens and closes, and the numbers on the page.
- **Surviving the Singularity: story checks (edits 1 to 578)** (a Google Sheet). Who knows what and when, the calendar, conversations, desires, money, objects, plants and payoffs, senses.
- **Surviving the Singularity: problems worked out on the page (edits 1 to 578)** (a Google Sheet). Problems already found and how the page settled them. Check here before calling anything broken.

Who wins when records disagree, first to last:

1. The author's rulings, wherever he gave them: they beat everything below.
2. The bones: the spreadsheets listed here.
3. The character folders in manuscript/novel/characters/ and the character notes in Drive.
4. The words in the Doc.

## The words right now

**StS v12 manuscript, editable** (a Google Doc). The book right now, and the one Doc that is edited. Made on 1 December as the editable copy of v11 (edits 1 to 605) and renamed v12 by the author on 16 December. Versions 5 to 11 between v4 and this one are Docs and PDFs in Drive (titles beginning "StS v5" to "StS v11", most marked OLD) and are not listed in this map.

## Every copy of the book

| Holds | State | What | Where |
|---|---|---|---|
| 2026-11-19 | behind by 13 | The author's Doc as it stood on 19 November, with his planning notes above the novel. | FINAL StS Manuscript |
| 2026-11-19 | behind by 13 | The repository copy of that Doc. Its commit history is the version history up to 19 November. | manuscript/novel/FINAL-StS-Manuscript.md |
| final | behind by 12 | The novel alone, 20 November. The first Revised Manuscript was made from it. | Surviving the Singularity, Final Manuscript |
| v1 | behind by 11 | Contradictions fixed, the 19 picture placeholders filled, the appendix added. | Surviving the Singularity, Revised Manuscript |
| v2 | behind by 10 | The fact-checked text: 204 claims checked, 13 changed. | Surviving the Singularity, Revised Manuscript v2 |
| v2 | behind by 10 | What a reader with the private link sees. One Markdown file for each section, in the order novel.json gives, with the 19 pictures. | The private reader at /novel/<key>/ |
| v3 | behind by 9 | The book as it stood before version 4, which was made from it. It keeps its 19 pictures. Leave it as it is. | Surviving the Singularity, Revised Manuscript v3 |
| v3 | stale copy | Superseded. A copy of v3 made at 8:05 on 22 November with the 19 pictures and captions removed. It has none of the edits made to v3 after that. It was first titled Revised Manuscript v4. | OLD: v3 text-only copy from Nov 22 morning (not v4) |
| v4 | behind by 8 | The plan for version 4 and the place where sessions leave notes for the author. At the top: who is working on what, and "Waiting on you". Then the rulings ("Decided so far"), a profile for every character, the list of fixes, and four notes for every chapter. No prose. | v4 scaffold |
| v4 | behind by 8 | Version 4, kept as it was on 24 November. The book was the current copy here until v5 was made from it. Do not edit it. | StS Final Draft v4 Surviving the Singularity |
| v3 | stale copy | Topics and entries about the people, places and things in the book. Written from v3 as it stood on the morning of 22 November. Out of date since: it still says Second Crop (now Crop Dust), and its Items entry is the Fisher woodstove, which v3 has replaced with an amp. | The compendium at /novel/<key>/compendium |
| v12 | CURRENT | The book right now, and the one Doc that is edited. Made on 1 December as the editable copy of v11 (edits 1 to 605) and renamed v12 by the author on 16 December. Versions 5 to 11 between v4 and this one are Docs and PDFs in Drive (titles beginning "StS v5" to "StS v11", most marked OLD) and are not listed in this map. | StS v12 manuscript, editable |

Google Docs are named by title only, because this repository is public. Search Drive for the title.

## Notes about the book

- **Surviving the Singularity: Revision Plan.** The plan v3 was made from, 21 November.
- **Surviving the Singularity: The Harshest Critics.** What hostile readers would say about v2, 21 November.
- **Surviving the Singularity, v3 Change Log.** Every change from v2 to v3, with the words before and after.
- **Surviving the Singularity, Fact-Check Log (v2).** 204 claims and their sources.
- **Surviving the Singularity, Revised Manuscript: Change Log.** Every change from the Final Manuscript to the first revision.
- **Story Map 1 to 5.** Chapter by chapter, timeline, places, factions, characters. Written against the Final Manuscript on 21 November, so later versions can disagree with them.
- **00 Summary report, and dossiers 01 to 28.** One Drive dossier for each character, checked against the Final Manuscript.
- **Surviving the Singularity, Lived Layer (Nov 22, 2026).** A new layer for 21 dossiers. Its own note says none of it is in the book yet.
- **manuscript/novel/characters/.** A folder for each of 35 characters in the repository, built from the text of 19 November.
- **Surviving the Singularity, Characters (Drive folder).** The summary report, 28 character dossiers and the Lived Layer. Checked against the Final Manuscript of 20 November; the v4 scaffold's Characters section is newer.
- **Surviving the Singularity, Story Map (Drive folder).** Story Maps 1 to 5: contradictions, chapter by chapter, timeline and places, characters. Written 20 to 21 November.
- **Surviving the Singularity, Revision Notes (Drive folder).** The Revision Plan, the Harshest Critics, and the v3 Change Log, which ends with the November 22 passes.
- **Surviving the Singularity, Revised Manuscript v3 (compressed).pdf.** A PDF of v3 made early on 22 November, before that day's edits.
- **StS Preorders and Discount Codes (from Supabase, 2026-11-22).** A spreadsheet another session made on 22 November. It holds customer data, so it is listed by title only and was not opened.
- **StS v4 Chapter Arcs.** A story arc for each of the 46 sections, and the new chapter titles, written from version 4 by another session. Claude Code checked its 426 quotations against version 4: 6 are not word for word. The instructions it followed are in the Doc "Claude Code prompt: v4 chapter arcs and chapter titles" and on the branch novel/v4-arcs-titles-prompt.
- **OLD: V3 to V4 Readiness Audit (made without seeing the book; see the Editor's Letter).** Made by a tool that could not see the book. It contains nothing about the text. Replaced by the Editor's Letter.
- **StS v4: Editor's Letter and Readiness Audit (Nov 23).** The editorial read of version 4, 23 November: answers on arcs, sentences and voice, ten calls for the author, small continuity questions, notes for the Amazon file, and a punch list for all 46 sections. Its 124 quoted lines were checked against version 4.
- **StS workboard: who is doing what.** A Drive copy of manuscript/novel/WORKBOARD.md for chats that cannot read GitHub, made on 23 November at 6 PM. Whoever changes the workboard remakes this copy.

## How to change the words

1. Check the workboard before you start (manuscript/novel/WORKBOARD.md, or the block "Who is working on what" at the top of the v4 scaffold), and claim your task there. Two sessions started the same job on 22 November without knowing.
2. Read the bones before the words. Open the spreadsheets listed at the top of this page that bear on your task. If the author has ruled on something there, it is settled: do not put it to him again. A change to the story goes into the spreadsheet first, and the words follow.
3. Find the Doc that holds the words. Exactly one copy in the map is marked CURRENT. Edit that one and no other.
4. Read it fresh, right before the edit. The author and other chats type in it while you work, so a read from ten minutes ago is out of date.
5. Make the change as a suggestion, so the author can accept or reject it. Make a direct edit only when he has said so, in so many words, in this conversation.
6. Change words by exact match, never by position. Pick a short plain passage that appears exactly once in the whole Doc, and replace it.
7. Keep the match short. A suggestion deletes the matched words and types them again, which drops italics and links on them.
8. Read the Doc again. Confirm your suggestion is there and that nothing else moved.
9. Tell the author what you changed in a few plain lines, with the chapter.
10. If the change settles a fact (a name, a distance, who knows what), write it in that character's notes file and under "Decided so far" in the v4 scaffold.
11. If you make a new copy or a new version, add it to the map: instances.json in the repository, and the bridge page in Google Drive.

## House rules

- No em dashes or en dashes anywhere in the book or in notes about it.
- When the author dictates lines, use his words. Fix typos and change nothing else.
- The 19 pictures stay in the manuscript. Do not remove them.
- The book never says who Bidwell's watcher is. No edit may clear anyone of being that person.
- The author's personal journal material stays out of every file.
- Pushing to main on GitHub redeploys the live site. Do it only when he says.
- Reply to the author in a few short plain lines. Lead with what happened.

## If your chat can run code

```bash
node scripts/sts-bridge.mjs current             the version, the Doc that holds the words, and the spreadsheets that are the bones
node scripts/sts-bridge.mjs status              every copy, and which one is the book right now
node scripts/sts-bridge.mjs check               is the map sound
node scripts/sts-bridge.mjs where <name>        an entry, a chapter (chapter-9), or a copy (site-reader)
node scripts/sts-bridge.mjs edit READ.json --find "old words" --replace "new words"     checks the change and prints the request to send
node scripts/sts-bridge.mjs suggestions READ.json     the suggestions waiting in the Doc, by chapter
node scripts/sts-bridge.mjs verify READ.json --replace "new words"     after sending: is it there
```

`READ.json` is the saved result of the Docs connector's `read_doc` on the current manuscript. The
script never calls Google and never writes to the Doc. It checks your change and prints the request
for the connector's `update_doc`.

## If your chat cannot run code

1. Open the bridge page in Google Drive (search Drive for "sts-bridge"). It lists every copy with a link and marks the current one.
2. Open the spreadsheets listed under "The bones" and read the ones that bear on your task, before the Doc.
3. Read the Doc that holds the words with the Docs connector.
4. Count how many times your passage appears. If it is not exactly once, lengthen it until it is.
5. Send one replaceAllText request with writeControl.writeMode set to SUGGEST and matchCase true.
6. Read the Doc again and find your suggestion.

```json
{
  "documentId": "<the current manuscript's id>",
  "writeControl": {
    "writeMode": "SUGGEST"
  },
  "requests": [
    {
      "replaceAllText": {
        "containsText": {
          "text": "old words, appearing once",
          "matchCase": true
        },
        "replaceText": "new words"
      }
    }
  ]
}
```

