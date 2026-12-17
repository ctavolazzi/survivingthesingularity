# Surviving the Singularity — project guide

## Product and stack

SvelteKit 2 / Svelte 4 / Vite 5 site for the book **Surviving the Singularity**.
The v0.11 release combines the book, a free public sample and checklist, a blog,
and the $5 digital preorder. `src/lib/offer.js` owns purchase promises. Keep
consumer copy consistent with that module; print is a separate product.

## Source and generated files

Read README.md's **Book content: the single source of truth** before changing
book prose. `src/lib/data/book/book.json` sets the order of canonical Markdown
in that directory. PDFs, EPUBs, snapshots, and bonus archives are generated.
Do not hand-edit those outputs. `publication/README.md` describes the current
artifact pipeline and provenance checks.

Read `FACTCHECK.md` before editing the claim harness or trace page. The current
public trace is a historical mechanical snapshot, not semantic certification
of the current book. Do not describe URL/image resolution as factual support.

## The novel in progress

The next version of the book is a novel. It is not the text in `src/lib/data/book/`.

**Everything about the novel is indexed in one file: `SINGLE-SOURCE-OF-TRUTH.json` at the top of the repository.**
Read it before anything else about the novel. It does not hold the book: it says where every part of it is.

- `state` says the last edit and how far each sheet is behind it.
- `ask` lists the kinds of question and, for each, which files to open and in what order. Answer from
  those files. Do not read a whole chapter to answer what a sheet or a person's `lines.md` already holds.
- `chapters` holds every scene: when, where, whose it is, who is on the page and what happens.
- `people` names each person's branch, which holds their profile, every line they say and every scene.
- `files` lists every file, the branch it is on, what it holds and the edit it was made at.
- `version` is the version of the book right now. `bones` are the spreadsheets that are the source of
  truth for the story. `words` is the one Google Doc whose prose is edited, named by its exact title.
  Read these three with `node scripts/sts-bridge.mjs current`. Do not work out the current copy any other
  way: not from memory, an older note, a branch, or the newest-looking file in Drive. If the Doc with
  that title cannot be found, stop and ask him.
- When a file is added, moved, renamed or brought up to a newer edit, change its entry in the same commit.
  `node scripts/sts-bridge.mjs truth-check` says whether every file named is where the index says.
- No Drive ids go in it. This repository is public.

**The spreadsheets are the bones. The words in the Doc are the dressing on them.**
`SINGLE-SOURCE-OF-TRUTH.json` lists them under `bones`, by exact title, and `current` prints them. The order of
authority is: his rulings, then the spreadsheets, then the character folders and notes, then the Doc.

- Before any audit, summary, plot line, character answer or edit, open the spreadsheets that bear on
  it and read them. Then read the Doc. Never answer about the story from the Doc alone.
- Where the Doc and a spreadsheet disagree, the Doc is wrong: change the Doc, as a suggestion.
- Before calling anything open, broken or missing, check the conflicts sheet's ruling column and the
  problems worked out sheet. If he has ruled on it, it is settled. Do not put it to him again.
- A change to the story goes into the spreadsheet first, and the words follow. If he changes the words
  himself, bring the spreadsheets up to the Doc and tell him what moved.
- Each spreadsheet's title says which edit it was made at. If that is behind the Doc, say so with
  every answer that leans on it.
- If a spreadsheet with a listed title cannot be found, stop and ask him. When one is renamed or
  replaced, change its title in `SINGLE-SOURCE-OF-TRUTH.json` in the same commit.

- When a new version or a new Doc becomes the book, run
  `node scripts/sts-bridge.mjs set-current VERSION "TITLE"` (add `--new-doc` if it is a new Doc and
  not a rename), then `node scripts/sts-bridge.mjs export md > manuscript/novel/BRIDGE.md`, and
  commit. Rename the Doc to match. Never rename the Doc alone.
- `manuscript/novel/BRIDGE.md` lists every other copy and gives the one way to change the
  manuscript. `node scripts/sts-bridge.mjs status` shows the version and the Doc and marks one copy CURRENT.
- To change the manuscript: read the current Doc fresh with the Docs connector, then
  `node scripts/sts-bridge.mjs edit READ.json --find "old words" --replace "new words"`. It checks
  that the passage appears exactly once and prints the request to send. Changes go in as
  suggestions the author accepts or rejects. A direct edit needs his say-so each time.
- `node scripts/sts-bridge.mjs suggestions READ.json` lists what is waiting on him.
- When another copy is made, add it to `src/lib/data/novel/instances.json`, export BRIDGE.md again,
  and remake the bridge page in Google Drive ("sts-bridge: read this first"), which chats without
  code read.
- `manuscript/novel/README.md` and `manuscript/tools/book.py` describe the method of 19 November,
  when the manuscript was "FINAL StS Manuscript". The repository copy made then is behind.
- Each character has a folder in `manuscript/novel/characters/` and a notes file in Drive.
- Pushing to `main` redeploys the live site. Merge the book into `main` only when he says.

## Routes and data

- `/sample`: open introduction and reading guide from canonical book source.
- `/book`, `/book/[sectionId]`, `/read`: draft readers with a shared access-code
  gate. This is intentional client-side friction, not authentication.
- `/early-access` and `/early-access/success`: purchase and verified receipt access.
- `/checklist`, `/blog`, `/about`, `/factcheck`, `/signals`: public site content.
- `/api/*`: server handlers. Customer data uses only the server service-role
  client in `src/lib/server/supabaseAdmin.js`; never add a public Supabase client.

Blog posts are per-route Svelte pages registered in
`src/routes/blog/+page.server.js` and `static/sitemap.xml`. The legacy
`create-blog` scaffolder does not register a post; do not use it for new posts.
The static sitemap is authoritative; exclude gated and transient routes.

## Paid delivery and release

`docs/payment-reliability-rollout.md` is the rollout/runbook. Migration 017 must
precede the new payment code. Missing DB, email, or reviewed bundle configuration
is a retryable/unavailable condition, never a successful paid delivery.
The bundle path, book version, and SHA256 in deployment configuration must match
the generated bundle manifest after a remote-byte verification. Never default to
an old bundle. Production synthetic sessions cannot grant access.

`npm run check`, `npm run test:release`, `npm run build`, `npm run test:cloudflare`,
and `npm run test:launch-browser` are release checks. The browser suite requires a
built site and installed Playwright browsers, intercepts writes, and does not
prove a live payment or inbox delivery. The disposable Postgres integration
suite is documented alongside the payment tests.

Cloudflare uses the pinned adapter and dashboard-managed production settings.
Do not add an automatically discovered root Wrangler configuration without
importing the existing dashboard settings: it takes over environment variables.
`tests/fixtures/cloudflare-runtime.json` is only for isolated local emulation.
`_headers` and the generated `_redirects` belong at the repository root. The local Worker guard
isolates credentials, verifies all canonical chapter loads and checks static
routing; it does not deploy. Markdown sanitization must work without a DOM.

## Working conventions

Dark theme, Inter UI, JetBrains Mono labels, amber actions. Reuse existing styles
and accessible modal behavior. Keep third-party videos click-to-load.
Stage explicit paths and review the diff; other sessions may own dirty files.
Never commit secrets or customer records. Keep production migrations, storage
upload verification and test-mode purchase evidence separate from mocked tests.
Merging the release to main deploys production; do not treat a local build as
proof that hosting secrets, database changes or private storage are configured.
