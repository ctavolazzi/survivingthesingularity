"""The revision pass as a dataset: every option the readers found, checked against the book, merged with the earlier
could-cut lists, in book order. It never changes the book.

    python3 manuscript/tools/book/revision_dataset.py OUT/book.txt READER.json [...] --pdf LARGE_PRINT.pdf --map MAP.json \
        --out manuscript/novel/revision-dataset-DATE.csv --gaps-out manuscript/novel/show-tell-gaps-DATE.csv \
        [--keep-cases KEEP.json ...] [--checks CHECKS.json] [--rejects REJECTS.json] [--old]

CT, 29 Nov 2026 (manuscript/novel/REVISION-PASS.md): "we need to know if we can safely cut it or not"; "let's also do a
\"show don't tell\" check"; "I'm fine adding words or more importantly subbing words out, removing ineffective phrases
and replacing them, or better yet, streamlining scenes by combining things together".

Readers write rows of five kinds (combine, swap, cut, tell-shown, tell-gap), two readers a stretch, files named
S01-a.json, S01-b.json and so on. For each row this script:
- proves the quote is in the book exactly once (or once on the line given), and the second quote too; a row that fails
  is set aside with the reason;
- merges the two readers' rows that cover the same words into one, marked "both readers";
- with --old, folds in pass one (repeat-dataset-2026-11-29.csv), pass two (claude-words-dataset-2026-11-29.csv) and the
  CUT and TRIM rows of the 29 Nov cut list (cut-read-2026-11-29/cut-list-rows.json, made at edit 494, found again in
  the text by their first and last words), and marks a reader row that one of them already holds;
- sets aside a row whose case for keeping the page as it is holds ("holds": "yes", every quote it rests on found on
  the page), since by the author's test the line then stays;
- adds the page in the large print PDF, the scene, whether it is a problem scene, the sample and ending flags, the
  sheets and rulings that quote the words, whose words the record says (whose_map.py; information, not a gate), the
  edit and commit, the page after the cut, and the case for keeping it (--keep-cases, keyed by line and quote).
The tell-gap rows (told, and nothing on the page shows it) go to their own CSV: they are places to add, not to cut.
"""
import argparse, csv, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cut_dataset as C
import history as H
import version as V

NOVEL = V.NOVEL
KINDS = ("combine", "swap", "cut", "tell-shown", "tell-gap")


def span(lines, ln, q):
    i = lines[ln - 1].find(q) if 0 < ln <= len(lines) else -1
    return (ln, i, i + len(q)) if i >= 0 else None


def overlap(a, b):
    return a and b and a[0] == b[0] and a[1] < b[2] and b[1] < a[2]


def locate(text, lines, q, given):
    """The line a quote stands on: the line given if it holds it once, else the one line in the book that does."""
    if not q:
        return None, "no quote"
    if 0 < given <= len(lines) and lines[given - 1].count(q) == 1:
        return given, ""
    if text.count(q) == 1:
        return next(i for i, l in enumerate(lines, 1) if q in l), ""
    return None, f"the quote is in the book {text.count(q)} times, and not once on line {given}"


def whose(wmap, lines, sp):
    """What the record says about the words in a span: CT, Claude, cannot tell, or mixed."""
    if not sp:
        return ""
    ln, a, b = sp
    para = lines[ln - 1]
    got = []
    for r in wmap.get(ln, []):
        k = para.find(r["text"])
        if k >= 0 and k < b and k + len(r["text"]) > a:
            got.append(r["whose"])
    if not got:
        return "cannot tell"
    s = sorted(set(got))
    return s[0] if len(s) == 1 else "mixed: " + ", ".join(s)


