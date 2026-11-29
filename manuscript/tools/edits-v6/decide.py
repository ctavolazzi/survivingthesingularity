"""A decision matrix for a narrative choice. Run it after the evidence is gathered (design_paths.py) and the options
are written out. It does not pick. It says which option the table favors and what that turns on.

    python3 manuscript/tools/edits-v6/decide.py manuscript/novel/decisions/FOLDER [--out report.md]

The folder holds three CSV files (three tabs of one spreadsheet):

 options.csv    Option, What it is
 criteria.csv   Criterion, Kind, Weight, Better, Whose, The words
                  Kind is "gate" or "score". A gate cannot be traded: an option that fails one is out.
                  Weight is 1 to 5 (CT's to set). Better is "high" or "low", used only for raw numbers.
                  Whose says whose criterion it is (CT's words, or Claude's), with the quote in The words.
 scores.csv     Criterion, Option, Score, Raw, How, Evidence, Where
                  Score is 1 to 5, or pass / fail for a gate. Raw is a counted number instead of a score (words,
                  lines changed, days); the tool scales the raw numbers of one criterion onto 1 to 5.
                  How is "measured" (counted from the page, a sheet or the build) or "judged" (a reading).
                  A judged score with no Evidence is flagged and left out of the total.

What it reports: the gates; the ranking with each option's total broken out by criterion; the gap between first and
second; for each weight, how far it would have to move before the winner changes; any single judged score that flips
the winner if it is off by one; and the ranking again with equal weights and with measured scores only.

Plain weighted sum, no libraries. A total is given as a share of the most an option could get (0 to 100).
"""
import csv, sys
from pathlib import Path

CLOSE = 5.0     # a gap under this many points out of 100 is called close


def read(path):
    with open(path, newline="") as f:
        return [{k.strip(): (v or "").strip() for k, v in r.items()} for r in csv.DictReader(f)]


def load(folder):
    options = [r["Option"] for r in read(folder / "options.csv")]
    what = {r["Option"]: r["What it is"] for r in read(folder / "options.csv")}
    crit = read(folder / "criteria.csv")
    cells, problems = {}, []
    for r in read(folder / "scores.csv"):
        cells[(r["Criterion"], r["Option"])] = r
    names = [c["Criterion"] for c in crit]
    for (c, o) in cells:
        if c not in names:
            problems.append(f"scores.csv names a criterion that is not in criteria.csv: {c}")
        if o not in options:
            problems.append(f"scores.csv names an option that is not in options.csv: {o}")
    return options, what, crit, cells, problems


def scale_raw(crit, options, cells):
    """Turn the raw numbers of one criterion into 1 to 5. The best raw number gets 5 and the worst gets 1."""
    out = {}
    for c in crit:
        raws = {o: float(cells[(c["Criterion"], o)]["Raw"]) for o in options
                if (c["Criterion"], o) in cells and cells[(c["Criterion"], o)]["Raw"] != ""}
        if not raws:
            continue
        lo, hi = min(raws.values()), max(raws.values())
        for o, v in raws.items():
            if hi == lo:
                s = 3.0
            else:
                frac = (v - lo) / (hi - lo)
                s = 1 + 4 * (frac if c.get("Better", "high").lower() != "low" else 1 - frac)
            out[(c["Criterion"], o)] = s
    return out


def table(options, crit, cells, scaled, weights=None, measured_only=False):
    """Return {option: (share of 100, {criterion: weighted points})} and the list of flags."""
    flags, totals = [], {}
    scored = [c for c in crit if c["Kind"].lower() == "score"]
    for o in options:
        parts, got, most = {}, 0.0, 0.0
        for c in scored:
            name = c["Criterion"]
            w = float(weights[name]) if weights else float(c["Weight"] or 1)
            cell = cells.get((name, o))
            if cell is None:
                flags.append(f"no score for '{name}' on {o}; left out")
                continue
            how = cell["How"].lower()
            if measured_only and how != "measured":
                continue
            if how != "measured" and not cell["Evidence"]:
                flags.append(f"judged score with no evidence: '{name}' on {o}; left out")
                continue
            s = scaled.get((name, o))
            if s is None:
                try:
                    s = float(cell["Score"])
                except ValueError:
                    flags.append(f"score is not a number: '{name}' on {o}; left out")
                    continue
            parts[name] = w * s
            got += w * s
            most += w * 5
        totals[o] = (100 * got / most if most else 0.0, parts)
    return totals, sorted(set(flags))


