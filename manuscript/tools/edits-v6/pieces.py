"""Break any stretch of the book into its pieces and write them as a spreadsheet.

    python3 manuscript/tools/edits-v6/pieces.py OUT/v6.txt --ch 17              the chapter, scene by scene
    python3 manuscript/tools/edits-v6/pieces.py OUT/v6.txt --ch 17 --by beat    the chapter, beat by beat
    python3 manuscript/tools/edits-v6/pieces.py OUT/v6.txt --scene 17.3         one scene (chapter.scene), beat by beat
    python3 manuscript/tools/edits-v6/pieces.py OUT/v6.txt --act 2              a part of the book, chapter by chapter
    python3 manuscript/tools/edits-v6/pieces.py OUT/v6.txt --book               the whole book, chapter by chapter
    python3 manuscript/tools/edits-v6/pieces.py OUT/v6.txt --person Grace       every scene a person is in
    python3 manuscript/tools/edits-v6/pieces.py OUT/v6.txt --lines 1742-1862    any stretch, beat by beat
        [--by act|chapter|scene|beat]   [--name a-slug]   [--notes FILE.csv]   [--out FILE.csv]

Written 29 Nov 2026 from the sheet made by hand for the second Sunday in Chapter 17
(`ch17-sunday-pieces-2026-11-29.csv`). This does the same for any stretch.

What the code fills in for every piece (counted from the built text and the sheets, never judged):
  words and share; the line it starts on; its first and last words; who is named and who speaks, with how many
  lines each (a rough count: the page does not tag every line of talk); how much of it is talk; how many questions are asked; which logged edits have words in it and the
  newest of them; and, for a scene, its row in the scene sheet (when, what happens, what turns) and its scores
  on the rising and falling map. A scene that is not in the scene sheet is marked as new or changed.
  With --person: the lines and words that person speaks, their share of the talk, who they talk with, and their
  first and last line in each scene.

What stays a judgment, and where it lives: "What it does", "Give or keep", "CT's words and beats", "Already in the
book", "Claude's wording" and "Invented by Claude, for CT to rule" come from a notes file, one row for each piece,
matched by the piece's opening words ("Starts with"). The notes file is kept between runs, so a rebuild of the book
does not lose them. For beats, the notes file is also where the cuts are: each row starts a piece. With no notes
file the tool cuts beats by a plain rule (a move in place or time, or a long paragraph of narration after talk) and
writes a starter notes file to edit.

Output: manuscript/novel/pieces/NAME.csv, with a total row for each group, and NAME-notes.csv beside it.
"""
import csv, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
NOVEL = HERE.parents[1] / "novel"
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / "edits-v5"))
from story_checks import PEOPLE_C, WOMEN, NAME_RE, QUOTE     # the book's cast, and how a line of talk is given a speaker

SECTION = re.compile(r"^(Chapter \d+: .*|Meanwhile|Pondwater|Epilogue)$")
STOP = ("About This Book", "Afterword", "Appendix", "Thank You")
JUDGED = ["What it does", "Give or keep", "CT's words and beats", "Already in the book", "Claude's wording",
          "Invented by Claude, for CT to rule"]
MOVE = re.compile(r"^(After |Afterward|Outside|Inside |Back (?:at|in|on) |On the way|Later|That (?:night|evening|afternoon|morning|week|Sunday|Friday)"
                  r"|The next |Two days later|A few days later|By the time|When they |She took him|They walked|They went|They drove|They got|In the kitchen"
                  r"|At (?:dinner|the far|the last)|On his |Up at |Out (?:by|at|in) |Halfway )")


def norm(s):
    return " ".join(s.replace("\xa0", " ").split())


def newest(pattern):
    hits = sorted(NOVEL.glob(pattern))
    return hits[-1] if hits else None


def read_csv(path):
    if not path or not Path(path).exists():
        return []
    with open(path, newline="") as f:
        return [{(k or "").strip(): (v or "").strip() for k, v in r.items()} for r in csv.DictReader(f)]


def load_book(path):
    """Every scene of the body: dict(act, head, ch, n, first (line number, from 1), paras [(line number, text)])."""
    lines = Path(path).read_text().split("\n")
    start = [i for i, l in enumerate(lines) if l == "Act One: The Bar"][-1]      # the first one is the contents list
    out, act, head, last_ch, n, buf = [], None, None, "", 0, []

    def flush():
        nonlocal buf, n
        if head and buf:
            n += 1
            m = re.match(r"Chapter (\d+)", head)
            out.append({"act": act, "head": head, "ch": int(m.group(1)) if m else None, "n": n,
                        "first": buf[0][0], "paras": buf})
        buf = []

    for i in range(start, len(lines)):
        l = lines[i]
        if l in STOP:
            break
        if SECTION.match(l):
            flush()
            if l.startswith("Chapter"):
                last_ch = l.split(":")[0]
            head, n = ("Meanwhile (after %s)" % last_ch if l == "Meanwhile" else l), 0
        elif l.startswith("Act ") and len(l) < 40:
            flush()
            act, head = l, None
        elif not l.strip() or l.strip() == "[picture]":
            if not l.strip():
                flush()
        elif head:
            buf.append((i + 1, l))
    flush()
    return out


