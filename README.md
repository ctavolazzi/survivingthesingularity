# Surviving the Singularity

> A field manual for staying agentic as AI rewrites work, money, medicine, and meaning.

**Live site:** [survivingthesingularity.com](https://survivingthesingularity.com)
**Local source edition:** v0.11.0, clarifying the title's promise and adding ownership, participation, and solarpunk sections. Existing scenes and artwork remain. See [edition notes](docs/v0.11.0/EDITION-NOTES.md) and [production instructions](publication/README.md).

Open the [reading PDF](book-build/Surviving-the-Singularity-v0.11.0.pdf), [EPUB](book-build/Surviving-the-Singularity-v0.11.0.epub), or [grayscale print interior](book-build/Surviving-the-Singularity-v0.11.0-print-interior.pdf). Previous source and deliveries remain in their worktrees. Public download artifacts are generated from v0.11.0, verified against canonical source, and sized for Cloudflare Pages. This branch is a release candidate; see the launch handoff for deployment requirements.

---

**Editing the book?** The single source of truth is
[`src/lib/data/book/`](src/lib/data/book/) plus
[`book.json`](src/lib/data/book/book.json). Everything else that contains book
text is generated output. Full rules: [Book content: the single source of
truth](#book-content-the-single-source-of-truth).

---

## Open the local illustrated edition

From this edition's worktree, run `npm run build`, then `node docs/v0.11.0/reader-proof/server.mjs` to preview that build. Open
[the chapter reader](http://localhost:5193/book) or
[the continuous reader](http://localhost:5193/read). Both use the existing
draft-password gate. The new figures are part of the canonical manuscript,
so both readers load the same edition.

The three scenes appear within their chapters:

- [Chapter 9](http://localhost:5193/book/chapter9): one harvest, five doors.
- [Chapter 15](http://localhost:5193/book/chapter15): a growing bed and the inputs and outputs around it.
- [Chapter 17](http://localhost:5193/book/chapter17): shared tools and the people and supplies that keep them useful.

Choose **Explore in 3D** to load a scene. Camera buttons and connection
controls work with a keyboard. Static illustrations, captions, and text
explanations remain available when WebGL cannot run. PDF and EPUB editions
use the static SVG illustrations; they do not run the Three.js scenes.
[Scene reproduction and browser proof](docs/v0.10.1/scenes/SCENE-REVIEW.md)
document the implementation.

---

## 📖 The book reader just got a real upgrade (2026-07-15)

The `/book` reading experience went from "a page with chapters on it" to an actual reader, in one long session:

- **Reader Mode.** A real, engineered distraction-free mode (browsers don't expose an API to trigger their native reader mode from the page, so we built our own): one tap strips the chrome - our own nav, the site's floating navbar, all of it - and bumps the type size up for comfortable reading. Toggle lives bottom-right, always reachable, remembers your preference.
- **The chapter nav gets out of your way.** Scroll down to read, the TOC/Chapters pill slides out of sight. Scroll up, it slides back. Less UI fighting the text for space.
- **It remembers your page, but re-locks on refresh.** Reload the tab, close it, open a new one - the password gate comes back, on purpose. But your reading position survives all of that, so re-entering the password drops you right back where you left off.
- **Continue Reading, fixed for real.** It used to freeze on whatever chapter you first opened, because SvelteKit reuses the page component across chapter navigation and the old code only checked on first mount. Now it tracks properly across every chapter you visit.
- **Word counts instead of "X min read."** Time estimates read like a chore. A number doesn't.
- **All 287 em dashes gone** from the actual book text - replaced with whatever punctuation the sentence actually wanted (comma, ellipsis for interrupted dialogue, colon in two titles), not a blind find-and-replace.
- **Keyboard nav.** Left/right arrows move between chapters.
- **A real "thank you."** The quiet footer line on every page now opens an actual note - short, direct, no fluff, because the people who read this far into a book about the Singularity deserve better than a decorative emoji.

Four PRs, all tested against production with real browser automation before being called done, not just "looks right in the diff."

---

## What this is

A SvelteKit site built around one question:

> What does it look like to build a life that doesn't depend on the things AI is about to dissolve?

It is not a sales page. It is not a course. It is a working draft of a book, a long blueprint of practical answers, and a blog of dispatches from the curve. The repository contains the manuscript and site source. The current draft readers use a password gate; there is no account sign-in.

## Who this is for

- People who have read Kurzweil, Hinton, Aschenbrenner, Amodei and want to take the timeline seriously.
- People who can feel the economic ground shifting under their feet and want a practical move, not another think piece.
- Makers, builders, parents, teachers, anyone who would rather stay agentic than be passive cargo.

For this local edition, start with [the Introduction](http://localhost:5193/book/introduction) after opening the draft reader.

## What is on the site

| Route | What it is |
|-------|-----------|
| [`/`](https://survivingthesingularity.com/) | Landing page and book offer. |
| `/book` and `/book/[sectionId]` | Password-gated contents and chapter reader. The local routes above serve v0.11.0. |
| `/read` | Password-gated continuous reader, with the same illustrations and optional 3D scenes. |
| [`/blog`](https://survivingthesingularity.com/blog) | Dispatches. Some philosophical, some profane. |
| [`/about`](https://survivingthesingularity.com/about) | What this project is and is not. |
| [`/factcheck`](https://survivingthesingularity.com/factcheck) | Historical mechanical source trace, with explicit coverage limits. |

## Check the book yourself

The public [`/factcheck`](https://survivingthesingularity.com/factcheck) page
labels its historical v0.7.4 mechanical trace separately from the current book.
It records detected claims, source links, local assets and provenance. A resolved
reference does not establish that a claim is true. It does not certify the
current manuscript or every marketing statement. Read the linked primary
sources and [`FACTCHECK.md`](FACTCHECK.md) for coverage and limits.

Read the introduction and reading guide without an email or password at
[`/sample`](https://survivingthesingularity.com/sample). The full draft uses the
shared code provided with the purchase; no account sign-in is required.

## Stay in touch

There is one channel: [thecoffeejesus.substack.com](https://thecoffeejesus.substack.com). Subscribe if you want chapter drops and launch alerts. Otherwise the site is here, always, and you can read it whenever.

---

## For developers

This project is open source. If you want to fork it, remix it, or contribute fixes, here is what you need to know.

### Stack

- **Framework:** SvelteKit v2 + Vite v5
- **Styling:** Tailwind CSS v3 + scoped component CSS, dark-only theme
- **Database:** Supabase, server-side only through the service role (see "Database access" below). There is no auth; see the header of `src/hooks.server.js`.
- **Fonts:** Inter (UI) + JetBrains Mono (numbers, code)
- **Deployment:** pinned Cloudflare Pages adapter; `npm run test:cloudflare` checks the built Worker locally

### Database access

**This project has no browser-side Supabase client, and it must stay that way.**

Every database read and write goes through [`src/lib/server/supabaseAdmin.js`](src/lib/server/supabaseAdmin.js)
using the service-role key, called only from `+page.server.js` / `+server.js`
endpoints. There is no `PUBLIC_SUPABASE_ANON_KEY` anywhere in `src/`, so no
Supabase credential is a build input and none can reach the bundle.

Do not add one. Specifically, do not create `src/lib/supabaseClient.js`, and do
not follow the Supabase onboarding snippet that tells you to. That snippet ships
a publishable key to every visitor.

The reason this is a written rule rather than a preference: it already happened.
An older deployment shipped a chunk literally named `supabaseClient.<hash>.js`
containing a working key for a previous Supabase project, and it is still
publicly fetchable from historical Cloudflare Pages deployment URLs. On
2026-07-28 an audit found that the publishable key could `INSERT` into
`waitlist` and `preorders`, which was not a spam problem but a silent
denial-of-fulfillment: `preorders` is unique on `(email, edition_type)`, so a
pre-planted row makes a genuine paid order collide, and the collision is read as
"duplicate customer", which is exactly the flag that suppresses the admin alert.
`sql/012_lockdown_public_grants.sql` closed the grant. Removing the client
removes the other half.

Supabase publishable keys are *designed* to be public, so their confidentiality
is not a security control. The control is that the database grants nothing to
`anon`. If a future feature genuinely needs public data, add a server endpoint
for it rather than shipping a key.

### Design tokens

- Background: `#020617` (deep navy-black)
- Primary accent: `#f59e0b` (amber)
- Secondary accent: `#3b82f6` (blue)
- Tokens: [`src/lib/styles/theme.css`](src/lib/styles/theme.css)

### Local development

```bash
git clone https://github.com/ctavolazzi/survivingthesingularity.git
cd survivingthesingularity
npm ci
npm run dev -- --port 5189 --strictPort
```

Without `SUPABASE_SERVICE_KEY` in `.env`, `/api/waitlist` returns 503 and the
waitlist form reports that signups are unavailable. Paid checkout and email delivery also require their configured services; missing
credentials fail closed. There is deliberately no anonymous-key fallback: `sql/012` revoked every `anon` grant,
so such a fallback could only ever fail with `permission denied`.

### Building

```bash
npm run check
npm run test:release
npm run build
npm run test:launch-browser
npm run preview
```

### Project layout

```text
src/
  routes/                Pages and API endpoints
    +page.svelte         Landing
    book/                The book, one route per section
      [sectionId]/       Dynamic section pages
    read/                Continuous reader (whole book, one scroll)
    blog/                Posts
    about/               Project framing
  lib/
    bookContent.js       Loads the book from book.json + the .md files
    components/          Reusable Svelte components (41+)
    data/
      book/              THE BOOK. Source of truth. See below.
      blog-posts/        Legacy per-slug blog content (do not add new posts here)
      blueprint.js       Orphaned: no route renders this any more
    styles/theme.css     Design tokens
static/
  book-images/           Canonical figure assets and prepared print variants
```

### Book content: the single source of truth

**The book is the 35 Markdown files in [`src/lib/data/book/`](src/lib/data/book/), and [`book.json`](src/lib/data/book/book.json) decides which files are the book and in what order.**

Both halves are required:

- **`*.md`** holds the prose, one file per section.
- **`book.json`** is the manifest: which files, what order, what titles, plus the version, title and subtitle that become EPUB and PDF metadata.

Neither is the book on its own. **A `.md` file in that folder that is not listed in `book.json` is not in the book.** That is how `VOICE-GUIDE.md`, `ELIJAH-PROTOCOL.md` and `README.md` live in the directory without leaking into the manuscript. It is a real gate, not a convention: the build tools read the manifest through `scripts/sts.py` or the publication loader, and the website reads the same manifest in `src/lib/bookContent.js`.

Everything else is **output, derived from those two inputs**:

| Artifact | Made by | What it is |
| --- | --- | --- |
| The `/book` reader and `/read` | `src/lib/bookContent.js` | rebuilt from source every deploy |
| Shipping EPUB and review PDF | `scripts/build-epub.sh` | regenerated by the build |
| PLAIN and DELUXE PDFs | `scripts/build-pdf-variants.sh` | regenerated by the build |
| `manuscript/StS-Complete-Draft-*.md` | `sts.py compile` | export snapshots, nothing reads them back |
| `src/lib/data/book/manuscript-index.json` | `sts.py id build` | a generated cache |

The consumers do not maintain editable manuscript copies. Hand-editing any of them is lost work: the next build overwrites it.

Three ways people get this wrong:

1. **Editing a compiled draft.** The files in `manuscript/` look like the manuscript. They are exports. Edits there are a dead end.
2. **Trusting the index.** `manuscript-index.json` is a cache over the truth. `sts.py id verify` re-parses the live source and checks that against itself, so it *cannot* tell you the index file on disk has gone stale. A clean `id verify` is not evidence the index is current.
3. **Editing an orphan that looks like the source.** `src/lib/data/book-v1-archive/` is an older draft with near-identical filenames, and `src/lib/data/sample.md` is stale promo copy. Nothing imports either one, verified by grep, so neither can reach the site or any build. If your edit changes nothing, check which directory you are in.

For version and word count, the only authorities are `book.json` and `scripts/sts.py` run live. Any document asserting a number is making a claim, not a measurement.

### The novel in progress

The next version of the book is a novel, and it is kept in `manuscript/novel/` with its version
history. It is a different text from the book the site sells now, which is the Markdown in
`src/lib/data/book/` described above.

- Start at [`SINGLE-SOURCE-OF-TRUTH.json`](SINGLE-SOURCE-OF-TRUTH.json), at the top of the repository.
  It is the index of where everything about the novel lives: the version, the Doc that holds the
  words, the spreadsheets that hold the story, every scene, every person's branch, and which file
  answers which kind of question. `node scripts/sts-bridge.mjs current` prints the first three.
- The words are in a Google Doc, named there by title. `manuscript/novel/FINAL-StS-Manuscript.md` is
  the repository copy of 19 November and is far behind.
- The edit list, the story sheets and the tools are on the book branch the index names. They are not
  on `main`.
- [`manuscript/novel/README.md`](manuscript/novel/README.md) is the record of the earlier methods.
- Each character has a folder in `manuscript/novel/characters/` and a branch, `character/<name>`.

### Blueprint content

[`src/lib/data/blueprint.js`](src/lib/data/blueprint.js) still exists but **no route renders it** - the `/blueprint` route was removed in a past redesign. Treat it as orphaned rather than as a content source, and do not link to `/blueprint`.

### Blog posts

```bash
npm run create-blog "Your Post Title"
```

Creates a new directory in `src/lib/data/blog-posts/` with `content.md` and `index.js`.

### Conventions

- Dark mode only (class-forced)
- Component-scoped CSS preferred over Tailwind for page-level styling
- JetBrains Mono for numbers, labels, and code
- Amber (`#f59e0b`) for primary actions
- Tables follow the `data-table` pattern used in blueprint sections
- No em-dashes anywhere in copy. Hyphens, commas, periods, or parentheticals only.

### Contributing

PRs welcome for bug fixes, accessibility improvements, and performance. Content edits live in `src/lib/data/`. See [docs/contributing/CONTRIBUTING.md](docs/contributing/CONTRIBUTING.md) for details.

## License

Code: open source. Book content: all rights reserved. Source-image credits and adaptation notices remain attached to the artwork; generated edits do not erase the source-license requirements.

## Author

Christopher Tavolazzi. Writes as [Coffee Jesus](https://thecoffeejesus.substack.com).
