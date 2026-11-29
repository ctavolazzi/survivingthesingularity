#!/usr/bin/env python3
"""Assemble the cut list (book order) from the reader candidates plus my extras.

Reads work/flat3.json (88 reader candidates with dependency checks, chapter, sample flag)
and writes work/cut-list-rows.json and work/CUT-LIST-2026-11-29.md.
Call codes: CUT = nothing later depends on it; TRIM = part can go, rest stays; WEIGH = something protects it
(his words, a plant, an explaining line, a problem scene). Words: CUT = whole span; TRIM = words that can go;
WEIGH = words in the span if he opens it.
"""
import json, re, sys

SP = '/tmp/claude-0/-home-user/9074465d-82e3-5b46-8906-194abed8f040/scratchpad'
rows = json.load(open(SP + '/work/flat3.json'))
book = open(SP + '/out/book.txt').read().split('\n')
heads = json.load(open(SP + '/work/heads2.json'))


def chap(line):
    cur = None
    for i, l in heads:
        if i <= line:
            cur = l
        else:
            break
    return cur


def wc(a, b=None):
    b = b or a
    return len(' '.join(book[a - 1:b]).split())


# call, saved words (for CUT/TRIM), dependency note, mark override (None = auto)
D = {
 0: ('WEIGH', 0, 'The "wires" in the next line only make sense because of the trick lines here. Two sentences are his (edit 252). Only "Nobody was cheating." (4 words) is free.', None),
 1: ('TRIM', 29, 'Nothing later quotes it. Cut the first and third "ordinary" statements (29 words). Keep "They weren\'t villains. That was the terrifying part.", the root of "Not because anybody\'s evil" in Chapter 6.', None),
 2: ('CUT', 44, 'Nothing depends on it. It is the third sentence of the line, his hand-edited sentence, and the book\'s only starship image.', None),
 3: ('WEIGH', 0, 'Sentences 2 to 4 are his (edit 260) and give the motive for the night. "Prediction" in the next paragraph leans on them.', None),
 4: ('WEIGH', 0, 'Answers his own question (edit 264: why the tower was off a week). Plants "off the deep end" for David (Ch 7) and Grace\'s letter (Ch 15).', None),
 5: ('WEIGH', 0, 'The only place the book sets up map and territory, and the turn "he finally took it personally". His dictated phrase (edit 269) is inside it.', None),
 6: ('WEIGH', 0, 'Nothing later quotes it. The last two sentences are his and he approved the paragraph (edit 36). Sets up the club soda that closes the scene.', None),
 7: ('WEIGH', 0, 'Nothing later quotes it. Sentence 1 is his confirmed wording (edit 147); it is why he pushes record, and "Just say it once" answers it.', None),
 8: ('CUT', 105, 'Nothing depends on it. Only a soft echo at "prior dating history" in Ch 26. It goes whole (the third sentence opens with "But"), so there is no smaller trim. Words are his, from edit 96 ("the forever lines").', None),
 9: ('CUT', 122, 'Nothing depends on it. "Both sides like you" repeats the lines just before; "beginner\'s luck" is told differently at Ruby\'s pitch. The dialogue is his (edit 47).', None),
 10: ('WEIGH', 0, 'His smell example, kept as the book\'s model "verb that carries the physics" line. One of only about 17 smells in the book.', None),
 11: ('WEIGH', 0, 'His words, rewritten by him twice (edits 225, 280). Ruby\'s "But if I were in your shoes" answers it. The view count is said twice here; that was flagged to him before.', None),
 12: ('TRIM', 55, 'Five sentences, about 55 words, can go; their facts live elsewhere (Ruby sends the pass, the woman is never named, her warning is quoted again in Ch 11, the father\'s rule is in Ch 0). Keep "He was always someone who had trusted his gut", which plants his dictated line in Ch 15. The cut words are his.', None),
 13: ('WEIGH', 0, 'His dictated answer (edit 371) to his own "didn\'t he save his money?". "His savings, until they ran out" in Ch 31 echoes it.', None),
 14: ('WEIGH', 0, 'His words (edit 371, 28 Nov) and the paragraph he defended on 29 Nov (edit 475). Nothing later quotes it.', None),
 15: ('WEIGH', 0, 'He asked for these small arguments (edit 371b); the words are Claude\'s. Nothing later depends on it.', 'CLAUDE'),
 16: ('TRIM', 17, 'If you want Ch 11 shorter: three of his sentences ("That\'s the whole secret, man" and two more, 17 words). Cutting the whole 52 drops his "capital was first" idea. Nothing later breaks either way.', None),
 17: ('WEIGH', 0, 'Gus\'s "Gus would come" in a later paragraph treats the number as a standing offer. "No, take my number" is his (edit 65).', None),
 18: ('WEIGH', 0, 'Sets up "Greedy little grub, at six" in Ch 14. His (edit 370). The truck and porch-light sentence repeats the two lines before it, but cutting only that is a small trim.', None),
 19: ('WEIGH', 0, 'Ch 18 calls back "took stock" (edit 421). His beat (edit 326); it is why the shower is the low point.', None),
 20: ('WEIGH', 0, 'The only line that says he started smoking again. His original text. A mood action he has praised.', None),
 21: ('WEIGH', 0, '"I didn\'t want to be the crackpot again" in Ch 25 leans on it. His dictation (edit 325), asked for to show his insecurity.', None),
 22: ('WEIGH', 0, 'Explains the lowest night in the book. His dictation (edit 325). Nothing later quotes it.', None),
 23: ('WEIGH', 0, 'The only place that says what the last relationship was. Ch 8, Ch 23 ("not to date where you eat") and Ch 26 ("prior dating history") lean on it. His beat (edit 69), Claude\'s words.', 'CLAUDE'),
 24: ('WEIGH', 0, 'Nothing later needs sentences 2 to 7, but they are his dictation (edit 98). Elijah\'s "She kept the payments off the table" in Ch 32 echoes it.', None),
 25: ('TRIM', 9, 'Cut "The stages, the podcasts, the rate he didn\'t have." (9 words, Claude\'s example; repeats a list earlier in the same scene). Keep the million-dollar line, which is his.', None),
 26: ('WEIGH', 0, 'His beats in his order (edit 79), left in on purpose in the pronoun pass (edit 373). "He came up empty" is his own phrase.', None),
 27: ('WEIGH', 0, 'His paragraph (edit 82). The only line that says he left on Friday morning; the Ch 14 opening and the calendar rest on it.', None),
 28: ('WEIGH', 0, 'His typed words (edit 376). You ruled on 29 Nov that "wingnut" stays all four times, and this is one of them.', None),
 29: ('TRIM', 6, 'Only "It thanked him for his service." (6 words) is free. The rest is the only cause for the lost income and the Tuesday and Wednesday anchor the lien clock uses.', None),
 30: ('CUT', 61, 'Nothing depends on it. The old man comes back through other lines in Ch 15, Ch 35, Ch 39 and the Appendix. The words are the dictation in his 19 Nov Doc.', None),
 31: ('WEIGH', 0, 'His dictated turn of the chapter (edit 382). Answers "waiting to feel different" in the line before.', None),
 32: ('WEIGH', 0, 'His words (edit 386). The call scene already shows the warmth; nothing later leans on this line.', None),
 33: ('WEIGH', 0, 'Nothing later leans on the boots or "light as a feather". All 49 words are his dictation (edit 228). If you agree, cut from "But there was a certain temperance" through "light as a feather" and keep "He moved gently." (Lou\'s gentle hand in Ch 37 rests on it).', None),
 34: ('WEIGH', 0, 'The uncle, Hopi and Eagle Scout appear only here; no line relies on them. His dictation (edit 228).', None),
 35: ('WEIGH', 0, 'The reasons he lies about the arms. "He had meant to trust nobody with this", a few paragraphs later, rests on it.', None),
 36: ('TRIM', 30, 'Remove "It felt like a scene from a movie... didn\'t faze him" (24 words) and "What is even happening, he thought." (6). The first contradicts the two dreaming beats. All his words (edit 396). Or drop only the first.', None),
 37: ('WEIGH', 0, 'The line repeats "I don\'t care" three times, but it is the only place Praether says you "ain\'t getting them back". His (edit 230).', None),
 38: ('WEIGH', 0, 'It opens the new scene after the jump and pays off "They\'ll be here on Wednesday" in the Praether scene; "setting down something heavy" needs it. Sentence 2 is Claude\'s but carries his "delivered to a separate location" beat. Two of three sentences are his.', None),
 39: ('WEIGH', 0, 'The secrecy is told several times, but the plants sheet pays "why must the arms stay secret" a few lines later, and the harvest fire (Ch 27), the arms meeting (Ch 34) and the leaving scene (Ch 36) lean on this stretch. His words.', None),
 40: ('WEIGH', 0, 'His dictation (edits 242, 409). Sets up the wrong perfume guess that Grace corrects, and "better than anyone" is paid in Pondwater.', None),
 41: ('WEIGH', 0, 'Nothing later quotes it. All five sentences are his (edit 106).', None),
 42: ('WEIGH', 0, 'Nothing later quotes it. His (edit 411). Inside the Rosa problem scene.', None),
 43: ('WEIGH', 0, 'Different fact from the line before (what households get). His dictation of 29 Nov (edit 494). Inside a problem scene.', None),
 44: ('TRIM', 29, 'Cut the 29-word forfeiture speech (the second paragraph only). Nothing relies on "forfeiture", "feds" or the cruiser. Keep the Curtis two-finger wave. Claude\'s words, 22 Nov.', 'CLAUDE'),
 45: ('WEIGH', 0, 'Nothing later refers back to it, but it is all his (edit 417, 28 Nov) and sits next to the Curtis and Grace open question.', None),
 46: ('TRIM', 54, 'Only the second paragraph (54 words) is free: no function later. Keep the first, the one line that shows the feed feeding on him. His words (edits 114, 115).', None),
 47: ('WEIGH', 0, 'The call is named three times before it is shown. Claude flagged this to you in edit 423 and you have not ruled. The last two sentences are yours.', None),
 48: ('WEIGH', 0, 'Nothing later depends on it. The last line is his dictated thought (edit 421). Inside the Gary and Sal problem scene.', None),
 49: ('WEIGH', 0, 'His dictated beat (edit 427). Gives the want that makes Marta\'s critique land. The chores part repeats the opening of Ch 18.', None),
 50: ('WEIGH', 0, 'Nothing later quotes it. Original text in a problem scene (Marta and the design).', None),
 51: ('WEIGH', 0, 'Carries the Curtis and Grace "agreed" question, one of your open questions, and his words.', None),
 52: ('WEIGH', 0, 'Claude\'s words (edit 132). Nothing on any sheet rests on it; soft leans only (the "file" Tyler mentions later in the same scene). Cut is mechanically clean; a judgment call about weight in a problem scene.', 'CLAUDE'),
 53: ('WEIGH', 0, 'The only plain statement of Lou\'s method, which Ch 35 calls back ("He did what he always did", three questions, then "one thing").', None),
 54: ('TRIM', 8, 'Cut only "Nobody had to ask where that line came from." (8 words), which restates Denny\'s "no" a few lines up. The rest is original text and Ch 31 leans on the money rule.', None),
 55: ('TRIM', 36, 'Cut the bracket sentence and "He liked it a lot more than he had expected..." (36 words, both Claude\'s). Keep "Elijah forgot about the crimper."', 'CLAUDE'),
 56: ('WEIGH', 0, 'The only line that says Priya could have done it by phone; it answers Reuben\'s "Then go" just before it.', None),
 57: ('WEIGH', 0, 'The only place that states his obstacle. Ch 26 ("prior dating history"), Pondwater ("did you date a coworker before?") and the bed scene ("a rule about not messing things up") lean on it.', None),
 58: ('WEIGH', 0, 'Nothing later depends on it, but it is his dictation (edit 458) and he put the laugh before the head on the shoulder.', None),
 59: ('WEIGH', 0, 'His dictation of 29 Nov (edit 489). Gives new information (names he knew were expensive) and answers "No, not quite."', None),
 60: ('CUT', 40, 'Nothing depends on it. But these are his dictated sentences of 29 Nov (edit 489), so it goes to you marked his.', None),
 61: ('WEIGH', 0, 'Nothing later refers back. His dictation of 29 Nov (edit 489).', None),
 62: ('WEIGH', 0, 'All his (edit 226). You kept it on 29 Nov when asked. Gives the not-rocking-the-boat reason that the later "We work together" does not.', None),
 63: ('WEIGH', 0, 'His dictation (edit 224). The last sentence gives "Absolutely fucking not." its speaker.', None),
 64: ('WEIGH', 0, 'Nothing later breaks. All his dictation (edit 224).', None),
 65: ('WEIGH', 0, 'His dictation (edit 436). Gives three facts, including the new fretboard.', None),
 66: ('WEIGH', 0, 'No sentence can go cleanly. Mostly his (edit 240).', None),
 67: ('WEIGH', 0, 'Nothing later quotes it. His (edit 240).', None),
 68: ('WEIGH', 0, 'Nothing later depends on it ("does Tyler know" opens in this scene and pays off at the Thanksgiving table). His (edit 229).', None),
 69: ('TRIM', 4, 'Cut only "Marta\'s shop stayed lit." (4 words). The rest sets up the lit-versus-hole contrast and node 7.', None),
 70: ('WEIGH', 0, 'Claude\'s words. The only line that puts the names column in the library; Priya\'s "I checked that file" at the Thanksgiving table rests on it.', 'CLAUDE'),
 71: ('WEIGH', 0, 'You ruled on 27 Nov (edit 300): "The line about his father stays." Nothing later quotes it, but it is the sixth telling of "never take a handout" (Ch 0, 8, 10, 12, 15 and here). A trim cannot isolate that sentence.', None),
 72: ('WEIGH', 0, 'The last two sentences are the only on-page source for Wren\'s "You said you were done bringing plans" in the arms meeting. The only trim is the first two sentences (about 20 words).', None),
 73: ('TRIM', 19, 'Cut from "Nobody knows who said it first" (19 words). Keeps Marianne and her card; the Khan idea is not told a third time at length.', None),
 74: ('WEIGH', 0, 'Nothing points at it, but the Afterword echoes "grow our food, build our houses". Original text.', None),
 75: ('WEIGH', 0, 'Nothing later breaks. It is the only line that shows why the no hurt. Original text.', None),
 76: ('WEIGH', 0, 'His dictated closing scene (edit 213). The control lesson is told again in Ch 35.', None),
 77: ('WEIGH', 0, 'The pee line is his statement of what the book is about, kept once already. The cowboy-and-car turn is repeated in the next two lines.', None),
 78: ('WEIGH', 0, 'Nothing else quotes it. Two of the three lines are his words verbatim.', None),
 79: ('WEIGH', 0, 'Nothing later depends on it. His (edit 359). In the chapters you want touched least.', None),
 80: ('TRIM', 73, 'Four sentences, 73 words, "Their story follows a man..." to "...starts listening". Nothing depends on them. Three are original text, so they go to you as his.', None),
 81: ('TRIM', 52, 'Cut "We are getting better at producing things..." and "The food can still grow..." (52 words). Keep "Those fears deserve a better answer." Original text in the Afterword.', None),
 82: ('TRIM', 20, 'Cut only the first line, "If we have all the tools necessary...why wouldn\'t we?" (20 words). Keep the "because they want to / because they have to" line. Original text.', None),
 83: ('WEIGH', 0, 'Nothing depends on it. Original text, in the Afterword. It restates "What if it all goes right?" from the Afterword\'s opening.', None),
 84: ('WEIGH', 0, 'Nothing in the book depends on it, but the four labels, Marta\'s Luddite objection and "We\'ll-Sees" exist only here. Original text.', None),
 85: ('TRIM', 24, 'Already names plus one phrase; trimming each to a name and one phrase saves about 24 words, not most of the 167. Nothing depends on it.', None),
 86: ('CUT', 107, 'Nothing depends on it. Back matter; every place is shown in a scene. Original text.', None),
 87: ('CUT', 210, 'Nothing depends on it. Back matter; every event is shown in a scene. Claude\'s words, added 20 Nov.', 'CLAUDE'),
}

