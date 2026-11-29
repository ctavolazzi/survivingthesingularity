"""The repeat pass as a dataset: every candidate checked against the book, with its page, scene, edit and flags.

    python3 manuscript/tools/book/cut_dataset.py OUT/book.txt CANDIDATES.json [MORE.json ...] \
        --pdf LARGE_PRINT.pdf --out manuscript/novel/repeat-dataset-DATE.csv [--rejects REJECTS.json]

CT, 29 Nov 2026: "I'm trying to have you make a dataset of a cut list of things we COULD cut by repeating this process
over the v10 edition of the book". The rule is his (manuscript/novel/REPEAT-PASS.md): only what is said twice with
nothing new. Readers find candidates; this script checks and measures them. It never cuts.

For each candidate (the JSON the readers write, fields in REPEAT-PASS.md) it:
- proves the words to cut are in the book exactly once (or exactly once on the line given, when the same words
  stand elsewhere too), and that the telling
  that stays is in the book; a candidate that fails is set aside in --rejects with the reason;
- counts the words saved (less any "keeps", words inside the span that stay), and the share of a large print page (words per page measured from the PDF);
- finds the page in the large print PDF, by matching the words to the PDF's text page by page;
- finds the scene: its number in the scene sheet, and whether it is one of CT's protected problem scenes;
- names the edits whose words are on that line and the commit that logged the newest (history.py), or "v5 Doc";
- marks Chapters 0 to 10 (the published sample) and Chapter 37 to the Epilogue (the lightest touch);
- adds the case for keeping it, from a second reader who argues the other side (--keep-cases);
- lists any story sheet (plants and payoffs, who knows what, objects) that quotes words inside the cut, because a
  sheet that quotes them means something later may depend on them.
"""
import argparse, csv, json, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import version as V
import history as H
import pieces as P

NOVEL = V.NOVEL


def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def pdf_pages(pdf):
    """[normalized text of each page]."""
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
    out = []
    for p in range(1, n + 1):
        t = subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), "-layout", pdf, "-"], capture_output=True, text=True).stdout
        t = re.sub(r"-\n\s*", "", t)            # line-end hyphens
        out.append(norm(t))
    return out


def page_of(pages, text):
    """The page where the text starts, matched on its first words (they may run onto the next page)."""
    key = norm(" ".join(text.split()[:12]))
    for k in (key, key[:40], key[:24]):
        if not k:
            continue
        hits = [i + 1 for i, pg in enumerate(pages) if k in pg]
        if len(hits) == 1:
            return hits[0]
        # across a page break: join each page with the next
        hits = [i + 1 for i in range(len(pages) - 1) if k in pages[i][-400:] + pages[i + 1][:400]]
        if len(hits) == 1:
            return hits[0]
    return ""


def page_in_paragraph(pages, para, cut):
    """When the words to cut are too short or too common to place: the page of their paragraph that holds them."""
    start = page_of(pages, para)
    if not start:
        return ""
    k = norm(cut)[:30]
    for p in (start, start + 1, start + 2):
        if p <= len(pages) and k in pages[p - 1]:
            return p
    return start


def sheet_quotes():
    """[(sheet, row label, normalized quote)] from the sheets that say what depends on what."""
    out = []
    for f, col, lab in (("plants-payoffs-2026-11-27.csv", "The line (found by the script)", "The question it opens (scene sheet)"),
                        ("knowledge-evidence-2026-11-27.csv", "The line", "The fact"),
                        ("objects-2026-11-27.csv", "The line (found by the script)", "Object")):
        p = NOVEL / f
        if not p.exists():
            continue
        for r in csv.DictReader(open(p)):
            q = norm(r.get(col) or "")
            if len(q) >= 20:
                out.append((f.split("-2026")[0], (r.get(lab) or "")[:80], q))
    return out


def scene_index(book):
    """{line number: (scene sheet #, chapter head, scene n)} for every line in a scene."""
    rows = list(csv.DictReader(open(NOVEL / "scene-sheet-2026-11-27.csv")))
    num = {}
    for r in rows:
        try:
            num[(r["Chapter"], int(r["Scene"]))] = r["#"]
        except (KeyError, ValueError):
            pass
    out = {}
    for sc in P.load_book(book):
        key = (sc["head"], sc["n"])
        for ln, _t in sc["paras"]:
            out[ln] = (num.get(key, ""), sc["head"], sc["n"])
    return out


def protected():
    p = NOVEL / "problem-scenes-2026-11-29.csv"
    return {r["#"] for r in csv.DictReader(open(p))} if p.exists() else set()