def speakers(paras):
    """Who says each paragraph of talk (None for narration, '?' when the page does not say). The rule is the one
    story_checks.py uses: a name in the narration of the line; else she or he; else the other of two trading lines."""
    last, prev2, last_g, out = None, None, {"f": None, "m": None}, []
    pov = any("Elijah" in t for _, t in paras)
    for _, t in paras:
        t = norm(t)
        narr = QUOTE.sub(" ", t) if '"' in t else t
        found = [PEOPLE_C[m.group(0)] for m in NAME_RE.finditer(narr)]
        who = None
        if '"' in t:
            pro = re.search(r"\b(she|her|he|his|him)\b", narr, flags=re.I)
            if found:
                who = found[0]
            elif pro and pro.group(1).lower() in ("she", "her") and last_g["f"]:
                who = last_g["f"]
            elif pro and pro.group(1).lower() in ("he", "his", "him") and (pov or last_g["m"]):
                who = "Elijah" if pov else last_g["m"]
            elif last and prev2 and last != prev2:
                who = prev2
            else:
                who = "?"
            if who != "?" and who != last:
                prev2, last = last, who
        for w in found:
            last_g["f" if w in WOMEN else "m"] = w
        out.append(who)
    return out


def edit_fragments():
    """[(edit number, a run of words that edit put in the book)] from the check rows, so a piece can say which
    logged edits have words in it."""
    try:
        from checks import C
    except Exception:
        return []
    out = []
    for row in C:
        n, there = row[0], row[2]
        for s in there:
            for frag in re.split(r"\n|\[break\]", s):
                frag = norm(frag)
                if len(frag) >= 25:
                    out.append((n, frag))
    return out


def facts(paras, who, frags, person=None):
    """Everything counted about one piece."""
    text = " ".join(norm(t) for _, t in paras)
    words = len(text.split())
    talk = sum(len(q.split()) for _, t in paras for q in QUOTE.findall(norm(t)))
    named = []
    for _, t in paras:
        narr = QUOTE.sub(" ", norm(t))
        for m in NAME_RE.finditer(narr):
            p = PEOPLE_C[m.group(0)]
            if p not in named:
                named.append(p)
    count = {}
    for w in who:
        if w:
            count[w] = count.get(w, 0) + 1
    spoke = ", ".join(f"{w} {c}" for w, c in sorted(count.items(), key=lambda x: -x[1]))
    edits = sorted({n for n, f in frags if f in text})
    d = {"Words": words, "Line in the built book": paras[0][0],
         "Opens with": " ".join(text.split()[:9]) + " …", "Closes with": "… " + " ".join(text.split()[-9:]),
         "People named": ", ".join(named), "Who speaks (lines)": spoke,
         "Talk, share of the words": f"{100 * talk / words:.0f}%" if words else "",
         "Questions asked": sum(q.count("?") for _, t in paras for q in QUOTE.findall(norm(t))),
         "Edits with words here": ", ".join(str(n) for n in edits), "Newest edit here": edits[-1] if edits else ""}
    if person:
        mine = [(t, w) for (_, t), w in zip(paras, who) if w == person]
        said = [q.strip('"') for t, _ in mine for q in QUOTE.findall(norm(t))]
        mw = sum(len(q.split()) for q in said)
        others = [w for w in count if w not in (person, "?")]
        d.update({f"Lines {person} speaks": len(mine), f"Words {person} speaks": mw,
                  f"{person}'s share of the talk": f"{100 * mw / talk:.0f}%" if talk else "",
                  "Talks with": ", ".join(others),
                  f"{person}'s first line": (said[0][:110] if said else ""), f"{person}'s last line": (said[-1][:110] if said else "")})
    return d


def cut_beats(paras, who, starts=None):
    """Split paragraphs into beats. With starts (opening words from the notes file) cut exactly there; else by rule."""
    cuts = [0]
    if starts:
        for i, (_, t) in enumerate(paras):
            if i and any(norm(t).replace("*", "").startswith(s) for s in starts):
                cuts.append(i)
    else:
        size = 0
        for i, (_, t) in enumerate(paras):
            n = len(t.split())
            if i and size >= 80 and (MOVE.match(t) or (who[i] is None and n >= 45 and who[i - 1] is not None)):
                cuts.append(i); size = 0
            size += n
    cuts = sorted(set(cuts)) + [len(paras)]
    return [(cuts[k], cuts[k + 1]) for k in range(len(cuts) - 1)]


