"""Whose words each sentence of the book is, by the record. The map pass two works from.

    python3 manuscript/tools/book/whose_map.py OUT/book.txt BASE_READ.json --out MAP.json \
        [--annotate DIR --stretch NAME:FIRST-LAST ...]
    python3 manuscript/tools/book/whose_map.py entry 489      # one edit's entry in EDITS.md

CT, 29 Nov 2026, for pass two (manuscript/novel/CLAUDE-WORDS-PASS.md): "Claude's connective words that nothing later
leans on ... Not my words" and "If you cannot tell whose a line is, it is not a candidate." So before any reader
judges a line, this script says, for every sentence of the built book, where its words came from and what the record
says about whose they are. It finds and labels; it does not judge a cut.

For each sentence (a run of at least four words) it finds:
- the logged edit whose replacement text holds it (ops.py, edits 87 on), by shared five-word runs, the best match
  and, on a tie, the newest edit; a sentence that already stands in the base Doc word for word is old text the edit
  only carried along (a replaced span often takes its neighbours with it), and is read as base text;
- whether it is in CT's own Doc of 19 Nov (FINAL-StS-Manuscript.md), which counts as his (the rule of pass one);
- whether it is in the v5 Doc (the base), and if so whether an entry for edits 1 to 86 in EDITS.md quotes it, or the
  record of 23 and 24 Nov (manuscript/NOVEL-PROCESS-2026-11-23.md) does;
- whether its words are in CT's dictation as the record keeps it: his quoted words in EDITS.md, the CT-RULINGS files
  and the dictation files.

Then a label, from the record only:
- "CT": in his 19 Nov Doc, or in his dictation, or quoted in the edit's entry under his marks ([CT], "His", "CT's
  words", "word for word");
- "Claude": the edit's entry quotes it under Claude's marks ("Claude's", [Claude]), or the entry marks the edit's
  wording as Claude's and the sentence is not in his quoted words; for edits 1 to 86, the entry that quotes it is
  tagged [Claude]; for 23 and 24 Nov, the record quotes it outside "his call";
- "cannot tell": anything else. "cannot tell" is never a candidate.
Each label carries its evidence. A reader's candidate is checked against this map, and every row's evidence is read in
the entry before it goes in the dataset.
"""
import argparse, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
NOVEL = ROOT / "manuscript" / "novel"
sys.path.insert(0, str(HERE))
from ops import OPS
import history as H
from whose_words import doc_text

K = 5   # words in a run, for matching the book to the edits
Q = 4   # words in a run, for finding a quote of it in the record (shorter, so his short lines are found)


def norm_words(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"[*§]|\bH1 |\bC ", " ", s)
    return re.findall(r"[a-z0-9']+", s.lower())


def shingles(ws):
    return {" ".join(ws[i:i + K]) for i in range(max(1, len(ws) - K + 1))} if ws else set()


def ratio(sh, pool):
    return len(sh & pool) / len(sh) if sh else 0.0


def sentences(line):
    """Exact spans of a paragraph, split after . ! ? (and a closing quote), kept as they stand on the page."""
    out, pos = [], 0
    for m in re.finditer(r'[.!?]+["\')*]*(?=\s+|$)', line):
        end = m.end()
        out.append(line[pos:end].strip())
        pos = end
    rest = line[pos:].strip()
    if rest:
        out.append(rest)
    return [s for s in out if s]


def entries(edits_md):
    """{edit number: entry text} from EDITS.md: 87 on from 'New edits', 1 to 86 from 'Edits 1 to 86'."""
    lines = edits_md.split("\n")
    out = {}
    def grab(lo, hi, rng):
        cur, buf = None, []
        for l in lines[lo:hi]:
            m = re.match(r"^(\d{1,3})\. ", l)
            if m and int(m.group(1)) in rng:
                if cur is not None:
                    out.setdefault(cur, "\n".join(buf))
                cur, buf = int(m.group(1)), [l]
            elif l.startswith("## "):
                if cur is not None:
                    out.setdefault(cur, "\n".join(buf))
                cur, buf = None, []
            elif cur is not None:
                buf.append(l)
        if cur is not None:
            out.setdefault(cur, "\n".join(buf))
    i87 = next(i for i, l in enumerate(lines) if l.startswith("## New edits (from 87)"))
    i1 = next(i for i, l in enumerate(lines) if l.startswith("## Edits 1 to 86"))
    grab(i87, i1, range(87, 1000))
    grab(i1, len(lines), range(1, 87))
    return out


