// Builds index.html from the existing home page (snapshot/, taken from the running site on 2026-12-11)
// plus the opening and the doors (parts/). Run: node arg/sts4/build.cjs
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const D = __dirname, rd = f => fs.readFileSync(path.join(D, f), 'utf8');

const edit = () => {
  const SURVIVE = 'https://thecoffeejesus.com/book-sample/';
  const SPARROW = 'https://claude.ai/artifact/6AGhgQ2ywjNk3rX9Aij2s8';
  const home = document.querySelector('.home'), nav = document.querySelector('nav'), foot = document.querySelector('footer');
  const $ = (s, r = home) => r.querySelector(s), $$ = (s, r = home) => [...r.querySelectorAll(s)];
  const notes = [];
  const must = (el, what) => { if (!el) notes.push('MISSING ' + what); return el; };
  const mark = el => { const i = document.createElement('i'); i.className = 'door-mark blink'; i.setAttribute('aria-hidden', 'true'); el.prepend(i); };
  const door = (el, id, label) => { el.setAttribute('data-door', id); if (el.tagName !== 'A' && el.tagName !== 'BUTTON') { el.setAttribute('role', 'button'); el.setAttribute('tabindex', '0'); } if (label) el.setAttribute('aria-label', label); };
  $$('.visible').forEach(e => e.classList.remove('visible'));
  $$('img').forEach(i => { const s = i.getAttribute('src') || ''; i.setAttribute('src', 'img/' + s.split('/').pop()); });

  // hero: the headline stays. The lines that say it is a book go.
  $$('.hero-sub-line').forEach(p => { if (!p.classList.contains('hero-sub-punch')) p.remove(); });
  const acts = must($('.hero-actions'), 'hero actions');
  const primary = $('.btn-primary', acts); primary.textContent = '[ SURVIVE ]'; primary.classList.add('survive'); primary.href = SURVIVE; primary.target = '_blank'; primary.rel = 'noopener';
  $$('.btn-ghost', acts).forEach(e => e.remove());
  must($('.hero-video-wrap'), 'hero video').remove();

  // the countdown: now a door to the bet
  const agi = must($('.agi-section'), 'countdown'); agi.setAttribute('aria-label', 'The forecast');
  const a = $('.agi-countdown'); door(a, 'terms', 'Time until November 25, 2027. Open the bet.'); a.setAttribute('href', '#');
  $('.ac-context').textContent = '“Five years. Thanksgiving, 2027. A machine that can do any job in this building.”';
  $('.ac-display').classList.remove('ac-ready'); $('.ac-display').setAttribute('aria-label', 'Time until November 25, 2027');
  ['acY', 'acD', 'acH', 'acM', 'acS'].forEach((id, i) => { $$('.ac-value')[i].id = id; });

  // stats: two real ones stay, with their sources. The world's own numbers join them.
  const grid = must($('.ss-grid'), 'stats'), items = $$('.ss-item', grid);
  const stat = (el, label, num, desc, src, id) => {
    $('.ss-label', el).textContent = label; $('.ss-num', el).textContent = num; $('.ss-desc', el).textContent = desc;
    const old = $('.ss-src', el), b = document.createElement('button'); b.type = 'button'; b.className = old.className.replace('ss-src-link', '') + ' ss-src-link'; b.textContent = src; b.setAttribute('data-door', id); old.replaceWith(b);
  };
  stat(items[2], 'PorchRoot', '4M', 'units. Nobody returns it.', 'PorchRoot', 'porchroot');
  const s5 = items[0].cloneNode(true), s6 = items[0].cloneNode(true);
  stat(s5, 'North of Cloverdale', '53', 'parcels. Eleven companies. None of the companies have his name on them.', 'Three counties north of the bay', 'map');
  stat(s6, 'One week later', '3', 'people let go by a real estate office. “Good people, don’t get me wrong.”', 'The Bear Flag', 'three');
  items[2].after(s5, s6);
  const d1 = $('.ss-desc', items[1]); d1.textContent = d1.textContent.replace('1\u201320%', '1 to 20%');
  const food = $('.ss-src', items[3]); food.textContent = '[ SURVIVE ]'; food.href = SURVIVE; food.target = '_blank'; food.rel = 'noopener';

  // evidence: the real photographs stay. Two from the world join them, and those two open.
  const sub = $('.evidence-header .section-sub'); sub.textContent = sub.textContent.replace(' The book asks what they can teach us about useful local work.', '');
  const cells = $$('.ev-cell'), wide = $('.ev-cell-wide');
  const cell = (src, alt, title, subt, id) => { const c = cells[1].cloneNode(true); const im = $('img', c); im.setAttribute('src', src); im.setAttribute('alt', alt); $('.ev-cap-title', c).textContent = title; $('.ev-cap-sub', c).textContent = subt; door(c, id, title); mark(c); c.style.gridColumn = '1 / -1'; return c; };
  wide.before(
    cell('img/node44.jpg', 'Node 44, a motion computer in a finned aluminum housing with an orange spine', 'Node 44', 'Motion computer. Sparrow.', 'sparrow'));

  $$('.video-section').forEach(e => e.remove());
  const ri = must($('.reality-intro'), 'reality intro'); ri.textContent = ri.textContent.replace(' This book is an optimist\'s field manual for using them to make ordinary life more secure, starting with food.', '');
  must($('.middle-offer'), 'offer box').remove();

  // the stages: the cards stay. The list goes under them.
  const tl = must($('#timeline'), 'timeline'), descs = $$('.timeline-desc', tl), tItems = $$('.timeline-item', tl);
  descs[0].textContent = descs[0].textContent.replace(' The book treats this as a major turning point.', '');
  descs[2].textContent = descs[2].textContent.replace('ChatGPT brings conversational AI to a broad public.', 'PorusAI turns on Chat Horizon for the public. A white page with a text box.');
  door(tItems[2], 'horizon', 'The Breakout. Open.'); tItems[2].style.position = 'relative'; mark(tItems[2]);
  descs[3].innerHTML = descs[3].innerHTML.replace(' The author\'s November 2027 prediction is a separate personal forecast.', '');
  $$('.timeline-period', tl).forEach(e => { e.textContent = e.textContent.replace('\u2013', ' to '); });
  const list = document.createElement('div'); list.className = 'thelist reveal'; list.innerHTML = '<h3>The list</h3><div id="theList"></div>';
  $('.section-inner', tl).append(list);

  // this week: the real papers
  const wk = document.createElement('section'); wk.id = 'week'; wk.className = tl.className; wk.setAttribute('aria-label', 'This week');
  const hd = $('.timeline-header > div', tl).cloneNode(true); $('.section-label', hd).textContent = 'This week'; $('.section-heading', hd).textContent = 'These are real.';
  const inner = document.createElement('div'); inner.className = $('.section-inner', tl).className; const wrap = document.createElement('div'); wrap.className = 'reveal'; wrap.append(hd); inner.append(wrap);
  const ul = document.createElement('ul'); ul.className = 'sig reveal'; ul.id = 'sigList'; inner.append(ul); wk.append(inner); tl.after(wk);

  must($('#chapters'), 'chapters').remove();
  // the close: his own line from the Stages section, and the one button
  const act = must($('#act'), 'cta'); const h = $('.cta-heading', act); h.innerHTML = 'The question is where you’ll stand<br><em class="' + h.querySelector('em').className + '">for the next one.</em>';
  $('.cta-cover', act).remove(); $('.cta-sub', act).remove(); $$('p', act).forEach(p => p.remove());
  const cb = $('.btn-primary', act); cb.textContent = '[ SURVIVE ]'; cb.classList.add('survive'); cb.href = SURVIVE; cb.target = '_blank'; cb.rel = 'noopener';

  // nav pill: the mark, the clock, the one button
  $$('.nav-links,.nav-sep,.hamburger', nav).forEach(e => e.remove());
  const brand = $('.nav-brand', nav); brand.setAttribute('href', '#'); brand.setAttribute('data-jump', 'hero');
  const cta = $('.nav-cta', nav); cta.textContent = '[ SURVIVE ]'; cta.classList.add('survive'); cta.href = SURVIVE; cta.target = '_blank'; cta.rel = 'noopener';
  const nc = document.createElement('span'); nc.className = 'nav-clock'; nc.id = 'navClock'; nc.setAttribute('aria-hidden', 'true'); cta.before(nc);

  // footer: the fiction notice lives here, with the other links
  const cols = $$('.footer-col', foot), linkCls = $('.footer-link', foot).className.replace('footer-link-accent', '').trim(), acc = linkCls + ' footer-link-accent';
  const fill = (col, title, html) => { const t = $('.footer-col-title', col); t.textContent = title; [...col.children].forEach(c => { if (c !== t) c.remove(); }); col.insertAdjacentHTML('beforeend', html); };
  fill(cols[0], 'Navigate', `<a href="#" data-jump="hero" class="${linkCls}">Home</a><a href="#" data-jump="evidence" class="${linkCls}">The Evidence</a><a href="#" data-jump="timeline" class="${linkCls}">The Stages</a><a href="#" data-jump="week" class="${linkCls}">This week</a><a href="${SURVIVE}" target="_blank" rel="noopener" class="${acc} survive">[ SURVIVE ]</a>`);
  fill(cols[1], 'Elsewhere', `<a href="${SPARROW}" target="_blank" rel="noopener" class="${linkCls}">Sparrow Systems</a><button type="button" data-door="claypot" class="${linkCls}">Claypot</button><button type="button" data-door="horizon" class="${linkCls}">PorusAI</button><button type="button" data-door="porchroot" class="${linkCls}">PorchRoot</button>`);
  fill(cols[2], 'Resources', `<button type="button" class="${linkCls} fic">This is a work of fiction</button><button type="button" id="replay" class="${linkCls}">Watch the opening again</button>`);
  const consent = $('.footer-consent', foot); consent.innerHTML = '<button type="button" class="' + $('.footer-disclaimer-link', foot).className + ' fic" style="all:unset;cursor:pointer;text-decoration:underline">This is a work of fiction.</button>';
  $('.footer-copyright', foot).remove();
  $('.evidence-section').id = 'evidence';
  const paper = must($('.timeline-paper svg', tl), 'paper drawing');
  return { nav: nav.outerHTML, home: home.outerHTML, foot: foot.outerHTML, paper: paper ? paper.outerHTML : '', notes };
};

