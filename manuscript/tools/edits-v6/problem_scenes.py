"""The scenes where people hit a problem and work it out on the page (CT, 29 Nov: "I want to see people solve
problems").

    python3 manuscript/tools/edits-v6/problem_scenes.py OUT/v6.txt OUT.csv OUT.xlsx [--edit N]

R below is written by hand: one row per scene (the scene sheet's #), with the problem, how it is worked out, who
changes, the kind, the size, and a phrase that finds a line in the scene. The script finds each scene in the built
book and the line, and writes the CSV and a workbook whose # links to the scene sheet. --edit N says in the workbook
which edit the book stood at (default: read from the newest row of ops.py).
"""
import csv, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import scene_sheet
N = str(HERE.parents[1] / "novel") + "/"
EDIT = sys.argv[sys.argv.index("--edit") + 1] if "--edit" in sys.argv else max(n for n, *_ in __import__("ops").OPS)
BOOK=sys.argv[1]
sc=scene_sheet.scenes(BOOK)
sheet=[r for r in csv.DictReader(open(N+'scene-sheet-2026-11-27.csv',newline=''))]
live=[r for r in sheet if r['Opens with']!='(cut)']
book=open(BOOK).read().split('\n')
norm=lambda s: re.sub(r'\s+',' ',s.replace('’',"'").replace('“','"').replace('”','"')).strip()
NB=[norm(l) for l in book]
byid={r['#']:(r,s) for r,s in zip(live,sc)}
sheetline={r['#']:i+2 for i,r in enumerate(sheet)}
# id, the problem, how they work it out, who changes or learns, kind, size, phrase to find a line
R=[
('41','Elijah arrives pitching an app nobody asked for.','Marta takes the pitch apart point by point, then hands him a broom. He sweeps until dusk.','Elijah: from pitching to working.','Argued and settled','Full','Nobody here needs an app'),
('46','A wrong meal is delivered to Rosa on the route.','Curtis asks her what she wants and writes it on the route sheet where she can see him do it.','Elijah learns the route is fixed by asking.','Fixed by asking','Small','Rosa asked for the less spicy one'),
('48','A Claypot launch sends Elijah into a three-day doom spiral.','Marta tells him about Gary and Sal and shuts his laptop. One real thing before noon.','Elijah: from scrolling alone to work in his hands.','Taught','Full','Gary and Sal'),
('49','Forty boxes are ordered and Elijah designs a sleek board the growers cannot use.','Marta guts it with three numbers. He lays out the plain one (with a hidden AI) and she approves it.','Elijah learns "made by us"; the hidden board comes back in Chapter 21.','Argued and settled','Full','made by us and not Claypot'),
('51','The customer, Patricia, objects to firmware an AI wrote.','Grace calls Elijah on staying silent. He and Tyler find and patch a frost-week flaw.','Elijah and Tyler; Patricia stays doubtful.','Argued, then fixed','Full','You picked nothing.'),
('52','His check-engine light is on and he cannot afford a shop.','Curtis fixes it with two dollars of hose.','Elijah learns Curtis.','Fixed by hand','Small','hose'),
('54','Elijah\'s optimized cut of Denny\'s story gets forty-one views; Denny\'s plain take spreads.','The co-op makes the channel Denny\'s.','Elijah: his way is not the way that works here.','Argued and settled','Full','Forty-one views.'),
('55','A box dies in the heat and cooks six thousand of Lupe\'s plugs.','The shed argues blame while Grace makes a plan for the other boxes and Tyler tests the board.','The co-op; the cause (the Iowa board) is still hidden.','Argued, then fixed','Full','the six this side of the river'),
('57','Elijah left the co-op\'s journal open to the internet overnight.','He rings the bell and confesses it and the Iowa board. The co-op keeps the model and adds hand checks.','Elijah confesses; the co-op changes its rules.','Argued and settled','Full','You published which houses stand empty'),
('58','Every family on the list was exposed by the breach.','Grace and Reuben write to each one by hand. Denny posts the account.','Grace and Elijah, afterward.','Fixed by hand','Full','We\'re not waiting for somebody to prove we owe them the truth'),
('59','Cash buyers are chasing Irene\'s forty acres.','Reuben deals out a land trust. The table chooses it over paying the Ochoas. Dale objects by phone, pages change, Irene signs.','The co-op; the Ochoas pay for it.','Argued and settled','Full','I\'m asking who drives her to the doctor.'),
('61','The Ochoas\' box failed in the sun.','Elijah installs the new board in the shade and signs Lupe\'s new INSTALLED BY line.','Elijah puts his name on it.','Fixed by hand','Small','INSTALLED BY'),
('62','His shouse needs a header weld and his own weld is not good enough.','Marta breaks his practice weld and welds the header herself.','Elijah learns what a passing weld is.','Taught','Full','header'),
('68','Frank\'s hardware store is closing.','The co-op buys the stock the tool library can use at honest wholesale and gives Frank the counter.','Elijah, rebuked by Denny for sitting on the chart.','Argued and settled','Full','honest wholesale'),
('69','Tyler\'s solder joints on his cyberdeck are cold.','Frank reflows them at the bench.','Tyler learns from Frank.','Taught','Small','Frank reflowed the first joint'),
('76','The co-op buys a small rover and cannot agree what it is for.','They argue it out at the wash station, and Curtis learns to drive it.','Curtis: from wanting an EMP to writing code.','Argued and settled','Full','It waters lettuce.'),
('77','Rain bellies bed three and strands the rover.','Elijah starts coding around it. Lou stops him and has him square the bed with string.','Elijah learns to fix the bed, not the code.','Taught','Full','Close the laptop.'),
('79','The big models go dark and Tyler cannot read his own firmware.','Elijah and Tyler read it line by line and find the bugs first.','Tyler learns his own code.','Taught','Full','the big models went dark'),
('81','Elijah\'s broadfork trial shows no effect.','Priya has him dig pits. His sensors only read the crust, and deep probes show the forked beds hold water.','Elijah learns to dig before he concludes.','Taught','Full','DEPTH OF SENSOR'),
('85','Sell the stove plans to fund the route, or give them away?','Elijah and Grace want to sell. Frank and Marta argue for free. The table votes free.','Elijah and Grace are outvoted.','Argued and settled','Full','It feeds people, Frank'),
('86','A stranger resells the free files, and Patricia wants a no-machine pledge.','The table argues it. Lupe signs, Hector refuses, and the co-op signs later.','The co-op; the Ochoas split.','Argued and settled','Full','pledge'),
('90','Alarm over a data center and the well.','Priya teaches Tyler to measure the well by hand with a chalked tape: seven inches below Walt\'s 1987 mark.','Tyler learns a patient baseline.','Taught','Full','1987'),
('91','A storm blacks out the county and Elijah\'s rushed update kills ridge node 7.','He and Curtis climb in the storm and fix it.','Curtis lets him onto his side of the fence.','Fixed by hand','Full','The radio never did.'),
('92','Marta is hiding a bad shoulder.','Yvonne names it a rotator cuff while they cook, and the women push Marta to train Tyler to weld.','Marta agrees to a successor.','Argued and settled','Full','Yvonne'),
('93','Elijah\'s failure model has no people in it.','The room adds them: Denny\'s burnout, Marta\'s shoulder, the route\'s money.','Elijah adds the names column.','Argued and settled','Full','Burnout, said Priya'),
('95','Grace has three minutes at the county meeting.','Priya says lead with a number. Grace says lead with a person. They land on one name, then the number, then stop.','Both.','Argued and settled','Full','Then the number. Then stop.'),
('97','Tyler\'s welds keep failing.','Marta teaches from a bucket with her hands pinned. He finds the rod oven unplugged and the rods wet.','Tyler finds the cause himself.','Taught','Full','rod oven'),
('102','Elijah is wrecked after the tea circle.','Marta takes him to the shop and talks him through one bracket, and tells him about her cousin Emeka.','Elijah finishes the bracket.','Taught','Full','bracket'),
('108','The trust\'s payment to Irene comes up short.','Grace sits on it for a week. She and Elijah fight and make up at the pond. The table shares it.','Grace and Elijah: secrets on both sides, then shared.','Argued and settled','Full','Give me a week'),
('109','Tyler\'s trimmer cuts a branch of Walt\'s juniper to bare wood.','Wren shows him jin, and the rule: don\'t cut without green.','Tyler learns from Wren.','Taught','Full','jin'),
('113','The tractor locks out a new sensor until a dealer pairs it, with the squash due in.','Curtis and Lou revive Walt\'s old tractor.','The co-op harvests with what runs.','Fixed by hand','Full','dealer'),
('114','The little rover is down again and Priya wants the tall one.','In Irene\'s kitchen Marta, the treasurer, says not this year. Priya, Grace and Irene argue her round.','Marta: "Let\'s order one."','Argued and settled','Full','Let\'s order one'),
]
H=['#','Chapter','When','Who is on the page','The problem','How they work it out','Who changes or learns','Kind','Size','A line from the page','Line','Words']
out=[H]; miss=[]
for sid,prob,how,who,kind,size,ph in R:
    r,s=byid[sid]; paras=s[2]
    first=NB.index(norm(paras[0]))+1
    q=''; ln=''
    for j,p in enumerate(paras):
        if ph in norm(p):
            sents=re.split(r'(?<=[.!?"])\s+', norm(p))
            hit=[x for x in sents if ph in x]
            q=(hit[0] if hit and len(hit[0])<220 else norm(p)[:200]); ln=NB.index(norm(p))+1; break
    if not q: miss.append((sid,ph))
    out.append([sid,r['Chapter'],r['When'],r['On the page'],prob,how,who,kind,size,q,ln or first,int(r['Words'])])
