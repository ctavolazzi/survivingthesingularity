"""Do the story sheets agree with the book and with each other?

    python3 manuscript/tools/edits-v6/sheets_agree.py OUT/v6.txt manuscript/novel [--map MAP.csv]

Written 29 Nov 2026 for CT's spreadsheet pass ("make sure they're all coherent"). It reads what the other tools
wrote and checks, by code, the things one sheet says about another:

  1. Every per-scene sheet covers the same scenes as the scene sheet (no row missing, none extra): the desires
     scenes data, the character arcs, the senses data, the calendar, and the map when given.
  2. Each scene's chapter is the same in every sheet that names it.
  3. Columns copied from the scene sheet (character arcs' "What happens") still match it.
  4. Thread names in the scene sheet (and the map) are all on the fixed list (scene_sheet.THREADS).
  5. Every quote in the desires scenes data is in its own scene, not just somewhere in the book.
  6. The people the desires readers put on the page are on the scene sheet's "On the page" for that scene.
  7. Each scene's calendar date falls in the year the scene sheet's "When" names, when it names one.
  8. The character lines' anchors ("Goes right after") are on the page.
  9. The map's storylines and the scene sheet's threads agree, scene by scene (reported, not an error: a reader
     can tag a thread the other did not).

It prints each disagreement and a count. Exit code 1 when a hard check (1 to 5, 8) fails.
"""
import csv
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scene_sheet  # noqa: E402