# Extras I found on my own read. (id, start, end, firstWords, lastWords, words, kind, call, saved, dep, mark)
X = [
 ('X1', 1670, 1672, 'Elijah carried the name around for a day.', 'He decided to ask Lou for help.', 68, 'explaining', 'WEIGH', 0,
  'Nothing later quotes it. It rests on the lie told a few paragraphs earlier, and "He decided to ask Lou" moves the plot.', 'HIS'),
 ('X2', 2890, 2894, 'On the last market Saturday in June,', 'so he sat down on the bed.', 174, 'connective', 'WEIGH', 0,
  'Claude\'s way in (edit 489, flagged). The soldering iron on the only chair comes back when she moves it to take the chair, and "sitting on her bed" is used again in the talk. Chapter 27 returns to this room. A trim of the stairwell and some room objects is possible (about 60 words).', 'CLAUDE'),
 ('X3', 2896, 2900, '"You\'ve read Kurzweil?"', 'forgot he was sitting on her bed.', 77, 'summary-of-shown', 'WEIGH', 0,
  'Claude\'s four lines and the summary of the talk (edit 489, flagged). Kurzweil appears nowhere else in the book. It is his beat ("the two of them excited about it"), so cutting it drops his beat, not his words.', 'CLAUDE'),
 ('X4', 2948, 2949, 'And we help each other learn." She counted', 'Marta\'s got me breaking welds."', 62, 'repeated-lesson', 'TRIM', 36,
  'The list of who taught whom (edit 489, flagged). Cut from "And we help each other learn" through "Marta\'s got me breaking welds." and "That\'s how it starts." (about 36 words). The scenes already show each teaching. Keep his Curtis pop culture line. Claude\'s words.', 'CLAUDE'),
 ('X5', 3330, 3356, 'Priya went out to the pump house', 'and February, and March.', 630, 'repeated-lesson', 'WEIGH', 0,
  'A scene (Priya, Tyler and the chalked tape). The lesson "one reading tells you nothing, keep measuring" is Priya\'s same lesson as the August pits ("One field, one season... It\'s not a recipe"). One soft plant: "If it\'s ever low in March, that\'s not normal" makes "never been down in March" (the Hollis girl\'s text in Ch 32) land harder. Original text.', 'DOC'),
 ('X6', 3177, 3197, '"My uncle used to play Jonathan Richman', 'being part of a small community."', 345, 'tangent', 'WEIGH', 0,
  'The Jonathan Richman talk around the harvest fire. Nothing later refers to it. It is his scene, his words (edit 441). Cutting only Grace\'s question and his answer ("How old were you when you learned all those Jonathan Richman songs?" to "...part of a small community", about 180 words) keeps the song.', 'HIS'),
 ('X7', 3420, 3420, 'Supply shocks: modeled.', 'modeled, modeled, modeled, modeled.', 46, 'summary-of-shown', 'TRIM', 46,
  'The list of risks his model covered. Marta\'s "no column for the stuff that actually kills these things" needs only the lines on either side. Original text.', 'DOC'),
 ('X8', 3843, 3867, 'Walt Calder\'s juniper sat on the porch rail', 'IF THERE\'S NO GREEN PAST THE CUT, DON\'T.', 784, 'scene', 'WEIGH', 0,
  'A stand-alone scene (Tyler, Irene, Wren). Nothing refers back to the juniper, the jin or the card (searched). It carries the "you can\'t undo a cut" idea and Irene\'s "It has." Original text. Cutting it takes a whole scene.', 'DOC'),
 ('X9', 4136, 4143, 'Priya caught Curtis\'s eye,', 'at the table smiling.', 124, 'tangent', 'WEIGH', 0,
  'Curtis the Trekkie and Commander Data. Nothing later refers to it. His dictated beat (edit 213).', 'HIS'),
]

