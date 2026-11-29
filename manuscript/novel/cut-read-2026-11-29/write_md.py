import json,re
SP='/tmp/claude-0/-home-user/9074465d-82e3-5b46-8906-194abed8f040/scratchpad'
rows=json.load(open(SP+'/work/cut-list-rows.json'))
# overrides to marks
OV={'13':'HIS','40':'HIS','43':'HIS','36':'HIS','2':'DOC'}
for r in rows:
    if r['key'] in OV: r['mark']=OV[r['key']]
def shortchap(c):
    if not c: return '?'
    m=re.match(r'Chapter (\d+):',c)
    if m: return 'Ch '+m.group(1)
    if c.startswith('Act '): return 'Act'
    return c
def clean(s):
    s=s.replace('—',',').replace('–','-').replace('|','/')
    s=s.replace('“','"').replace('”','"').replace('’',"'").replace('‘',"'")
    return s.strip()
def q(s,n=34,tail=False):
    s=clean(s)
    w=s.split()
    k=6 if not tail else 5
    if len(w)<=k: return s
    return ' '.join(w[-k:]) if tail else ' '.join(w[:k])
PAGES=119947/858
out=[]
A=out.append
A('# V10 cut candidates, in book order (29 Nov 2026)')
A('')
A('Cut nothing until you say which. Built from the text at edit 494.')
A('')
A('**Answer first.** The candidates that nothing later depends on come to about 1,240 words, about 9 large print pages. The 30 pages you need to get under 828 are about 4,200 words. The rest of the list is protected (your words, plants, explaining lines, problem scenes), so the gap is your call, row by row.')
A('')
A('How to read it: **Call** is CUT (nothing later depends on it, the whole span can go), TRIM (part can go, the rest stays; Words says how much) or WEIGH (something protects it; Words is the whole span if you open it). **His** is HIS (your dictated or typed words, logged in EDITS.md), DOC (in your 19 Nov Doc, no edit changed it), MIX (both; the What depends column says which words) or CLAUDE (Claude\'s words). **Sample** marks Chapters 0 to 10, the published sample. **Page** is waiting on your V10 large print PDF.')
A('')
A('| No. | Ch | Page | Starts ... ends | Words | Kind | Call | What depends on it later | His | Sample |')
A('|---|---|---|---|---|---|---|---|---|---|')
for n,r in enumerate(rows,1):
    if r['call']=='CUT': w=str(r['words'])
    elif r['call']=='TRIM': w=f"trim {r['saved']} of {r['words']}"
    else: w=f"{r['words']} if opened"
    A(f"| {n} | {shortchap(r['chapter'])} | ? | {q(r['first'])} ... {q(r['last'],30,True)} | {w} | {clean(r['kind'])} | {r['call']} | {clean(r['dep'])} | {r['mark']} | {'yes' if r['sample'] else ''} |")
cut=sum(r['saved'] for r in rows if r['call']=='CUT')
trim=sum(r['saved'] for r in rows if r['call']=='TRIM')
wei=sum(r['words'] for r in rows if r['call']=='WEIGH')
cc=sum(1 for r in rows if r['call']=='CUT'); tc=sum(1 for r in rows if r['call']=='TRIM'); wc=sum(1 for r in rows if r['call']=='WEIGH')
allw=sum(r['words'] for r in rows)
samp=[str(n) for n,r in enumerate(rows,1) if r['sample']]
A('')
A('## Totals')
A('')
A(f'- CUT: {cc} rows, {cut} words, about {cut/PAGES:.1f} pages.')
A(f'- TRIM: {tc} rows, {trim} words that can go, about {trim/PAGES:.1f} pages.')
A(f'- CUT and TRIM together: {cut+trim} words, about {(cut+trim)/PAGES:.1f} pages.')
A(f'- WEIGH: {wc} rows, {wei} words in the spans, about {wei/PAGES:.1f} pages if you opened every one. That is not a recommendation.')
A(f'- Every row: {allw} words, about {allw/PAGES:.1f} pages.')
A(f'- What you need: 858 pages down to 828 is 30 pages, about 4,200 words.')
A(f'- Pages are an estimate: 119,947 words over 858 pages is {PAGES:.1f} words a page, so treat the page figures as plus or minus a page or two.')
A(f'- Rows in the published sample (Chapters 0 to 10): {", ".join(samp)}.')
txt='\n'.join(out)+'\n'
open(SP+'/work/CUT-LIST-2026-11-29.md','w').write(txt)
bad=[c for c in ('—','–') if c in txt]
print('dash chars',bad,'rows',len(rows),'len',len(txt))
print(cut,trim,wei,allw)