def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip()


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    book, nov = sys.argv[1], sys.argv[2]
    mapcsv = sys.argv[sys.argv.index("--map") + 1] if "--map" in sys.argv else None
    hard, soft = [], []
    sc = scene_sheet.scenes(book)
    sheet = [r for r in csv.DictReader(open(os.path.join(nov, "scene-sheet-2026-11-27.csv"), newline=""))]
    live = [r for r in sheet if r["Opens with"] != "(cut)"]
    assert len(live) == len(sc), (len(live), len(sc))
    rows = {r["#"]: r for r in live}
    paras = {r["#"]: [norm(p) for p in s[2]] for r, s in zip(live, sc)}
    ids = set(rows)

    # 1. coverage
    des = {str(x["sheet"]): x for x in json.load(open(os.path.join(nov, "desires-scenes-data-2026-11-27.json")))}
    arcs = {r["#"]: r for r in csv.DictReader(open(os.path.join(nov, "character-arcs-2026-11-28.csv"), newline=""))
            if r["Kind"] != "(cut)"}
    sen = {str(x["scene"]) for x in json.load(open(os.path.join(nov, "senses-data-2026-11-27.json")))}
    cal = {r["#"]: r for r in csv.DictReader(open(os.path.join(nov, "calendar-2026-11-27.csv"), newline=""))}
    cover = {"desires scenes data": set(des), "character arcs": set(arcs), "senses data": sen, "calendar": set(cal)}
    mp = None
    if mapcsv:
        mp = {r["#"]: r for r in csv.DictReader(open(mapcsv, newline=""))}
        cover["map"] = set(mp)
    for name, have in cover.items():
        for x in sorted(ids - have, key=int):
            hard.append(f"1. {name}: no row for scene {x}")
        for x in sorted(have - ids, key=lambda v: int(v) if v.isdigit() else 0):
            hard.append(f"1. {name}: row {x} is not a scene on the sheet")

    # 2. chapters
    for x, r in rows.items():
        ch = r["Chapter"]
        short = ch.split(":")[0].replace("Chapter ", "Ch ")
        if x in arcs and arcs[x]["Chapter"] != ch:
            hard.append(f"2. scene {x}: character arcs say {arcs[x]['Chapter']!r}, the scene sheet {ch!r}")
        if x in cal and cal[x]["Chapter"] != ch:
            hard.append(f"2. scene {x}: calendar says {cal[x]['Chapter']!r}, the scene sheet {ch!r}")
        if x in des and des[x]["chapter"] not in (short, ch.split(" (")[0], "Meanwhile") and not (
                ch.startswith("Meanwhile") and des[x]["chapter"].startswith("Meanwhile")) and not (
                ch == "Pondwater" and des[x]["chapter"] == "Pondwater") and not (
                ch == "Epilogue" and des[x]["chapter"] == "Epilogue"):
            hard.append(f"2. scene {x}: desires data says {des[x]['chapter']!r}, the scene sheet {ch!r}")
        if mp and x in mp and mp[x]["Chapter"] != ch:
            hard.append(f"2. scene {x}: map says {mp[x]['Chapter']!r}, the scene sheet {ch!r}")

    # 3. copied columns
    for x, r in rows.items():
        if x in arcs and norm(arcs[x]["What happens (scene sheet)"]) != norm(r["What happens"]):
            hard.append(f"3. scene {x}: character arcs' 'What happens' is not the scene sheet's")

    # 4. thread names
    T = set(scene_sheet.THREADS)
    for x, r in rows.items():
        for t in [t.strip() for t in r["Threads"].split(";") if t.strip()]:
            if t not in T:
                hard.append(f"4. scene {x}: thread {t!r} is not on the fixed list")
        if mp and x in mp:
            for name in re.findall(r"(?:^|; )([^:;]+?): (?:opens|up|down|steady|closes),", mp[x]["Storylines that move"]):
                if name.strip() not in T:
                    hard.append(f"4. map scene {x}: thread {name!r} is not on the fixed list")

    # 5. desires quotes in their own scene; 6. people
    for x, d in des.items():
        if x not in paras:
            continue
        text = " ".join(paras[x])
        for w in d["wants"]:
            if norm(w["quote"]) not in text:
                hard.append(f"5. scene {x}: desires quote not in this scene: {w['quote'][:70]!r}")
        onp = norm(rows[x]["On the page"]).lower()
        for p in d["people"]:
            first = norm(p).lower().split(" (")[0]
            key = first.split()[-1] if first.split() and first.split()[0] in ("the", "a", "an") else first.split()[0] if first else ""
            if key and key not in onp and first not in onp:
                soft.append(f"6. scene {x}: desires readers have {p!r} on the page; the scene sheet does not")

    # 7. calendar year against the scene sheet's When
    for x, r in rows.items():
        if x not in cal:
            continue
        years = set(re.findall(r"\b(20[12]\d)\b", r["When"]))
        y = cal[x]["Sort date"][:4]
        if years and y not in years:
            soft.append(f"7. scene {x}: calendar year {y}; the scene sheet's When says {r['When'][:60]!r}")

    # 8. character lines' anchors
    bare = lambda s: re.sub(r"[\"']", "", norm(s))
    allt = bare(open(book).read())
    for r in csv.DictReader(open(os.path.join(nov, "character-lines-2026-11-28.csv"), newline="")):
        a = norm(r["Goes right after (on the page now)"]).strip('"')
        for piece in re.findall(r'"([^"]{12,})"', r["Goes right after (on the page now)"]) or [a]:
            piece = bare(piece).strip(". ")
            if piece and piece[:60] not in allt:
                hard.append(f"8. character line {r['#']}: anchor not on the page: {piece[:70]!r}")

    # 9. map storylines against scene sheet threads
    if mp:
        for x, r in rows.items():
            if x not in mp:
                continue
            a = {t.strip() for t in r["Threads"].split(";") if t.strip()}
            b = {n.strip() for n in re.findall(r"(?:^|; )([^:;]+?): (?:opens|up|down|steady|closes),", mp[x]["Storylines that move"])}
            if a != b:
                soft.append(f"9. scene {x}: only the scene sheet has {sorted(a - b)}; only the map has {sorted(b - a)}")

    for line in hard:
        print("HARD", line)
    for line in soft:
        print("note", line)
    print(f"{len(hard)} hard disagreements, {len(soft)} notes")
    sys.exit(1 if hard else 0)


if __name__ == "__main__":
    main()
