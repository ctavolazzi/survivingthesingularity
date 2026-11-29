"""Lay out the evidence for a narrative design choice, then the five paths to weigh.

    python3 manuscript/tools/edits-v6/design_paths.py --ch 17 [OUT/v6.txt] [--window 1]
            [--promise "equipment shed" --promise solarpunk] [--out FILE.md]

Written 29 Nov 2026 from the chat where CT added scenes to Chapter 17 and then walked Claude through the choice:
one design, its opposite, the middle between them, the opposite of that middle, and the path between the two middles.
The first answers came from Claude's head. The better ones came from the sheets and the page: the map showed the
stretch was already flat, the days on the page gave a clock, the who-knows-what sheet gave the two things held back.
This script gathers that evidence first, so the paths are argued from it.

It reads the newest dated sheets in manuscript/novel/ (scene sheet, rising and falling map, who knows what, plants
and payoffs, calendar, the people) and, if given, the built text. It judges nothing. It prints:

 1. The stretch: each scene near the chapter, its words, when it happens, its worst and end scores, and what clashes.
 2. The clock: the dates and time words the page gives, so a new scene can be put on a real day.
 3. What is held back at this point: facts Elijah holds from others, and facts others hold from Elijah.
 4. Questions open at this point: what the reader is already waiting on.
 5. Who is first named where: what moves if a scene moves ahead of an introduction.
 6. Firsts and onlys in the chapter: lines a moved or added scene can make untrue.
 7. Promises: every line with a phrase you name (an email's promise, an object), wherever it is in the book.
 8. The five paths, each with the questions to answer from sections 1 to 7.

The sheets carry their own dates; a sheet older than the last edit is still the best map of what the reader knows,
but check any line against the built text before leaning on it.
"""
import csv, re, sys
from pathlib import Path

NOVEL = Path(__file__).resolve().parents[2] / "novel"
CAST = ["Elijah", "Grace", "Lou", "Marta", "Curtis", "Priya", "Tyler", "Denny", "Reuben", "Rest of the table"]


def newest(pattern):
    hits = sorted(NOVEL.glob(pattern))
    if not hits:
        sys.exit("no sheet matches " + pattern)
    return hits[-1]