# Marks in an entry that open a stretch of whose words. Claude's: "Claude's wording", "Mine:", "Claude's, flagged",
# "[Claude", "Claude:". His: "[CT", "His:", "**CT's words**", "CT, 29 Nov:", "CT:". The book's older words: "The book's".
CL_MARK = re.compile(r"Claude's|\[Claude|\bClaude:|\bMine:|\bMine,|Claude wrote|Claude worded|by Claude|\bInvented")
CT_MARK = re.compile(r"\[CT\b|\bCT's|\bHis[,:]|\bhis words|word for word|\bCT, \d|\bCT:|\bCT \(|\bhis own|\bhis line|"
                     r"his call|he dictated|his dictation|\bCT said|\bCT asked|\bCT\b")
BOOK_MARK = re.compile(r"The book's|the book's words|kept from the book|from the book|as before|Book now")
GENERAL_CL = re.compile(r"Claude's wording(?!\s+for\s+his\s+\")|\bMine:|everything else|Claude's, flagged|Claude's join|"
                        r"joining words are Claude's|\[Claude|Claude's words|Claude's lines?\b|written by Claude|"
                        r"Everything new is Claude's|drafted by Claude|Claude's draft")


def tokens(text):
    t = text.lower().replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return [(m.group(0), m.start()) for m in re.finditer(r"[a-z0-9']+", t)]


class Entry:
    """An entry's words with their places, so a quote found in it can be traced to the mark before it."""
    def __init__(self, text):
        self.text = text
        self.toks = tokens(text)
        self.joined = " " + " ".join(w for w, _ in self.toks) + " "
        self.starts = []          # char offset in joined -> token index
        pos = 1
        for k, (w, _o) in enumerate(self.toks):
            self.starts.append(pos)
            pos += len(w) + 1

    def find(self, ws):
        """Original offsets where the word run ws stands in the entry."""
        key = " " + " ".join(ws) + " "
        out, j = [], self.joined.find(key)
        while j >= 0:
            # token index of j+1
            import bisect
            k = bisect.bisect_left(self.starts, j + 1)
            if k < len(self.toks):
                out.append(self.toks[k][1])
            j = self.joined.find(key, j + 1)
        return out

    def mixed_brackets(self):
        """[(start, end, text)] of each [...] that names both CT's words and Claude's (a note like "[the messages ...
        are CT's words; the teacher's introduction ... are Claude's]"). Inside one, the nearest mark says nothing about a
        quote; its clauses are read one by one instead."""
        if not hasattr(self, "_mixed"):
            self._mixed = []
            for m in re.finditer(r"\[[^\[\]]{10,1500}\]", self.text):
                b = m.group(0)
                if CL_MARK.search(b) and CT_MARK.search(b):
                    self._mixed.append((m.start(), m.end(), b))
        return self._mixed

    def mark_at(self, off):
        """The nearest mark before an offset: ('Claude'|'CT'|'book'|'mixed'|None, mark text)."""
        if not hasattr(self, "_marks"):
            ms = []
            for kind, rx in (("CT", CT_MARK), ("book", BOOK_MARK), ("Claude", CL_MARK)):
                ms += [(m.start(), kind == "Claude", kind, m.group(0)) for m in rx.finditer(self.text)]
            ms.sort()
            self._marks, self._pos = ms, [m[0] for m in ms]
        import bisect
        k = bisect.bisect_left(self._pos, off) - 1
        best = (None, "")
        if k >= 0:
            # on the same start, Claude's mark wins (the sort puts it last)
            best = (self._marks[k][2], self._marks[k][3])
            mp = self._marks[k][0]
            for b0, b1, b in self.mixed_brackets():
                if b0 <= mp < b1:
                    return "mixed", b[:60]
        # a quote followed at once by "is Claude's" or "are Claude's" belongs to Claude
        after = self.text[off:off + 400]
        m = re.search(r"\"\s*(?:\([^)]*\)\s*)?(?:is|are|was|were) (Claude's|his|CT's)", after)
        if m and m.start() < 300:
            return ("Claude" if m.group(1) == "Claude's" else "CT"), m.group(0)
        return best


