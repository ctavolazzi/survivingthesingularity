# Look and feel research for the ARG opening (arg/sts4)

Date: 2026-12-11. Research only; nothing built from it yet. Asked by CT: research how ARGs, Formula 1, Enter the Matrix,
brand systems and mobile-first experiences draw people in, and which open-source tools to use instead of hand-coding.

How: his repos first (all branches of survivingthesingularity, _workbench, NovaSystem), then four researchers at once
(about 2 minutes each): ARGs and Matrix, F1 and brand systems, mobile-first, open-source libraries. A separate checker
then reopened 15 sources (section 8). Licenses were read from the package files themselves (npm tarballs). Techniques and
numbers only: nothing here copies a specific film, game, site or logo.

Source key: OPENED = fetched and read (the fetch tool summarizes, so wording is near, not verbatim). SEARCH = seen only
as a search result; it drives nothing. Self-reported = an agency or award claim.

Blocked: web.archive.org, lumon.industries (503), lbbonline.com, webdesignmuseum.org, fastcompany.com,
creativereview.co.uk, bloomberg.com, design.gov.uk, github.com pages and api.github.com (403), wklondon.com (404).

---

## 0. What his repos already had

- `arg/RESEARCH.md` (today): ARG trails, pacing, hiding techniques, fiction disclaimers. It does not cover the look.
- `_workbench/fogsift-system/design/tokens.css`: CT's own token file, with a `matrix` theme (phosphor green #00FF41 on
  #0D0208, 1px borders, glow shadows, 4px radius, linear 50 to 100 ms motion, JetBrains Mono, scanline texture). Proof
  he already thinks in tokens and themes; a starting point, not a decision.
- The current page (contact sheets, 390 px, today): the clock is the strongest element. What reads as cartoonish:
  flat toy drawings (lamp, turkey, faces with smiles), yellow "TAP" pills, rounded white cards, and a different visual
  style at every stop (white card, calendar, video player, terminal). Also amber on near-black is a common stock look.

## 1. How ARGs look and hook (lens 1)

1. I Love Bees opened as an ordinary honey site, visibly broken by "random characters and sentence fragments", with
   its webmaster saying it had been hacked. Self-reported reach: 250,000 at launch, 2 to 3 million over three months.
   OPENED en.wikipedia.org/wiki/I_Love_Bees (reference).
2. LONGLEGS microsite (CLIO winner): looks like a mid 1990s page, tiled backgrounds, folder icons, HTML tables, framed
   as a found detective blog; no modern responsive layout. OPENED contra.com/p/c66ZAlRs-longlegs-micro-site-clio-award-winner
   (designer portfolio, self-reported).