def rank(totals):
    return sorted(totals, key=lambda o: -totals[o][0])


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    folder = Path(a[0])
    out_path = folder / (a[a.index("--out") + 1] if "--out" in a else "report.md")
    options, what, crit, cells, problems = load(folder)
    scaled = scale_raw(crit, options, cells)
    P = []
    say = P.append
    say(f"# Decision matrix: {folder.name}\n")
    say("The table does not decide. It shows which option it favors and what that turns on.\n")
    say("## The options\n")
    for o in options:
        say(f"- **{o}.** {what[o]}")
    for p in problems:
        say(f"\n**Problem:** {p}")

    # gates
    say("\n## Gates\n")
    gates = [c for c in crit if c["Kind"].lower() == "gate"]
    out_of_it = {}
    say("| Gate | " + " | ".join(options) + " |")
    say("|---|" + "---|" * len(options))
    for g in gates:
        row = []
        for o in options:
            cell = cells.get((g["Criterion"], o))
            v = (cell["Score"].lower() if cell else "")
            if v not in ("pass", "fail"):
                v = "not answered"
            if v != "pass":
                out_of_it.setdefault(o, []).append(f"{g['Criterion']} ({v}" + (f": {cell['Evidence']}" if cell and cell["Evidence"] else "") + ")")
            row.append(v)
        say(f"| {g['Criterion']} | " + " | ".join(row) + " |")
    if out_of_it:
        say("")
        for o, why in out_of_it.items():
            say(f"- **{o} is out:** " + "; ".join(why))
    else:
        say("\nEvery option passes every gate.")
    alive = [o for o in options if o not in out_of_it]

    # the ranking
    totals, flags = table(alive, crit, cells, scaled)
    order = rank(totals)
    scored = [c for c in crit if c["Kind"].lower() == "score"]
    say("\n## The ranking\n")
    say("| Criterion (weight, whose) | " + " | ".join(order) + " |")
    say("|---|" + "---|" * len(order))
    for c in scored:
        name = c["Criterion"]
        row = []
        for o in order:
            cell = cells.get((name, o))
            if name not in totals[o][1] or cell is None:
                row.append("left out")
                continue
            s = scaled.get((name, o), None)
            shown = f"{s:.1f} (raw {cell['Raw']})" if s is not None else cell["Score"]
            row.append(shown + ("" if cell["How"].lower() == "measured" else " j"))
        say(f"| {name} ({c['Weight']}, {c['Whose']}) | " + " | ".join(row) + " |")
    say("| **Total, out of 100** | " + " | ".join(f"**{totals[o][0]:.1f}**" for o in order) + " |")
    say("\nA score marked j is judged (a reading). The rest are measured (counted).")
    for f in flags:
        say(f"- Flag: {f}")
    if len(order) < 2:
        say("\nFewer than two options are left, so there is nothing to compare.")
        out_path.write_text("\n".join(P) + "\n"); print("wrote", out_path); return
    first, second = order[0], order[1]
    gap = totals[first][0] - totals[second][0]
    say(f"\n**The table favors {first}** at {totals[first][0]:.1f}, then {second} at {totals[second][0]:.1f}. "
        f"The gap is {gap:.1f} points" + (". **That is a close call.**" if gap < CLOSE else "."))

    # what it turns on: weights
    say("\n## What it turns on\n")
    say("**Weights.** How far one weight would have to move, with the others held, before the winner changes:\n")
    base = {c["Criterion"]: float(c["Weight"] or 1) for c in scored}
    any_w = False
    for c in scored:
        name = c["Criterion"]
        found = None
        for w10 in list(range(int(base[name] * 10), -1, -5)) + list(range(int(base[name] * 10), 101, 5)):
            w = dict(base); w[name] = w10 / 10
            t, _ = table(alive, crit, cells, scaled, weights=w)
            if rank(t)[0] != first and (found is None or abs(w10 / 10 - base[name]) < abs(found[0] - base[name])):
                found = (w10 / 10, rank(t)[0])
        if found:
            any_w = True
            say(f"- {name}: now {base[name]:g}. At {found[0]:g} the winner becomes {found[1]}.")
        else:
            say(f"- {name}: now {base[name]:g}. No weight from 0 to 10 changes the winner.")
    if not any_w:
        say("\nNo single weight changes the winner.")

    # single judged scores
    say("\n**Judged scores.** Any single judged score that changes the winner if it is off by one:\n")
    flips = []
    for (name, o), cell in cells.items():
        if o not in alive or cell["How"].lower() == "measured" or (name, o) in scaled:
            continue
        try:
            s = float(cell["Score"])
        except ValueError:
            continue
        for d in (-1, 1):
            if not 1 <= s + d <= 5:
                continue
            trial = dict(cells); trial[(name, o)] = dict(cell, Score=str(s + d))
            t, _ = table(alive, crit, trial, scaled)
            if rank(t)[0] != first:
                flips.append(f"- '{name}' on {o}: {s:g} to {s + d:g} makes the winner {rank(t)[0]}.")
    for f in flips or ["- None. No single judged score, moved by one, changes the winner."]:
        say(f)

    # other views
    say("\n## The same table, read two other ways\n")
    eq, _ = table(alive, crit, cells, scaled, weights={c["Criterion"]: 1 for c in scored})
    say("- **Every weight equal:** " + ", ".join(f"{o} {eq[o][0]:.1f}" for o in rank(eq)) + ".")
    mo, _ = table(alive, crit, cells, scaled, measured_only=True)
    if any(mo[o][1] for o in alive):
        say("- **Measured scores only:** " + ", ".join(f"{o} {mo[o][0]:.1f}" for o in rank(mo)) + ".")
    else:
        say("- **Measured scores only:** there are none, so the whole table rests on judgment.")
    n_j = sum(1 for (n, o), c in cells.items() if o in alive and c["How"].lower() != "measured" and any(x["Criterion"] == n and x["Kind"].lower() == "score" for x in crit))
    n_m = sum(1 for (n, o), c in cells.items() if o in alive and c["How"].lower() == "measured" and any(x["Criterion"] == n and x["Kind"].lower() == "score" for x in crit))
    say(f"\n{n_j} of the {n_j + n_m} scores are judged and {n_m} are measured.")

    # the evidence
    say("\n## The evidence behind each score\n")
    for c in crit:
        say(f"**{c['Criterion']}** ({c['Kind']}; {c['Whose']}): {c['The words']}")
        for o in options:
            cell = cells.get((c["Criterion"], o))
            if cell:
                v = cell["Score"] or ("raw " + cell["Raw"])
                say(f"- {o}: {v}. {cell['Evidence']}" + (f" ({cell['Where']})" if cell["Where"] else ""))
        say("")
    text = "\n".join(P) + "\n"
    out_path.write_text(text)
    print("wrote", out_path)
    print(f"favors {first} {totals[first][0]:.1f}; then {second} {totals[second][0]:.1f}; gap {gap:.1f}")


if __name__ == "__main__":
    main()