(async () => {
  const css = rd('snapshot/site.css').replace(/@font-face\s*\{[^}]*\}/g, '');
  const b = await chromium.launch({ executablePath: process.env.CHROME || '/opt/pw-browsers/chromium' }); const p = await b.newPage();
  await p.setContent('<!DOCTYPE html><html><body>' + rd('snapshot/nav.html') + rd('snapshot/home.html') + rd('snapshot/footer.html') + '</body></html>');
  const r = await p.evaluate(edit); await b.close();
  if (r.notes.length) { console.error(r.notes.join('\n')); process.exit(1); }
  const app = rd('parts/app.js').replace('/*SIGNALS*/[]', rd('parts/signals-sample.json').trim()).replace('/*PAPER*/""', JSON.stringify(r.paper).replace(/<\//g, '<\\/'));
  const html = `<!DOCTYPE html>
<html lang="en" class="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Surviving the Singularity</title>
<meta name="claude:search" content="A dark page that opens on a live countdown to November 25, 2027 above a dated road of events. Scrolling moves the clock through each event; Skip or the blinking cursor at the end opens the full site: a headline, the countdown, large numbers, a grid of photographs, a timeline of stages and a list of this week's research papers. Items marked with an amber cursor open short documents from an invented world, and a cursor button takes typed words. An in-world site for a story.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800;900&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;700;800&display=swap" rel="stylesheet">
<style>
${css}
</style>
<style>
${rd('parts/extra.css')}
</style>
</head>
<body>
${rd('parts/opening.html')}
<div id="site" hidden>
${r.nav}
${r.home}
${r.foot}
</div>
${rd('parts/chrome.html')}
<script>
${app}
</script>
</body>
</html>
`;
  fs.writeFileSync(path.join(D, 'index.html'), html);
  console.log('index.html', html.length, 'bytes');
})();
