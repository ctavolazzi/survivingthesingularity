"""The history behind the page: which logged edit put each paragraph there, when, and what else says the same thing.

    python3 manuscript/tools/book/history.py OUT/book.txt --ch 17 [--to 26] [--pairs-only] [--min 0.34] [--out FILE.md]

CT, 29 Nov 2026, starting the repeat pass: "let's use commits to help decide what to cut as we review the text like
this systematically." So each paragraph of a chapter is traced to the edits whose replacement text is in it (ops.py),
and each edit to the commit that first logged it (git log -S on ops.py, under its path now and the path it had until 29 Nov, manuscript/tools/edits-v6/ops.py). A paragraph no edit reaches is from the v5
Doc (which already holds CT's edits 1 to 86 as suggestions, so "v5 Doc" does not mean "older text": check EDITS.md).

Then it pairs paragraphs that say much the same thing (shared content words), across the chapters asked for, and
marks the pairs where the later telling came in with a later edit than the earlier one. A repeat often starts that
way: a new scene or a moved line tells something the page already had, and nothing took the first telling out.

It only finds. It does not say whose words a line is (run whose_words.py and read the entry in EDITS.md), and it does
not judge a repeat: the test in manuscript/novel/REPEAT-PASS.md does.
"""
import argparse, re, subprocess, sys
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path.insert(0, str(HERE))
from ops import OPS

STOP = set("""a an the and or but if then so of to in on at by for with from into onto over under up down out off as
is was were be been being am are it its it's he him his she her hers they them their theirs we us our you your i me my
mine this that these those there here what which who whom whose when where why how not no nor all any some one two
had has have do did does done would could should will can just like than too very more most much many such only own
said says say get got go went come came back still again even about around through after before while because
""".split())


def words(s):
    return re.findall(r"[a-z][a-z']+", s.lower())


def content(s):
    return {w for w in words(s) if w not in STOP and len(w) > 2}


def chapters(lines):
    """[(start line, title)] for each heading line, numbered from 1."""
    pat = r"^(Chapter \d+:|Meanwhile$|Pondwater$|Epilogue$|Act (One|Two|Three|Four):|About This Book$|Afterword$|Appendix$)"
    heads = []
    for i, l in enumerate(lines, 1):
        nxt = lines[i] if i < len(lines) else ""
        # The contents page lists the headings one after another; a real heading is followed by text.
        if re.match(pat, l) and not re.match(pat, nxt) and nxt.strip():
            heads.append((i, l))
    return heads


def span_for(lines, first, last):
    heads = chapters(lines)
    def num(t):
        m = re.match(r"Chapter (\d+):", t)
        return int(m.group(1)) if m else None
    start = end = None
    for k, (i, t) in enumerate(heads):
        n = num(t)
        if n == first and start is None:
            start = i
        if start is not None and n is not None and n > last:
            end = i - 1
            break
    if start is None:
        sys.exit(f"no Chapter {first}")
    return start, end or len(lines)


def chunks(text, n=8):
    """Runs of n words from a replacement, plain (no markup), to look for in the book."""
    t = re.sub(r"[*§]|H1 |C ", " ", text)
    out = []
    for para in t.split("\n"):
        w = para.split()
        if len(w) < n:
            if len(w) >= 4:
                out.append(" ".join(w))
            continue
        for k in range(0, len(w) - n + 1, n):
            out.append(" ".join(w[k:k + n]))
    return out


@lru_cache(maxsize=None)
def commit_for(edit):
    """The first commit that logged this edit's row in ops.py: (hash, date, subject)."""
    try:
        r = subprocess.run(["git", "log", "--reverse", "--format=%h|%ad|%s", "--date=format:%d %b %H:%M",
                            f"-S({edit},", "--", "manuscript/tools/book/ops.py", "manuscript/tools/edits-v6/ops.py"],
                           cwd=ROOT, capture_output=True, text=True, timeout=60)
        first = r.stdout.strip().splitlines()
        if first:
            h, d, s = first[0].split("|", 2)
            return h, d, s
    except Exception:
        pass
    return "", "", ""


