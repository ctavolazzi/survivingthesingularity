"""make_list.py BOOK.txt : write V11-BATCH-2026-11-30.md from picks.py and the dataset."""
import csv, re, sys
sys.path.insert(0, 'v11-batch')
from picks import TAKES
book = open(sys.argv[1]).read()
lines = book.split('\n')
rows = {x['#']: x for x in csv.DictReader(open('revision-dataset-2026-11-29.csv'))}
gaps = {x['#']: x for x in csv.DictReader(open('show-tell-gaps-2026-11-29.csv'))}

def chapter_at(pos):
    ch = ''
    off = 0
    for l in lines:
        if re.match(r'^(Chapter \d+|Epilogue|Appendix|Meanwhile|Pondwater|Afterword|About This Book)', l) and len(l) < 80:
            ch = l
        off += len(l) + 1
        if off > pos: break
    return ch

def sent_bounds(text, a, b, pad=1):
    """widen [a,b) to sentence boundaries, plus pad sentences each side, inside the paragraph(s)."""
    s = a
    for _ in range(pad + 1):
        m = max(text.rfind('. ', 0, max(s - 1, 0)), text.rfind('\n', 0, max(s - 1, 0)), text.rfind('" ', 0, max(s - 1, 0)), text.rfind('? ', 0, max(s - 1, 0)))
        if m < 0 or text[m] == '\n':
            s = m + 1 if m >= 0 else 0
            break
        s = m + 2
    e = b
    for _ in range(pad + 1):
        cands = [x for x in (text.find('. ', e), text.find('\n', e), text.find('? ', e), text.find('." ', e)) if x >= 0]
        if not cands: e = len(text); break
        m = min(cands)
        if text[m] == '\n': e = m; break
        e = m + (2 if text[m:m+2] == '."' else 1)
    return s, e

def q(txt):
    return '\n'.join('> ' + l for l in txt.strip().split('\n'))

out = []
W = out.append
takes = []
for i, f, r, note in TAKES:
    p = book.index(f)
    takes.append((p, i, f, r, note))
takes.sort()
saved = sum(len(f.split()) - len(r.split()) for _, _, f, r, _ in takes)
sample = [i for p, i, f, r, n in takes if i in rows and 'sample' in rows[i]['Flags']]
ending = [i for p, i, f, r, n in takes if i in rows and 'ending' in rows[i]['Flags']]
yours = [i for p, i, f, r, n in takes if i in rows and rows[i]['Whose words (record)'].startswith('CT')]

W('# V11: the one list (30 Nov 2026)\n')
W('Everything left, in one place, with my pick for each. Nothing here is in the book yet. Approve the whole list in a word, or name the ones to strike or change.\n')
W(f'- **Changes I would make: {len(takes)}.** They take about {saved} words out. {len(sample)} are in Chapters 0 to 10 (the published sample, which already has to be remade for edits 474 to 491). {len(ending)} are in Chapter 37 to the end. {len(yours)} touch words the record says are yours; each of those is marked.')
W('- **Options I would leave: the rest of the 305**, listed at the bottom with the reason, so you can pull any of them up.')
W('- The book is 46 large print pages over the limit, and this list does not fix that. It is a tighter book, not a shorter one.\n')

W('## Part 1. The slips and the open questions\n')
W('Done tonight (edits 502 to 506): the ninety-nine-year lease, Curtis\'s dragon, the first Friday dinner, the first two weeks, Rosa\'s wrist. The lecture count stays as it is.\n')
W('**Still open, with my pick:**\n')
W('1. **Rosa speaks before "the first thing she\'d said" (Ch 38).** Give the early "What does this mean?" to Irene. Shown in Part 2.')
W('2. **Rosa quotes a line you cut (Ch 38).** "You told me it doesn\'t change my dinner." becomes "You told me a bajillion robots couldn\'t replace me." Shown in Part 2.')
W('3. **Gaelen or Galen.** Settled: the book says Gaelen all three times, on your ruling. No change.')
W('4. **The two hoarding lines** (Curtis in Ch 17, Priya in Ch 26, nearly the same words). Leave both. With the dragon line in, Priya is now throwing Curtis\'s own line back at him while he sticks up for the CEO.')
W('5. **The receipt\'s day (Ch 17).** Elijah tells Lou the lien sale is "This Sunday", and the receipt came "Two days later", after the sale. Make it "The next morning". Shown in Part 2.')
W('6. **The Sunday table is long** (you said "I want it to be brief"; it is 1,067 words). Leave it. Every line in it is one you dictated, and cutting your lines is your call.')
W('7. **Lines I invented in the Sunday chat** ("Does anybody here read music?", Priya\'s "Seventy-six", Lou\'s Friday invitation, the father and the carrot, the dry end of the shed, "A few days later", "You\'ve seen how he gets"). Keep all. Lou\'s invitation is now what the first Friday dinner hangs on.')
W('8. **Priya, "she\'s right"** (your note: "God, she\'s always such a bitch. But she\'s right."). Leave it off the page. It reads as your reaction to her, not a line for Elijah.')
W('9. **The rover\'s price.** Leave it off the page.')
W('10. **Later chapters do not mention the cottages, the ponies or the hundred acres.** Leave them. Nothing later contradicts the bigger farm, and adding mentions would be padding.\n')