def chapter_no(head):
    m = re.match(r"Chapter (\d+)", head or "")
    return int(m.group(1)) if m else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("book")
    ap.add_argument("candidates", nargs="+")
    ap.add_argument("--pdf", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--rejects")
    ap.add_argument("--keep-cases", help="JSON list of {line, keep_case, holds, breaks} from the reader who argues to keep")
    a = ap.parse_args()

    text = Path(a.book).read_text()
    lines = text.split("\n")
    pages = pdf_pages(a.pdf)
    wpp = len(text.split()) / max(1, len(pages))
    scenes = scene_index(a.book)
    safe = protected()
    quotes = sheet_quotes()
    src = H.trace(lines, 1, len(lines))
    heads = H.chapters(lines)

    def where(i):
        hs = [t for k, t in heads if k <= i]
        return hs[-1] if hs else "front"

    keep = {}
    if a.keep_cases:
        for k in json.load(open(a.keep_cases)):
            keep[int(k["line"])] = k
    rows, rejects = [], []
    cands = []
    for f in a.candidates:
        for c in json.load(open(f)):
            c["_from"] = Path(f).name
            cands.append(c)
    for c in cands:
        cut, first = c.get("cut", ""), c.get("first", "")
        why_out = None
        given = int(c.get("line") or 0)
        on_line = 0 < given <= len(lines) and lines[given - 1].count(cut) == 1
        if text.count(cut) != 1 and not on_line:
            why_out = f"the words to cut are in the book {text.count(cut)} times, and not once on line {given}"
        elif first and first not in text:
            why_out = "the telling that stays is not in the book word for word"
        if why_out:
            rejects.append({**c, "rejected": why_out})
            continue
        ln = given if on_line else next(i for i, l in enumerate(lines, 1) if cut in l)
        fl = next((i for i, l in enumerate(lines, 1) if first and first in l), "")
        es = src.get(ln) or []
        if es:
            h, d, _s = H.commit_for(es[-1])
            source = f"edit {es[-1]} ({h}, {d})" + (f"; edits on the line: {', '.join(map(str, es))}" if len(es) > 1 else "")
        else:
            source = "v5 Doc (no logged edit on this line)"
        sc = scenes.get(ln, ("", where(ln), ""))
        ch = chapter_no(sc[1]) if sc[1] else chapter_no(where(ln))
        head = sc[1] or where(ln)
        flags = []
        if ch is not None and ch <= 10:
            flags.append("free sample (Ch 0 to 10)")
        if (ch is not None and ch >= 37) or head.startswith(("Epilogue", "Meanwhile (after Chapter 37")):
            flags.append("ending (lightest touch)")
        if sc[0] and sc[0] in safe:
            flags.append(f"inside problem scene #{sc[0]}")
        nc = norm(cut)
        touches = sorted({f"{s}: {lab}" for s, lab, q in quotes if q in nc or (len(nc) >= 30 and nc in q)})
        words = len(cut.split()) - len((c.get("keeps") or "").split())   # "keeps": words inside the span that stay
        rows.append({
            "Page (V10, edit 501)": page_of(pages, cut) or page_in_paragraph(pages, lines[ln - 1], cut),
            "Chapter": head,
            "Scene #": sc[0],
            "Line": ln,
            "Words to cut": cut,
            "Other telling (stays)": first,
            "Its line": fl,
            "Kind": c.get("kind", ""),
            "Why it adds nothing": c.get("why", ""),
            "The page after the cut": c.get("after", ""),
            "Fix needed": c.get("fix", ""),
            "Words saved": words,
            "Large print pages": round(words / wpp, 2),
            "Whose words": c.get("whose", ""),
            "Whose: evidence": c.get("whose_evidence", ""),
            "Edit and commit": source,
            "Strength": c.get("strength", ""),
            "Flags": "; ".join(flags),
            "Sheets that quote it": "; ".join(touches),
            "Case for keeping": keep.get(int(c.get("line", 0)), {}).get("keep_case", ""),
            "Does the case hold": keep.get(int(c.get("line", 0)), {}).get("holds", ""),
            "What breaks if cut": keep.get(int(c.get("line", 0)), {}).get("breaks", ""),
            "CT's call": c.get("ct", ""),
        })
    rows.sort(key=lambda r: r["Line"])
    for k, r in enumerate(rows, 1):
        r["#"] = k
    cols = ["#"] + [k for k in rows[0] if k != "#"] if rows else ["#"]
    with open(a.out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    if a.rejects:
        json.dump(rejects, open(a.rejects, "w"), indent=1)
    tot = sum(r["Words saved"] for r in rows)
    print(f"wrote {a.out}: {len(rows)} candidates, {tot} words, about {tot / wpp:.1f} large print pages "
          f"({wpp:.0f} words a page, measured); {len(rejects)} set aside")


if __name__ == "__main__":
    main()
