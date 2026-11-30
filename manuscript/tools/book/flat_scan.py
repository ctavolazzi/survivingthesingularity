#!/usr/bin/env python3
"""Find scenes that read as "just a series of events" (CT, 30 Nov 2026, on the farm chapters and Chapter 38).

    python3 manuscript/tools/book/flat_scan.py OUT/book.txt WHOSE.json [--from 16] [--csv FILE]

WHOSE.json is whose_map.py's --out file. It only measures; a person reads the scenes it ranks. Per scene:
  steps      share of narration sentences that only say what somebody did next (final_check.tag)
  run        the longest run of such sentences in a row
  told       lines that report talk instead of giving it ("Tyler said this was ...", "wanted to know", "told him to")
  flat       stock group reactions ("Nobody said anything", "Nobody answered", "Nobody moved", "People looked at each other")
  abs        absolutes in narration per 1,000 words (every, everybody, all of them, nobody, the whole ..., always, never)
  ask        share of spoken lines that are questions (his Chapter 38: people ask, and nobody answers)
  summary    sentences that cover days or weeks in a line ("It took ten days.", "Tyler lasted two days."): the event is
             reported after the fact and nobody on the page finds it out
  senses     smell, sound, touch and taste lines in the scene
  not CT     share of the scene's sentences the record does not show as his (Claude's, or cannot tell)
The score adds them up so the flattest scenes not in his words come first. It is a place to start reading, not a verdict.
"""
import argparse, csv, json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import final_check as fc

TOLD = re.compile(r"\b(said (this|that|it|he|she|they|there) (was|were|had|would|could)|wanted to know|told (him|her|them) (to|that|about)|"
                  r"asked (him|her|them)? ?(if|whether|what|how|why)|explained (that|how)|talked about|went over|"
                  r"said (he|she|they)'d|argued (that|about))\b", re.I)
FLAT = re.compile(r"\b(Nobody (said|answered|moved|spoke|laughed)|No one (said|answered|moved|spoke)|didn't say anything|"
                  r"People looked at each other|Everyone looked|Everybody looked|The (room|table|trailer) went (quiet|still|silent))\b")
ABS = re.compile(r"\b(every(one|body| single)?|all of (them|it|us)|nobody|no one|the whole|always|never|anyone|everything)\b", re.I)
SENSE = re.compile(fc.PHYS, re.I)
NUM = r"(a|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|a few|a couple of|several|\d+)"
SUMMARY = re.compile(r"\b(for " + NUM + r" (days|weeks|months|nights)|(took|lasted) (him |her |them |all of them )?" + NUM + r" (days|weeks|months|weekends)|"
                     r"by the (second|third|fourth|end of the) (day|week|month)|" + NUM + r" (days|weeks|months) (went by|later|in)|"
                     r"on the (second|third|fourth|fifth|sixth|seventh|ninth|tenth) (day|night)|most (nights|days|mornings|weeks)|"
                     r"every (morning|night|evening|friday|sunday)|all (that )?(week|month|summer|winter|spring|fall))\b", re.I)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("book"); ap.add_argument("whose")
    ap.add_argument("--from", dest="first", type=int, default=16); ap.add_argument("--csv")
    a = ap.parse_args()
    who = {}
    for r in json.load(open(a.whose)):
        who.setdefault(r["line"], []).append(r)
    book = fc.Book(a.book, a.first)
    rows = []
    for sc in book.body():
        sents = book.sentences(sc)
        nar = [t for _, _, _, n, t in sents if n]
        talk = [t for _, _, _, n, t in sents if not n]
        if len(nar) < 8:
            continue
        tags = [fc.tag(t) for t in nar]
        run = best = 0
        for g in tags:
            run = run + 1 if g == "step" else 0
            best = max(best, run)
        words = sum(len(fc.toks(t)) for _, _, _, _, t in sents)
        nwords = sum(len(fc.toks(t)) for t in nar) or 1
        lines = [l for l, _ in sc["paras"]]
        ws = [r for l in range(min(lines), max(lines) + 2) for r in who.get(l, []) if r["chapter"] != "front"]
        notct = sum(r["words"] for r in ws if r.get("whose") != "CT") / (sum(r["words"] for r in ws) or 1)
        steps = tags.count("step") / len(tags)
        told = sum(1 for t in nar if TOLD.search(t)); flat = sum(1 for t in nar if FLAT.search(t))
        ab = 1000 * sum(len(ABS.findall(t)) for t in nar) / nwords
        ask = sum(1 for t in talk if "?" in t) / (len(talk) or 1)
        senses = sum(1 for t in nar if SENSE.search(t))
        summ = sum(1 for t in nar if SUMMARY.search(t))
        first = sc["paras"][0][1][:60]
        score = (steps * 100 + best * 4 + (told + flat + summ) * 1000 / words * 6 + ab * 1.5 - senses * 1000 / words * 4) * (0.4 + notct)
        rows.append(dict(score=round(score, 1), chapter=sc["head"][:34], line=lines[0] + 1, words=words, steps=round(steps, 2), run=best,
                         told=told, flat=flat, summary=summ, abs=round(ab, 1), ask=round(ask, 2), senses=senses, notCT=round(notct, 2), opens=first))
    rows.sort(key=lambda r: -r["score"])
    if a.csv:
        w = csv.DictWriter(open(a.csv, "w", newline=""), fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(f"{len(rows)} scenes from Chapter {a.first} on")
    for r in rows[:30]:
        print("{score:6} | {chapter:34} | line {line:5} | {words:5}w | steps {steps} run {run} | told {told} flat {flat} summary {summary} | abs {abs} | ask {ask} | senses {senses} | notCT {notCT} | {opens}".format(**r))

if __name__ == "__main__":
    main()