def trace(lines, start, end):
    """{line number: sorted edits whose replacement text is on that line}."""
    found = {}
    rows = [(e, chunks(rep)) for e, _find, rep in OPS if rep]
    for i in range(start, end + 1):
        l = lines[i - 1]
        if len(l.split()) < 4:
            continue
        hits = set()
        for e, cs in rows:
            for c in cs:
                if c in l:
                    hits.add(e)
                    break
        found[i] = sorted(hits)
    return found


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("book")
    ap.add_argument("--ch", type=int, required=True)
    ap.add_argument("--to", type=int)
    ap.add_argument("--min", type=float, default=0.2, help="share of their rare words two paragraphs must share")
    ap.add_argument("--shared", type=int, default=4, help="rare words two paragraphs must share")
    ap.add_argument("--pairs-only", action="store_true")
    ap.add_argument("--out")
    a = ap.parse_args()
    lines = Path(a.book).read_text().split("\n")
    start, end = span_for(lines, a.ch, a.to or a.ch)
    src = trace(lines, start, end)
    heads = {i: t for i, t in chapters(lines)}

    def where(i):
        h = max(k for k in heads if k <= i)
        return heads[h].split(":")[0]

    def source(i):
        es = src.get(i) or []
        if not es:
            return "v5 Doc"
        last = es[-1]
        h, d, _s = commit_for(last)
        more = f", reworked by {len(es)} edits" if len(es) > 1 else ""
        return f"edit {last} ({h}, {d}){more}"

    out = [f"# History: Chapter {a.ch}" + (f" to {a.to}" if a.to else ""), "",
           f"Built text: `{a.book}`, lines {start} to {end}. Each paragraph's source is the newest logged edit whose "
           "words are in it, and the commit that first logged that edit.", ""]
    if not a.pairs_only:
        out += ["## Paragraphs", "", "| Line | Where | Words | Source | Opens with |", "|---|---|---|---|---|"]
        for i in range(start, end + 1):
            l = lines[i - 1]
            if len(l.split()) < 4:
                continue
            out.append(f"| {i} | {where(i)} | {len(l.split())} | {source(i)} | {l[:60].replace('|', '/')} |")
        out.append("")

    paras = [(i, content(lines[i - 1])) for i in range(start, end + 1) if len(lines[i - 1].split()) >= 12]
    # Count only the words that are rare in this stretch: a name or "looked" says nothing about a repeat.
    df = {}
    for _i, c in paras:
        for w in c:
            df[w] = df.get(w, 0) + 1
    rare = max(3, len(paras) // 25)
    pairs = []
    for x in range(len(paras)):
        i, ci = paras[x]
        ri = {w for w in ci if df[w] <= rare}
        for y in range(x + 1, len(paras)):
            j, cj = paras[y]
            rj = {w for w in cj if df[w] <= rare}
            common = ri & rj
            if len(common) < a.shared or not ri or not rj:
                continue
            share = len(common) / min(len(ri), len(rj))
            if share >= a.min:
                pairs.append((share, i, j, sorted(common)))
    pairs.sort(reverse=True)
    out += ["## Paragraphs that share most of their words", "",
            "A later edit telling what an earlier paragraph already told is marked LATER. Read both before judging.", "",
            "| Share | First | Again | Later edit? | Words they share |", "|---|---|---|---|---|"]
    for share, i, j, common in pairs:
        ei, ej = (src.get(i) or [0]), (src.get(j) or [0])
        later = "LATER" if max(ej) > max(ei) else ""
        out.append(f"| {share:.2f} | {i} ({where(i)}, {source(i)}) | {j} ({where(j)}, {source(j)}) | {later} | "
                   f"{', '.join(common[:14])} |")
    if not pairs:
        out.append("| | none at this threshold | | | |")
    text = "\n".join(out) + "\n"
    if a.out:
        Path(a.out).write_text(text)
        print(f"wrote {a.out}: {len(pairs)} pairs")
    else:
        print(text)


if __name__ == "__main__":
    main()