W('## Part 2. The changes I would make, in book order\n')
W('Each one shows the passage as it is and as it would be. "Yours" means the record says the words being changed are yours.\n')
cur = None
k = 0
for p, i, f, r, note in takes:
    ch = chapter_at(p)
    if ch != cur:
        cur = ch
        tag = ''
        n = re.match(r'Chapter (\d+)', ch)
        if n and int(n.group(1)) <= 10: tag = ' (in the sample)'
        if n and int(n.group(1)) >= 37: tag = ' (the ending: lightest touch)'
        W(f'\n### {ch}{tag}\n')
    k += 1
    s, e = sent_bounds(book, p, p + len(f))
    before = book[s:e]
    after = book[s:p] + r + book[p + len(f):e]
    after = re.sub(r'  +', ' ', after)
    kind = ''
    if i in rows:
        x = rows[i]
        kind = {'cut': 'cut', 'tell-shown': 'cut (told, and already shown)', 'swap': 'swap', 'combine': 'combine', 'trim': 'trim'}[x['Kind']]
        if x['Whose words (record)'].startswith('CT'): kind += ', yours'
        why = note or x['What is wrong, or what they share'].split(';')[0].rstrip('.')
        if len(why) > 190: why = why[:187].rsplit(' ', 1)[0] + ' ...'
    elif i.startswith('G'):
        kind = 'told, not shown: one beat added'
        why = gaps[i[1:]]['Why'].split(';')[0]
        if len(why) > 190: why = why[:187].rsplit(' ', 1)[0] + ' ...'
        why += ' (' + note + ')'
    else:
        kind = 'continuity'
        why = note
    W(f'**{k}.** *{kind}.* {why[0].upper() + why[1:]}.' if not why.endswith(('.', ')', '"')) else f'**{k}.** *{kind}.* {why[0].upper() + why[1:]}')
    W('\nBefore:\n' + q(before))
    W('\nAfter:\n' + q(after) + '\n')

# Part 3
taken = {i for i, *_ in TAKES}
covered = {'77': '79', '78': '79', '94': '95', '147': '148', '177': '176', '217': '218', '287': '286'}
W('\n## Part 3. What I would leave, and why\n')
W('One line each, in book order. The reasons are short on purpose; the full case for each is in the dataset.\n')
REASON = {
 'yours': 'Your line, in your voice. I would not reword it.',
 'ending': 'The ending and the back matter get the lightest touch, and nothing here is wrong.',
}
OVERRIDE = {
 '45': 'You ruled on this tonight: it stays.',
 '64': 'The trim would take five of your sentences to save 55 words; "There was sincerity" is part of your rhythm.',
 '103': 'One of your own lines that the writing rules hold up as your voice. It stays.',
 '106': 'Your image, as you dictated it on 28 Nov.',
 '186': '',
 '202': 'You kept this after the repeat was flagged to you.',
 '210': 'You said "Keep it."',
 '134': 'Marta\'s "seven Sundays running" a few lines down matches it.',
 '37': 'Your smell line. I would leave it.',
 '100': 'Your storyteller\'s voice ("or set of reasons"). I would leave it.',
 '112': 'Your storyteller\'s voice, like "life gets in the way sometimes". I would leave it.',
}
cur = None
left = 0
for n in sorted(rows, key=int):
    if n in taken: continue
    x = rows[n]
    left += 1
    ch = x['Chapter'].split(':')[0]
    if ch != cur:
        cur = ch; W(f'\n**{ch}**\n')
    words = x['The words'].strip()
    if len(words) > 110: words = words[:107].rsplit(' ', 1)[0] + ' ...'
    if n in covered:
        why = 'Covered by a change in Part 2 on the same line.'
    elif n in OVERRIDE and OVERRIDE[n]:
        why = OVERRIDE[n]
    elif 'ending' in x['Flags']:
        why = REASON['ending']
    elif x['Does the case hold'].startswith('close'):
        kc = re.split(r'(?<=[.!?])\s', x['Case for keeping'].strip())
        why = 'The case for keeping it is good: ' + ' '.join(kc[:2])
        if len(why) > 260: why = why[:257].rsplit(' ', 1)[0] + ' ...'
    elif x['Whose words (record)'].startswith('CT'):
        why = REASON['yours']
    else:
        why = 'A fair option, but the page reads fine as it is and the gain is too small to touch it.'
    W(f'- ({x["Kind"]}) "{words}" {why}')
W('\n**Told and not shown, left as they are**\n')
W('- (Ch 17) "Some of the jokes were not for mixed company. He apologized for those, sincerely, every time, to every woman at the table, by name." Showing it means writing an off-color joke for Curtis, and that joke is yours to write. Say the word and I will draft one.')
W('- (Ch 17) "the trauma of recent events coursing through him". Your words, and Marta\'s food bank line a few pages earlier already shows what he is carrying.')
def scrub(l):
    if l.startswith('>'): return l
    l = re.sub(r"\s*\(\d{4}(?:, \d{4})*\)", '', l)
    l = re.sub(r"\bReasons? \d(?: and \d)?(?:, [a-z]+)?: ", '', l)
    l = re.sub(r"\bCT's\b", 'your', l); l = re.sub(r"\bThe author's own\b", 'Your own', l); l = re.sub(r"\bthe author's\b", 'your', l)
    l = re.sub(r"\bCT\b", 'you', l)
    l = l.replace('A combine: t', 'T').replace('A combine: a', 'A')
    l = l.replace('The case for keeping it is good: ', 'Keep: ')
    l = re.sub(r"\s*\((?:[^()]*?\b(?:L|lines? )\d{3,4}[^()]*)\)", '', l)
    l = re.sub(r",?\s*\b(?:at |on |from )?(?:L|lines? )\d{3,4}(?: (?:to|and) L?\d{3,4})?", '', l)
    l = re.sub(r"\b\d{4}(?: and \d{4})?'s\b", "the earlier line's", l)
    return l
open('V11-BATCH-2026-11-30.md', 'w').write('\n'.join(scrub(l) for l in '\n'.join(out).split('\n')) + '\n')
print(len(takes), 'takes;', left, 'left;', saved, 'words out; sample', len(sample), 'ending', len(ending), 'yours', len(yours))