# auto mark from the checker's whoseWords, with overrides above
def automark(w):
    s = w.strip().lstrip('"').lower()
    mostly = 'mostly' in s[:90]
    if s.startswith("claude's words"):
        return 'CLAUDE'
    if s.startswith("author's words"):
        return 'HIS'
    if s.startswith('original manuscript'):
        return 'DOC'
    if s.startswith('mixed'):
        return 'MIX (mostly his)' if mostly else 'MIX'
    return 'MIX'

out = []
for r in rows:
    i = r['id']
    c = r['cand']
    call, saved, dep, mk = D[i]
    mark = mk or automark(r['check']['whoseWords'])
    out.append(dict(key=str(i), start=c['startLine'], end=c['endLine'], chapter=chap(c['startLine']),
                    first=c['firstWords'], last=c['lastWords'], words=c['exactWords'], kind=c['kind'],
                    call=call, saved=saved if call != 'WEIGH' else 0, dep=dep, mark=mark,
                    sample=c['startLine'] < 919, src='reader'))
for (k, a, b, f, l, w, kind, call, saved, dep, mk) in X:
    out.append(dict(key=k, start=a, end=b, chapter=chap(a), first=f, last=l, words=w, kind=kind, call=call,
                    saved=saved, dep=dep, mark=mk, sample=a < 919, src='mine'))
out.sort(key=lambda e: (e['start'], e['end']))
json.dump(out, open(SP + '/work/cut-list-rows.json', 'w'), indent=1)

tot = {'CUT': 0, 'TRIM': 0, 'WEIGH': 0}
cnt = {'CUT': 0, 'TRIM': 0, 'WEIGH': 0}
wsp = {'CUT': 0, 'TRIM': 0, 'WEIGH': 0}
smp = {'CUT': 0, 'TRIM': 0, 'WEIGH': 0}
for e in out:
    tot[e['call']] += e['saved']
    cnt[e['call']] += 1
    wsp[e['call']] += e['words']
    if e['sample']:
        smp[e['call']] += 1
print('counts', cnt)
print('words saved if CUT/TRIM taken', tot, 'sum', tot['CUT'] + tot['TRIM'])
print('span words by call', wsp, 'all', sum(wsp.values()))
print('sample entries', smp)