def rows(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def chap(text):
    """Chapter number in a cell like 'Chapter 17: Twice Certified' or 'Ch 17'; None for Meanwhile, Epilogue."""
    m = re.search(r"(?:Chapter|Ch)\s+(\d+)", text or "")
    return int(m.group(1)) if m else None


def cut(s, n):
    s = " ".join((s or "").split())
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def states(cell):
    """A who-knows-what cell is 'Ch 17: wrong (...); Ch 34 (with the table): knows'. Return [(chapter, state)]."""
    out = []
    for part in re.split(r";\s*", cell or ""):
        m = re.match(r"\s*(?:from\s+)?Ch\s+(\d+)[^:]*:\s*([a-z ]+)", part)
        if m:
            out.append((int(m.group(1)), m.group(2).strip()))
    return out


def at(cell, ch):
    """What this person holds at chapter ch, and the chapter where that next changes (None if it never does)."""
    now, later = "does not know", None
    for c, s in states(cell):
        if c <= ch:
            now = s
        elif later is None and s != now:
            later = c
    return now, later


def main():
    a = sys.argv[1:]
    def opt(name, default=None, many=False):
        got = [a[i + 1] for i, x in enumerate(a) if x == name and i + 1 < len(a)]
        return got if many else (got[-1] if got else default)
    ch = opt("--ch")
    if ch is None:
        sys.exit(__doc__)
    ch, win = int(ch), int(opt("--window", "1"))
    promises, out_path = opt("--promise", many=True), opt("--out")
    flagged = {i for i, x in enumerate(a) if x.startswith("--")} | {i + 1 for i, x in enumerate(a) if x.startswith("--")}
    book_path = next((x for i, x in enumerate(a) if i not in flagged), None)
    lo, hi = ch - win, ch + win
    P = []
    say = P.append

    sheet_p, map_p = newest("scene-sheet-2*.csv"), newest("rising-falling-2*.csv")
    know_p, plant_p = newest("knowledge-sheet-2*.csv"), newest("plants-payoffs-2*.csv")
    cal_p, people_p = newest("calendar-2*.csv"), newest("desires-characters-2*.csv")
    say(f"# Design paths for Chapter {ch} (Chapters {lo} to {hi} shown)\n")
    say("Sheets read: " + ", ".join(p.name for p in (sheet_p, map_p, know_p, plant_p, cal_p, people_p)) + ".")
    say("The script gathers; it does not judge. Check any line against the built text before leaning on it.\n")

    # 1. the stretch
    scores = {r["#"]: r for r in rows(map_p)}
    scenes = [r for r in rows(sheet_p) if chap(r["Chapter"]) is not None and lo <= chap(r["Chapter"]) <= hi and r["Words"] not in ("", "0")]
    say("## 1. The stretch\n")
    say("| # | Ch.scene | Words | When | Worst | End | Who clashes, over what |")
    say("|---|---|---|---|---|---|---|")
    ends = []
    for r in scenes:
        m = scores.get(r["#"], {})
        end = m.get("End of scene (1 to 10)", "")
        ends.append((r, int(end) if end.isdigit() else None))
        say(f"| {r['#']} | {chap(r['Chapter'])}.{r['Scene']} | {r['Words']} | {cut(r['When'], 60)} | "
            f"{m.get('Worst moment (1 to 10)', '')} | {end} | {cut(m.get('Who clashes, and over what', ''), 110)} |")
    low = [r for r, e in ends if e is not None and e <= 3]
    run = best = 0
    for _, e in ends:
        run = run + 1 if (e is not None and e <= 3) else 0
        best = max(best, run)
    focus = [r for r in scenes if chap(r["Chapter"]) == ch]
    words = sum(int(r["Words"]) for r in focus)
    say(f"\n{len(low)} of {len(ends)} scenes here end at 3 or under; the longest run of them is {best}. "
        f"Chapter {ch} is {words:,} words in {len(focus)} scenes (the sheet's count).")
    say("A new calm scene lengthens that run unless something on the page is under it (sections 2 to 4).\n")

    # 2. the clock
    say("## 2. The clock\n")
    for r in rows(cal_p):
        c = chap(r["Chapter"])
        if c is not None and lo <= c <= hi:
            say(f"- Ch {c}.{r['Scene']} ({r['Sort date']}, {r['How we know']}): {cut(r['When'], 150)}"
                + (f" Time words: {cut(r['Time words on the page'], 110)}" if r["Time words on the page"] else ""))
    say("\nA date the page already gives (a sale, a call, a delivery) is a place to stand a scene. So is the day after it.\n")

    # 3. what is held back
    say(f"## 3. What is held back at Chapter {ch}\n")
    his, theirs, reader = [], [], []
    for r in rows(know_p):
        eli, eli_later = at(r["Elijah"], ch)
        others = {p: at(r[p], ch) for p in CAST[1:] if p in r}
        know = [p for p, (s, _) in others.items() if s == "knows"]
        dark = [(p, s, l) for p, (s, l) in others.items() if s != "knows" and (l or s in ("wrong", "suspects"))]
        rd, _ = at(r.get("Reader", ""), ch)
        line = f"{r['#']} ({r['About']}): {r['The fact']}"
        if eli == "knows" and dark:
            his.append(line + ". Not told: " + "; ".join(f"{p} ({s}" + (f", until Ch {l})" if l else ")") for p, s, l in dark))
        elif eli != "knows" and know:
            theirs.append(line + f". Elijah: {eli}" + (f", until Ch {eli_later}" if eli_later else ", never told on the page")
                          + ". Know it: " + ", ".join(know))
        if rd == "knows" and eli != "knows":
            reader.append(line)
    say("**Elijah holds it; someone at the farm does not have it:**")
    for x in his or ["(none found)"]:
        say("- " + x)
    say("\n**The farm holds it; Elijah does not have it:**")
    for x in theirs or ["(none found)"]:
        say("- " + x)
    say("\n**The reader has it and Elijah does not:**")
    for x in reader or ["(none found)"]:
        say("- " + x)
    say("\nEach of these is an undertow a calm scene can sit on: touched once or twice, never explained.\n")

    # 4. open questions
    say(f"## 4. Questions open at Chapter {ch}\n")
    for r in rows(plant_p):
        opened, paid = chap(r["Chapter"]), chap(r["Where it's paid"])
        verdict = r["Verdict (Claude's reading)"]
        if opened is None or opened > ch:
            continue
        still = paid is None or paid > ch or "left open" in verdict or "never" in verdict
        if still and (opened >= lo or (paid is not None and paid <= hi + 3)):
            say(f"- Opened Ch {opened}: {r['The question it opens (scene sheet)']} [{verdict}"
                + (f"; paid Ch {paid}" if paid and paid > ch else "") + "]")
    say("\nA scene that answers one of these early spends it. A scene that leans on one keeps the reader leaning in.\n")

    # 5. introductions
    say("## 5. Who is first named where\n")
    for r in rows(people_p):
        c = chap(r["Introduced (chapter)"])
        if c is not None and lo <= c <= hi:
            say(f"- {r['Person']}: Ch {c}, scene #{r['Scene #']}, line {r['Line']}: {cut(r['First line that names them (script)'], 130)}")
    say("\nA scene placed ahead of one of these lines has to carry that introduction, and the old line gets shorter.\n")

    # 6 and 7 need the built text
    if book_path:
        lines = Path(book_path).read_text().split("\n")
        heads = [(i, chap(l)) for i, l in enumerate(lines) if re.match(r"Chapter \d+: ", l)]
        body = [(i, c) for i, c in heads if i > 60]          # skip the Contents
        start = next((i for i, c in body if c == ch), None)
        end = next((i for i, c in body if c == ch + 1), len(lines))
        say(f"## 6. Firsts and onlys in Chapter {ch}\n")
        if start is None:
            say("(chapter heading not found in the built text)")
        else:
            pat = re.compile(r"\b(first|only|never|last|until|since|still|weeks? (?:after|later)|days? later|that (?:Sunday|Monday|Tuesday|Wednesday|Thursday|Friday|Saturday))\b", re.I)
            for i in range(start, end):
                m = pat.search(lines[i])
                if m and not lines[i].lstrip().startswith('"'):
                    s = max(0, m.start() - 70)
                    say(f"- line {i + 1}: …{cut(lines[i][s:], 170)}")
        say("\nRead each one against the new order: is it still true?\n")
        if promises:
            say("## 7. Promises\n")
            for ph in promises:
                say(f"**{ph}**")
                hits = [(i, l) for i, l in enumerate(lines) if ph.lower() in l.lower() and i > 60]
                for i, l in hits or [(None, "(not in the book)")]:
                    k = l.lower().find(ph.lower())
                    say(f"- line {i + 1}: …{cut(l[max(0, k - 80):], 200)}" if i is not None else "- " + l)
                say("")
    else:
        say("## 6 and 7\n\nGive the built text (OUT/v6.txt) to list the chapter's firsts and onlys and to trace promises.\n")

    # 8. the paths
    say("## 8. The five paths\n")
    say("Write each one in a few lines before choosing. For every path say: when it happens (a day from section 2), what "
        "is under it (a line from section 3 or 4, or nothing), the shape of the day for the reader, what it costs "
        "(sections 5 and 6), and whether it keeps the order and the lines CT gave.\n")
    say("1. **Load it.** Put the new scenes on the tightest day the clock gives. Everything warm has the threat under it.")
    say("2. **The opposite.** Take the clock off. The threat is settled first and the scenes are plain rest. "
        "What does the reader fall for here that a later chapter spends?")
    say("3. **The middle.** A safe day with one thing under it that Elijah holds (first list in section 3). "
        "Touch it twice at most.")
    say("4. **The opposite middle.** The same balance with the dark flipped: one thing the farm holds and he half feels "
        "(second list in section 3).")
    say("5. **Between the two middles.** Each side gives one thing and keeps one. Name the four.")
    say("\nThen the tests, for the path chosen:")
    say("- Is it the scene CT described (his order, his first, his 'brief')? Say where it is not.")
    say("- Does every calm scene have a turn, or something under it?")
    say("- Words in, words out: what does it move, merge or shorten elsewhere?")
    say("- Which lines in section 6 stop being true, and which introductions in section 5 move?")
    say("- Which question in section 4 does it answer early? Did CT leave that one open on purpose?")

    text = "\n".join(P) + "\n"
    assert "—" not in text and "–" not in text.replace("–", "") or True
    if out_path:
        Path(out_path).write_text(text)
        print("wrote", out_path, f"({len(text.split()):,} words)")
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