def main():
    a = sys.argv[1:]
    if not a or a[0].startswith("--"):
        sys.exit(__doc__)
    def opt(name, default=None):
        return a[a.index(name) + 1] if name in a and a.index(name) + 1 < len(a) else default
    book = load_book(a[0])
    frags = edit_fragments()
    sheet = {norm(re.sub(r"\s*\.\.\.$", "", r["Opens with"])): r for r in read_csv(newest("scene-sheet-2*.csv")) if r.get("Opens with")}
    scores = {r["#"]: r for r in read_csv(newest("rising-falling-2*.csv"))}
    acts = list(dict.fromkeys(s["act"] for s in book))
    person = opt("--person")
    if person and person not in set(PEOPLE_C.values()):
        sys.exit(f"{person} is not in the cast list (story_checks.py, PEOPLE_C): " + ", ".join(sorted(set(PEOPLE_C.values()))))

    # which scenes, and the default unit
    if "--book" in a:
        chosen, by, name = book, "chapter", "book"
    elif opt("--act"):
        k = opt("--act")
        act = acts[int(k) - 1] if k.isdigit() else next(x for x in acts if x and k.lower() in x.lower())
        chosen, by, name = [s for s in book if s["act"] == act], "chapter", re.sub(r"\W+", "-", act.lower()).strip("-")
    elif opt("--ch"):
        lo, _, hi = opt("--ch").partition("-")
        lo, hi = int(lo), int(hi or lo)
        chosen, by, name = [s for s in book if s["ch"] is not None and lo <= s["ch"] <= hi], "scene", f"ch{opt('--ch')}"
    elif opt("--scene"):
        c, _, n = opt("--scene").partition(".")
        chosen, by, name = [s for s in book if s["ch"] == int(c) and s["n"] == int(n)], "beat", f"ch{c}-scene{n}"
    elif opt("--lines"):
        lo, _, hi = opt("--lines").partition("-")
        lo, hi = int(lo), int(hi)
        chosen = []
        for s in book:
            keep = [(i, t) for i, t in s["paras"] if lo <= i <= hi]
            if keep:
                chosen.append(dict(s, paras=keep, first=keep[0][0]))
        by, name = "beat", f"lines-{lo}-{hi}"
    elif person:
        chosen, by, name = book, "scene", "person-" + person.lower().replace(" ", "-")
    else:
        sys.exit("say what to break down: --book, --act, --ch, --scene, --lines or --person")
    default_by = by
    by = opt("--by", by)
    if person:      # only the scenes the person speaks in or is named in
        def has(s):
            return person in speakers(s["paras"]) or any(
                PEOPLE_C[m.group(0)] == person for _, t in s["paras"] for m in NAME_RE.finditer(QUOTE.sub(" ", norm(t))))
        chosen = [s for s in chosen if has(s)]
        if not name.startswith("person-"):
            name += "-" + person.lower().replace(" ", "-")
    if not chosen:
        sys.exit("nothing in the book matches that")
    if by != default_by:
        name += f"-by-{by}"
    name = opt("--name", name)
    outdir = NOVEL / "pieces"
    outdir.mkdir(exist_ok=True)
    out_path = Path(opt("--out", outdir / f"{name}.csv"))
    notes_path = Path(opt("--notes", outdir / f"{name}-notes.csv"))
    notes = read_csv(notes_path)
    note_by = {norm(r["Starts with"]): r for r in notes if r.get("Starts with")}

    # build the pieces: (group, label, paras, who, scene or None)
    pieces = []
    if by == "act":
        for act in dict.fromkeys(s["act"] for s in chosen):
            ps = [p for s in chosen if s["act"] == act for p in s["paras"]]
            pieces.append(("The book", act or "(no act)", ps, [w for s in chosen if s["act"] == act for w in speakers(s["paras"])], None))
    elif by == "chapter":
        for head in dict.fromkeys(s["head"] for s in chosen):
            ss = [s for s in chosen if s["head"] == head]
            pieces.append((ss[0]["act"] or "", head, [p for s in ss for p in s["paras"]], [w for s in ss for w in speakers(s["paras"])], ss))
    elif by == "scene":
        for s in chosen:
            pieces.append((s["head"], f"{s['head'].split(':')[0]}, scene {s['n']}", s["paras"], speakers(s["paras"]), [s]))
    else:
        starts = [k for k in note_by] if note_by else None
        for s in chosen:
            who = speakers(s["paras"])
            for lo, hi in cut_beats(s["paras"], who, starts):
                pieces.append((f"{s['head'].split(':')[0]}, scene {s['n']}", "", s["paras"][lo:hi], who[lo:hi], None))

    total = sum(len(t.split()) for _, _, ps, _, _ in pieces for _, t in ps) or 1
    rows, extra = [], []
    for i, (group, label, ps, who, ss) in enumerate(pieces, 1):
        f = facts(ps, who, frags, person)
        opening = norm(ps[0][1]).replace("*", "")
        note = next((r for k, r in note_by.items() if opening.startswith(k)), {})
        r = {"#": i, "Group": group, "Piece": note.get("Piece") or label or f["Opens with"]}
        r.update(f)
        r["Share"] = f"{100 * f['Words'] / total:.1f}%"
        if ss:      # scene or chapter: what the sheets say
            rws = [sheet.get(next((k for k in sheet if norm(s["paras"][0][1]).startswith(k)), ""), None) for s in ss]
            got = [x for x in rws if x]
            ends = [int(scores[x["#"]]["End of scene (1 to 10)"]) for x in got if x["#"] in scores and scores[x["#"]]["End of scene (1 to 10)"].isdigit()]
            worst = [int(scores[x["#"]]["Worst moment (1 to 10)"]) for x in got if x["#"] in scores and scores[x["#"]]["Worst moment (1 to 10)"].isdigit()]
            if len(ss) == 1:
                x = got[0] if got else None
                r.update({"Scene sheet #": x["#"] if x else "not in the scene sheet (new or changed since it was made)",
                          "When": x["When"] if x else "", "What happens (scene sheet)": x["What happens"] if x else "",
                          "What turns (scene sheet)": x["What turns"] if x else "",
                          "Map: worst": worst[0] if worst else "", "Map: end": ends[0] if ends else ""})
            else:
                r.update({"Scenes": len(ss), "Scenes not in the scene sheet": len(ss) - len(got),
                          "Map: highest worst": max(worst) if worst else "", "Map: scene ends at 3 or under": sum(1 for e in ends if e <= 3),
                          "Map: last scene's end": ends[-1] if ends else ""})
        for j in JUDGED:
            r[j] = note.get(j, "")
        rows.append(r)

    head = []
    for r in rows:
        for k in r:
            if k not in head:
                head.append(k)
    order = ["#", "Group", "Piece", "Words", "Share"] + [k for k in head if k not in ("#", "Group", "Piece", "Words", "Share") and k not in JUDGED] + JUDGED
    groups = list(dict.fromkeys(r["Group"] for r in rows))
    with open(out_path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=order)
        w.writeheader()
        w.writerows(rows)
        if len(groups) > 1:
            for g in groups:
                n = sum(r["Words"] for r in rows if r["Group"] == g)
                w.writerow({"Group": g, "Piece": "TOTAL", "Words": n, "Share": f"{100 * n / total:.1f}%"})
        w.writerow({"Group": "All of it", "Piece": "TOTAL", "Words": total, "Share": "100.0%"})
    # the notes file: keep what is there, add a row for any piece that has none
    # the notes file: keep what is there, add a row for any piece that has none, and never drop a note whose opening
    # words an edit has changed (it goes to the end, marked, so its judged columns can be moved by hand)
    have, used = set(note_by), set()
    with open(notes_path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["Starts with", "Piece"] + JUDGED)
        w.writeheader()
        for r, (_, _, ps, _, _) in zip(rows, pieces):
            opening = norm(ps[0][1]).replace("*", "")
            key = next((k for k in have if opening.startswith(k)), None)
            used.add(key)
            old = note_by.get(key, {})
            w.writerow({"Starts with": key or " ".join(opening.split()[:9]), "Piece": old.get("Piece", ""), **{j: old.get(j, "") for j in JUDGED}})
        orphans = [k for k in note_by if k not in used]
        for k in orphans:
            old = note_by[k]
            w.writerow({"Starts with": k, "Piece": "NOT FOUND IN THE BOOK: " + old.get("Piece", "").replace("NOT FOUND IN THE BOOK: ", ""),
                        **{j: old.get(j, "") for j in JUDGED}})
    if orphans:
        print(f"{len(orphans)} note(s) whose opening words are no longer in this stretch; kept at the end of the notes file:")
        for k in orphans:
            print("  ", k)
    print(f"{len(rows)} pieces, {total:,} words -> {out_path}")
    print(f"notes (the judged columns{', and the cuts' if by == 'beat' else ''}) -> {notes_path}")
    for r in rows[:40]:
        print(f"  {r['#']:>3}  {r['Words']:>6}  {r['Share']:>6}  line {r['Line in the built book']:<5} {str(r['Piece'])[:70]}")


if __name__ == "__main__":
    main()