csv.writer(open(sys.argv[2],'w',newline=''),lineterminator='\r\n').writerows(out)
print(len(out)-1,'rows; missing quotes:',miss)
from collections import Counter
print(Counter(x[7] for x in out[1:]), Counter(x[8] for x in out[1:]))
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
wb=Workbook(); ws=wb.active; ws.title='Problems worked out'
ws.append(H)
U='https://docs.google.com/spreadsheets/d/13hXnHxprSx-IGW_-TOFzeJFHIpzWyicHx_NtTgaya7o/edit#gid=1437472826&range=A%d'
for row in out[1:]:
    ws.append(['=HYPERLINK("%s","%s")' % (U % sheetline[row[0]], row[0])]+row[1:])
for i,w in enumerate([6,28,26,34,44,56,40,18,8,50,7,7]):
    ws.column_dimensions[ws.cell(row=1,column=i+1).column_letter].width=w
for c in ws[1]: c.font=Font(name='Arial',bold=True); c.fill=PatternFill('solid',fgColor='EFEFEF'); c.alignment=Alignment(wrap_text=True,vertical='top')
for rw in ws.iter_rows(min_row=2):
    for c in rw: c.alignment=Alignment(wrap_text=True,vertical='top'); c.font=Font(name='Arial')
ws.freeze_panes='B2'
w2=wb.create_sheet('Read me')
i16=next(k for k,r in enumerate(sheet) if r['Chapter'].startswith('Chapter 16'))
n16=sum(1 for r in sheet[i16:] if r['Opens with']!='(cut)')     # live scenes from Chapter 16 on (the cut row is not a scene)
for t in ['Scenes from Chapter 16 on where people hit an obstacle and work it out on the page: %d of the %d scenes in those chapters.' % (len(out)-1, n16),
 'Counted by Claude from the scene sheet on 29 Nov 2026; this build is at edit %s. Each # opens that scene\'s row in the scene sheet.' % EDIT,
 'Kind: "Argued and settled" is a disagreement talked through to a decision. "Taught" is one person showing another. "Fixed by hand" or "by asking" is a fix with little talk.',
 'Size: Small is a few lines inside a larger scene. Full is most of a scene.',
 'Not in this list: scenes where a problem is raised and not solved (the pay vote, the county vote, the arms), and scenes where one is solved in a sentence of summary (the boxes\' first week and the third build weekend in Chapter 19, Irene and Dale reworking the trust in Chapter 23, Frank\'s deal in Chapter 25).']:
    w2.append([t])
w2.column_dimensions['A'].width=120
for rw in w2.iter_rows():
    for c in rw: c.alignment=Alignment(wrap_text=True,vertical='top'); c.font=Font(name='Arial')
wb.save(sys.argv[3])
