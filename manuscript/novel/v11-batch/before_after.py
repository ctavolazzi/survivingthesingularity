"""before_after.py BOOK.txt PDF OUT.md : every change of edits 502 onward, in book order, with the V11 page."""
import re, subprocess, sys
sys.path.insert(0, 'manuscript/tools/book')
from ops import OPS
book = open(sys.argv[1]).read(); lines = book.split('\n')
pages = subprocess.run(['pdftotext', sys.argv[2], '-'], capture_output=True, text=True).stdout.split('\f')
def norm(s): return re.sub(r'[^a-z0-9]', '', s.lower())
pn = [norm(p) for p in pages]
def page_of(snip):
    k = norm(snip)[:45]
    for i, p in enumerate(pn):
        if k and k in p: return i + 1
    k = norm(snip)[:22]
    for i, p in enumerate(pn):
        if k and k in p: return i + 1
    return None
def printed(i):
    # the printed page number is the last number on the page
    m = re.findall(r'\n(\d{1,3})\s*$', pages[i - 1].rstrip() + '\n') if i else []
    return m[-1] if m else str(i)
def chapter_at(pos):
    ch = ''; off = 0
    for l in lines:
        if re.match(r'^(Chapter \d+|Epilogue|Appendix|Meanwhile|Pondwater|Afterword|About This Book)', l) and len(l) < 80: ch = l
        off += len(l) + 1
        if off > pos: break
    return ch
items = []
for e, f, r in OPS:
    if e < 502 or not isinstance(f, str): continue
    key = r if r.strip() else None
    # where the change sits in the built book
    if key and key in book: p = book.index(key)
    else:
        # a pure cut: find by the words just before it in an earlier op is not possible; skip position, use None
        p = None
    items.append([e, f, r, p])
# place pure cuts by looking the old words up in the book as it was at edit 501 is not possible here, so use neighbours:
old = open(sys.argv[4]).read() if len(sys.argv) > 4 else None
out = ['# Surviving the Singularity: V11, before and after (edits 502 to 578)\n',
       'Made 30 Nov 2026 for CT, to read beside the V11 large print PDF (edits 1 to 578, 870 pages). Page numbers are that PDF\'s printed numbers.\n',
       'Every change to the words of the book since the V10 PDF (edits 1 to 501, 874 pages), in book order. Edits 502 to 506 are his rulings on the continuity slips; 507 to 578 are the 72 changes he approved from the one list (`V11-BATCH-2026-11-30.md`). To undo any one change, say which. It comes out as its own edit.\n']
rows = []
for e, f, r, p in items:
    if p is None and old is not None and f in old:
        # map the old position to the new book by the 60 characters before it
        q = old.index(f); pre = old[max(0, q - 60):q]
        p = book.index(pre) + len(pre) if pre in book else None
    rows.append((p if p is not None else 10**9, e, f, r, p))
rows.sort()
cur = None
for _, e, f, r, p in rows:
    ch = chapter_at(p) if p is not None else 'Place not found'
    if ch != cur: cur = ch; out.append(f'\n## {ch}\n')
    ctx = (r if r.strip() else book[max(0, p - 80):p + 80]) if p is not None else f
    pg = page_of(ctx.split('\n')[0] if ctx.strip() else f)
    head = f'Page {printed(pg)}, edit {e}' if pg else f'Edit {e}'
    out.append(head)
    fb = f.strip().replace('\n', ' / '); rb = r.strip().replace('\n', ' / ')
    if not rb: out.append(f'- Cut: {fb}')
    elif fb and rb.startswith(fb) and len(rb) > len(fb): out.append(f'- New, after "{fb[-70:]}": {rb[len(fb):].strip()}')
    elif fb and rb.endswith(fb) and len(rb) > len(fb): out.append(f'- New, before "{fb[:70]}": {rb[:-len(fb)].strip()}')
    else: out.append(f'- Before: {fb}\n- After: {rb}')
    out.append('')
txt = '\n'.join(out) + '\n'
assert '—' not in txt and '–' not in txt
open(sys.argv[3], 'w').write(txt); print(len(rows), 'changes;', sum(1 for l in out if l.startswith('Edit ')), 'without a page')
