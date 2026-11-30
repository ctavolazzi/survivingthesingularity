"""A reading copy of one stretch of the built book, with whose words each sentence is by the record, inline.

    python3 manuscript/tools/book/whose_map.py OUT/book.txt BASE_READ.json --out OUT/whose.json
    python3 manuscript/novel/farm-reread-2026-11-30/read_copy.py OUT/book.txt OUT/whose.json 1624 2006

It only prints. It judges nothing. A tag stands in front of the first sentence it covers and holds until the next tag.

    [his]      CT's by the record: in his dictation, or quoted as his in the edit's entry (eN = the edit)
    [C]        Claude's by the record (eN = the edit)
    [?]        an edit put it there and the entry does not say whose (eN = the edit)
    [19N]      already in the Doc of 19 Nov 2026. The record does NOT say who wrote these. Never call them CT's.
    [nov20s]   came in between 20 and 24 Nov, no entry quotes it. Most likely Claude's; the record cannot tell.
A sentence under four words has no tag of its own.
"""
import json, sys

def tag(r):
    ev, o, w = r["evidence"], r["origin"], r["whose"]
    e = (" e" + o.split()[1]) if o.startswith("edit") else ""
    if ev.startswith("in his dictation") or w == "CT" and o != "CT's Doc of 19 Nov":
        return "[his%s]" % e
    if w == "Claude":
        return "[C%s]" % e
    if o == "CT's Doc of 19 Nov":
        return "[19N]"
    if o == "v5 Doc":
        return "[nov20s]"
    return "[?%s]" % e

def main():
    book, mapfile, first, last = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    lines = open(book, encoding="utf-8").read().split("\n")
    by = {}
    for r in json.load(open(mapfile, encoding="utf-8")):
        if r["line"]:
            by.setdefault(r["line"], []).append(r)
    for n in range(first, last + 1):
        text = lines[n - 1]
        if not text.strip():
            print("L%d: * * *" % n)
            continue
        out, cur, prev = [], 0, None
        for r in by.get(n, []):
            i = text.find(r["text"], cur)
            if i < 0:
                i = text.find(r["text"][:25], cur)
            if i < 0:
                continue
            t = tag(r)
            if t != prev:
                out.append(text[cur:i] + t + " ")
                prev = t
            else:
                out.append(text[cur:i])
            cur = i
        out.append(text[cur:])
        print("L%d: %s" % (n, "".join(out)))

main()
