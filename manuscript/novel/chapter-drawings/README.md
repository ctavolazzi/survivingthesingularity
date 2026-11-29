# Chapter heading drawings (stashed)

CT, 2026-11-29: "Draw the full set and stash them for later." Nothing here is in a PDF or on a page yet.

- **42 drawings**: one for each of Chapters 0 to 39, Pondwater and the Epilogue. None for a Meanwhile (CT, same day).
  Two alternates are the sample page's drawings for Chapters 0 and 29.
- Each is one unbroken pen line, the kind CT approved on the sample page of thecoffeejesus.com ("YES I like this!!!").
  Claude chose every subject, from the chapter's title or a scene in it (the scene list is
  `../rising-falling-2026-11-29.csv`; the titles are the book's at edit 501). `drawings.mjs` says what each one is.
- `node manuscript/novel/chapter-drawings/drawings.mjs` writes `svg/<name>.svg` (ink in currentColor, 160 by 80) and
  `sheet.html`, all of them on one page. `sheet.png` is a picture of that page, made 2026-11-29.
- To draw one on scroll the way the sample page does, use `inkStroke()` from `drawings.mjs`: it returns the ink and
  the centre line the page animates (thecoffeejesus, `scripts/build_gallery.mjs`, `chapterArt`).

First pass, looked at by Claude only. The ones Claude thinks are weakest: Chapter 0 (the glasses), 15 (the twenty),
19 (the circuit board), 25 (the card), 30 (item seven), 39 (the clock).
