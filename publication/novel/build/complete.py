#!/usr/bin/env python3
"""The complete PDF for sale: the letter-size reader PDF (front cover on page 1) plus a back cover page.

    python3 publication/novel/build/complete.py

Run it after `build.py SOURCE --only reader`, which makes and checks the reader PDF. This adds one page, the back
cover, set from `back_cover` in book.json (the same words as the paperback's back cover, approved by CT), and writes
`surviving-the-singularity-VERSION-complete-letter.pdf` in ../output. It then checks the result: one page more than
the reader PDF, every other page untouched, letter size throughout, bookmarks kept.

CT, 30 Nov 2026: "I want a complete PDF, with the cover, back cover, and all other sheets included so that somebody
could print it out and bind it in a binder on standard letter paper".
"""
import html, json, sys
from pathlib import Path
from PIL import Image, ImageFilter, ImageOps
from pypdf import PdfReader, PdfWriter
from weasyprint import HTML

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
OUT, WORK = HERE.parent / "output", HERE.parent / "work"
CFG = json.loads((HERE / "book.json").read_text())
esc = html.escape


def back_cover(target):
    col, bc = CFG["cover_colors"], CFG["back_cover"]
    fonts = (REPO / CFG["fonts"]).as_uri()
    art = Image.open(WORK / "cover-art.jpg")
    px_h, px_w = 1650, 1275
    bg = ImageOps.mirror(art)
    bg = bg.resize((max(px_w, round(bg.width * px_h / bg.height)), px_h))
    bg = bg.crop((bg.width - px_w, 0, bg.width, px_h)).filter(ImageFilter.GaussianBlur(28))
    bg = Image.blend(bg, Image.new("RGB", bg.size, tuple(col["tint"])), 0.80)
    bg.save(WORK / "complete-back.jpg", quality=92)
    cls = {"p": "", "turn": ' class="turn"', "close": ' class="close"'}
    body = "".join(f"<p{cls[k]}>{esc(t)}</p>" for k, t in bc["blocks"])
    photo = REPO / bc["author_photo"]
    photo_html = f'<img src="{photo.as_uri()}" alt="" />' if photo.exists() else ""
    doc = f"""<!DOCTYPE html><html lang="{CFG['language']}"><head><meta charset="utf-8" />
<title>{esc(CFG['title'])} back cover</title><style>
@font-face {{ font-family: S; src: url("{fonts}/SourceSerif4-Regular.otf"); }}
@font-face {{ font-family: S; font-style: italic; src: url("{fonts}/SourceSerif4-It.otf"); }}
@font-face {{ font-family: S; font-weight: 600; src: url("{fonts}/SourceSerif4-Semibold.otf"); }}
@font-face {{ font-family: N; src: url("{fonts}/SourceSansPro-Regular.otf"); }}
@font-face {{ font-family: N; font-weight: 600; src: url("{fonts}/SourceSansPro-Semibold.otf"); }}
@page {{ size: 8.5in 11in; margin: 0; }}
html, body {{ margin: 0; padding: 0; }}
body {{ width: 8.5in; height: 11in; position: relative; overflow: hidden; font-family: S; color: {col['ink']}; }}
.bg {{ position: absolute; left: 0; top: 0; width: 8.5in; height: 11in; }}
.back {{ position: absolute; left: 1.25in; top: 1.1in; width: 6in; }}
.label {{ font-family: N; font-weight: 600; font-size: 11pt; letter-spacing: 0.22em; text-transform: uppercase;
          color: {col['accent']}; margin-bottom: 0.26in; }}
.hl {{ font-weight: 600; font-size: 30pt; line-height: 1.16; margin-bottom: 0.28in; }}
.rule {{ width: 1.1in; height: 3pt; background: {col['accent']}; margin-bottom: 0.3in; }}
p {{ font-size: 13.5pt; line-height: 1.5; margin: 0 0 0.7em; }}
p.turn {{ font-weight: 600; font-size: 20pt; line-height: 1.25; margin: 0.75em 0 0.8em; color: {col['accent']}; }}
p.close {{ font-style: italic; font-size: 16pt; line-height: 1.4; margin-top: 1em; }}
p.close + p.close {{ margin-top: 0.35em; }}
p.turn + p.turn {{ margin-top: -0.35em; }}
.foot {{ position: absolute; left: 1.25in; bottom: 0.8in; width: 6in; min-height: 1in; padding-left: 1.2in;
         box-sizing: border-box; font-family: N; font-size: 10.5pt; line-height: 1.4; color: {col['soft']}; }}
.foot img {{ position: absolute; left: 0; top: 0.02in; width: 1in; height: 1in; border-radius: 50%; }}
.foot b {{ font-weight: 600; color: {col['ink']}; font-size: 11.5pt; letter-spacing: 0.04em; text-transform: uppercase; }}
.foot .web {{ margin-top: 0.07in; color: {col['accent']}; font-weight: 600; letter-spacing: 0.05em; }}
</style></head><body>
<img class="bg" src="{(WORK / 'complete-back.jpg').as_uri()}" alt="" />
<div class="back">
<div class="label">{esc(bc['label'])}</div>
<div class="hl">{'<br />'.join(esc(l) for l in bc['headline'])}</div>
<div class="rule"></div>
{body}
</div>
<div class="foot">{photo_html}<b>{esc(bc['author_name'])}</b><br />{esc(bc['author_line'])}<div class="web">{esc(bc['website'])}</div></div>
</body></html>"""
    src = WORK / "complete-back.html"
    src.write_text(doc, encoding="utf-8")
    d = HTML(filename=str(src)).render()
    assert len(d.pages) == 1, f"the back cover runs to {len(d.pages)} pages"
    d.write_pdf(str(target))