def old_rows(text, lines):
    """The earlier lists, as rows of this dataset."""
    out = []
    for f, src in (("repeat-dataset-2026-11-29.csv", "pass one (repeats)"),
                   ("claude-words-dataset-2026-11-29.csv", "pass two (Claude's connective words)")):
        p = NOVEL / f
        if not p.exists():
            continue
        for r in csv.DictReader(open(p)):
            q = r["Words to cut"]
            kind = "cut"
            if src.startswith("pass two") and r.get("Kind") == "explanation":
                kind = "tell-shown"
            out.append({"kind": kind, "line": int(r["Line"]), "quote": q,
                        "quote2": r.get("Other telling (stays)") or r.get("Shown on the page by") or "",
                        "what": r.get("Why it adds nothing") or r.get("Why it could go") or "",
                        "offer": "", "fix": r.get("Fix needed", ""), "words_saved": int(r["Words saved"] or 0),
                        "strength": r.get("Strength", ""), "_src": src,
                        "_keep": {"keep_case": r.get("Case for keeping", ""), "holds": r.get("Does the case hold", ""),
                                  "breaks": r.get("What breaks if cut", "")},
                        "test": {"fact": r.get("Test: fact", ""), "setup": r.get("Test: setup", ""),
                                 "orientation": r.get("Test: orientation", ""), "confusing": r.get("Test: confusing", ""),
                                 "weight": r.get("Test: weight", "")}})
    p = NOVEL / "cut-read-2026-11-29" / "cut-list-rows.json"
    if p.exists():
        for r in json.load(open(p)):
            if r.get("call") not in ("CUT", "TRIM"):
                continue
            first, last = r["first"], r["last"]
            hit = [i for i, l in enumerate(lines, 1) if first in l]
            if len(hit) != 1:
                out.append({"_bad": f"29 Nov cut list row {r['key']}: its first words are in the book {len(hit)} times at edit 501",
                            "quote": first, "kind": r["call"].lower(), "line": 0})
                continue
            ln = hit[0]
            para = lines[ln - 1]
            a = para.find(first)
            b = para.find(last, a)
            q2 = ""
            if b >= 0:
                q = para[a:b + len(last)]
            else:                                   # the span runs into the next paragraphs
                q = para[a:]
                end = next((i for i in range(ln + 1, min(ln + 12, len(lines)) + 1) if last in lines[i - 1]), None)
                q2 = lines[end - 1][:lines[end - 1].find(last) + len(last)] if end else ""
            out.append({"kind": "cut" if r["call"] == "CUT" else "trim", "line": ln, "quote": q, "quote2": q2,
                        "what": r.get("dep", ""), "offer": "", "fix": "", "words_saved": int(r.get("saved") or 0),
                        "strength": "", "_src": "the 29 Nov cut list (edit 494)", "test": {},
                        "_keep": {"keep_case": "", "holds": "", "breaks": ""},
                        "_note": ("trim: only part of the quoted span goes; the cut list says which: " if r["call"] == "TRIM" else "")
                                 + (f"the span runs on to: \"{q2[-60:]}\"" if q2 else "")})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("book")
    ap.add_argument("readers", nargs="+")
    ap.add_argument("--pdf", required=True)
    ap.add_argument("--map", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--gaps-out", required=True)
    ap.add_argument("--rejects")
    ap.add_argument("--keep-cases", action="append", default=[])
    ap.add_argument("--checks")
    ap.add_argument("--old", action="store_true")
    a = ap.parse_args()

    text = Path(a.book).read_text()
    lines = text.split("\n")
    pages = C.pdf_pages(a.pdf)
    wpp = len(text.split()) / max(1, len(pages))
    scenes = C.scene_index(a.book)
    safe = C.protected()
    quotes = C.sheet_quotes()
    src = H.trace(lines, 1, len(lines))
    heads = H.chapters(lines)
    wmap = {}
    for r in json.load(open(a.map)):
        wmap.setdefault(r["line"], []).append(r)
    keep = {}
    bad_evidence = 0
    for f in a.keep_cases:
        for k in json.load(open(f)):
            # a case rests on its quotes: each must stand on the line it gives (or once in the book)
            ev = k.get("evidence") or []
            ok = all((0 < int(e.get("line") or 0) <= len(lines) and e.get("quote", "") in lines[int(e["line"]) - 1])
                     or text.count(e.get("quote", "")) == 1 for e in ev)
            if not ok:
                bad_evidence += 1
                k = {**k, "holds": (k.get("holds") or "") + " (a quote it rests on is not in the book; not counted)",
                     "_unproved": True}
            keep[(int(k["line"]), k.get("quote") or k.get("cut") or "")] = k
    checks = {}
    if a.checks:
        for k in json.load(open(a.checks)):
            checks[(int(k["line"]), k["quote"])] = k

    def where(i):
        hs = [t for k, t in heads if k <= i]
        return hs[-1] if hs else "front"

    rejects, rows = [], []
    cands = []
    for f in a.readers:
        who = Path(f).stem
        for c in json.load(open(f)):
            c["_src"] = who
            cands.append(c)
    olds = old_rows(text, lines) if a.old else []
    for c in olds:
        if c.get("_bad"):
            rejects.append({**c, "rejected": c["_bad"]})
        else:
            cands.append(c)

    for c in cands:
        kind = (c.get("kind") or "").strip()
        if kind not in KINDS + ("trim",):
            rejects.append({**c, "rejected": f"unknown kind '{kind}'"})
            continue
        q, q2 = c.get("quote", ""), c.get("quote2", "") or ""
        ln, why = locate(text, lines, q, int(c.get("line") or 0))
        if not ln:
            rejects.append({**c, "rejected": why})
            continue
        ln2 = None
        if q2:
            parts = C.shown_parts(q2)           # a reader may give several, each with its line: 'words (L2077); more (L2080)'
            ln2, _w = locate(text, lines, parts[0] if parts else q2, int(c.get("line2") or 0))
            if not all(p in text for p in parts):
                rejects.append({**c, "rejected": "the second quote is not in the book word for word"})
                continue
        c["_ln"], c["_ln2"], c["_sp"] = ln, ln2, span(lines, ln, q)
        rows.append(c)

    # one row for the same words: both readers, or a reader and an earlier list
    merged = []
    for c in sorted(rows, key=lambda c: (c["_ln"], c["_sp"][1])):
        twin = next((m for m in merged if overlap(m["_sp"], c["_sp"]) and
                     (m["kind"] == c["kind"] or {m["kind"], c["kind"]} <= {"cut", "tell-shown", "trim"})), None)
        if twin:
            twin["_found"].add(c["_src"])
            if c.get("strength") == "clear" and twin.get("strength") != "clear":
                for k in ("what", "offer", "test", "fix", "strength", "quote2"):
                    if c.get(k):
                        twin[k] = c[k]
            if c.get("offer") and twin.get("offer") and c["offer"] != twin["offer"]:
                twin["_alt"] = c["offer"]
            if c.get("_keep") and not twin.get("_keep"):
                twin["_keep"] = c["_keep"]
            continue
        c["_found"] = {c["_src"]}
        merged.append(c)

    def found_by(s):
        readers = sorted(x for x in s if re.match(r"S\d\d-[ab]$", x))
        lists = sorted(x for x in s if not re.match(r"S\d\d-[ab]$", x))
        stretch = {x[:3] for x in readers}
        out = []
        if len(readers) >= 2 and len(stretch) == 1:
            out.append("both readers")
        elif readers:
            out.append("one reader")
        out += lists
        return "; ".join(out)

    opt_rows, gap_rows = [], []
    for c in merged:
        ln, q = c["_ln"], c["quote"]
        sc = scenes.get(ln, ("", where(ln), ""))
        head = sc[1] or where(ln)
        ch = C.chapter_no(head)
        flags = []
        if ch is not None and ch <= 10:
            flags.append("free sample (Ch 0 to 10)")
        if (ch is not None and ch >= 37) or head.startswith(("Epilogue", "About This Book", "Afterword", "Appendix")):
            flags.append("ending or back matter (lightest touch)")
        if sc[0] and sc[0] in safe:
            flags.append(f"inside problem scene #{sc[0]}")
        if c.get("_note"):
            flags.append(c["_note"])
        nq = C.norm(q)
        touches = sorted({f"{s}: {lab}" for s, lab, qq in quotes if qq in nq or (len(nq) >= 30 and nq in qq)})
        es = src.get(ln) or []
        if es:
            h, d, _s = H.commit_for(es[-1])
            edit = f"edit {es[-1]} ({h}, {d})" + (f"; edits on the line: {', '.join(map(str, es))}" if len(es) > 1 else "")
        else:
            edit = "v5 Doc (no logged edit on this line)"
        w = whose(wmap, lines, c["_sp"])
        page = C.page_of(pages, q) or C.page_in_paragraph(pages, lines[ln - 1], q)
        k = keep.get((ln, q)) or c.get("_keep") or {}
        ck = checks.get((ln, q), {})
        if c["kind"] != "tell-gap" and (k.get("holds") or "").strip() == "yes" and not k.get("_unproved"):
            rejects.append({**{x: y for x, y in c.items() if not x.startswith("_")},
                            "rejected": "the case for keeping the page as it is holds: " + (k.get("keep_case") or "")[:400],
                            "keep_evidence": k.get("evidence", [])})
            continue
        if ck.get("drop"):
            rejects.append({**{x: y for x, y in c.items() if not x.startswith("_")}, "rejected": ck["drop"]})
            continue
        t = c.get("test") or {}
        ws = c.get("words_saved")
        if ws in (None, "") and c["kind"] in ("cut", "tell-shown"):
            ws = len(q.split())
        ws = int(ws or 0)
        if c["kind"] == "tell-gap":
            gap_rows.append({"Page (V10, edit 501)": page, "Chapter": head, "Scene #": sc[0], "Line": ln,
                             "The telling words": q, "What is missing": c.get("offer", ""),
                             "Why": c.get("what", ""), "Strength": c.get("strength", ""),
                             "Found by": found_by(c["_found"]), "Whose words (record)": w,
                             "Edit and commit": edit, "Flags": "; ".join(flags), "CT's call": ""})
            continue
        offer = c.get("offer", "")
        if c["kind"] == "swap" and w.startswith("CT"):
            offer = f"(his line: his to approve or write) {offer}"
        opt_rows.append({
            "Page (V10, edit 501)": page, "Chapter": head, "Scene #": sc[0], "Line": ln, "Kind": c["kind"],
            "The words": q, "Second piece": c.get("quote2", ""), "Its line": c["_ln2"] or "",
            "What is wrong, or what they share": c.get("what", ""), "Offer": offer,
            "Another reader's offer": c.get("_alt", ""),
            "Test: fact": t.get("fact", ""), "Test: setup": t.get("setup", ""),
            "Test: orientation": t.get("orientation", ""), "Test: confusing": t.get("confusing", ""),
            "Test: weight": t.get("weight", ""),
            "The page after the cut": C.page_after(lines, ln, q) if c["kind"] in ("cut", "tell-shown") else "",
            "Fix needed": c.get("fix", ""), "Words saved": ws, "Large print pages": round(ws / wpp, 2),
            "Strength": c.get("strength", ""), "Found by": found_by(c["_found"]),
            "Whose words (record)": w, "Edit and commit": edit, "Flags": "; ".join(flags),
            "Sheets that quote it": "; ".join(touches), "Rulings that quote it": "; ".join(C.rulings_that_quote(q)),
            "Checked": ck.get("check", ""),
            "Case for keeping": k.get("keep_case", ""), "Does the case hold": k.get("holds", ""),
            "What breaks if cut": k.get("breaks", ""), "CT's call": "",
        })
    for name, rs in ((a.out, opt_rows), (a.gaps_out, gap_rows)):
        rs.sort(key=lambda r: (r["Line"],))
        for n, r in enumerate(rs, 1):
            r["#"] = n
        cols = ["#"] + [k for k in rs[0] if k != "#"] if rs else ["#"]
        with open(name, "w", newline="") as fh:
            wr = csv.DictWriter(fh, fieldnames=cols)
            wr.writeheader()
            wr.writerows(rs)
    if a.rejects:
        json.dump([{x: y for x, y in r.items() if not x.startswith("_")} | {"rejected": r["rejected"]} for r in rejects],
                  open(a.rejects, "w"), indent=1)
    by = {}
    for r in opt_rows:
        by.setdefault(r["Kind"], [0, 0])
        by[r["Kind"]][0] += 1
        by[r["Kind"]][1] += r["Words saved"]
    tot = sum(v[1] for v in by.values())
    print(f"wrote {a.out}: {len(opt_rows)} options (" + ", ".join(f"{k} {v[0]}, {v[1]} words" for k, v in sorted(by.items()))
          + f"); about {tot} words, {tot / wpp:.1f} large print pages ({wpp:.0f} words a page)")
    print(f"wrote {a.gaps_out}: {len(gap_rows)} places told and not shown; {len(rejects)} set aside "
          f"({sum(1 for r in rejects if r['rejected'].startswith('the case for keeping'))} because the case for keeping holds); "
          f"{bad_evidence} keep cases rest on a quote not in the book")


if __name__ == "__main__":
    main()