def ct_quotes(*texts):
    """CT's quoted words as the record keeps them: text in double quotes within a little of a 'CT' mark."""
    pool = set()
    for t in texts:
        for m in re.finditer(r"\bCT\b[^\n\"]{0,80}?:?\s*\"", t):
            j = t.find('"', m.end())
            if j > m.end():
                pool |= shingles(norm_words(t[m.end():j]))
    return pool


RESIDUAL = re.compile(r"everything else|Everything new is Claude's|No new words of CT's|written by Claude|\[CT's beats\. Claude's wording|"
                      r"CT's beats(?:, | and )?(?:his )?(?:facts?|order)?[;.,]? Claude's wording|Claude's wording throughout")
HIS_WHOLE = re.compile(r"in his words|his words|word for word|his lines|CT's lines|his dialogue|his exchange|CT's words|"
                       r"\bHis[,:]|his order")
STEM = re.compile(r"(?:'s|ies|es|s|ed|ing|ly)$")


def cwords(text):
    return {STEM.sub("", w) for w in norm_words(text) if w not in H.STOP and len(w) > 3}


def segments(ent):
    """The entry cut at its marks: [(kind, text)], each stretch owned by the mark that opens it."""
    ms = []
    for kind, rx in (("CT", CT_MARK), ("Claude", CL_MARK)):     # "Book now" opens a quote, not a list
        ms += [(m.start(), kind) for m in rx.finditer(ent.text)]
    ms.sort()
    out = []
    mixed = ent.mixed_brackets()
    for k, (pos, kind) in enumerate(ms):
        if any(b0 <= pos < b1 for b0, b1, _b in mixed):
            continue
        end = ms[k + 1][0] if k + 1 < len(ms) else len(ent.text)
        out.append((kind, ent.text[pos:end]))
    for _b0, _b1, b in mixed:                 # each clause of a mixed note belongs to the mark inside it
        for clause in re.split(r";|(?<=\.)\s+(?=(?:Claude|CT|His|Mine)\b)", b.strip("[]")):
            cm, tm = CL_MARK.search(clause), CT_MARK.search(clause)
            if cm and tm:                       # two marks in one clause: cut it at the later one
                cut = max(cm.start(), tm.start())
                first, second = clause[:cut], clause[cut:]
                out.append(("Claude" if cm.start() < tm.start() else "CT", first))
                out.append(("CT" if cm.start() < tm.start() else "Claude", second))
            elif cm or tm:
                out.append(("Claude" if cm else "CT", clause))
    return out