def main():
    base = f"{CFG['slug']}-{CFG['version']}"
    reader_path = OUT / f"{base}-reader-letter.pdf"
    if not reader_path.exists():
        sys.exit(f"build the reader PDF first: {reader_path.name} is missing")
    back = WORK / "complete-back.pdf"
    back_cover(back)
    w = PdfWriter(clone_from=str(reader_path))
    w.add_page(PdfReader(str(back)).pages[0])
    w.add_metadata({"/Title": CFG["title"], "/Author": CFG["back_cover"]["author_name"]})
    target = OUT / f"{base}-complete-letter.pdf"
    with open(target, "wb") as f:
        w.write(f)
    # checks
    a, b = PdfReader(str(reader_path)), PdfReader(str(target))
    fails = []
    if len(b.pages) != len(a.pages) + 1: fails.append(f"pages: {len(b.pages)}, wanted {len(a.pages) + 1}")
    sizes = {(round(float(p.mediabox.width) / 72, 2), round(float(p.mediabox.height) / 72, 2)) for p in b.pages}
    if sizes != {(8.5, 11.0)}: fails.append(f"page sizes: {sizes}")
    for i in (1, 2, len(a.pages) // 2, len(a.pages) - 1):
        if a.pages[i].extract_text() != b.pages[i].extract_text(): fails.append(f"page {i + 1} changed")
    def count(o):
        return sum(count(x) if isinstance(x, list) else 1 for x in o)
    if count(b.outline) != count(a.outline): fails.append("bookmarks lost")
    last = b.pages[-1].extract_text()
    for line in CFG["back_cover"]["headline"]:
        if line.replace("’", "'") not in last.replace("’", "'"): fails.append(f"back cover is missing: {line}")
    print(f"{target.name}: {len(b.pages)} pages ({len(a.pages)} from the reader PDF, front cover on page 1, back cover last), "
          f"letter size, {count(b.outline)} bookmarks, {target.stat().st_size / 1e6:.1f} MB")
    if fails:
        sys.exit("FAIL: " + "; ".join(fails))
    print("PASS")


if __name__ == "__main__":
    main()