3. Westworld Delos: a glossy luxury booking site (packages, a guest contract that claims guests' bodily material); an
   access box opens a plain internal layer. Booking and contract OPENED slashfilm.com/547040/westworld-map-and-contract;
   the access box is SEARCH only.
4. Narrative before puzzles: "the primary goal shouldn't be to present puzzles, but should be to present a compelling
   alternate reality". OPENED gamedeveloper.com (Frog Fractions 2 ARG co-creator interview).
5. Year Zero: 8 to 12 weeks is the prime window; tempo and rhythm matter; they never seeded the community boards.
   OPENED sundance.org blog on Susan Bonds' talk (near primary).
6. Cicada 3301: every clue signed with one key, so players could trust a clue was genuine. OPENED Wikipedia.
7. Lumon (Severance) reads as real because it is bland and explains nothing. SEARCH only (sites blocked).
8. Matrix-style screens: the code rain technique is a fixed grid of glyphs with light moving through it (not moving
   letters), one glow, a little dither. OPENED github.com/Rezmason/matrix README via search tool (open-source project's
   own docs). The 2003 Enter the Matrix game's look: NOT FOUND (archive blocked). Nothing here relies on memory of it.

What it means: the realest ARG artifacts look like cheap, real, slightly broken things from a business or an era,
never like illustration. Documents, forms, logs, tables, system messages, contracts.

## 2. Formula 1 and brand systems (lens 2)

1. The 2018 F1 identity is a loose kit: one mark, three custom typefaces, three colors (red, black, white), with loose
   rules so broadcasters can apply it. OPENED transformmagazine.net (trade press).
2. W+K built a TouchDesigner tool that applies F1's treatment (color, texture, movement) to any image or video;
   over 500 deliverables a year, for "consistent executions" around the world. OPENED itsnicethat.com (design press).
3. Broadcast lessons from a reviewer: the timing tower highlights a driver green or red only when a place is gained or
   lost; the live speed counter "does not appear to serve any purpose"; the type was too small at the first race. OPENED motorsportbroadcasting.com (independent blog).
4. F1's own graphics lead: "There can't be just numbers everywhere on screen." OPENED autosport.com.
5. F1's US growth came from story and people (Drive to Survive, social, family), not the logo: about 360,000 new US
   viewers after the show (Nielsen); discovery 22% social, 21% family, 14% the show (CNBC citing Buzz Radar). OPENED
   nielsen.com and cnbc.com. Do not credit the look for growth.
6. IBM Carbon motion: two modes. Productive (quiet, while working) and expressive (big, for key moments). Durations
   70, 110, 150, 240, 400, 700 ms. OPENED carbondesignsystem.com (official docs).
7. Atlassian motion: interactions 50 to 150 ms, transitions 150 to 400 ms; motion is "a clarifying layer, not
   decoration". OPENED atlassian.design.
8. Design tokens: the W3C community group JSON format (`$value`, `$type`) lets one file feed web, video and social. It
   is a draft, not a standard. OPENED designtokens.org.
9. WCAG 2.3.1: no more than three flashes in any one second. OPENED w3.org.
10. Fonts, all SIL OFL 1.1 (license files OPENED on GitHub; features measured with fontTools): Barlow Condensed
    (tabular figures yes), Space Grotesk (tabular figures and slashed zero yes), JetBrains Mono (monospaced, already
    used), Big Shoulders Display and Oswald (no tabular figures: digits would jitter in a ticking clock).

What it means: what carries across surfaces is a small kit (one mark, two or three faces, three colors) plus one
treatment applied the same way to every still, clip and page. Color only for a change of state. One big number and
one plain line; detail behind a tap.

## 3. Mobile-first (lens 3)

1. Core Web Vitals "good": LCP 2.5 s, INP 200 ms, CLS 0.1. OPENED web.dev.
2. Animate only transform and opacity; a top/left animation dropped 50% of frames against 1% for transform.
   OPENED web.dev/articles/animations-guide.
3. svh is the small viewport (toolbars expanded), so 100svh is never hidden behind them; 100dvh switches between small
   and large as the toolbars move. OPENED web.dev/blog/viewport-units.
4. Tap targets: WCAG 2.5.8 minimum 24 px; 2.5.5 suggests 44 px; Material 48 dp. OPENED w3.org, m3.material.io (excerpt).
5. Vibration: not supported in any iOS Safari version. OPENED caniuse.com/vibration, MDN.
6. Sound: muted autoplay only; sound needs a tap first. OPENED developer.chrome.com (Chrome only).
7. Sequential visual stories (NPR, 2 million+ page views): average completion 35.4%, 50.9% of those who started; an
   audio notice on the title card cut the advance rate from 74.4% to 59.8%. OPENED blog.apps.npr.org (newsroom, 2015).
8. Attention: about 57% of viewing time above the fold, 74% in the first two screens (NN/g 2018). OPENED nngroup.com.
9. Reading: people read about 20 to 28% of a page; half gets read only under about 111 words. OPENED nngroup.com
   (2005 to 2006, desktop: directional only).
10. In-app browsers (TikTok, Instagram) are WebViews that inject scripts; iOS has no reliable "open in browser" from a
    link. OPENED blog.master.dev (developer blog).
11. Scroll versus tap-through: no head-to-head data found.

What it means: one or two sentences a stop (the page already does this); no sound prompt before stop one; svh units;
48 px targets in the lower half; expect about a third to reach the end, so the first two screens carry the hook.

## 4. Open-source tools (lens 4)

Licenses read from each package's own LICENSE or package.json (npm tarballs, 2026-12-11). Sizes are min+gzip,
measured by the researcher.

| Library | Does | License | Size | Fit |
|---|---|---|---|---|
| Motion 15 (`motion/mini`) | animate with the Web Animations API | MIT | 3.3 KB (33 KB with scroll and inView) | replaces the hand-written tap animations; needs one bundling step to one file |
| anime.js 5.0.1 | timelines, stagger, scroll | MIT | 45 KB full UMD, one file | alternative to Motion, no build step |
| NumberFlow 0.6.2 | rolling digits | MIT | 4.5 KB (lite) | the countdown clock; needs one bundling step |
| baffle 0.3.6 | text scramble/decode | MIT | 1.8 KB | "decrypting" text; unmaintained since 2016 but tiny |
| Lenis 1.3.30 | smooth scroll | MIT | 6.3 KB | skip: native iOS scrolling is better on phones |
| Scrollama 3.2.0 | scroll steps | MIT | 2.1 KB | the page already does this with IntersectionObserver |
| Open Props 1.7.23 | CSS tokens (easings etc.) | MIT | CSS | copy values, no dependency |
| GSAP 3.15.1 + ScrollTrigger, SplitText, ScrambleText | everything above in one family | custom "no charge" license (not open source) | about 54 KB together | see the license note |
| typed.js 3.0.0, TypeIt 8.8.7 | typing effect | GPL-3.0 | | do not use |
| Rive, dotLottie | vector animation runtimes | MIT | 380 to 490 KB WASM | too heavy; only with designed assets |
| lottie-web 5.13 | After Effects animations | MIT | 46 KB light | only if someone makes After Effects files |
| Lucide (ISC), Tabler, Phosphor (MIT) | icons | permissive | per icon | inline single SVGs |

GSAP license note: the license page (saved copy read today) says "Commercial usage is covered under the standard
license", but its plain-English summary still says it is fine "as long as end users are not charged a fee of any kind
to use your product or gain access to any part of it". The site sells a $5 preorder. The page is free to visit, so it
is probably fine, but that is CT's call. The MIT route avoids the question.

Artifact limits that shape the choice (from the artifact server's page rules): scripts may load from cdnjs,
cdn.jsdelivr.net/npm and unpkg; fonts from Google Fonts; remote images and outside fetches are blocked. So a library
can be pinned from jsDelivr or shipped as one of the artifact's own files, and per-stop analytics cannot run inside the
artifact.

## 5. Adopt, adapt, reject

Adopt
- Evidence, not illustration: each stop's picture becomes a real-looking fragment (a log line, a terms clause, a sales
  readout, a status page, a news ticker) instead of a drawing. Sources 1.1 to 1.3. This answers "cartoonish" directly.
- One kit for every surface: one mark, two typefaces, three colors, one treatment (grain or scanlines with fixed values)
  applied to the page, thumbnails, Instagram and video. Sources 2.1, 2.2, 2.8.
- Color only for a change of state (live, cut, offline). Source 2.3.
- Two motion modes: quiet 150 to 240 ms for taps, one expressive moment per stop at 400 to 700 ms. Sources 2.6, 2.7.
- Tabular figures or a monospaced face for the clock so digits never jitter. Source 2.10.
- svh units, 48 px targets in the lower half, transform/opacity only, reduced motion, under three flashes a second, no
  sound prompt at the start. Section 3.
- No GPL code. Section 4.

Adapt
- Matrix: the technique (fixed grid, light moving through it, one glow, dither) as a texture behind the clock, not green
  code rain. Source 1.8.
- Westworld's two layers: polished company fronts and a plain raw layer for Elijah's notes, in a different look.
  Source 1.3. This fits the maze after Enter.
- A signature: Elijah's notes always carry the same mark, so players learn which notes are genuine. Source 1.6.
- CT's own `matrix` token theme as a starting file for the tokens (section 0), with its values replaced by whatever kit
  CT picks.

Reject
- Recreating F1's, Lumon's, the Matrix films' or any campaign's specific look, type or logo.
- Rive, dotLottie, three.js, Pixi for this page (weight).
- Treating any visitor or reach number in this file as a target. Most are self-reported.

## 6. Change list (not started; waits for CT)

1. `parts/extra.css`: replace Outfit in the clock and stop text with one display face (Barlow Condensed or Space
   Grotesk, OFL) and JetBrains Mono for numbers and labels; `font-variant-numeric: tabular-nums` on the clock. Sources
   2.10, 4 (MDN).
2. `parts/extra.css`: drop the rounded white cards, the yellow "TAP" pills and the radius; hard edges, 1 px rules.
   Section 0 critique, source 2.1.
3. `parts/app.js` table `V`: redraw each stop's picture as an evidence fragment in one shared style. Sources 1.1 to 1.3.
4. A tokens block at the top of `parts/extra.css` (colors, type, durations 150/240/400/700 ms, easings), one source
   for the page and the thumbnails. Sources 2.6, 2.8.
5. A grain or scanline treatment in CSS (SVG feTurbulence, 0 KB) over the whole page. Sources 2.2, 1.8.
6. Clock: rolling digits with NumberFlow (MIT) or Motion (MIT). Section 4.
7. Height units to svh; tap targets 48 px. Sources 3.3, 3.4.

## 7. Not found

- The 2003 Enter the Matrix game's interface and web look (archive blocked).
- Any F1 grid or motion specification; W+K's own case page.
- Completion or time-on-site numbers for any ARG.
- Head-to-head scroll versus tap data on phones.
- Instagram or TikTok first-party notes on their in-app browsers.
- Swiss style, brutalist web, NASA manual contents, GOV.UK, Material and Polaris motion (second pass if wanted).

## 8. Source check

A separate reader reopened 15 sources and answered only whether each says what is claimed. 10 yes, 3 partly (wording
corrected above: 2.2, 2.3, 3.3), 2 unreachable.

| Claim | Result |
|---|---|
| GSAP license lines (4) | unreachable for the checker (bot wall); both lines confirmed by me with grep in the researcher's saved copy of the page |
| Carbon two modes and durations (2.6) | yes |
| W+K TouchDesigner tool (2.2) | partly: "over 500 deliverables every year", "consistent executions" |
| Timing tower and speed counter (2.3) | partly: highlight, not flash; quote reworded |
| "There can't be just numbers everywhere" (2.4) | yes, Dean Locke, F1 director of broadcast and media |
| NPR completion and audio notice (3.7) | yes |
| NN/g 57% and 74% (3.8) | yes |
| Vibration not on iOS Safari (3.5) | yes |
| LONGLEGS microsite (1.2) | yes |
| Narrative before puzzles (1.4) | yes |
| Westworld booking and contract (1.3) | yes ("luxury" is ours, not the article's) |
| Year Zero 8 to 12 weeks, no seeding (1.5) | yes |
| svh and dvh (3.3) | partly: reworded |
| Three flashes a second (2.9) | yes |
| CSS scroll-driven animation in Safari 26 | unreachable; drives no change here |

Licenses: Motion, NumberFlow, Lenis, anime.js, Open Props, Scrollama, baffle MIT; typed.js 3.0.0 and TypeIt GPL-3.0;
GSAP custom. Read by me from each package's LICENSE file or package.json in the downloaded tarballs.

## 9. Critic (done in the main chat, not by a separate critic, to keep this short)

- The strongest finding, "evidence, not illustration", pulls against CT's note that the Claypot terms box confused
  people because it looked real. He also said that is the point of an ARG. Needs his call (question 1).
- Nothing here measures whether a sleeker look keeps more people to the end. The NPR numbers are for a different
  format. Only a test with real visitors would show it, and the artifact cannot send analytics.
- The F1 and Matrix findings are mostly about restraint and kits, not visuals to copy; the look itself still has to
  be designed and shown to CT.
- Fonts were checked for license and tabular figures, not tried on the page yet.

## 10. Used in the build (2026-12-11, second build)

- Libraries, bundled as the page's own files (vendor/, notices in vendor/LICENSES.txt): Motion 14.14.0 (MIT) for
  entrances and stagger; NumberFlow 0.6.2 (MIT) for every rolling number (clock, units, days dark, parcels); baffle 0.3.6
  (MIT) for the scramble on the lead line, Claypot and Elijah's notes. About 34 KB gzip together. Versions at least two
  weeks old. No GPL code.
- tokens.json: one file of colours, faces, durations, easings and grain; build.cjs turns it into the page's CSS.
- The field behind the clock: a still grid of digits with a band of light sweeping across (1.8, adapted). The critic
  found the first version, falling columns, too close to code rain; changed.
- Broadcast: a running order with live "time since" for each company; red only for a changed state (2.3).
- Evidence: every company front on the same paper; Elijah is the one dark layer breaking through (1.1 to 1.3, 1.6).
- Critic (Sonnet, separate) raised 10 points. Fixed: one style for all fronts, no Georgia, the rain, scramble only in
  view and clearing itself, focus and inert for documents, visible fiction line in the footer, 44 px hit areas, red only
  after the plug is pulled. Not changed: room texts are long in places (manuscript lines; CT to decide); amber stays as
  the one accent, not only for state.
- Checked on an emulated iPhone 13, a 320 px phone and desktop in Chromium. Not on a real phone or in Safari.

## 11. Second round: comparable sites and artistic libraries (2026-12-11, after CT asked for "artistic, interesting, intriguing, not overwhelming")

Two researchers at once. Same rules: OPENED = read; SEARCH = snippet only. Licenses and sizes VERIFIED from npm tarballs.

Comparable sites
- Black Mirror × TCKR Systems (2025, Shorty Gold): a real-looking company site, launched quietly, clues in the terms and
  conditions; "IS THIS REAL?" comments. OPENED shortyawards.com.
- Fallout Vault 33 (Clio Gold 2025): rooms added as the premiere neared. OPENED clios.com.
- Igloo Inc (Awwwards Site of the Year 2024): three sections only "to keep the experience focused"; scramble text and
  glitch only on select elements. OPENED awwwards.com case study.
- ai-2027.com: date-stamped headings, collapsible detail, a "Choose your ending" fork. OPENED.
- Doomsday Clock: one sentence is the whole first screen; it calls the clock "a metaphor". OPENED thebulletin.org.
- Curiosity peaks when part of the answer is shown (Loewenstein 1994, SEARCH); progressive disclosure, at most two
  levels (NN/g 2006, OPENED).
- The competition (PauseAI, The Compendium, Keep the Future Human, The Coming Wave; all OPENED): alarmed headline,
  repeated buy or donate buttons, blurbs, logos, card grids. None puts the visitor inside the fiction or asks them
  anything.

Libraries (all VERIFIED unless marked)
- @paper-design/shaders 0.0.84, Apache-2.0 (keep its NOTICE), 7 to 8 KB for dithering or mesh gradient; pre-1.0.
- OGL 1.0.11, Unlicense, 12.7 KB; twgl 7.0.5, MIT, 10.9 KB. three.js is 132 KB for one shader quad: too heavy.
- anime.js 5.0.1, MIT: scrambleText 3.5 KB (a maintained replacement for baffle, last published 2016).
- Splitting.js 1.1.0, MIT, 1.8 KB. Motion 15.0.2, MIT, motion/mini 3.3 KB.
- GSAP 3.15.1 is free but under Webflow's custom license, which Webflow may amend or terminate; not open source.
- View Transitions (same page) on iOS 18; CSS scroll-driven animation only from iOS 26; feTurbulence grain everywhere.
- Avoid: p5.js (LGPL, 308 KB), Rive and dotLottie (WASM), tsParticles, shader-park (conflicting licenses).
- Sound: Howler 2.2.4 MIT 8 KB, only behind a visible tap; iOS silent switch mutes Web Audio unless audioSession is set.

What was built from it
- The field: our own ordered-dither (Bayer 8x8) shader, no library, at 3 CSS px a dot, a horizon of amber that moves
  slowly, brightens under a finger and sends one ring up at each key moment (Enter, SURVIVE, the answer). Strongest on
  the countdown, faint behind the list. 30 fps, paused when hidden, a still frame under reduced motion. Answers "one
  treatment applied everywhere" (section 5) and Igloo's restraint: one effect, not many.
- View transitions between the three screens (iOS 18 and up; a plain swap elsewhere).
- Kept: one question before the reveal (the competition never asks), date stamps in mono (ai-2027), one sentence a
  screen (Doomsday Clock).
- Built next (same day, CT: "Do it"):
  - Dated stages (Vault 33): each stage carries a date (data-on, Pacific). A stage is done once its date passes; the
    answer line counts them. A return visit skips the question and stamps New, in red, on a stage done since the last
    visit (localStorage; works without it). Stage 4's date, 2027-03-01, is a placeholder for CT. ?at=YYYY-MM-DD
    previews another day.
  - A clue in the fine print (TCKR): "p. 14 (over)" under the list. It turns the page over (two 350 ms halves) to the
    line Elijah writes under the stages after his mother's call: "It won't take the machines away first..."
  - anime.js 5.0.1 (MIT) animate and scrambleText, bundled with esbuild as vendor/anime.min.js (16 KB gzip), in place
    of baffle (unmaintained since 2016).