def classify_in_entry(ws, ent, sent):
    """Whose a sentence is by its edit's entry: (whose, evidence).
    1. A run of its words quoted in the entry: the mark before the quote decides (his anywhere wins over Claude's).
    2. Not quoted: the entry's lists are read item by item; a sentence that shares two or more content words with an
       item listed as Claude's, and fewer with any item listed as his, is Claude's.
    3. Else, only an entry that says the rest is Claude's ("everything else", "Everything new is Claude's", "CT's
       beats. Claude's wording") makes it Claude's, and only if the entry does not also say his words are in it.
    4. Else cannot tell."""
    runs = [ws[i:i + Q] for i in range(0, max(1, len(ws) - Q + 1))] if len(ws) >= Q else [ws]
    kinds = {}
    for r in runs:
        for off in ent.find(r):
            kd, mk = ent.mark_at(off)
            kinds.setdefault(kd, set()).add(mk)
    kinds.pop(None, None)
    kinds.pop("mixed", None)        # a quote inside a note that names both: read its clauses below
    if kinds:
        if "CT" in kinds or "book" in kinds:
            if "Claude" in kinds:
                return "cannot tell", f"quoted in the entry both after a Claude mark ({sorted(kinds['Claude'])[0]}) and after another ({sorted(kinds.get('CT') or kinds.get('book'))[0]})"
            k = "CT" if "CT" in kinds else "book"
            return ("CT" if k == "CT" else "cannot tell"), f"quoted in the entry after the mark '{sorted(kinds[k])[0]}'"
        if "Claude" in kinds:
            return "Claude", f"quoted in the entry after the mark '{sorted(kinds['Claude'])[0]}'"
        return "cannot tell", "quoted in the entry with no mark before it"
    cw = cwords(sent)
    best = {"Claude": (0, ""), "CT": (0, ""), "book": (0, "")}
    for kind, seg in segments(ent):
        for item in re.split(r"[;\n]|, (?=the |her |his |a |an |that |what )", seg):
            n = len(cw & cwords(item))
            if n > best[kind][0]:
                best[kind] = (n, item.strip()[:90])
    c, h = best["Claude"][0], max(best["CT"][0], best["book"][0])
    if c >= 2 and h >= 2:
        return "cannot tell", f"not quoted plainly; it matches items the entry gives to both: Claude's '{best['Claude'][1][:50]}' and his '{(best['CT'] if best['CT'][0] >= best['book'][0] else best['book'])[1][:50]}'"
    if c >= 2 and c > h:
        return "Claude", f"not quoted; it matches an item the entry lists as Claude's: '{best['Claude'][1]}'"
    if h >= 2 and h >= c:
        return "cannot tell", f"not quoted; it matches an item the entry gives as his or the book's: '{(best['CT'] if best['CT'][0] >= best['book'][0] else best['book'])[1]}'"
    g = RESIDUAL.search(ent.text)
    if g and not (HIS_WHOLE.search(ent.text) and not re.search(r"everything else|Everything new is Claude's|No new words of CT's", ent.text)):
        return "Claude", f"not quoted as his; the entry says '{g.group(0)}'"
    return "cannot tell", "not quoted, not matched to a listed item, and the entry does not say the rest is Claude's"


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "entry":      # print one edit's entry: whose_map.py entry 489
        print(entries((NOVEL / "EDITS.md").read_text()).get(int(sys.argv[2]), "no entry found"))
        return
    ap = argparse.ArgumentParser()
    ap.add_argument("book")
    ap.add_argument("base_read")
    ap.add_argument("--out", required=True)
    ap.add_argument("--annotate", help="folder for one annotated text per stretch")
    ap.add_argument("--stretch", action="append", default=[], help="NAME:FIRSTLINE-LASTLINE")
    a = ap.parse_args()

    lines = Path(a.book).read_text().split("\n")
    edits_md = (NOVEL / "EDITS.md").read_text()
    ent = entries(edits_md)
    fw = norm_words((NOVEL / "FINAL-StS-Manuscript.md").read_text())
    vw = norm_words(doc_text(a.base_read))
    final, v5 = shingles(fw), shingles(vw)
    final_join, v5_join = " " + " ".join(fw) + " ", " " + " ".join(vw) + " "
    process = (ROOT / "manuscript" / "NOVEL-PROCESS-2026-11-23.md").read_text()
    PROC = Entry(process)

    def PROC_mark(off):
        """His marks in the 23 Nov record: his call, His, he dictated, Christopher, CT."""
        best = (None, "", -1)
        for kind, rx in (("CT", re.compile(r"his call|\bHis\b|\bhis\b|[Hh]e dictated|Christopher|\bCT\b")),
                         ("Claude", re.compile(r"Claude"))):
            for m in rx.finditer(process, max(0, off - 500), off):
                if m.start() > best[2]:
                    best = (kind, m.group(0), m.start())
        return best[0], best[1]
    dict_texts = [p.read_text() for p in sorted(NOVEL.glob("CT-RULINGS-*.md"))] + \
                 [p.read_text() for p in sorted(NOVEL.glob("dictation-*.md"))]
    ct_pool = ct_quotes(edits_md, *dict_texts)
    for t in dict_texts:                       # the rulings files' blockquotes are his dictation whole
        for blk in re.findall(r"^> (.+)$", t, re.M):
            ct_pool |= shingles(norm_words(blk))

    # replacement text of each edit, and an index from a run of words to the edits that hold it
    rep = {}
    for e, _f, r in OPS:
        if r:
            rep.setdefault(e, set()).update(shingles(norm_words(r)))
    rep_join = {}
    for e, _f, r in OPS:
        if r:
            rep_join[e] = rep_join.get(e, " ") + " ".join(norm_words(r)) + " "
    index = {}
    for e, sh in rep.items():
        for x in sh:
            index.setdefault(x, set()).add(e)
    ent_sh = {e: shingles(norm_words(t)) for e, t in ent.items()}
    E = {e: Entry(t) for e, t in ent.items()}
    draft_heads = {}                           # edit -> the header of the drafts file logged as that edit
    for f in sorted((NOVEL / "drafts").glob("*.md")):
        head = "\n".join(f.read_text().split("\n")[:12])
        for n in re.findall(r"logged as edits? (\d+)", head):
            draft_heads[int(n)] = head
    ct4 = set()                                # four-word runs of every quote the record gives as his
    for t in [edits_md] + dict_texts:
        en = Entry(t)
        for m in re.finditer(r'"([^"\n]{8,}?)"', t.replace("“", '"').replace("”", '"')):
            kd, _mk = en.mark_at(m.start())
            if kd == "CT":
                w = norm_words(m.group(1))
                ct4 |= {" ".join(w[i:i + Q]) for i in range(max(1, len(w) - Q + 1))}
    for t in dict_texts:
        for blk in re.findall(r"^> (.+)$", t, re.M):
            w = norm_words(blk)
            ct4 |= {" ".join(w[i:i + Q]) for i in range(max(1, len(w) - Q + 1))}
    nv = NOVEL / "next-version-scenes-2026-11-26.md"        # his dictated scenes of 26 and 27 Nov, "His words, as sent"
    if nv.exists():
        t = nv.read_text()
        for m in re.finditer(r"^### [^\n]*[Hh]is words[^\n]*\n(.*?)(?=^### |^## |\Z)", t, re.M | re.S):
            if "draft" in m.group(0).split("\n")[0].lower():
                continue
            w = norm_words(m.group(1))
            ct4 |= {" ".join(w[i:i + Q]) for i in range(max(1, len(w) - Q + 1))}
        for b in re.findall(r"\*\*(.+?)\*\*", t, re.S):
            w = norm_words(b)
            if len(w) >= 2:
                ct4 |= {" ".join(w[i:i + Q]) for i in range(max(1, len(w) - Q + 1))}
    for f in sorted((NOVEL / "drafts").glob("*.md")):      # the chapter drafts set his words in bold
        for b in re.findall(r"\*\*(.+?)\*\*", f.read_text(), re.S):
            w = norm_words(b)
            if len(w) >= 2:
                ct4 |= {" ".join(w[i:i + Q]) for i in range(max(1, len(w) - Q + 1))}
    heads = H.chapters(lines)

    def chapter(i):
        hs = [t for k, t in heads if k <= i]
        return hs[-1] if hs else "front"

    rows = []
    for i, l in enumerate(lines, 1):
        for s in sentences(l):
            ws = norm_words(s)
            if len(ws) < 4:
                continue
            sh = shingles(ws)
            cand = {}
            if len(ws) < K:
                key = " " + " ".join(ws) + " "
                cand = {e: len(sh) for e, j in rep_join.items() if key in j}
            for x in sh:
                for e in index.get(x, ()):
                    cand[e] = cand.get(e, 0) + 1
            best = max(cand, key=lambda e: (cand[e], e)) if cand else None
            best_r = cand[best] / len(sh) if best else 0.0
            r_final, r_v5 = ratio(sh, final), ratio(sh, v5)
            q4 = {" ".join(ws[i:i + Q]) for i in range(max(1, len(ws) - Q + 1))}
            r_ct = max(ratio(sh, ct_pool), ratio(q4, ct4))
            if len(ws) < K:
                key = " " + " ".join(ws) + " "
                r_final, r_v5 = float(key in final_join), float(key in v5_join)
            row = {"line": i, "chapter": chapter(i), "text": s, "words": len(s.split())}
            touched = sorted(e for e in cand if cand[e] / len(sh) >= 0.3)
            if r_final >= 0.8:
                row.update(origin="CT's Doc of 19 Nov", whose="CT", evidence=f"in FINAL-StS-Manuscript.md ({r_final:.0%} of its runs)")
            elif r_ct >= 0.5:
                row.update(origin=f"edit {best}" if best_r >= 0.5 else "v5 Doc", whose="CT",
                           evidence=f"in his dictation as the record keeps it ({r_ct:.0%} of its runs)")
            elif best and best_r >= 0.5 and r_v5 < 0.8:      # in the base Doc already: the edit only carried it
                e = best
                row["origin"] = f"edit {e}"
                if e not in E:
                    row.update(whose="cannot tell", evidence=f"edit {e} has no entry found in EDITS.md")
                else:
                    w, ev = classify_in_entry(ws, E[e], s)
                    hd = draft_heads.get(e, "")
                    if w == "cannot tell" and "not quoted, not matched" in ev and re.search(r"Everything new is Claude's|No new words of CT's", hd):
                        w, ev = "Claude", "not quoted; its drafts file says \"Everything new is Claude's\" for this edit"
                    row.update(whose=w, evidence=f"edit {e}: {ev}")
            elif r_v5 >= 0.8:
                row["origin"] = "v5 Doc"
                hits = [(ratio(sh, ent_sh[e]), e) for e in ent if e <= 86]
                q, e = max(hits) if hits else (0, None)
                if q >= 0.6:
                    tag = re.findall(r"\[(CT|Claude)[^\]]*\]", ent[e])
                    whose = "Claude" if tag and all(x == "Claude" for x in tag) else "CT" if tag and all(x == "CT" for x in tag) else "cannot tell"
                    row.update(whose=whose, evidence=f"edit {e} (1 to 86) quotes it; its tags: {', '.join(tag) or 'none'}")
                elif ratio(sh, shingles(norm_words(process))) >= 0.6:
                    offs = PROC.find(ws[:Q])
                    kd, mk = PROC_mark(offs[0]) if offs else (None, "")
                    whose = "CT" if kd == "CT" or not offs else "Claude"
                    whose = "cannot tell" if not offs else whose
                    row.update(whose=whose, evidence="quoted in NOVEL-PROCESS-2026-11-23.md" + (f" after '{mk}'" if mk else ", no mark before it (the record: everything not his call is Claude's)"))
                else:
                    row.update(whose="cannot tell", evidence="in the v5 Doc, not in his 19 Nov Doc, and no entry or record quotes it (the 20 to 24 Nov work)")
            else:
                row.update(origin="mixed", whose="cannot tell",
                           evidence=f"partly from edits {touched or [best]} and partly older text; best edit match {best_r:.0%}")
            row["touched_by"] = touched
            rows.append(row)

    json.dump(rows, open(a.out, "w"), indent=0)
    tot = {}
    for r in rows:
        tot.setdefault(r["whose"], [0, 0])
        tot[r["whose"]][0] += 1
        tot[r["whose"]][1] += r["words"]
    print(f"wrote {a.out}: {len(rows)} sentences; " + "; ".join(f"{k} {v[0]} ({v[1]:,} words)" for k, v in sorted(tot.items())))

    if a.annotate:
        d = Path(a.annotate)
        d.mkdir(parents=True, exist_ok=True)
        by_line = {}
        for r in rows:
            by_line.setdefault(r["line"], []).append(r)
        tag = {"CT": "CT", "Claude": "CLAUDE", "cannot tell": "?"}

        def shown(r):
            return r["whose"] == "Claude" or (r["whose"] == "cannot tell" and r["origin"].startswith("edit"))
        for spec in a.stretch:
            name, rng = spec.split(":")
            lo, hi = map(int, rng.split("-"))
            out = []
            for i in range(lo, min(hi, len(lines)) + 1):
                l = lines[i - 1]
                out.append(f"L{i}: {l}")
                for r in by_line.get(i, []):
                    if r["whose"] == "Claude":
                        out.append(f"      [CLAUDE | {r['origin']} | {r['evidence']}] {r['text']}")
                    elif shown(r):
                        out.append(f"      [CHECK | {r['origin']} | the map cannot tell] {r['text']}")
                if any(shown(r) for r in by_line.get(i, [])):
                    out.append("")
            (d / f"{name}.txt").write_text("\n".join(out) + "\n")
        print(f"annotated {len(a.stretch)} stretches in {d}")


if __name__ == "__main__":
    main()
