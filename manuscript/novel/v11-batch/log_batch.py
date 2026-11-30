"""log_batch.py BOOK.txt : log every approved pick as its own edit (ops row, check row, EDITS.md entry).
Struck by CT on 30 Nov ("the awkward phrasing on those is the point"): STRUCK. Run once; it asserts the numbers are free."""
import csv, re, sys, json
sys.path.insert(0, 'manuscript/novel/v11-batch'); sys.path.insert(0, 'manuscript/tools/book')
from picks import TAKES
STRUCK = {'186', '272', '269', '85', '200', '195'}
book = open(sys.argv[1]).read()
rows = {x['#']: x for x in csv.DictReader(open('manuscript/novel/revision-dataset-2026-11-29.csv'))}
from ops import OPS
n = max(e for e, *_ in OPS) + 1
first = n
takes = sorted(((book.index(f), i, f, r, note) for i, f, r, note in TAKES if i not in STRUCK))
lines = book.split('\n')
def chapter_at(pos):
    ch = ''; off = 0
    for l in lines:
        if re.match(r'^(Chapter \d+|Epilogue|Appendix|Meanwhile|Pondwater|Afterword|About This Book)', l) and len(l) < 80: ch = l
        off += len(l) + 1
        if off > pos: break
    return ch
ops_rows = []; check_rows = []; entries = []; calls = {}
new_book = book
for p, i, f, r, note in takes:
    new_book = new_book.replace(f, r, 1)
for p, i, f, r, note in takes:
    ch = chapter_at(p); m = re.match(r'Chapter (\d+)', ch); where = f'Ch {m.group(1)}' if m else ch
    ops_rows.append(f"    ({n}, {f!r}, {r!r}),\n")
    # check row: the changed words in place, with a little of the page either side, on one paragraph
    a = max(book.rfind('\n', 0, p) + 1, p - 40); a = book.find(' ', a, p) + 1 if book.find(' ', a, p) >= 0 and a != book.rfind('\n', 0, p) + 1 else a
    e_par = book.find('\n', p + len(f)); e_par = len(book) if e_par < 0 else e_par
    b = min(e_par, p + len(f) + 40); b = book.rfind(' ', p + len(f), b) if b < e_par and book.rfind(' ', p + len(f), b) > 0 else b
    must_txt = (book[a:p] + r + book[p + len(f):b]).split('\n')[-1].strip() if '\n' not in r else r.split('\n')[-1].strip()
    must_txt = re.sub(r'  +', ' ', must_txt)
    assert must_txt and must_txt in re.sub(r'  +', ' ', new_book), (i, must_txt)
    gone = [g for g in [f.strip().split('\n')[0]] if g not in new_book]
    check_rows.append(f"({n}, {where!r}, {[must_txt]!r}, {gone!r}),\n")
    if i in rows:
        x = rows[i]; src = f"dataset row {i} ({x['Kind']}; {x['Found by']}; whose words by the record: {x['Whose words (record)']})"
        why = note or x['What is wrong, or what they share']
    elif i.startswith('G'):
        src = f"told and not shown, row {i[1:]} of show-tell-gaps-2026-11-29.csv; the added sentence is Claude's"; why = note
    else:
        src = "the Chapter 17 Sunday chat's open question on the receipt's day"; why = note
    flag = ''
    if m and int(m.group(1)) <= 10: flag = ' THE FREE SAMPLE MUST BE REMADE.'
    fb = f.strip().replace('\n', ' / '); rb = r.strip().replace('\n', ' / ')
    change = f'"{fb}" is cut.' if not r.strip() else f'"{fb}" becomes "{rb}"'
    short = (fb[:70].rsplit(' ', 1)[0] + ' ...') if len(fb) > 70 else fb
    entries.append(f"""{n}. **{ch.split(':')[0]}: "{short}"** The V11 batch: {src}. CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - {change}
     - Why: {why.strip().rstrip('.')}.{flag}

""")
    calls[i] = f"take (edit {n}); CT, 30 Nov: \"I agree with almost all of these\""
    n += 1
last = n - 1
P = 'manuscript/tools/book/ops.py'; s = open(P).read(); k = "]\n\n# Lines that must be italic from end to end"; assert s.count(k) == 1
open(P, 'w').write(s.replace(k, ''.join(ops_rows) + k))
P = 'manuscript/tools/book/checks.py'; c = open(P).read(); j = c.rstrip().rfind(']'); open(P, 'w').write(c[:j] + ''.join(check_rows) + c[j:])
P = 'manuscript/novel/EDITS.md'; t = open(P).read(); k = '     Build change, 28 Nov, reading V9 (not a numbered edit'; assert t.count(k) == 1
body = ''.join(entries); assert '—' not in body and '–' not in body
open(P, 'w').write(t.replace(k, body + k))
json.dump({'first': first, 'last': last, 'calls': calls}, open('manuscript/novel/v11-batch/logged.json', 'w'), indent=1)
print('logged edits', first, 'to', last, ':', len(takes))
