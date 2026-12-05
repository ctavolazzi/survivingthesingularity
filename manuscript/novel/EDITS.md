# Edits to the novel: the running list

Running list, started 2026-11-25. These are CT's edits to the v5 manuscript (Google Doc "StS v5 draft (Nov 23)").

**Where the edits stand (27 Nov, end of the eleventh logging chat):** edits 1 to 223 are in the book, the Google Doc "StS
v8 draft (Nov 26)", made on CT's word from `manuscript/tools/edits-v6/make_v6.py`'s build (the v5 Doc with its
suggestions accepted, then every row of `ops.py`). Each of those entries still says where it stood when it was logged
("Logged only; not in the v6 Doc yet."); that is its history. Edits 224 to 233 (tenth and eleventh chats) are logged only,
until CT clears them for the Doc. Since then: edit 234 (27 Nov, the Riemann chat) and edits 235 and 236 (27 Nov, the
smell chat) and edits 237 to 242 (27 Nov, the same chat), edit 243 (27 Nov, the thirteenth chat) and edits 244 to 287 (27 Nov, the fourteenth chat) and edits 288 to 291 (27 Nov, the fifteenth chat) and edits 292 to 295 (27 Nov, the sixteenth chat) and edits 296 to 300 (27 Nov, the seventeenth chat) and edits 301 to 322 (28 Nov, the same chat: the habits pass, in the PDF for CT's review) and edits 323 to 327 (28 Nov, CT's fixes from reading the PDF) and edits 328 to 347 (28 Nov, the final pass: `FINAL-PASS-PROMPT.md`, with `final_check.py gate` READY) and edit 348 (28 Nov, CT's barn smell), logged only. The next edit is 349.

**So nothing gets dropped:** every edit has a check row in `manuscript/tools/edits-v5/checks.py`. Run
`python3 manuscript/tools/edits-v5/verify.py READ.json --table manuscript/novel/EDITS-status.md` on a fresh read of the
v8 Doc; `EDITS-status.md` is the one table of where each edit stands (all 223 "accepted" on 26 Nov). A copy of this list
lives in Google Drive as "StS edit list, edits 1 to N (mirror of GitHub)"; the link to the newest one is in
`EDIT-LOGGING-PROCEDURE.md`, step 10. It is refreshed once, at the end of a session.

## Character notes from CT (context, not for the page)

- Elijah, 2026-11-25: "It makes sense that people think he's just some punk-ass rich kid with a bone to pick with
  the world. And from a certain perspective, he kind of is. But from his perspective, he's just trying to
  demonstrate that he cares in all the ways he was told that he didn't." Also: "somebody who was falsely accused of
  being a piece of shit and spent his whole life trying to prove otherwise."
- Gus expected Elijah to say no to the show, which is why he lets the loneliness slip (edit 65).

## Direction from CT, 25 Nov: stakes and personality conflict (context, not for the page)

Given after edit 136, at the end of Chapter 19. Nothing below is an edit yet. The plan is written ("The plan for
Chapter 19", below the first thinking); on CT's go it was carried out in edits 131 to 137.

CT: "at the beginning here, we have everything sort of centered around perspectives and viewpoints, but we haven't
introduced any sort of like cross-character consequences. The stakes are so low, and we haven't raised them at all
... this big delivery of these products, it's sort of like glossed over. It's just like, oh, and then they did it.
But like it could have been an opportunity to talk about like the struggle of the old way of doing things, and then
Elijah's just like, wait a minute, I can just use AI for this. And so he does. But then he realizes, because of some
kind of foreshadowing, that even though this is a solar punk farm where they are friendly to this type of thing ...
If he tells people that he just used AI to generate it, Priya's going to have a problem. Somebody else is going to
have a problem. Like we haven't done I don't think a very good job of introducing personality conflict into this
manuscript."

**Claude's first thinking (25 Nov, kept for the record; the plan below it replaces it where they differ):**

1. Where the gap is. From Chapter 22 on, things Elijah does cost other people: the leak he has to confess (Ch 22),
   the retreat plan voted down and the tea circle (Ch 31), the arms meeting where Wren cries (Ch 34). Chapters 16 to
   21 are lessons: somebody corrects him with a story, and nothing he does lands on anyone else. CT is in that
   stretch now.
2. Chapter 19 already holds the pieces. Since edits 131 and 132, Elijah used an AI on the board himself, and in the
   Rod Code scene Tyler, nineteen, takes the customer's anger for doing the same thing while Elijah stands there
   with a deburring tool. If Elijah kept the board AI quiet, that silence stops being indecision and becomes a kid
   paying for Elijah's secret, in front of the buyer of more than half of Lou's crop. Grace's "You picked nothing"
   lands harder, because she doesn't know the half of it.
3. Raise the stakes on the order itself. The book says the network buys more than half of what Lou grows only
   after the fight (Grace, at the wash station). Said when the order comes in, the forty boxes are a risk to Lou's
   living, and Curtis's "what happened if they couldn't deliver" (edit 125) has teeth. The first design burns
   time (Marta's eleven weeks); laying out a second board the old way would take weeks he doesn't have. That is
   the struggle, and the reason he reaches for the AI.
4. Who would have the problem. Pushback on Priya as the one who hates it: in Chapter 21 she asks "What did it
   learn from?" and wants help searching her plant-disease references. Her line is provenance and proof, not
   hatred. The people the book already gives a reason: Curtis ("wanted nothing to do with any of it," Ch 21;
   Judgment Day, Ch 17), Denny (the arms took his warehouse), Marta (zero people can fix it), and Wren, who the
   reader meets in Chapter 20. Each minds for a different reason, which is the personality conflict.
5. The secret needs a bill. Options: he tells Tyler on the bumper the night they read the firmware (edit 136);
   Marta or Grace finds out; or it stays buried until Chapter 22, where he takes another quiet shortcut ("just to
   rule it out") and this time rings the bell and confesses. The last makes Chapter 22 the second time, not the
   first, and shows the growth.
6. Conflict between the members, not only with Elijah. The book has frictions that stay polite: Marta and Grace
   on how to treat him (the broom against "Grace will carry you"), Curtis against everyone on machines, Priya
   against Denny on saying a thing before it is measured (edits 90 and 103), Grace and Curtis ("Curtis, not
   now," edit 109). Cheaper to let two or three of those cost something than to invent new ones.
7. What it touches. Edits 131, 132, 133, 135 and 136 would be reworked, not stacked on. CT has said the book is
   long enough, so this should replace telling ("The forty units shipped in June") rather than add pages.

## Direction from CT, 26 Nov: Chapter 20 to the end (context, not for the page)

Given while reading Chapter 20, after the first readers' passes. Nothing below is an edit yet.

- CT: "this is the part where there's the payoff for all of that suffering that Elijah went through. So, like, are we
  doing what we should be doing here? ... Does Priya have a good arc? Does Curtis have a good arc? Does Lou guide
  everyone and help shape these people in his way where he's kind of silly, but also kind of serious? Is there a
  moment where we get to see different sides of the characters? ... Does the dialogue feel like natural? ... Do we
  have satisfying conclusions to the stuff that we put out there, or is it just like a series of events?"
- CT: "dialogue should be where a lot of the character traits, backstory, ideas, decisions, things that are
  discussed, dialogue should be where it is. And right now I feel like a lot of what I'm reading is just sort of a
  series of events that transpire without chutzpah ... Not always. There's quite a lot of special sauce in there.
  There's some memorable stuff. But I feel like we could chop, cut, remove a lot of the like filler and chaff, and we
  can replace it with ... this is the reduction process ... We're making a risotto, and we can use metaphor, simile,
  idioms. We can use the beauty and the color of language to make it more than just interesting events. We can make
  it impactful. We can make it relatable, topical, relevant, timeless, archetypal."
- CT: "Marta wanting to set Grace and Elijah up, and then having that actually pay off should take several chapters.
  There should be little bits where the reader is like, yeah, but I'm interested in this other thing that was going
  on over here ... The pond is where they should have like their first kiss, because obviously, right? Like
  obviously. I don't even know in the story where they have their first kiss right now."
- CT: "one of the strongest ways that we can flesh things out is to have the characters ask each other questions and
  then answer to the best of their ability, and have other characters interject to correct things that are wrong, but
  be wrong about things as well. These characters are not infallible, and they're not just pawns in a plot to deliver
  a sermon. I'm trying to figure out how to make them fully realized and have their story arcs really impart something
  memorable. I don't feel like the text currently does that, and I feel like chapter 20 is where I personally am
  starting to lose interest and where things are starting to get a little repetitive. We need to add some conflict.
  We need to add some drama. We need to add obstacles for the characters to overcome. Like, we've just seen that they
  can work together really well. They shipped 40 units. Things are going great. We need setbacks. We need problems.
  We need challenges for them to face."
- CT: "I love the way the book ends. It made me cry ... The end of the book is really good. I think we close out a lot
  of threads ... The argument between Grace and Elijah is pivotal, but the events leading up to the fire, all of the
  things that they've been through together, all of the challenges that they've overcome, the setbacks that they
  face, losses. There needs to be, like, stakes. Somebody needs to leave the farm. And it hurts. They leave for greener
  pastures. They give up. They decide that it's not worth it. Like, they give up on the vision too soon. That's a
  normal thing that would happen." So: Chapter 37 to the Epilogue stay; the work is Chapters 20 to 36.
- CT, on Elijah and Grace: "One of the big things I think we are overlooking is the will they, won't they push and
  pull between Elijah and Grace. We don't want the kiss to be sudden. We want it to be obviously foreshadowed and set
  up. Like, they like each other. They had that little moment where they were laying on the ground. Maybe there could
  be a line somewhere after that happens where they, like, shoot glances at each other. But something external
  prevents them from taking it further, and something internal inside Elijah prevents him from taking it further,
  where he is like, yes, I want to, but, like, also, I don't know. He thinks back on his pain from his prior
  relationships. And we don't need to get into the details there ... he's gotten involved with a coworker before, and
  this kind of feels the same. He learned a long time ago not to date where you eat, but there was just something so
  alluring about Grace. And then we can list some of her character traits. Like, Elijah loves that she's intelligent.
  He loves that that she's assertive. He loves that she cares so much. But in order to have him love those things,
  you know, she's strong-willed, but she can be silly. We need to show those parts of her. We can't just list them. I
  feel like a lot of this book, as I'm reading it right now, is kind of a lot of lists. And I want it to feel a
  little bit more vivid without being heavy-handed and without going over the line."
- CT, on the kiss, the year after it, Ma, and the letter scene: "I like it better if it's the fall, but it's to prevent
  him from leaving. The kiss is to prevent him from leaving. There needs to be another few months of like a will they,
  won't they. Maybe a full year goes by before he really like decides to go for it. He does something romantic that's
  meaningful to her personally. There needs to be backstory there that informs it, that's written somewhere in the
  book that foreshadows what he's going to do. He remembers. It's really sweet. We don't just drop his mom off the face
  of the earth either, right? There needs to be another conflict that maybe happens with his mom, like he has a scare.
  And he's like, maybe I need to go home right now. Like he goes home a couple of times to visit her on holidays and
  stuff, and he's writing her letters ... we can write a scene right now where he is writing a letter and Grace comes
  in to talk to him and sits on his desk, and it reveals some sort of like personal conflict that foreshadows the
  blowout fight that causes him to leave. They have their first little tiff, and she's like, why are you acting this
  way? And he goes, because I just, and he scratches his head and he breathes to try and calm himself down ... He
  grabs his hair up on the top of his head and he's like, I've lost a lot of people who were important to me, okay?
  I've been through a lot. Finishing this book is really important to me. You are really important to me. This farm is
  really important to me. These people are really important to me. And she's like, so then why can't you just whatever
  ... I don't know what she wants, but whatever it is that she wants, she's confronting him about it ... And he's
  like, because it's just, it's not fair. And she'll be like confused and like take a step back and cross her arms.
  Fair to who? And he's like, I don't know. Don't worry about it. And she's like, you're almost 40 and these are your
  conflict resolution skills? And he looks at her and ... he almost gets mad. And then he decides to just let it go,
  realizing, you know, it's not worth it to fight over something like this. He's like, Grace. He takes her hands. He's
  like, look, I'm sorry, okay? I'm sorry. Do you want to go into town and get ice cream? And she lights up ... but
  she's still a little mad. You can see it in her eyes ... She squints to show him that she's mad, but grins just a
  little bit. And she's like, I want frozen yogurt. And that makes them go to the store where Tyler is, where they
  have whatever pivotal conversation they have with Tyler."
- CT, on visiting Ma (after Claude's push-back that a visit home would break the visitor book in Ch 37): "I feel like
  that's fine ... he wants to go, he means to go. But it's just, it's too hard. And like, she's not even there anyway.
  And maybe one of the characters can even say that to him on the farm. Like, he's packing up, he's getting ready to
  leave. Because he feels like he just has to. He feels like he should. But then maybe someone, I don't know who, can
  ask him questions like, what are you going for? ... He's like, just to see her, just to show up. Like, I need to go
  see her. It's the right thing to do. And then they're like, I mean, is it? He's like, he just like looks at them
  like stunned. What do you mean? I mean, you said so yourself, like, all she says is Barry. And he's like, yeah, but
  she can still recognize me. Like, she still knows that I'm there. And like, does she? And he's like, I'm going. All
  right. And then he goes. And he gets maybe 100 miles before that check engine light comes back on. And he realizes
  that he really doesn't have enough money to fix it if it breaks on the road. He doesn't have anyone to ask. He can't
  take money from the fund that pays for his mom's care. And the best bet he has to get that money is on the farm
  with these people. He thinks through, like, maybe he could sell, go back to doing music ... Maybe he could make
  some art, sell it on his page ... But as he's thinking through the options, parked at a truck stop, he remembers
  the $17 shower and how desperate that felt and how awful that was. And he realizes he, even though he does have just
  enough to get there and back with gas, food, and everything else, at this point in time, it's just too big of a
  risk. And that just fucking eats him up, just tears him up. He gets emotional. A single tear slips out of his eye.
  He puts the truck in drive and flips a U and heads back towards the farm. Disappointed in himself for a whole bunch
  of reasons. He shows back up in the next part, or maybe the next chapter, and everybody's like, we thought you were
  going home. Not everybody, but like, you know, the people that knew ... Grace is excited, right? She sees him come
  back and she tries to hide her excitement, but she can't really hide it. Marta notices that Grace is excited. Lou
  notices that Grace is excited too. And if we weave it into the right part, then maybe this would be like Lou maybe
  realizing that those two like each other. Or if he's already known ... him like confirming something that he
  already knew. I don't know. You can read enough of the book to figure it out ... Let's finish the fight."
- CT, on the storm, power, the rover and the argument about being replaced: "The county goes dark for 3 days? That's
  ridiculous. That's not believable at all ... We need to change that to overnight. We also need to add power when it
  counts, and the farm needs to get a rover, one of those high tower rovers. And they need to discuss how to use it to
  do labor. And when they are discussing how to use it to do labor, there needs to be a philosophical argument, of
  course, about being replaced. And then Lou says, we're not being replaced, we're expanding our capacity. We're having
  productivity gains. And then Elijah has a flashback to what they said at Claypot. And Curtis isn't so sure because
  he's seen a lot of movies. And Curtis is like, next thing you know, we got government surveillance drones flying all
  over us. And he's like, I need to go build an EMP. And then he walks off and Lou shakes his head. And Marta's like, or
  whoever's there, Patricia maybe, if she's there, she's like, you're not actually going to let him build an EMP, are
  you? That's wildly illegal. And if it's Marta that says it, that's great. If it's Patricia that says it, that's also
  great. Maybe Priya says it, whoever's there in the scene, and it makes the most sense. And Lou's like, I'll go talk
  to him. And then he leaves. But since Elijah's the narrator and he's like the focal point of the story, we don't see
  that conversation. What we see is Elijah's apprehension and guilt. And we don't need to say Elijah was apprehensive
  and guilty. We need to show it."
- CT, on fans, wingnuts and the teacher: "Denny should get excited that they have fans online. There should be a
  conversation somewhere in there where Priya cautions him about crazy people and wingnuts. And he's like, what do you
  mean? And she's like, I ran for office, don't you remember? Like, there are some wild people out there. And then she
  looks over at Elijah and she's like, I mean, you know what I'm talking about, don't you? And Elijah does ... This is
  an opportunity for him to reflect. Like, yeah, he got some cool opportunities. Yeah, there were some wonderful
  things that happened. But also, he remembers some very hateful DMs that he got, and the way that his friends treated
  him, the way that his, community treated him was really hard, was really tough. We need to add a part at the
  beginning when his video first goes viral, talking about like how he's surprised with the backlash. He thought he
  was doing people a favor, but the messages that he gets from people online, like let's say his one of his old school
  teachers throws him a message. Somebody that he admired, somebody he really looked up to, like maybe his Spanish
  teacher. And the message that he gets from that guy is extremely condescending, negative, rude, mean, spirited ...
  And then something in the environment needs to happen so that it calls his attention away from it, and then it
  moves the story forward." (The teacher's lines are in edit 196.)
- What the book has now (corrected 26 Nov; Claude first told CT there was no kiss, which was wrong): one kiss, in
  Chapter 25, in the shouse after a Friday dinner ("she leaned down and kissed him, once, and stayed there with her
  forehead on his"), and her truck still in the gravel the next morning. Earlier in Chapter 25: Marta's scene ("You
  like her." ... "Don't make me sorry."), then the blanket by the amp ("her head came over and rested against the side
  of his, and stayed"), then Marta's nudge to Grace ("somebody ought to bring him something loud"). They become a
  couple off the page: Chapter 26 only says she wears his shirt and "where she slept now". The pond appears three times
  (Ch 17 frogs, Ch 18 and Ch 37 birds) and is never described or used for a scene.

### The plan for Chapter 20 to the end (Claude's draft, 26 Nov; nothing logged, waiting on CT)

**The current map is `PLAN-CHAPTERS-20-TO-36.md`** (same folder), written later the same day. What follows is the
earlier working: the readers' findings, plan v2 and the 59 line flags.

Made from five readers' passes over make_v6.py's v6.txt (setups and payoffs, Elijah's arc, the co-op cast, moments
told instead of shown, relationships), every anchor grep-checked. Their verdict on CT's question: the personal threads
mostly land (David and the bar, "Barry", the amp, the coupon that "became the steel", Curtis's fence, Rosa), and
Chapters 37 to 39 carry weight. It still reads as a series of events because (1) Chapters 20 to 30 are separate lessons,
each solved inside its chapter and ending on a notebook line; (2) the late payoffs are handed to Elijah by someone else
(David, Devendra, Lou); (3) outward threads go quiet (Bidwell's planted "somebody", the bet, the board secret, the
route's January, Marta's welder gap). Cast: Priya has a role, not an arc; Curtis's arc is good but undone in one line in
Ch 34; Lou lands through a job or a joke and turns into a lectern in Ch 33 and 35, is never wrong at a cost, and shapes
only Elijah and Curtis; Wren, Reuben and Denny are flat; dialogue works short and in a trade, is forced as a thesis.

**Plan v2 for Chapters 20 to 36 (Claude's, 26 Nov, after three more readers: timeline and stakes, who could
leave, Grace and Elijah beat by beat; CT keeps Ch 37 to the Epilogue as they are).** What the readers found: in Ch 20
to 36 the group never loses anything lasting (no money, land, member, customer or building; only the leaked data and
"Six CSA households canceled", never mentioned again). The route's money is restated, not escalated. Mrs. Delgado and
her insulin are first named at the fire. Denny's burnout, the county study, the welder gap and Bidwell's "somebody"
are dropped. The first kiss is in Ch 25, in the shouse; they become a couple off the page (Ch 26, "where she slept
now"). The pond is never a place. The ladder, each rung a loss that stays lost:
1. Ch 21, June 2025: the first heat wave. A controller on Patricia's network fails and a grower loses a house of
   starts (heat is Elijah's "first limit", Ch 1). Tyler traces it to the board; Elijah knows it is the AI-made part
   and says nothing. Patricia's Ch 27 pledge ("No generated code") then has a reason.
2. Ch 22, July: the leak and the bell; he confesses both, and people react. The six households that cancel get a
   number on the page, and the hole it leaves is the first money trouble. The hour of Ray's funeral passes on the page.
3. Ch 23: the trust saves the land, but the down payment takes the channel's surplus; Reuben's pages on a missed
   payment are planted.
4. Ch 18, 22, 24, 25: Marta's matchmaking spread across chapters (now all in Ch 25). Ch 25: the kiss moves from the
   shouse to the pond, where in Ch 17 he joked "this is a pretty good bleed-out spot".
5. Ch 26 and 27, 2026: one short beat of them as a couple in place of "where she slept now"; Grace pays for his pay
   vote with Curtis; Mrs. Delgado seen once on the route, through Rosa or Grace.
6. Ch 29 and 30: Denny's burnout named, the tool company's offer real, the welder gap open.
7. Ch 31, February 2027: Denny leaves for the tool company. The goodbye is on the page and it hurts. The channel's
   money stops and the trust payment is at risk; Elijah's $800 visitor plan becomes his panic fix (it already puts
   Denny's bench in it); the table turns it down; the tea circle.
8. Ch 32, March to June: Denny gone, Elijah alone with the signs; the route misses a delivery for the first time.
9. Ch 33, June: Denny comes back, quietly, before the July dinner (his Ch 33 and 34 lines, his porch in Ch 37 and
   the Thanksgiving livestream all stand, and mean more).
10. Ch 34 (optional): the north-house couple ("he'd take a robot over another October") leave for good after the
   arms are tabled, so "eighteen people short" is real and festival week costs what it says.
11. Ch 35: Lou's night sermon cut down. Ch 36: the fire now lands on things the reader saw.
Questions for CT: the heat failure as the spine; Denny leaves and comes back (or someone else, or for good); the kiss
at the pond; the north-house couple.
CT's answers (26 Nov): "Kiss at the pond, yes, but we need a good setup for it. Denny leaves and comes back. Yeah, that
sounds right. That sounds fine. The North House couple leaving permanently, yes. But that doesn't really add serious
stakes because we don't know them. The heat failure as the spine, I need a little more explanation for that."
Claude's idea for the couple (not decided): make them the grower who loses the starts in the Ch 21 heat failure, the
houses node 7 cut off in the Ch 28 storm, and the ones who leave in Ch 34, so the reader knows them and their leaving
is the bill for Elijah's shortcuts. They need names.
CT (26 Nov), yes to the heat failure and to the couple: "That hurts. That's good. Like, this is why we can't blindly
trust the machines. We need to double check everything. Like, we can lean on them for a lot, but for the critical stuff
that cannot fail, we need to do it ourselves to the best of our ability. I mean, of course we need to use the tools,
but there's an old IBM quote, and I think Lou should say it ... a machine cannot be held accountable, therefore a
machine should never make a management decision. And then, like, the starts are lost, yes, and that's a huge blow, but
it's not a break moment. It's not like he ruined everything. Elijah's going to feel terrible and want to leave. He's
going to, try to retreat in shame, but grace should stop him. And then that's what sets up their kiss."
(The IBM line, from a 1979 IBM training slide, reads "A computer can never be held accountable, therefore a computer
must never make a management decision." Lou can say it his way.)

**Spine (Claude's proposal, CT to decide):** one running problem from Ch 20 to about Ch 30 that the co-op gets wrong
before it gets right: the forty controllers go bad in the field. The failing part is the board Elijah made with an AI
(Ch 19); Tyler knew; Patricia is the customer; Marta's "zero people can fix it" is the problem; Curtis, Priya, Denny and
Lou each argue it their own way and are each partly wrong (CT: "characters ask each other questions ... other
characters interject to correct things that are wrong, but be wrong about things as well").

**Threads, each a small set of edits (replace telling with a scene; the book doesn't get longer):**
(The quoted lines below are the readers' placeholders for what each beat says, not prose. Several are the mirrored
contrast shape CT has ruled out; every line gets written fresh, in the characters' own voices, before CT sees it.)
A. The board secret comes due. Ch 22: the one-clause confession becomes a choice ("because Tyler was standing at the
   back") and gets reactions: Curtis "Twice", Tyler "It said so in the file", Grace "And the board. In front of that
   kid." Feeds the spine.
B. Grace and Elijah. Marta's nudge grows across chapters (now one line, end of Ch 24); first kiss at the pond (CT);
   Ch 31: the morning after on the page, Grace choosing "Nothing that mattered", Elijah telling her "I'm not okay";
   Ch 37: the lamp makes him hear "You're the lamp"; Ch 39: Grace on the "could" side (he can knock, and let her slam it).
C. Lou fallible. Cut the Ch 35 night sermon to the walnut, "The man who refuses to launch it" and ALC; Grace to Lou in
   Ch 38, "He got that from you"; on the step in Ch 37, "I told you people change their own. I didn't tell you to quit
   showing up while they did."
D. Members against each other. Ch 38: Grace and Patricia ("I'm the one who asked Tyler"); Ch 34: Curtis, "He's on this
   side of the fence. His friends aren't."; the free-files vote's bill (Ch 27 Grace and Frank; Ch 38 Curtis to Marta,
   "Ship them, you said", and Priya's margin note costs her); Ch 38: Wren, "It had mine too. Nobody thanked me."; Tyler
   and Wren at Thanksgiving; Ch 37: Marta, "I told you not to make me sorry", and she steps out of the door; Ch 26:
   Grace, "He asked it looking at me."
E. Elijah closes his own threads. Ch 33: "I sold it to them" (pays FOUNDER HIDES THINGS; Reuben); Ch 37: the uncashed
   checks endorsed to the route; Epilogue: Marta gets "They ate"; the bet paid with Devendra's lamb photo and the rubber
   band off the first notebook; a copy at the desk for M. Madrone; Ch 39: David's forgiveness after the apology, not
   before; one line to Denny ("I forgot your warehouse").
F. On the page, not summary. Festival week (Elijah picks Lou's squash row; "Guy with arms"); the hour of Ray's
   funeral passing (Ch 22); Tyler's yes to the apprenticeship (Ch 29); the land trust closing with Lou there (Ch 23);
   the morning Tyler loses his job (Ch 25); Devendra's call reaching Ma (Ch 37).
G. Dropped threads. Bidwell's "somebody" folded into Devendra ("They asked me to keep calling you. I'd have called
   anyway."); the Hollis cousins kept or cut; the route's January answered in Lou's picture in the Epilogue; Marta's
   welder gap closed at "It became the steel"; the manuscript seen being written once.
H. Repetition cut. Ch 28 node lesson (repeats Ch 22); the resentment that lands twice (Ch 31 and 34); the Ch 39
   can/can't list and the lines that explain what the actions already show.

**Line flags, Chapter 20 to the end** (59 given to CT in chat on 26 Nov; not logged; the ones inside a thread above
are handled there). Same order as in chat: Ch 20: "She'd eaten his too"; Wren's "call you back". Ch 21: "had been the
internet". Ch 22: Ray's words "A club soda with a lime"; "the first one they'd read". Ch 23: the power bill "said so";
"the kitchen-table meeting". Ch 24: "the place were his to run"; "nothing got built only once"; "where no room had
been". Ch 25: "augmented, not replaced"; paired the phone "so she wouldn't see his hands"; the truck song and the laugh;
"confessed to it". Ch 26: "spread it in all directions"; inches and centimeters; Lou's "man". Ch 27: Walt's card "two
lines under"; "pinned it at the paint"; "I'm just saying"; "did the pipes"; Irene's towels. Ch 29: "one he did not
keep"; Priya's margin note; "Marta or Frank"; "make one finished". Ch 30: "changed more to the rest"; Lou's "man" twice.
Ch 31: Marta's "I've lost one" (maybe deliberate); Melody's number "could still hear it"; "a year in the city". Ch 32:
the date "with his initials"; Reuben's "six years". Ch 33: "wrote well"; Wes's "It went to the TV"; "nobody asked the
three of them"; the empty line under Curtis's name; "Nights at the hospital in Ukiah"; Marta's fence (check her oh-nine
story); Lou's "Here."; the 50-word hinge sentence. Ch 34: the price list. Ch 35: the steam engine; Lou's "man"; "In the
same lane"; "this lady". Ch 36: "cross it". Ch 37: "before theirs did". Ch 38: "race her to the rail"; "looked at
Marta"; "what could be considered a wink". Ch 39: "Marta had heard it as a murder"; "one number blocked"; "a glass went
down"; "Not for good"; "Manny's well, four feet down"; "a hinge and a gatepost"; "donned".

### The plan for Chapter 19 (Claude's, written 25 Nov at CT's request)

**Status:** done. CT: "Go on the plan." Edits 131, 132, 133, 135 and 136 below were reworked in place to it, and
edit 137 is its Chapter 22 line; the contradictions pass then corrected 131, 136 and 137 (noted under each). CT on the outline in chat: "Okay, I think this is stronger," then:
"this is the first real opportunity for conflict among the crew, and I'd like it to be handled carefully with all
of the lessons that we've learned so far ... this is literally the midway point of the book, and it needs to keep
and hold the reader's interest and set things up for the end." Everything in this plan is Claude's unless it is in
quotation marks.

#### 1. What the book already has (25 Nov read of the Doc)

The ending leans on this scene already. Nothing below needs a new page later in the book.

- **Patricia is hiding the same thing.** At Thanksgiving (Ch 38) she says: "I've used it every day for three
  years. Every report. Every grant. I'd have lost the job in 2025." Chapter 19 is spring 2025, so she is using it
  when she goes after Tyler. The plant is in the scene now: "she kept her phone face down on the bench beside her
  the whole time." It is face down again in Ch 31 and Ch 34, and face up in Ch 38.
- **Her confession is Elijah's silence, said out loud.** Ch 38: "I used it and I still think it's wrong. Both of
  those." Ch 19: "Elijah thought they were both right. That was his excuse."
- **Tyler is the one who keeps secrets.** Ch 26, when the models go dark and he works out Patricia's: "He never
  said a word about what he'd figured out. He was twenty. He just put it away." Ch 38, to Patricia: "You could
  just tell them." and "I wasn't going to say anything."
- **Tyler cannot read his own code, and the book saves that for Ch 26.** "I can't read it. I told Patricia I read
  all of it. I read it like you read the terms on an app." Then Elijah pulls a stool over and they read the
  gantry's code line by line for ten days, with two coffees every morning.
- **Patricia's two questions are Marta's numbers.** Marta, on the first design: one supplier, and zero people in
  the valley who can fix it. Patricia, in the shed: "how many companies make Rod Code?" (one) and "how many people
  in this shed can read what it wrote?" That is why "Something had gone out of her face."
- **"Nobody asked" runs through the chapter.** Tyler's cases: "Nobody had asked him to." Reuben: "Nobody asks
  Reuben." Patricia: "Nobody asked them." It ends at the Architect's "It asked." (Ch 33).
- **Who has what riding on the order.** It came "through a friend of a friend of Priya's." The network "buys more
  than half of what Lou grows." Grace walks Patricia down the line, proud of them.
- **The next chapter already shows the bruise.** Ch 20: "the tractor's broke ... and Curtis is in a mood." Curtis
  and Lou trade the Matrix lines. Ch 34: Curtis "told everybody the very first night that laptop people show up
  and bring their friends."
- **The controller's paperwork has two mistakes later.** Ch 21: the repair card "named the wrong terminal." Ch 27:
  "One connector label in the controller drawing was wrong." They read differently once the reader knows who drew
  the board.
- **Chapter 22 is the same sin, bigger.** A quiet shortcut ("just to rule it out"), then: "He thought about
  keeping it to himself. Then he pictured Marta finding out some other way." Priya: "we took his confidence for a
  check."
- **The fights get bigger from here.** Ch 22 (the leak), Ch 31 (the vote), Ch 34 ("It was two arguments, and then
  it was four"), Ch 38 ("three tables now, at one table"). Chapter 19 is the first crack, so it stays the smallest.

#### 2. The idea

Three people in the shed have used an AI. One of them is nineteen and says so. The two adults keep quiet and let
him take it, one from each side of the argument. The reader knows about Elijah now and learns about Patricia at
the end, and the Chapter 19 scene turns over in their memory when they do.

That makes the midpoint a win with a debt inside it. The boxes ship and Elijah fits in for the first time (edit
127). He paid for it with the oldest habit he has: "he learned to read a room and make it like him" (edit 94).
CT's note on him holds: he is not cunning. He is a man who was told he was a piece of shit and has just found a
table that likes him.

#### 3. Narration (CT, 25 Nov)

CT: "whose feelings? Elijah's and his observations of others. BUT ... we have a hybrid narration style going on
here." The book sits on Elijah's shoulder, and above him is a storyteller who knows more than he does ("Although
Elijah was quite unaware of it," edit 106), leaves him (the kitchen trailer in Ch 17, Bidwell, Ch 38), goes into
other heads (Tyler in Ch 26, Grace in Ch 38) and talks to the reader ("Most people never do, at moments like
that," edit 100).

How the rework uses it:

- The fight stays on Elijah's shoulder. His silence is the event, so the reader has to be inside it.
- The others' feelings come through what he sees them do: Marta's crimper not moving, Grace's hands coming down,
  Lou setting something on the bench.
- The storyteller steps in twice, briefly, for things Elijah cannot know: that the network buys more than half of
  Lou's crop (said before the fight, so the reader watches him stand there without knowing it), and that Tyler
  knows about the board and is choosing not to say so.
- No scene leaves Elijah. Grace and Patricia at the car stay seen from the shed door. Going over there would make
  the storyteller either give Patricia away or visibly hold back.
- No new hint about Patricia. The phone is enough (edit 109's lesson: a seed, "not gone into hard").

**Open, for CT:** whether Chapter 19 should leave Elijah for a scene. This plan says no.

#### 4. Edit by edit

**Edit 131, the second design. Book now: "So he designed it again."** Becomes a short scene in four beats:

1. *The clock.* The first design cost him the weeks he had. One sentence from the storyteller gives Lou's stake
   here; Elijah still doesn't know it, so Grace's line at the wash station and "He hadn't known that" stay.
2. *The old way.* He starts the plain board by hand. Continuity: he laid out the four-layer board himself, so the
   trouble is not that he can't. It is time, and that the parts are now from the drawer and the hardware store:
   relays out of a coffee can (edit 124's drawer), measured with calipers, drawn one at a time. He loses a weekend
   and has a third of a board.
3. *CT's beats, in his words:* "a startup out of Iowa," the rabbit hole where he is lost, "came up for air," "Did
   he actually need to know all this?", "remembered his training," the minimum viable product, "got to work." The
   board is done in a night.
4. *The foreshadowing lands.* Marta's three numbers are still on the whiteboard, with the order pinned beside them
   (edit 125). One company makes the thing that drew his board. Zero people in the valley can read why it put a
   trace where it did, and he is one of the zero. A page earlier Marta asked him to "spend a little more time
   making this feel more like us than like Claypot" and told him "You're a good engineer. I mean it." He doesn't
   mention Iowa. Then he blocks out two weeks to write the firmware himself, by hand, to make up for it.

   Then "The second version was a Raspberry Pi..." as before.

**Edits 132 and 133, his silence in the shed.** Same two paragraphs, every fact and name kept (the $2,011.46 bill,
Kelsey, Carol, Mateo, the deburring tool, "both of them noticed"). What changes:

- "They were both right" is still his excuse. The board is the real reason, and the paragraph says so (132).
- "what would have taken him two weeks" now means the two weeks he set aside to do it honestly. A kid did it in a
  night with the same kind of tool and said so cheerfully.
- Patricia's two questions land on him as Marta's two numbers. He ran them on himself already, at the whiteboard.
- Tyler looks down the line at him once. The storyteller tells the reader what Elijah doesn't know: Tyler has seen
  the board's files, with the Iowa company's name at the top. To Tyler it was never a secret, it was a file ("Why
  wouldn't I?"). He sees Elijah's face, understands, and doesn't say it. Nobody asked him to.
- Sentence openings varied, as edit 133 already does.

Edit 134 ("Marta hadn't said a word either, not since Grace walked Patricia down the line") stays as logged.

**Edit 135, the end of the shed scene.** Marta's question, "I'd have to look," "Look," Tyler scrolling, "We'll
see," Patricia leaving and Grace going to the kitchen trailer all stay. Two things change:

- *The first crack in the crew,* after Grace is in the trailer and before Elijah finds Tyler outside. Six to eight
  lines of dialogue, every speaker named. It is not the argument about AI again (CT cut that once, edit 131). It
  is about what to do with forty boxes, and it is between the members:
  - Curtis goes at Tyler: throw the code out, write it by hand.
  - Lou tells Curtis to lay off the kid. It is Lou's buyer and Lou's date. (His pears stay in Ch 20.)
  - Priya, whose friend of a friend sent the order: don't believe it and don't burn it, test it, and write down
    what fails.
  - Somebody turns to Elijah: you're the engineer, is the kid's code good? He can't vouch for it, because he
    hasn't read it. He can't condemn it, because of the board. He gives them Tyler's own words back: it passed the
    bench. It is the second time that morning he picks nothing.
  - Marta ends it with the work, not a verdict. Her "We'll see" is still the only yes anyone gets.
  - Tyler takes his laptop and a crate of units outside. That is now why he is on the trunk of the Corolla.

  Not in it: Wren (the reader meets her in Ch 20), Grace (in the trailer), and any speech.
- *The trunk.* Elijah's half-confession stays ("I showed an AI to some realtors once. In a bar."). Tyler's "Okay"
  stays. Then Tyler says he knows about the board, and one line more: Elijah could have just told them. (Ch 38,
  Tyler to Patricia: "You could just tell them.") Tyler doesn't ask what happened with the realtors. He is
  nineteen and has twenty-six boxes to go.

Grace at the wash station is the book's, unchanged. She says "You had both halves of it in your head." He had
three, and he doesn't tell her either.

**Edit 136, the night, and June.**

- One line after "You picked nothing.": he had picked, and he knew what.
- The night scene stays (yard light, nineteen boxes to go, "Marta's question"), but they answer it **by test, not
  by reading.** They pull the probe's wire on a unit and watch: the valve opens and stays open. "Shit." Tyler asks
  Rod Code for the fix and gets four lines. They test it again: valve shut, light blinking. Neither of them can
  say why the four lines work, and Elijah, of all people, can't object. The card line and Marta's laminator stay.
  Marta's zero is still zero, and the storyteller can say so in a sentence.
- Why: as logged, 136 has them read the firmware "all of it this time, line by line." That is the Chapter 26
  scene, a year early, and it takes the weight off Tyler's "I can't read it." No coffees here either; Ch 26 has
  them.
- June: the paragraph "The forty units shipped in June. An electrician the CSA hired ... two growers ran the first
  boxes for a week" keeps its facts and gets a cause. They are what Patricia asked for at the car, the price of
  keeping the order. "Two probes died in the first month. Both valves failed shut." stays (edit 136, change 2).

#### 5. What each person carries out of the chapter

| Who | What it costs |
|---|---|
| Tyler | Takes the customer's anger alone, then Curtis's. Keeps Elijah's secret without being asked. |
| Lou | His buyer saw a fight in his shed. He crosses Curtis over a kid. |
| Curtis | Loses the argument. "In a mood" by Chapter 20. |
| Priya | Her name brought the order in. She wants a test and gets a "We'll see." |
| Marta | Her rule is broken twice in her own shed, and she knows about one. She has just told him he is a good engineer. |
| Grace | Her warm voice fails in front of her friend. She uses the other one on Elijah, and gets half an answer. |
| Patricia | Nothing yet. Her bill comes at Thanksgiving. |
| Elijah | Owes a nineteen-year-old. Has lied by leaving things out to Marta and Grace. The belonging he just got is resting on it. He has been wondering what Curtis and Grace agreed on (edit 127); now he is the one in the line with a secret. |

#### 6. Later chapters

Pays off with no change: Ch 20 (Curtis's mood; Lou and Curtis), Ch 21 (the wrong terminal), Ch 22 ("That's
Patricia's argument." / "I know. I stood there while she made it."; "we took his confidence for a check"), Ch 26
(Tyler can't read it; "Elijah knew that face"; Tyler puts Patricia's secret away, the second one he has kept),
Ch 27 (the pledge, the wrong connector label), Ch 34 (the leaf), Ch 38 ("You could just tell them"; "Both of
those").

To decide when CT reaches them, nothing made now:

- **Chapter 22, where Elijah tells it.** Recommended: at the bell, in a line or two, with Tyler in the room. If he
  confesses the leak and still hides the board, the book's first honest confession is half of one. The other
  place is Chapter 32, the page of small failures with the rubber band.
- **Edit 125** (the co-op's reactions to the order) and **edit 127** (the build) stand as logged.

#### 7. Lessons from edits 1 to 136 that the rework has to follow

- Take the reader through what is felt, not through the events (edit 100).
- People do the work, not objects (edit 127).
- Always clear who is speaking and who is in the room (edits 102, 109, 111).
- People get drawn out; they don't make speeches (edit 90).
- A seed, not a speech (edit 109).
- Never the same argument twice (edit 131, the cut).
- Marta is hard and kind in the same breath (edit 124). Her disappointment costs more than her anger.
- A chapter ends on something that moves the story (edit 136).
- A short line that would confuse out of context gets a little redundancy (edit 134).
- Vary the sentence openings (edit 133). No "suddenly" (edit 94).
- CT's words first, Claude's marked, his context never on the page.
- Check every later line that points back (the continuity pass).
- Replace telling with scenes. The book is long enough.

#### 8. Length

Claude's estimate: about one page added. The crew's argument and the longer trunk scene add; the June paragraph
turned into cause, and the reading cut from the night scene, give some back.

#### 9. Open for CT

1. Go, or changes.
2. Leave Elijah for a scene, or stay with him (section 3).
3. Tyler's line on the trunk, the one that sets up "You could just tell them." CT's wording if he has one.
4. Who puts the question to Elijah in the crew's argument: Priya, Lou or Curtis.
5. Where the secret comes out: Chapter 22 or Chapter 32 (section 6). Not needed for the rework.

**Settled 26 Nov.** CT asked Claude to answer these with its best reasoning, then: "OK." Nothing in the edits changes.
1. Go: done (edits 131 to 137).
2. Chapter 19 stays with Elijah. A scene at the car would make the storyteller give Patricia away or visibly hold back.
3. Tyler's line stays as logged in edit 135: "You could've just told them." It echoes his Ch 38 line to Patricia.
4. Curtis puts the question to Elijah (edit 135). He is the one who distrusts the machines; it leads into his mood in Ch 20.
5. The secret comes out in Chapter 22, at the bell (edit 137), so his first confession is a whole one.

#### 10. On go

Rework 131, 132, 133, 135 and 136 in place, one at a time, each with "Book now" and "Change to," its check row
updated in `manuscript/tools/edits-v5/checks.py`, verify run, commit and push. Then edit 137.

## New edits (from 87)

Not in the Doc yet. Same rules as below: [CT] is his wording, [Claude] is Claude's.

### Chapter 17: Twice Certified

87. The opening line, "For three weeks nobody asked him anything.", becomes:

    > For three days, no one really asked him anything. They let him settle. They fed him. They had discussions
    > about him behind closed doors, and he caught pieces of them through the wall of the kitchen trailer.
    >
    > "He looks thin."
    >
    > "Is he eating?"
    >
    > "Are we really sure this is a good idea?"
    >
    > "Do you actually believe he's just some guy who made a video or two?"

    Then "He had a cot in the room over the pump house..." as before. [CT: three days, they let him settle, they fed
    him, discussions behind closed doors, and the four lines. Claude: "and he caught pieces of them through the wall
    of the kitchen trailer", so the reader hears them from where Elijah is.] Left as is: "three weeks after he
    picked up the broom" at his first Friday dinner, a few paragraphs on; the co-op talked about him for three days,
    and he still waited three weeks for Friday.
88. How the arms get north (CT: how do they know anything about his life; he would have asked permission; they
    wouldn't just show up). What the book already has: Grace saw his public post ("Anybody have a dry corner for two
    robot arms? Can't pay much. Can work.") and offered the shed in her first email ("Your arms can live there for
    free while you figure it out."). Nobody up north knows about the lien sale. So Elijah asks, and tells them.
    "The arms came up that first week, the day before the lien sale. Somebody had a flatbed..." becomes:

    > On the fourth day he asked Grace if the dry end of the shed was still free. She had offered it in her first
    > message, after she saw his post about the arms. He told her the rest of it: two crates in a storage unit off
    > Highway 99, a lien sale at the end of the week, and nothing to pay it with.
    >
    > The arms came up the day before the lien sale. Somebody had a flatbed...

    and the paragraph goes on as before (the table voting to cover the unit as a loan, the crates in the dry end of
    the equipment shed). [Claude's wording, from CT's question. "On the fourth day" follows edit 87's three days.]
    Corrected 25 Nov (third logging chat): "her first email" became "her first message". The shed offer is in
    Grace's message in Chapter 15; her email from April is the one he opens at the food bank (edit 100).
89. The Sunday calls on the pump house steps, and how he meets Lou (CT: the calls are 9:40 on Sunday mornings, as
    changed in edit 30; the farm lets him be; a fan comes up and tries to talk to him, and one of them shoos the
    fan off, and that's how he meets Lou). Edit 30 already changes "The night aide held the phone" to "The aide
    held the phone" here; that is in the Doc as a pending suggestion. The paragraph "On Sundays at 9:40 he sat on
    the pump house steps and called the place with the rose garden. The aide held the phone by his mother's ear.
    He told the radio about his week." gets a new last sentence and is followed by:

    > ...He told the radio about his week. The co-op let him be.
    >
    > The second Sunday a man he didn't know came up the gravel with his phone already out. He had seen the video.
    > He wanted a picture, and he wanted to ask about the list, and he started in before Elijah had hung up.
    >
    > A sunburned man of about sixty set a bucket down by the pump house and walked over. "He's on the phone with
    > his mother," he said. "Go on, now." The man went. The sunburned one picked his bucket back up.
    >
    > "Lou," he said, and went back to the beds.

    Knock-on, at the first Friday dinner: "...without once looking at his hands. That was Lou. Lou ran the growing
    side, which meant the actual food." becomes "...without once looking at his hands. It was Lou, from the pump
    house steps. Lou ran the growing side, which meant the actual food."
    [CT's beats. Claude's wording. Lou's look (about sixty, sunburned) is taken from his description at the dinner.]
90. The first Friday dinner: they have to coax the horse ranch story out of him (CT: after everything about the
    horses, he wouldn't just go off on these people; they goad him: we read your stuff, we like you, we watch your
    videos, there's a reason you're here, just tell us your thoughts; Grace steps in, and Lou and Marta; Priya is
    looking forward to arguing; Denny is really trying to get him to talk; Lou puts a foot down, "only if you're
    comfortable", echoing Grace; Elijah thinks about it; "Well," begrudgingly, "imagine you run a horse ranch";
    Denny: "I like him already"; Elijah is taken aback; "This was the first warm, safe camaraderie he'd felt in a
    long time.").
    The dinner runs as before through Elijah's definitions, Lou's "What's it eat?" and Priya's "What would you
    measure?", up to "Nobody said anything for a second. The dog sneezed." Then "'I've got a story about it,' Elijah
    said. 'It's kind of dumb.' / 'Good,' said Denny. / 'Okay. Say you work on a horse ranch. Every morning your job
    is..." becomes:

    > "I've got a story about it," Elijah said. "It's kind of dumb." He looked at his plate. "I don't know. I'm kind
    > of off telling it."
    >
    > "Come on, man." Denny leaned in. "We read your stuff. We watch your videos. We like what you put out there.
    > There's a reason you're here. Just tell us what you think."
    >
    > Priya took the pencil from behind her ear, like somebody pulling a chair up to a fight she had been looking
    > forward to.
    >
    > "Denny," Grace said. "Only if he's comfortable."
    >
    > "Let him eat first," Marta said.
    >
    > Lou didn't look up from his walnuts. "Only if you're comfortable," he said.
    >
    > Elijah thought about it.
    >
    > "Well," he said, begrudgingly. "Imagine you run a horse ranch."
    >
    > "I like him already," Denny said.
    >
    > Elijah was taken aback. This was the first genuine camaraderie he'd felt in a hot minute. He noticed his
    > shoulders relax a bit.
    >
    > "Every morning your job is to make sure the horses have enough to eat. One day you walk out to the stable..."

    and the story goes on as before. [CT's beats and lines: Denny's push, "Only if you're comfortable", "Well,"
    begrudgingly, "Imagine you run a horse ranch", "I like him already", "This was the first genuine camaraderie he'd
    felt in a hot minute. He noticed his shoulders relax a bit." (CT's final wording).
    Claude: placing it right before the horse story, where the reluctance belongs; Elijah's "I don't know. I'm kind
    of off telling it."; Priya's pencil; Marta's "Let him eat first". This replaces the earlier draft of edit 90,
    which put the coaxing before his definitions; Lou is introduced at "What's it eat?" as in edit 89.]

### Elijah's father, and why he turns down the money (Chapters 0, 8, 10)

CT, 2026-11-25: Elijah turns down the money because of his father. His dad worked hard his whole life, made smart
investments (not prolific, not an early Google investor; a friend helped him play the market well), and retired
from the utility company with a good pension, back when they still gave those, so he was retired for most of
Elijah's life and they had a lot of good time together. He always told Elijah never to take a handout: "You gotta
work hard for every penny"; "The hand that feeds you controls you, remember that. So at least pick someone kind to
work for." Ironic, since he lived on a pension. When the woman says "Trust no one", Elijah remembers his father,
and that is why he says no to Ruby. Foreshadow it where the book first introduces him, and have a friend say "Man,
I sure wish I could get a handout. Every month I feel like I'm barely getting by."
What the book already says about him: he got sick (the star thistle summer), died about ten years before the
story, watched Iron Derby with Elijah, and is Melody's father. Nothing below contradicts that.

91. Chapter 0. After the paragraph "Elijah had grown up on a working farm in Sonoma County... That, it would turn
    out, was the most useful thing he ever learned." and before "Before the pandemic, Elijah's life ran on three
    engines.", add:

    > His father worked his whole life, and he worked his ass off. He had a career at the utility company and a
    > friend who helped him play the market well. He was never rich. He was no early Google investor. But he made
    > smart choices, and when he retired he got a good pension, back when they still gave those. He was retired for
    > most of Elijah's life, so the two of them got a lot of good time together, out on the farm and in front of the
    > TV.
    >
    > He told Elijah the same thing for twenty years. "Never take a handout. You work hard for every penny you get in
    > this life, son. The hand that feeds you controls you. Remember that. So at least pick someone kind to work
    > for." It was a long time before Elijah noticed that this came from a man living on a pension.
    >
    > He said it once to Wes, in the van after a gig, splitting a tip jar three ways. Wes laughed. "Man, I sure wish
    > I could get a handout. Every month I feel like I'm barely getting by."

    [CT's facts and lines. Claude's wording; the friend is Wes, the band's flyer maker, who is barely getting by in
    the book, and the tip jar is the band's. "In front of the TV" points to Iron Derby in Ch 11.]
92. Chapter 8, the whisper at the coffee urn (edit 45). After "Trust no one. Don't take the golden handcuffs." and
    before "She backed up, looked him right in the eyes, and nodded.", add: "For a second it was his father's voice.
    The hand that feeds you controls you." [Claude]
93. Chapter 10, after he turns down the million (edit 63). The paragraph "He didn't know why he listened to her and
    not Ruby. ... He was always someone who had trusted his gut." gets a last sentence: "And there was his father,
    plain as the kitchen table: never take a handout. A million dollars to do nothing was the biggest handout anyone
    had ever offered him." [Claude, from CT's "that's why he decides not to take it".] CT: "Same thing for the next
    opportunity" (Gus, Ch 11) needs no line.

### Chapter 8: Elijah Madrona

96. At the conference (the event Ruby got him into), before the woman at the coffee urn. After "They would not stand
    near each other. ... It was like a wedding where the families had already been to court." and before "A woman
    was next to him at the urn, filling a paper cup.", add:

    > Across the hall two young women were looking at him. One leaned in and whispered something to the other, and
    > they both laughed and looked away, and then looked back.
    >
    > He thought about going over. He was no stranger to that kind of look. His days as a musician had been a lot of
    > fun.
    >
    > But after the last relationship he was in, he had decided that at this point in his life he was looking for
    > forever, not just tonight. Not that tonight couldn't turn into forever. But he didn't feel like getting
    > entangled in a city he barely knew. At least, not today.
    >
    > He went to get a coffee.

    [CT's beats and most of the words, including "His days as a musician had been a lot of fun." and the forever
    lines. Claude: the first paragraph's wording and "He went to get a coffee.", which walks him to the urn. Not a
    womanizer, per CT. The last relationship is the one he remembers in Chapter 13 (edit 69).]

### Chapter 12: The Seventeen-Dollar Shower

97. The seventeen-dollar shower becomes a short scene (CT: he searches online for somewhere to shower and sees in a
    Reddit thread that you can sometimes use truck stops; he asks the PorusAI thing that started all this, "where can
    I take a fucking shower right now?"; it answers in classic AI language, "Oh man, sounds like you need a quick spot
    to get clean. I hear you. And honestly? That's brave."; he hated the way it talked, sometimes, but goddamn was it
    useful; it told him about the truck stop nearby; there was a shower; only problem? it was seventeen goddamn
    dollars; it had been a minute, so he forked over the money to the other machine, not the one in his pocket).
    In the paragraph that starts "'We'll sort you out Friday,' Trent said, the first Friday.", the last two
    sentences, "A shower at the truck stop on the highway was seventeen dollars. He took one every other day, and when
    the money got low he stopped.", come out of that paragraph (it now ends "...with the windows cracked and a towel
    over the wheel.") and are replaced by:

    > By the end of the first week he needed a shower worse than he needed to eat. He searched for somewhere to get
    > one, and a Reddit thread said truck stops sometimes had them. He asked Chat Horizon, because it was faster.
    >
    > where can I take a fucking shower right now
    >
    > Oh man, sounds like you need a quick spot to get clean. I hear you. And honestly? That's brave.
    >
    > He hated the way it talked sometimes. But goddamn, was it useful. It told him about a truck stop out on the
    > highway, eleven minutes away, and sure enough, there was a shower. Only problem? It was seventeen goddamn
    > dollars.
    >
    > It had been a minute, so he fed the money into the other machine, the one on the wall, not the one in his
    > pocket. After that he discovered that Planet Fitness was only twenty-five dollars a month, and they had all the
    > showers you need.

    [CT's beats and lines, lightly smoothed at his request: "Sometimes." joined to the sentence before it, and "It had been a minute" joined
    to the next sentence; "Only problem?" kept.
    Claude: the first paragraph, "eleven minutes away", "the one on the wall". The last sentence is CT's (Planet
    Fitness, twenty-five dollars a month) and replaces the book's "After that he took one every other day, and when
    the money got low he stopped." The AI's "And honestly? That's brave." keeps its break on purpose: that is how it talks. Chat Horizon is PorusAI's product, the "thing that started this whole thing" in
    Chapter 0. His typed line is lower case with no punctuation, like the texts in the book; the reply is set like
    its other replies (Ch 7: "You're not crazy, Elijah, it wrote. You're early.").]

### Chapter 13: The Buckets in the Barn

98. In the barn, why she never told him (CT: he realizes she didn't tell him because she didn't want him to worry;
    it was a constant thing and a big frustration between them, because he was always worried about her, the farm,
    his family, his friends, everything; people often said it seemed like he just didn't care, but that couldn't be
    further from the truth; it wasn't that he didn't care, he didn't always know how to show it). After "The slips
    were in a coffee can. ... and that was where the payment on the place had gone since the new year." and before
    "The amp was in the back, under its blanket, behind the wheat.", add:

    > She hadn't told him because she didn't want him to worry. It was a constant thing between them, and a big
    > frustration. He was always worried, about her, about the farm, about his family and his friends and
    > everything else, and she was always keeping things from him so he wouldn't be. People often said it seemed
    > like he just didn't care. That couldn't have been further from the truth. It wasn't that he didn't care. He
    > just didn't always know how to show it.

    [CT's beats and most of the words. Claude: "and she was always keeping things from him so he wouldn't be", which
    says why it was a frustration on both sides.]

### Chapter 15: The Twenty, Folded Small

99. Applying for jobs from the truck. "One of them asked him to record a video introduction. He looked at himself in
    the little window for a while and closed it." The second sentence becomes "He looked at himself in the phone
    screen and realized just how haggard he'd become. He closed it and put it away with disgust." [CT]

### Chapter 14: A Stain Shaped Like Ohio

94. When he blocks Melody, the memories come (CT: a rush of memory of being bullied his whole life, told he was
    greedy, shitty, dumb, selfish, self-absorbed; how he tried to make up for it by being generous and giving, and as
    a performer by getting people to like him; small, not a diatribe; his subconscious decides it's time to process
    decades of suppressed trauma; then the breakdown, wherever it fits; the reader should see he isn't a privileged
    kid who threw it all away, but someone falsely accused of being a piece of shit who spent his whole life trying
    to prove otherwise; don't use "suddenly"). The book's meltdown starts right here ("I hate this"), so the memories
    go just before it. After "...He thought it was what a man does when he has lost.", the line "The phone was quiet."
    becomes:

    > The phone was quiet, and the quiet let everything else in. Some part of him had decided it was time, finally,
    > to go through thirty years of things he had put away. Greedy little grub, at six, over a piece of cake. The
    > boys at the back of the bus asking him questions just to watch him try. Selfish. Dumb. Full of himself.
    > Always knew you thought you were better than us. He had heard every one of them from people who were supposed
    > to know him, and he had spent his whole life trying to prove them wrong. He gave away the bigger piece. He
    > picked up the tab. He played every wedding and said sure to every request, and he learned to read a room and
    > make it like him. Everything he had ever done to be liked, he had done to be anything but that.
    >
    > And here he was, in a truck under a tree, and his sister had just called him a greedy little piece of shit.

    Then "He laughed. It came out of him like a bark. Then it was not laughing." and the meltdown, as before.
    [CT's beats. Claude's wording. Every insult is one the book already gives him: Melody's "greedy little grub" at
    six (Ch 13 and 14), the boys on the bus (Ch 1), "Always knew you thought you were better than us" (the messages,
    Ch 13), and Melody's "greedy little piece of shit" a minute earlier. "Said sure to every request" echoes Ch 7:
    weddings, "where the whole job is to say sure".]

95. The meltdown, the question to God (CT: he screams "Why? Why me? Why now? Why?", waits for God's answer, and it is
    met only with the crushing weight of his own feelings in the silence). After the paragraph that ends "...Why did
    you do this to me? What did I do? Tell me what I did!", the next lines "He waited." / "He actually waited. He sat
    there with his chest going..." / "Nothing answered." become:

    > "Why? Why me? Why now? Why!?!"
    >
    > He waited for God's answer.
    >
    > He actually waited. He sat there with his chest going and his hands open on his knees, like a man who has asked
    > a fair question and is owed an answer.
    >
    > It was met only with the crushing weight of his own feelings in the silence.

    Then "The engine ticked as it cooled..." as before. [CT's lines. Kept from the book: "He actually waited..." The
    paragraph before already has a "Why me?" in the middle; CT's cry is the last thing he shouts.]

107. **Chapter 14, the meltdown: "I lost everything!" and the steering wheel.** CT: "I want Elijah to also scream
     'I lost everything!' And some physical action of maybe shaking the steering wheel, which remained attached
     despite the force of Elijah's body. 'Everything!!'" The book already has "He had the wheel in both hands and he
     was shaking it." That paragraph and the next become [CT's lines; the joining words are Claude's]:

     > He was sitting up now. He had the wheel in both hands and he was shaking it with the whole force of his body.
     > Somehow it stayed attached.
     >
     > "I lost everything!" He shook it again. "Everything!!"
     >
     > "I wish I never saw it! I wish I never typed a goddamn word! I wish this never happened!"

     Placed at the wheel, the one place the scene already has him holding it, before "I wish I never saw it!" Then
     the scene goes on as before.

### From CT's other chat, morning of 25 November (edits 100 to 103)

CT dictated these in a chat that could not write to GitHub or the Doc, and pasted the list here. Copied as given.
Every "Find" appears exactly once in the Doc (checked against the 25 November read). The list asked for v5 to be
added to the bridge map and marked CURRENT; that is already done on this branch. Italics are marked with `*`.

100. **Chapter 15, the food bank to his reply to Grace.** More feeling, sentence openings varied, the email beat,
     and his hesitation. CT: "It doesn't feel ... this feels like you're moving the reader along through the story
     events, not through the emotions he's feeling."
     **Find** (the whole run, from the start of this paragraph through the italic line): "Nobody asked him for
     anything. There was no form. ... I don't want a boss. I don't want to be one either."
     **Replace with:**

     > Nobody asked him for anything. There was no form. Two women at a folding table were handing out bags, and
     > when he got to the front one of them looked at him the way his mother would have, and handed him two.
     >
     > "You come back in two weeks, honey," she said. "We're here every other Saturday."
     >
     > Honey. It landed somewhere under his ribs. He said thank you and got out of the way fast, before his face
     > could do anything in front of all those people.
     >
     > He looked for the old man in the line. Not seeing him sat in his chest longer than it should have.
     >
     > The first peanut butter sandwich went down in the truck with the door open, so fast he barely tasted it. The
     > second one he ate slowly, because it might have to last, and because his body had finally figured out it was
     > allowed to be hungry.
     >
     > Then he sat there with the twenty in his hand. It had gone soft from being folded, warm from the old man's
     > coat and then from his own fist. *Somebody did it for me.*
     >
     > *Focus on the people that say yes,* an old man had told him.
     >
     > He turned the phone over. It occurred to him that he hadn't checked his email in a while. Months, maybe. What
     > the hell. Maybe somebody owed him a free coffee. Maybe he had enough points for free guac at Chipotle.
     >
     > He scrolled. Eleven hundred unread, give or take, and most of them were people who wanted something. Then,
     > down in April, a name he knew now.
     >
     > Grace.
     >
     > He didn't know why he stopped on it. Most people never do, at moments like that. But something told him to
     > open it, so he did.
     >
     > [GRACE'S APRIL EMAIL. CT TO WRITE. Her DM earlier in the chapter says "I emailed you last spring, too, and
     > never heard back."]
     >
     > She had been saying yes to him since spring. He just hadn't been looking.
     >
     > He didn't answer right away. He sat with his thumb over the screen and ran it the way he ran everything now.
     > A stranger, eight hundred miles away, offering a broke man a room. He had seen that one before. It could be a
     > scam. It could be a cult with a nice website. It could be one more person who wanted him to be something, and
     > he didn't have anything left to be.
     >
     > Then that same little voice spoke up again, the one that had told him to open it. The quiet one that steers
     > you toward where you're supposed to be, if you let it.
     >
     > So he typed out his reply.
     >
     > Writing back was the hardest thing he'd done in that town. Twenty minutes of thumbs, and what came out was
     > six lines. That he was living in his truck. That his mother was in a chair by a window. He had never typed
     > that to anybody, and seeing it on the screen made it true in a way it hadn't been in his head. He had to stop
     > and look out the windshield a while before he could finish. The important line was the last one, and it was
     > the only one he didn't have to think about.
     >
     > *I don't want a boss. I don't want to be one either.*
     >
     > He sent it.

     **Still open, for CT:**
     - Write Grace's April email (the placeholder above).
     - A few paragraphs later, "He went and looked. It was there, from April, under eleven hundred other things he
       hadn't opened. It had been sitting there the whole time." He has now already found it. Cut it or turn it into
       a callback (suggested: "He'd found it in a search for free guac.").
     - "It could be a cult." now appears twice in the chapter (the new hesitation paragraph, and later in "He
       didn't know these people up north"). Reword one.

     How it sits with this list: edit 99 (the video introduction) comes before it in the chapter, and edits 83
     and 84 (Grace's answer, and the tug he feels) come right after "He sent it." Nothing overlaps.

101. **Chapter 15, the drive north.** "Can't be worse, he thought." becomes "Can't be much worse, he thought." (keep
     the italics on the thought)
102. **Chapter 17, Denny's toast: make the speaker clear.** CT: "It's unclear who says the line." "He picked up his
     water glass and held it out over the table like a man at a wedding." / "So the robots have taken over.
     Congratulations! You've lost." becomes:

     > Denny picked up his water glass and held it out over the table like a man at a wedding.
     >
     > "So the robots have taken over," he said. "Congratulations! You've lost."

103. **Chapter 17, the reskilling speech: the table's discomfort.** CT: Denny's speech "needs to be punctuated by
     their clear discomfort ... he kept going anyway, oblivious to the mood of the people around him, as he usually
     was." Priya is not looking down; she is looking straight at Denny, waiting to pounce. Insert after the paragraph
     ending "Six months. Nights." and before "He looked around the table, then back.":

     > Nobody moved. Priya was looking straight at Denny, almost daring him to say something to her directly,
     > waiting for her moment to pounce. Curtis found something interesting about his napkin. Across the table
     > somebody started to say something and stopped, and the quiet got heavier for it. Elijah could feel the whole
     > table wishing he hadn't said the word.
     >
     > But Denny kept going anyway, oblivious to the mood of the people around him, as he usually was.

     **Settled by CT (26 Nov):** keep the line. "Then back to what?" Edit 180 makes it "then back at Elijah."

104. **Chapter 17, after the dinner: the notebook page of names.** CT: "he looked at that page for a long time,
     while listening to the birds." Context from CT, not for the page: birds don't chirp when there are predators
     around. And: "this is when [Elijah's] nervous system is first starting to relax after all that shit
     that he's been through." Book now: "He looked at the page a long time." Change to:

     > He looked at the page a long time, while listening to the frogs at the pond nearby. You know, he thought,
     > this is a pretty good bleed-out spot.
     >
     > A chuckle came over him and he went to bed that night feeling a little bit lighter.

     CT's final wording (25 Nov): "You know, he thought, this is a pretty good bleed out spot. / A chuckle came over
     him and he went to bed that night feeling a little bit lighter." It replaces "He smiled and chuckled."

     CT added the joke: "he thought to himself, this is a pretty good bleed out spot. He smiled and chuckled." CT
     confirmed the word: "Bleed out. I meant bleed out." Context from CT, not for the page: the smile is "obviously
     a sign that his nervous system is finally starting to relax."

     CT changed birds to frogs (it is late at night, and birds don't usually sing then): "maybe he's listening to
     the frogs at the pond nearby." Note: the book has no pond at Grace's farm yet; the only one is the flooded low
     spot at the end of bed three, later.

105. **Chapter 17: a scene break before "That Sunday Grace helped him clean out the truck."** CT: "I want the
     [scene] break indicator in there," the three dots used at the other scene breaks. In the Doc that is an empty
     paragraph between "He looked at the page a long time." (edit 104 adds the frogs) and "That Sunday Grace helped
     him clean out the truck." The build turns it into the mark.

106. **Chapter 17, the truck clean-out: Grace asks before she touches the amp.** CT: "Grace would ask Elijah's
     consent to touch his amp." Book now: "Oh my God." / "She had the amp out on the tailgate before he could say
     anything, turning it to the light, reading the stickers like a yearbook." Change to [Claude's wording for CT's
     instruction]:

     > "Oh my God." She looked at him. "Can I?"
     >
     > He nodded.
     >
     > She asked me first, Elijah thought. He liked the way it made him feel. He was more or less accustomed to
     > being treated like a thing. Inside his psyche something started to turn. Although Elijah was quite unaware
     > of it, his nervous system was beginning to let down its guard.
     >
     > She had the amp out on the tailgate, turning it to the light, reading the stickers like a yearbook.

     Cut: "before he could say anything". The nod is Claude's wording (CT did not say otherwise). The paragraph
     after it is CT's, verbatim (25 Nov), placed between the nod and her taking the amp out. CT then changed its last words: "His
     nervous system was beginning to let down its guard. That's a better way to say it."

108. **Chapter 17, the kitchen trailer: Lou and Grace, longer.** CT: the scene is too short after "more than most of
     us." Grace "should protest ... she's defensive": "I was just asking if you wanted to play." Lou delivers
     "another big kernel of wisdom": "He will play when he's ready. We cannot force the music out of him." Grace
     processes that for a second, grabs some water and says "I'm gonna go see if Marta needs any help." Lou smiles
     with one side of his mouth, nods, pats her on the shoulder: "You do that," he says. (Dictation said "Blue" for
     Lou and "Martha" for Marta.)

     Book now, after "That man has been through more than most of us.": "She didn't say anything for a while.
     Through the little window over the sink she could see the truck, and Elijah putting the blanket back over the
     amp and tucking in the corners, like something asleep." Then the scene ends. Change to [CT's lines; "I was just
     asking him" and the joining words are Claude's; the window paragraph is the book's, kept as her second of
     processing]:

     > "Grace," he said. "Please be gentle with our guest." He started taking the radishes out one bunch at a time
     > and lining them up. "That man has been through more than most of us."
     >
     > "I was just asking him if he wanted to play."
     >
     > "I know you were." Lou set down another bunch. "He will play when he's ready. We cannot force the music out
     > of him."
     >
     > She didn't say anything for a while. Through the little window over the sink she could see the truck, and
     > Elijah putting the blanket back over the amp and tucking in the corners, like something asleep.
     >
     > She got a glass down and filled it at the sink and drank some of it. "I'm gonna go see if Marta needs any
     > help."
     >
     > Lou smiled with one side of his mouth and nodded, and patted her on the shoulder.
     >
     > "You do that," he said.

     **Settled by CT (26 Nov):** "if he wanted to play" stays; she is talking to Lou about Elijah, so it is the clear
     one. CT: "Always clarity." Lou's "I know you were." is Claude's.

109. **Chapter 17, the ride-along to Rosa's: who is talking, and the kitchen scene.** CT (25 Nov): the "You don't
     owe us a work day" exchange is confusing; clean it up "to indicate who's talking and what's actually
     happening." CT approved this placement: the exchange moves to the town kitchen, the one moment that day when
     Elijah, Grace and Curtis are in the same room (at Rosa's, Grace is only on speaker). CT's beats: Elijah is
     confused ("I'm sorry, I thought I was here to contribute"); Grace: "You are, and you do," touches his arm
     (electric, clearly affectionate, one of the first in a while; his knowledge earns his keep); Curtis: "Your
     knack for marketing is going to come in real handy"; Grace: "Curtis, not now"; Curtis: "What? The dude's got
     the gift for gab. I thought we agreed."; Grace: "Curtis, I said not now." Affection, then a seed of doubt, not
     gone into hard. Context from CT, NOT for the page: this is the first time the reader might remember Bidwell
     ("Find out where he lands. Then put somebody near him.") and wonder if one of these people is the spy.

     **Change 1, at Rosa's door.** Book now: "Curtis lowered the phone. "You don't owe us a work day."" Change to
     [tag only, Claude's]: Curtis lowered the phone. "You don't owe us a work day," he told her.

     **Change 2, replace "They got to the kitchen before it closed and drove back."** with [CT's lines; the joining
     words, and the last two lines, are Claude's]:

     > They got to the kitchen before it closed. Grace was at the pass with a clipboard. While Curtis loaded the
     > right container into the cooler, Elijah stayed where he was.
     >
     > "Can I ask you something? At Rosa's, Curtis told her she didn't owe us a work day." He heard how it sounded.
     > "I'm sorry. I thought I was here to contribute."
     >
     > "You are," Grace said. "And you do." She touched his arm.
     >
     > It went through him like current. It was a plain, warm, affectionate touch, and it was one of the first he'd
     > felt in a long while. He didn't move, in case it stopped.
     >
     > "Your knowledge earns your keep here, Elijah. That's all."
     >
     > "Your knack for marketing is going to come in real handy," Curtis said from the cooler.
     >
     > Grace didn't turn around. "Curtis. Not now."
     >
     > "What? The dude's got the gift for gab. I thought we agreed."
     >
     > "Curtis, I said not now."
     >
     > Curtis shut the cooler lid. Nobody said anything else. The warm place on Elijah's arm stayed warm, but
     > something behind it had gone quiet.
     >
     > They drove back.

     Then "Rosa checked the containers..." as before. Rosa's "mijo" (edit 110) comes right after the doubt.
     Context from CT, NOT for the page: "marketing" is deliberate. Elijah is a creator, not a marketer: he has done
     code, social media and some good videos, and has not really sold anything. Curtis's line is the slip: they
     want him for something he has no experience in. Nothing in the book needs to fix that.
     **Settled by CT (26 Nov):** the touch lines and "Your knowledge earns your keep here, Elijah. That's all." stay
     (Claude's wording for his beats; "marketing" is his word); the last line is changed by edit 181. The Chapter 17 notebook ending ("Ask. Don't guess." / "What's your solution?") is unchanged.

110. **Chapter 17, Rosa at the door: she says "mijo" out loud.** CT: before the book says she called them mijo,
     "she needs to say the word mijo": "Mijo, you look muy flaco. Come in, eat." She "reminds him of some of his
     extended family. And we don't need to go into that. We can just leave it there." Context from CT, not for the
     page: "now we're demonstrating the cross-cultural power of the farm"; Marta contributes to Elijah's recovery,
     and so does Rosa.

     Book now: "Rosa opened the door with her left hand and a smile that took in both of them, and asked if they
     were hungry before they could ask her anything. Her right wrist was in a brace." Change to [CT's lines; the
     joining words are Claude's]:

     > Rosa opened the door with her left hand and a smile that took in both of them. She looked at Elijah.
     >
     > "Mijo, you look muy flaco. Come in, eat."
     >
     > She reminded him of some of his extended family.
     >
     > Her right wrist was in a brace.

     The later line "She called them both mijo, Curtis included, who had twenty years on her." stays.
     (Restored 25 Nov, third logging chat: this entry was dropped by mistake when edit 109 was rewritten, commit
     f8e5160. Its check row had stayed in checks.py. Text as first logged, commit 140050b.)

111. **Chapter 17, the drive home: Curtis adjusts himself in the seat.** CT: after Curtis's line "You don't knock
     out a wall till you know what it's holding up," he adjusts his body, mirroring the line he just spoke. CT first
     said "from one foot to the other"; Curtis is driving the truck, so CT settled it: "he should just sort of adjust
     himself in the seat." Book now: "...You don't knock out a wall till you know what it's holding up. So go on.
     What's your solution, then, bud?" Change to [Claude's wording for CT's instruction]:

     > ... You don't knock out a wall till you know what it's holding up." Curtis adjusted himself in the seat. "So
     > go on. What's your solution, then, bud?"

112. **Chapter 18, the opening: less heavy-handed.** CT: "The spiral found Elijah again in late April" is "a little
     heavy-handed." Set the stage instead: his "next crisis found him in the middle of" an ordinary place, "it didn't
     announce itself ... as most don't. He just more or less stumbled into it, or he somewhat stumbled into it." CT
     did not remember what kind of place (hardware store, grocery store). In the book it is neither: "the shop" is the
     co-op's workshop, and he reads the Claypot launch post standing in the gravel lot, then goes up to the room over
     the pump house. Book now:

     > The spiral found Elijah again in late April.
     >
     > It was seven weeks after he'd walked into the shop, and it did not announce itself as a spiral. It announced
     > itself as diligence.

     Change to [CT's sentence shapes; Claude's wording]:

     > Elijah's next crisis found him in late April, seven weeks after he'd walked into the shop. It didn't announce
     > itself, as most don't. He more or less stumbled into it.

     The place is left to the next paragraph (the gravel lot). **Open, for CT:** keep it at the gravel lot, or set
     the crisis in a store? "Claypot shipped Companion 2.0 on a Thursday..." follows unchanged.
     **Settled by CT (26 Nov):** the co-op's gravel lot. Edit 183.

113. **Chapter 18, who reads the post.** CT: "It's not clear who was reading the announcement post. So Elijah read
     the announcement post for Companion 2.0." Book now: "Claypot shipped Companion 2.0 on a Thursday. He read the
     launch post standing in the gravel lot with a late cold snap coming through his jacket, and the feature list..."
     Change to [CT's sentence, with "Companion 2.0" kept in the sentence before it, since that sentence already
     names it; Claude's join]:

     > Claypot shipped Companion 2.0 on a Thursday. Elijah read the announcement post standing in the gravel lot
     > with a late cold snap coming through his jacket, and the feature list...

     If CT wants it in the sentence itself: "Elijah read the announcement post for Companion 2.0 standing in the
     gravel lot..." and the first sentence goes.

114. **Chapter 18, the reading spiral: anime avatar, and he consumes.** CT: "not a man with a flag avatar, a man with an
     anime avatar. He saw many such posts, right? He consumed until he couldn't consume anymore. He was voracious in
     his appetite. And the compelling crackpots of the world rose to meet his demand." Book now: "...a different
     economist explaining why it was over, a man with a flag avatar explaining whose fault it was." Change to [CT's
     words, verbatim, with the "right?" dropped]:

     > ...a different economist explaining why it was over, a man with an anime avatar explaining whose fault it was.
     >
     > He saw many such posts. He consumed until he couldn't consume anymore. He was voracious in his appetite. And
     > the compelling crackpots of the world rose to meet his demand.

     Then "Somewhere after midnight he found the layoff tracker..." as before.

115. **Chapter 18, the reading spiral: the truth is never clean.** CT (25 Nov), continuing edit 114; placed right after
     "...the compelling crackpots of the world rose to meet his demand." and before "Somewhere after midnight he
     found the layoff tracker...". CT dictated: "...somewhere in between all the different voices was the truth. Was
     reality. So it was clear that somewhere between all the different voices was something that resembled
     consensus." The second phrasing is his correction of the first, made while dictating: not the truth, something
     that resembled consensus, because the next line says the truth was never clean. Merged, his words:

     > It had grown harder to tell whose voice was worth listening to in all the clutter, but it was clear that
     > somewhere between all the different voices was something that resembled consensus. The truth was never clean.
     > It often came as an amalgamation, like Frankenstein's monster, made of everyone's hopes and dreams and pain.

116. **Chapter 18, after "Nothing but cortisol and tabs.": name him.** CT: "I want it to say Elijah had done this
     before." Book now: "He had been here before. At a kitchen table with a chatbot at four in the morning. In a
     truck in a parking lot in Stockton. Nobody had come either time." Change to [only the name; the book's "been
     here" kept, since CT said "done this" from memory and the next lines name the places]:

     > Elijah had been here before. At a kitchen table with a chatbot at four in the morning. In a truck in a
     > parking lot in Stockton. Nobody had come either time.

     Settled (CT, 26 Nov): keep "been here before."

117. **Chapter 18, Marta at the laptop: "It doesn't leave much day."** CT: "I wanted to say, it doesn't leave much
     room in the day for the good things to surprise you." (Dictation said "Martha"; Marta.) Book now: "You're trying
     to watch every bad thing closely enough that it can't surprise you," she said. "I know the trick. It doesn't
     leave much day." Change to [CT's words]:

     > "You're trying to watch every bad thing closely enough that it can't surprise you," she said. "I know the
     > trick. It doesn't leave much room in the day for the good things to surprise you."

     (It answers her own "can't surprise you" earlier in the line.)

118. **Chapter 18, Marta at the door: "Don't let her effort go to waste."** CT: "Instead of ... she'll carry you till
     her arms give out, don't let her, I want Marta to say, don't let her effort go to waste." Logged as: only the
     last two words of her sentence change; "Grace will carry you till her arms give out" stays. Book now: "Grace
     will carry you till her arms give out, and she will never once ask if you can walk. Don't let her." Change to:

     > "Grace will carry you till her arms give out, and she will never once ask if you can walk. Don't let her
     > effort go to waste."

     **Open, for CT:** if you meant the whole sentence to go, tell me and I'll cut "Grace will carry you till her
     arms give out, and she will never once ask if you can walk."

119. **Chapter 18, Marta's last line: "It's lunch" is too neat.** CT: "That's not a reward spreadsheet, it's lunch.
     That reads as AI to me, so it's not a reward spreadsheet for all your doom scrolling. And then her eyes
     twinkle. It's just lunch." Book now: "Soup's on at noon. That's not a reward, spreadsheet. It's lunch." Change
     to [CT's words; "Her eyes twinkled." is Claude's wording for his "her eyes twinkle"]:

     > "Soup's on at noon. That's not a reward, spreadsheet, for all your doom scrolling." Her eyes twinkled. "It's
     > just lunch."

120. **Chapter 18, the phone after Marta leaves: notifications for one number.** CT: "I don't think you can turn off
     notifications for specific numbers ... That line about the rose garden doesn't make sense." Claude's version,
     approved by CT ("Yeah, that's better"): Do Not Disturb with one exception. Book now: "He brought the jars in.
     Then he went and turned the notifications off, all of them except the number of the place with the rose garden,
     and put the phone in a drawer that closed." Change to:

     > He brought the jars in. Then he put the phone on Do Not Disturb, with one exception: the number for the place
     > with the rose garden. He put it in a drawer that closed.

121. **Chapter 18, Marta names Sal's rule.** CT asked where "Sal's rule" is set up before the notebook uses it (the
     notebook, and later the controller test in Chapter 19 and the Chapter 23 notebook). In the book Marta never calls
     it a rule: she says "fix one thing before noon ... Something with an end to it," and the brother-in-law "started
     coming by at eight." Claude's fix, approved by CT: Marta says the name herself. Book now, in her speech: "He
     just declined to rehearse it all day." She shrugged. "I used to tell that story as if Sal had found the right
     attitude and Gary hadn't." Change to [Claude's wording]:

     > ... He knew it was bad. He just declined to rehearse it all day. That was Sal's rule, if he'd have called it
     > one: one thing with an end to it, before noon." She shrugged. "I used to tell that story as if Sal had found
     > the right attitude and Gary hadn't."

     The notebook line stays: "In the notebook he wrote Sal's rule, one real thing before noon, and underneath it,
     somebody came by at eight." **Open, for CT:** Marta says "one thing"; the notebook says "one real thing."

122. **Chapter 18, the Sunday call after the soup: 9:40 in the morning.** CT: "it's 9:40 in the morning, so we're
     going to need to make sure that as we're editing, we catch those moving forward. Because after the stroke, he
     calls in the morning. There's the one call that happens at night, which is ... useful to tell that she's
     confused. But it happens. She's getting older ... It's not really a reason for alarm. But then we reveal the
     rest of the story as it comes on." In the book the line sits after the noon soup, the jars and the notebook, so
     it reads as 9:40 at night. Book now: "At 9:40 he called the place with the rose garden, the way he had every
     Sunday since he came north." Change to [Claude's wording]:

     > At 9:40 that morning he called the place with the rose garden, the way he had every Sunday since he came north.

     (Marta comes Sunday morning, so 9:40 falls before her "Soup's on at noon.")

**Final pass, CT's standing request (25 Nov): check every 9:40 and every call to his mother.** After the stroke Elijah
calls in the morning, Sunday 9:40. Before it, his mother called him Sundays at 9:40 (church time). Exactly one call
happens at night, and it is meant to show she is confused: small, not alarming, and the rest is revealed later. Found
in the 25 Nov read: Ch 3 "The phone rang at 9:40 on Sunday ... church time" (fine); Ch 13 "On Sunday at 9:40 the phone
rang on the dash. It was dark out" (**which is it, the night call or an error? she calls at 9:40 in the morning**);
Ch 15 "The next Sunday at 9:40 in the morning, under the sycamore" (fine); Ch 17 "On Sundays at 9:40 he sat on the
pump house steps" (fine); Ch 18 (edit 122); Ch 22 "The morning before, at 9:40" (fine); Ch 24 "The next morning
at 9:40 he stepped out under the eave" and "The next Sunday at 9:40 the aide said" (fine); Ch 31 "On Sunday at
9:40 he called the rose garden" (fine). Check each again on the final pass, and any new one added since.

123. **Chapter 18, the end: Grace and the jars.** CT: "Martha Knox [= Marta knocks], like a cop, she chuckled, and
     Elijah found himself studying the curves of her mouth. Found his eyes lingering on the curves of her mouth. With
     some doors, that's the right approach, she says. Maybe I'm a little too cautious. And Elijah will say, I think
     what you're doing is just right." Then CT added: "And then she'll say, maybe I should have knocked like Marta.
     And he'll say, I think what you're doing is just right." Book now:

     > "Marta knocks like a cop," she said. "Some doors, that's right." She was still looking at the jars. "I should
     > have knocked like Marta."

     Change to [CT's words, merged; "found his eyes lingering" is the version he chose of his two; tense and joins are
     Claude's; the book's "She was still looking at the jars" kept. His reply comes once, after her last line, since
     CT gave it twice]:

     > "Marta knocks like a cop," she said, and chuckled. Elijah found his eyes lingering on the curves of her mouth.
     > "With some doors, that's the right approach." She was still looking at the jars. "Maybe I'm a little too
     > cautious. Maybe I should have knocked like Marta."
     >
     > "I think what you're doing is just right," he said.

     Then "Chapter 19" as before.

124. **Chapter 19, Marta on the first design: gentler, and she pumps him back up.** CT: "It's a gorgeous design, but it
     has your prior work experience written all over it. It reminds me way too much of the mainstream devices we're
     starting to see come out, Elijah. And then he's a little dejected, but like she pumps him back up. You're a good
     engineer. I mean it. I just want you to spend a little more time making this feel more like us than like
     Claypot." Book now:

     > She capped the marker. "It's a gorgeous design. It's a Claypot design. Design it again. Parts from the drawer,
     > parts from the hardware store, and nothing your neighbor can't fix with the tools he already owns."

     Change to [CT's lines; "Elijah's shoulders dropped a little." is Claude's for "he's a little dejected"; the
     book's parts line kept, since the next lines ("That'll be uglier") answer it]:

     > She capped the marker. "It's a gorgeous design, but it has your prior work experience written all over it. It
     > reminds me way too much of the mainstream devices we're starting to see come out, Elijah."
     >
     > Elijah's shoulders dropped a little.
     >
     > "You're a good engineer," she said. "I mean it. I just want you to spend a little more time making this feel
     > more like us than like Claypot."
     >
     > Marta hooked the bottom drawer of the parts cabinet with her boot and slid it open. It rattled. Resistors in
     > envelopes, a coil of wire, a coffee can of old relays.
     >
     > "Parts from the drawer," she said. "Parts from the hardware store, and nothing your neighbor can't fix with
     > the tools he already owns."

     Then "That'll be uglier," Elijah said. as before. CT, on the first version: "split that up right there" after
     "more like us than Claypot," with action ("what is she doing with her body?") and her name again so the reader
     remembers who is talking. The drawer action is Claude's (her boot, not her hand: her bad shoulder); it shows
     the drawer she is talking about. Nothing in it the hardware store supplies later (the screw terminals).

125. **Chapter 19: the co-op's reactions to the order, and the Telecaster said plainly.** CT: "we've said Tuesday quite
     a few times ... Ran out on a Tuesday in May, the yellow ticket. What the fuck is that?" He wanted the line
     strengthened by "describing the way that people are expressing themselves ... People are excited. People are
     celebrating ... Other people are nervous and worried and cautious." Claude's proposal, approved by CT ("Yes, log
     the reactions and Telecaster as 125"). Claude's wording throughout.

     **Change 1.** After "Real money, a real deadline, real customers with seedlings on the line." and before
     "Elijah volunteered for the design.", add (each reaction sets up something later in the chapter: Grace proud
     at the demo, Marta's whiteboard. Reuben was in the first draft and was taken out: he is not introduced until the
     build, a page later; Lou asks about the parts instead, approved by CT 25 Nov):

     > Denny wanted to film the order coming in. Grace hugged Priya, and then Lou, and then Priya again. Curtis asked
     > what happened if they couldn't deliver, and nobody answered him right away. Lou asked who was paying for the
     > parts. Marta didn't say anything. She read the order twice and pinned it to the whiteboard.

     **Change 2.** Cut "The four months on the yellow ticket ran out on a Tuesday in May. He was under a sink at the
     time. He didn't find out until Thursday." from that paragraph. Add, after "Marta pinned the repair emails to the
     corkboard the way other shops hang their first dollar." and before "And somewhere in the middle of all that,
     somebody finally fixed Elijah's check-engine light.":

     > The four months on the pawn ticket had run out in May while he was under a sink. By the time he remembered,
     > his Telecaster was in the window on Fourth Street.

     (The pawn is in Chapter 15: a hundred and ten dollars, a yellow ticket, four months. Marta's later line "as red
     as the Telecaster he'd pawned" still holds.)

**Final pass, CT's standing request (25 Nov): day-of-week tics.** "Tuesday" appears 31 times in the 25 Nov read. Cut
the ones that only mark time. Keep a day where it matters (a deadline, a service, a dinner).

126. **Chapter 19, Marta and Tyler's cases: "practically a parade."** CT: "Martha said, huh, which from her was
     practically a parade." (Marta.) Book now: "Marta turned one over in her hands and said "Huh," which from her was
     a parade." Change to:

     > Marta turned one over in her hands and said "Huh," which from her was practically a parade.

127. **Chapter 19, the build: the people did it, not the shed.** CT asked what "The build took the shed three
     weekends" means, then: "we need to make it more clear that it's not an object that's doing the work, that it's
     the people. Blood, sweat, and tears poured into this ... People getting excited, asking questions, learning new
     things ... Elijah feeling, for the first time in a while, like maybe he belongs somewhere. He's hopeful but
     hesitant. He doesn't want to ... give too much into this. But for everyone involved, the build out feels pretty
     good." Book now: "The build took the shed three weekends. On the first one, everybody was in a line, deburring
     cases and crimping wire ends, when the door opened and let in the cold." Change to [CT's beats; Claude's
     wording, except "for the first time in a while" and "like maybe he was starting to fit in somewhere" (CT's
     correction of "belonged"), which are CT's]:

     > The build took all of them three weekends, and it took something out of every one of them. Thumbs got cut on
     > case edges. Curtis swore at a crimper until Tyler showed him the trick of it. Priya asked what every part did
     > and wrote the answers down. Lou, who had never held a multimeter, was arguing with one by the second Saturday.
     >
     > Elijah felt, for the first time in a while, like maybe he was starting to fit in somewhere. He didn't lean on
     > the feeling. Every so often he caught himself watching Curtis down the line and wondering what, exactly, Curtis and
     > Grace had agreed on. But recent events and the flow of the day put that doubt out of his mind quickly. The work
     > felt good, to him and to everybody else in the line.
     >
     > On the first weekend they were all in that line, deburring cases and crimping wire ends, when the door opened
     > and let in the cold.

     Then "A lean man in a good coat came in with it." as before.
     CT's correction (25 Nov): "Wondering what, exactly, he and Grace had agreed on. But recent events and the flow of
     the day put that doubt out of his mind quickly." His "he" is Curtis; written as "Curtis and Grace" so it can't
     read as Elijah.
     The Curtis sentence (Claude's, approved by CT, then smoothed at his request) gives the hesitation a source:
     Curtis's "I thought we agreed" from the kitchen scene (edit 109). It replaced "He had leaned on things before."

128. **Chapter 19, Reuben's first appearance: who he is.** CT: "Have we introduced this guy already? I don't see a
     description of him." This is his first appearance, and the book never says who he is; later he runs the agenda,
     handles the trust, files with the county clerk, and says "I've been reading deeds a long time." Claude's line,
     approved by CT ("I agree with this"): he is a retired title officer. Book now: "A lean man in a good coat came
     in with it. He looked too pleased with himself for a Saturday." Change to:

     > A lean man in a good coat came in with it. Reuben had spent thirty years as a title officer at the county, and
     > he looked too pleased with himself for a Saturday.

     Then "Reuben Vance," Marta said, ... as before.

129. **Chapter 19, Priya on Reuben: a pain in the ass, but useful.** CT: "Nobody asks Ruben. Ruben notices things.
     And Priya will go on to say it's what makes him such a pain in the ass. But he's quite useful." (Dictation said
     "Ruben"; Reuben.) Book now: "Nobody asks Reuben," Priya said, from the crimping line. "Reuben notices." Change
     to [CT's words; set as Priya's speech, since he said she goes on to say it]:

     > "Nobody asks Reuben," Priya said, from the crimping line. "Reuben notices things. It's what makes him such a
     > pain in the ass. But he's quite useful."

130. **Chapter 19, right after edit 129: somebody else answers Priya.** CT: "And then somebody else will say, saved our
     ass quite a few times." After Priya's "...But he's quite useful." and before the scene break and "The second
     weekend, Grace brought a visitor.", add [CT's line; the tag is Claude's]:

     > "Saved our ass quite a few times," Lou said, from down the line.

     CT: "Curtis already has enough lines leading up to this, make it someone else." Claude chose Lou: he is in
     the line that weekend (edit 127 has him at the multimeter), he has been at the co-op longest, and not Tyler,
     who is new and has no history with Reuben.

131. **Chapter 19, the second design: the old way, the AI out of Iowa, and the secret.** Reworked 25 Nov to the plan
     ("The plan for Chapter 19", above), on CT's "Go on the plan." CT's beats (first logging): Elijah uses the new AI
     to help design the controller; research turns up a startup out of Iowa with an AI PCB designer; it sends him down
     a rabbit hole where he feels lost; he comes up for air and asks "do I actually need to know all this?"; he
     remembers his training, the MVP, minimum viable product, and gets to work. CT's direction on stakes (25 Nov):
     "the struggle of the old way of doing things, and then Elijah's just like, wait a minute, I can just use AI for
     this. And so he does. But then he realizes, because of some kind of foreshadowing ... If he tells people that he
     just used AI to generate it ... Somebody else is going to have a problem."
     Context from CT, NOT for the page: local AI is "a fucking can of worms ... Book's already long enough"; and "it's
     obviously like character development, this is growth."

     Placed at the redesign, after Marta's "Ugly means the next guy can see how it works." Book now:

     > So he designed it again. The second version was a Raspberry Pi the regional supplier had in stock...

     "So he designed it again." becomes [Claude's wording, except "a startup out of Iowa", "came up for air", "Did he
     actually need to know all this?", "remembered his training" and "got to work", which are CT's]:

     > So he designed it again, and this time he started the old way. He spent a weekend at the bench with calipers
     > and graph paper, measuring relays out of Marta's coffee can one at a time, because no two of them had the same
     > footprint. By the end of the weekend he had a third of a board and a stack of crossed-out pages. The first
     > design had already eaten the better part of a month, and forty growers had seedlings waiting on him.
     >
     > So he went looking for help. A startup out of Iowa had an AI that laid out circuit boards. One evening with it
     > turned into two, and every answer opened three more questions. By midnight on the second night, Elijah was
     > lost.
     >
     > Finally he came up for air. Did he actually need to know all this?
     >
     > Not really. Then he remembered his training: the minimum viable product, the least you can build that still
     > does the job. Forty boxes. Read the dirt, read the air, open a vent. With that, he got to work, and by morning
     > the board was done.
     >
     > He printed it out and laid it on the bench under the whiteboard. Marta's three numbers were still up there,
     > with the order pinned beside them. Forty small boxes that could open a vent or a valve without asking a server
     > in Virginia for permission. One company made the thing that had drawn his board. Zero people in the valley
     > could say why it had put a trace where it did, and he was one of the zero.
     >
     > Marta came in with her coffee and looked the drawing over for a long time. She ran a finger along one of the
     > traces.
     >
     > "Now that's ours," she said.
     >
     > He didn't mention Iowa. It was a tool, he told himself, and he would have gotten there by hand in a couple of
     > weeks anyway. Then he blocked out two weeks to write the firmware himself, line by line, as if that squared it.

     Then "The second version was a Raspberry Pi..." and that paragraph as before.

     Why each piece is there:
     - The old way: the relays from the coffee can are the drawer Marta opens in edit 124. He laid out the four-layer
       board himself, so the trouble is time and odd parts, not skill.
     - The foreshadowing is the book's own: the order already asks for boxes that work "without asking a server in
       Virginia for permission," and Marta's eleven, one, zero is still on the whiteboard (Ch 31 still has it there).
     - Marta's "Now that's ours" answers her own "It'll be ours" a page earlier. She praises what she thinks he did by
       hand, so saying nothing is now a lie to her. Ch 22 already has him picture "Marta finding out some other way."
     - The two weeks: the book already says "Elijah had blocked out two weeks to write it. Tyler had shown up on
       Thursday with it done." Now the reader knows why he blocked them out.
     - The storyteller's voice ("as if that squared it") tells the reader what Elijah won't admit (CT, 25 Nov: the
       narration is hybrid).

     **Cut by CT (25 Nov): the shop's argument about it.** First logged here as a second change: Denny asking how he
     turned it around so fast, Priya's "I hate that AI crap", Elijah's "It looks good to me", Curtis's "LGTM", Grace's
     "Does a tree need to read its own DNA to produce fruit?" and "What?". CT: "I think we should cut it. He should
     find the PCB AI designer, but not that conversation shouldn't happen until the [Rod Code] conversation." Do not
     add it. The wording is in git history.
     Corrected 25 Nov, contradictions pass: "his nights at the bench" became "a weekend at the bench" (the next
     sentence ends "By the end of the weekend"), and "the growers needed the boxes before planting" became "forty
     growers had seedlings waiting on him" (the boxes ship in June; the order already says "real customers with
     seedlings on the line").

132. **Chapter 19, the Rod Code scene: the board is the real reason, and Tyler knows.** Reworked 25 Nov to the plan.
     First logged as one line ("And there was the board, where he had used one himself."), which CT asked for ("Log
     that line as 132"), because since edit 131 the reader may wonder why nobody points at Elijah. Now the board is
     the real reason he keeps quiet, and the second half of the answer is Tyler. Book now, the paragraph of his
     silence, then "Marta hadn't said anything either." (edit 134):

     > ...He stood there with a case in one hand and a deburring tool in the other and didn't say a word, and both of
     > them noticed.
     >
     > Marta hadn't said anything either.

     Change 1, in the first paragraph of his silence: after "He knew what the thing drank." add [Claude's wording]:

     > But the real reason was the board, where he had used one himself, at midnight, and told no one. One company.
     > Zero people who could read it. He had done that arithmetic at the whiteboard, and then he had kept going.

     Change 2, after "...didn't say a word, and both of them noticed." and before "Marta hadn't said a word either..."
     (edit 134), add [Claude's wording]:

     > Tyler noticed something else. He had the board's files on his laptop, the way he had everything, and the Iowa
     > company's name was at the top of every one of them. To Tyler it had never been a secret. It was a file. He
     > looked down the line at Elijah once, saw his face, and understood. He didn't say it. Nobody had asked him to.

     Notes: Patricia's two questions ("how many companies make Rod Code?" and "how many people in this shed can read
     what it wrote?") are Marta's one and zero; Change 1 makes Elijah hear that. Change 2 is the storyteller telling
     the reader what Elijah can't know (CT, 25 Nov: the narration is hybrid). "Nobody had asked him to" is the
     chapter's phrase (Tyler's cases, "Nobody asks Reuben," Patricia's "Nobody asked them"). It sets up Ch 26 ("He
     never said a word about what he'd figured out") and Ch 38 ("You could just tell them"). It does not clear Tyler
     of being Bidwell's watcher. Edit 134's "either" now follows Tyler not saying it, and still reads.

133. **Chapter 19, Elijah's silence in the Rod Code scene: vary the sentence openings.** CT: "Instead of starting
     everything with a pronoun, you gotta vary the sentence structure, bro." Then, of the book's own sentences in these
     two paragraphs: "yeah, vary those too." Reworked 25 Nov with edit 132 in place. Book now (with the $2,011.46
     follow-up):

     > Elijah thought they were both right. That was his excuse. He had a power bill for $2,011.46 in a box
     > somewhere. He knew what the thing drank. He also knew a nineteen-year-old had just done in a night what would
     > have taken him two weeks, and that the boxes worked, and that forty growers would get them for a price they
     > could pay.
     >
     > He had helped build one of these machines. He had shown one off in a bar, and three people lost their jobs.
     > Kelsey. Carol. Mateo. Their names had come off the realtors' website the week after the toast. He had never
     > looked them up. He could have said any of it. He stood there with a case in one hand and a deburring tool in
     > the other and didn't say a word, and both of them noticed.

     Change to [Claude's wording; only the openings and joins change, plus edit 132; every fact and name stays]:

     > Elijah thought they were both right. That was his excuse. He had a power bill for $2,011.46 in a box
     > somewhere, so he knew what the thing drank. But the real reason was the board, where he had used one himself,
     > at midnight, and told no one. One company. Zero people who could read it. He had done that arithmetic at the
     > whiteboard, and then he had kept going. Now a nineteen-year-old had done the same thing out loud. In one night
     > he had written the firmware Elijah had set aside two weeks to write by hand, to make up for the board. The
     > boxes worked. Forty growers would get them for a price they could pay.
     >
     > He had helped build one of these machines. Once, in a bar, he had shown one off, and three people lost their
     > jobs. Kelsey. Carol. Mateo. Their names had come off the realtors' website the week after the toast, and he
     > had never looked them up. He could have said any of it. Instead he stood there with a case in one hand and a
     > deburring tool in the other and didn't say a word, and both of them noticed.
     >
     > Tyler noticed something else. He had the board's files on his laptop, the way he had everything, and the Iowa
     > company's name was at the top of every one of them. To Tyler it had never been a secret. It was a file. He
     > looked down the line at Elijah once, saw his face, and understood. He didn't say it. Nobody had asked him to.

     "what would have taken him two weeks" becomes "In one night he had written the firmware Elijah had set aside two
     weeks to write by hand, to make up for the board": since edit 131 the two weeks are his penance for the board.
     When it goes into the Doc: "a power bill for $2,011.46" is itself a pending suggestion (the follow-ups), so match
     from "somewhere. He knew" onward and leave the bill's words alone.

134. **Chapter 19, the Rod Code scene: "Marta hadn't said anything either."** CT asked whether it is true (it is: in
     this scene Marta does not speak until "Frost week"), then: "Short sentences like that can be confusing if taken
     out of context. So we need to add a little bit of redundancy in those moments, but not every time. It's kind of
     like dealer's choice here." Book now: "Marta hadn't said anything either. She was looking at Tyler and at the
     laptop on his knee." Change to [Claude's wording]:

     > Marta hadn't said a word either, not since Grace walked Patricia down the line. She was looking at Tyler and at
     > the laptop on his knee.

     It ties back to "Grace walked her down the line with a hand on her arm, introducing everybody" at the start of
     the scene.

135. **Chapter 19, the end of the Rod Code scene: Marta, Patricia leaving, the crew's first crack, Elijah and
     Tyler.** CT: "Page 283 with everybody leaving and Patricia and Martha and all that other stuff, it just reads
     awkward, man. I feel like we just need to rework it." What read awkward: Marta's "Look" and her "We'll see" sit
     back to back with nothing between them; Patricia's exit is three clipped sentences; and Elijah's "I showed some
     realtors once" is too short to follow out of context (CT's rule, edit 134). Reworked 25 Nov to the plan: the
     crew's first argument after Patricia leaves (CT: "this is the first real opportunity for conflict among the
     crew"), and Tyler on the trunk tells Elijah he knows. Book now:

     > "Frost week," she said to Tyler. "Probe fails. Valve open or shut?"
     >
     > Tyler looked at the screen. "I'd have to look."
     >
     > "Look," Marta said.
     >
     > "We'll see," she said, to nobody, and went back to work.
     >
     > Patricia left before lunch. She shook everyone's hand. Grace walked her to the car, talking low, and came back
     > alone and went straight to the kitchen trailer without looking at anybody.
     >
     > Elijah found Tyler outside afterward, sitting on the trunk of a Corolla, flashing units one after another.
     >
     > "I showed some realtors once," Elijah said.
     >
     > "Okay," Tyler said.
     >
     > He didn't ask what happened. He was nineteen and he had twenty-six boxes left.

     Change to [Claude's wording; the book's dialogue kept, with "an AI" and "In a bar." added to Elijah's line]:

     > "Frost week," she said to Tyler. "Probe fails. Valve open or shut?"
     >
     > Tyler looked at the screen. "I'd have to look."
     >
     > "Look," Marta said.
     >
     > He scrolled. The whole line waited on him, and he was still scrolling when Marta went back to crimping.
     > "We'll see," she said, to nobody.
     >
     > Patricia left before lunch. On her way out she went down the line and shook everyone's hand. Grace walked her
     > to the car, and the two of them talked low beside it for a while. Then Grace came back alone and went straight
     > to the kitchen trailer without looking at anybody.
     >
     > Nobody picked a crimper back up.
     >
     > "So we pull it," Curtis said. He was looking at the laptop, not at Tyler. "Throw the code out and write it by
     > hand. That's what she was telling us."
     >
     > "Lay off the kid, Curtis," Lou said. "Those boxes go out in June either way."
     >
     > "Nobody's throwing anything out," Priya said. "We test it. Whatever fails goes up on the board, with the date."
     >
     > Curtis turned around. "You're the engineer, bud. Is the kid's code any good or isn't it?"
     >
     > Elijah hadn't read it. He couldn't vouch for it, and with his own board sitting in the same box, he couldn't
     > say one word against how it was made, either.
     >
     > "It passed the bench," he said.
     >
     > It was Tyler's line, and everybody in the shed had just heard Tyler say it. Curtis looked at Elijah a second
     > longer than he needed to. Then he went back to his crimper.
     >
     > "Wire ends," Marta said, and that was the end of it.
     >
     > Tyler shut the laptop, picked up a crate of units and carried them outside. Afterward Elijah found him there,
     > sitting on the trunk of a Corolla and flashing units one after another.
     >
     > "I showed an AI to some realtors once," Elijah said. "In a bar." It was as close as he could get to the rest
     > of it.
     >
     > "Okay," Tyler said. He didn't look up from the screen. "Your board's from Iowa, man. It says so in the file."
     >
     > Elijah didn't have anything to say to that.
     >
     > "You could've just told them."
     >
     > Tyler didn't ask what happened with the realtors. He was nineteen, and he still had twenty-six boxes to go.

     Then "Grace found Elijah that evening at the wash station..." as before.
     Notes:
     - The argument is about the forty boxes, not about AI again (CT cut that once, edit 131). Each speaker is named,
       and each minds for his or her own reason: Curtis the machine, Lou the date (his buyer, which Elijah doesn't
       know yet, so Grace's "He hadn't known that" at the wash station still holds), Priya the test (Ch 22: "Then that
       goes on the board too").
     - Curtis puts the question to Elijah ("bud" is his word for him, Ch 17). It is the second time that day Elijah
       picks nothing, before Grace says so; the scene doesn't say it for her.
     - Curtis's look leads into Ch 20, where "Curtis is in a mood."
     - Tyler's "You could've just told them." sets up Ch 38, Tyler to Patricia: "You could just tell them." Claude's
       wording; CT's if he has one.
     - Not in the scene: Wren (the reader meets her in Ch 20), Grace (in the kitchen trailer), Denny and Reuben (not
       on the line that weekend). Elijah tells Tyler only a piece of the bar story; Ch 24 says he never told the whole
       of it to anyone up there.
     - "In a bar" points back to edit 133 ("Once, in a bar, he had shown one off"). Edit 134 changes the line just
       before "Frost week".

136. **Chapter 19, the end: Marta's question answered, and what Elijah picked.** CT: "what is the moral of the end
     of that chapter? It feels like it's just moving things along instead of progressing the story ... come up with
     something that helps tie things together a little bit instead of it just being like, and then this happened,
     and then this happened." Claude's reading, agreed by CT: the moral is Marta's three numbers, a thing is yours
     only if somebody here can fix it. Two threads were loose: Marta's "Frost week. Probe fails. Valve open or shut?"
     is never answered in the book, and Grace's "You picked nothing" gets no reply. CT approved the first draft ("I
     agree. Proceed."). Reworked 25 Nov to the plan, on CT's "Go on the plan." Claude's wording throughout. Italics
     are marked with `*`.

     Why it was reworked: the first draft had Elijah and Tyler read the firmware "all of it this time, line by line."
     That contradicts the book twice. In Ch 26, a year later, Tyler says "I can't read it. I told Patricia I read all
     of it," and he and Elijah read the gantry's code line by line for ten days. In Ch 32 he writes firmware "line by
     line, the way he'd learned on the gantry the summer before." So here they answer Marta's question by test, and
     nobody reads anything. The two coffees are gone too; Ch 26 has them.

     **Change 1.** After Grace's "You picked." She turned off the tap. "You picked nothing." and before the scene
     break and "The forty units shipped in June.", add:

     > He had picked. He had picked keeping his board quiet over a nineteen-year-old on a bucket, and he didn't tell
     > her that either.
     >
     > Tyler was still out on the trunk of the Corolla when the yard light came on, with nineteen boxes to go.
     > Elijah carried a finished unit out from the shed and sat down on the bumper.
     >
     > "Marta's question," he said. "Let's find out."
     >
     > Neither of them could have said where the answer was in the code, so they tested it. Tyler pulled the probe
     > wire on it, and the two of them sat and watched the little valve. A dead probe looked exactly like dry
     > dirt. The valve clicked open and stayed open. On the coldest night of the year, it would have stayed open all
     > night.
     >
     > "Shit," Tyler said.
     >
     > He asked Rod Code for a fix, and four lines came back. They pulled the wire again. This time the valve stayed
     > shut, and a light on the lid started blinking. Neither of them could have told you why the four lines worked,
     > and Elijah was in no position to complain about that. He wrote a new line for the repair card: *Light
     > blinking? Valve stays shut. Swap the probe.* In the morning Marta read it, and ran the card through the
     > laminator herself.
     >
     > The last number on her whiteboard was still a zero. Nobody in the valley could read what was inside those
     > boxes, including the two people who had put it there.

     **Change 2.** In June: "Two growers needed new probes in the first month. They changed them by hand, off the
     card, without throwing anything away." becomes:

     > Two probes died in the first month. Both valves failed shut. The growers changed the probes by hand, off the
     > card, without throwing anything away.

     Notes: "nineteen boxes to go" follows edit 135's twenty-six that afternoon. The bench test already showed the
     answer (probe out, valve clicks open). Grace's "You had both halves of it in your head" stays: she thinks he had
     two halves, and the new line says he had a third. The zero on the whiteboard waits for Ch 26, where Tyler admits
     he can't read his code and the two of them learn to. Curtis's hose is left as it is; it returns in Ch 23.
     Corrected 25 Nov, contradictions pass: "a spare unit" became "a finished unit" (the order is for forty; there
     is no spare).

137. **Chapter 22, at the dinner bell: he tells them about the board.** From the plan for Chapter 19 (section 6, and
     "the bare minimum" in chat, 25 Nov): a secret the reader has been shown has to come out once, and if he confesses
     the leak and still hides the board, the book's first honest confession is half of one. CT: "Go on the plan."
     Book now:

     > ...and stood in his funeral shirt in front of everyone it brought, and read them the timestamps.

     After it, in the same paragraph, add [Claude's wording]:

     > Then, because he was already standing there, he told them about the board too. The startup out of Iowa, the
     > two nights it took, and the two weeks of firmware he had blocked out to make it square. At the back of the
     > crowd, Tyler looked at the floor.

     Then the scene break and "Marta did not raise her voice." as before. Nothing after it changes. The replies
     already in the scene now cover both: Curtis's "You brought their machine inside the wire," and Priya's "we took
     his confidence for a check." The line before it, "He thought about keeping it to himself. Then he pictured Marta
     finding out some other way," points back at Marta's "Now that's ours" (edit 131).
     Corrected 25 Nov, contradictions pass: "the one night it took" became "the two nights it took" (edit 131 has
     two evenings and a night).
     Changed 26 Nov by edit 182, item 6: "the board" became "the circuit board" (the whiteboard is "the board" on the
     same page). This part of 137 is in the v6 Doc, so 182 changes it there too when it goes in.

138. **Chapter 15: two lines edit 100 left behind.** CT, 25 Nov: "Before we do any more work, you MUST resolve
     contradictions that may have been created." Both were open items under edit 100. Claude's fix: cut, add nothing.

     **Change 1.** Book now, after "Don't ask me. Ask Tyler.":

     > He went and looked. It was there, from April, under eleven hundred other things he hadn't opened. It had
     > been sitting there the whole time.

     Cut. Since edit 100 he has already found and opened her April email at the food bank, so this line contradicts
     it. "He asked for the video call." now follows "Ask Tyler."

     **Change 2.** Book now: "...holding a rich man's empty glass. It could be a cult. It could be nothing, an empty
     shed and a woman who talked too much." Change to: "...holding a rich man's empty glass. It could be nothing, an
     empty shed and a woman who talked too much." Edit 100 already has "It could be a cult with a nice website" a
     page earlier.

139. **Author's Note: "But this is different."** CT (26 Nov, reading v6): "Was a thing that did a thing. The shovel never
     dug its own hole. I want to say in between those two lines, but this is different." Book now:

     > Everything humanity ever built before was a tool that does a thing. The shovel never dug its own hole.

     Change to [CT's words]:

     > Everything humanity ever built before was a tool that does a thing. But this is different. The shovel never
     > dug its own hole.

     Logged only; not in the v6 Doc yet.

140. **Author's Note: what he asks of the reader.** CT (26 Nov): "I am asking them to trust me, so we need to change
     that." He tried "I'm not asking you to take me at my word" and "I'm not asking you to just blindly accept this",
     then: "No, none of those are good. If I can ask anything of anyone, it's that you take a look at this for
     yourself." His last version kept. Book now:

     > I'm not asking you to trust me. I'm asking you to take a look for yourself.

     Change to [CT's words]:

     > If I can ask anything of anyone, it's that you take a look at this for yourself.

     The next lines, "Get your goddamn hands on it." / "Use it yourself." / "Then you'll know.", stay. Logged only;
     not in the v6 Doc yet.

141. **Author's Note: no scene break before "This could be the most pivotal moment".** CT (26 Nov): "I don't really
     understand why there's 3 stars there at the end. Right before this could be the most pivotal moment in human
     history. Let's remove those stars." The stars are the build's scene-break mark, made from an empty paragraph in
     the Doc between "...you might not be paying enough attention." and "This could be the most pivotal moment yet in
     all of human history." Change: delete that empty paragraph, so the two lines follow each other like the rest of
     the note. No words change. Logged only; not in the v6 Doc yet.
     Done 26 Nov, and the cause found: the blank paragraph was made by a bug in make_v6.py (when a suggestion joined
     two paragraphs, it left a blank one behind). Fixed in the tool, and all 12 such blanks (here, Ch 2 before
     Devendra's "You doing okay?", Ch 11, and two in Ch 13) deleted from the v6 Doc on CT's yes.

142. **Chapter 1: "So it had a ceiling."** CT (26 Nov): "So it had a ceiling. The ceiling was a power bill. That's
     confusing because we didn't talk about power before that. We talked about heat. So it had a ceiling. Just leave
     it at that." Book now:

     > So it had a ceiling. The ceiling was a power bill. Whoever could pay for the power and the cooling could have
     > as much of it as they wanted.

     Change to [CT's cut]:

     > So it had a ceiling. Whoever could pay for the power and the cooling could have as much of it as they wanted.

     The rest of the paragraph ("He stood at the window in his boxers...") stays. Logged only; not in the v6 Doc yet.

143. **Chapter 2: Wes's "is this true" in italics.** CT (26 Nov): "The 'is this true' line is not italicized in Wes's
     text. It needs to be." The book sets texts in italics (*is my stuff in that thing*, *Let me look into it,* he
     sent). Book now, after "A minute later Wes sent a link. It was a hit piece on how much water Companion was going
     to drink.": the line "is this true" in roman. Change to: *is this true*, in italics. No words change (edit 22's
     line). Logged only; not in the v6 Doc yet. verify.py reads words, not italics, so make_v6.py checks this one.

144. **Chapter 2, the dated page: "so later he could look back and see if he was right."** CT (26 Nov): "So later he
     couldn't pretend he hadn't seen it coming. That's confusing as well. So later he could look back and see if he
     was right is better." Book now:

     > He dated the page and put his initials next to the date, so that later he couldn't pretend he hadn't seen it
     > coming.

     Change to [CT's words]:

     > He dated the page and put his initials next to the date, so that later he could look back and see if he was
     > right.

     Logged only; not in the v6 Doc yet.

145. **Chapter 5, the amp and the call: he starts to play, and the call he was expecting.** CT (26 Nov): "We got some
     confusing wording here. The call never came. The call he was expecting never came. And also he never got around
     to the jam. That's also confusing. He started playing but didn't continue because he noticed the time." Both
     lines were edits 38 and 39 (the "never got around to the jam" was Claude's knock-on). Book now:

     > He never got around to the jam. He set it in the corner of the living room and didn't plug anything into it,
     > as a monument, which was the point.
     >
     > The call never came. He looked at the clock. It was 10:30. That didn't make sense.

     Change to [CT's beats and "The call he was expecting never came."; the first sentence is Claude's wording of
     "He started playing but didn't continue because he noticed the time", and "again" is Claude's knock-on]:

     > He plugged in and started to play, but a few bars in he noticed the time and stopped. He set the amp in the
     > corner of the living room and didn't plug anything into it again, as a monument, which was the point.
     >
     > The call he was expecting never came. He looked at the clock. It was 10:30. That didn't make sense.

     Why "again": the book says he "didn't plug anything into it"; now he plays first, so it would contradict itself
     without the word. Logged only; not in the v6 Doc yet.

146. **Chapter 6, Nina in the parking structure: "Keep your head down and stay focused for me."** CT (26 Nov): "Head
     down for me is confusing. Let's say she says, keep your head down and stay focused for me. And then the next one
     is, he meant to, he wanted to, but life gets in the way sometimes." Book now:

     > He thanked her. She hugged him, there in the parking structure, which nobody at Claypot did. "Head down," she
     > said. "For me."
     >
     > He didn't put his head down. He didn't know how anymore.

     Change to [CT's words; "she said" placed by Claude]:

     > He thanked her. She hugged him, there in the parking structure, which nobody at Claypot did. "Keep your head
     > down and stay focused for me," she said.
     >
     > He meant to. He wanted to. But life gets in the way sometimes.

     Logged only; not in the v6 Doc yet.

147. **Chapter 6: "For a year he had tried explaining it to each of them one at a time."** CT (26 Nov), confirmed: "Yes,
     that's what I want." Book now:

     > For a year he had explained it to every one of them, one at a time.

     Change to [CT's words]:

     > For a year he had tried explaining it to each of them one at a time.

     The rest of the paragraph ("He'd explained it across the bar and over the gate latch and in the van...") stays.
     Logged only; not in the v6 Doc yet.

148. **Chapter 9, the swinging door: Elijah stays on the other side.** CT (26 Nov): "It needs to be very clear that Elijah
     is on the other side of the swinging door. Like, it swung shut. Ruby walked through the door, it swung shut behind
     him, closing Elijah off from seeing what was going on, but he could still hear." Book now:

     > Ruby shouldered through the swinging door. It swung shut behind him.

     Change to [CT's words; "from the hall" is Claude's, to place him]:

     > Ruby walked through the swinging door, and it swung shut behind him, closing Elijah off from seeing what was
     > going on. But from the hall, he could still hear.

     Then ""I brought you one," Ruby said on the other side." as before. The round window is already "papered over
     from the inside", so he can't see through it. Logged only; not in the v6 Doc yet.

149. **Chapter 10, the text to Ruby: "for the life of him."** CT (26 Nov): "He couldn't write a billionaire without
     wanting something, and for the life of him, he still couldn't figure out what he wanted." Book now:

     > He couldn't figure out how to write to a billionaire without wanting something, and he couldn't figure out what
     > he wanted.

     Change to [CT's words]:

     > He couldn't write a billionaire without wanting something, and for the life of him, he still couldn't figure out
     > what he wanted.

     Logged only; not in the v6 Doc yet.

150. **Chapter 11, Trent's deal: he says it himself.** CT (26 Nov): "Instead of just declaratively stating that they have
     two spares, let's make Trent say it. Trent pondered for a moment and then said, you know what? And then said,
     you know, tell you what. You say you're good at carrying stuff. I got a lot of things that need to be carried,
     and some of them are quite expensive. If you do the work, we got two spare robot arms with your name on em."
     His last version of the opening kept ("tell you what"). Book now (edit 66):

     > Trent thought about that. They had six robot arms coming down from Oakland, a launch party in three weeks and
     > nobody to put them in. They also had two spares in crates that they were never going to need. "Tell you what,"
     > he said. "Ride down with the arms. Help the crew bolt them in for the launch. Do that, and the two spares are
     > yours."

     Change to [CT's words; kept from the book, so the trip to the Oakland warehouse that follows is still set up:
     "They had six robot arms coming down from Oakland, a launch party in three weeks and nobody to put them in." and
     "Ride down with the arms. Help the crew bolt them in for the launch."]:

     > Trent pondered for a moment. They had six robot arms coming down from Oakland, a launch party in three weeks
     > and nobody to put them in. "Tell you what," he said. "You say you're good at carrying stuff. I got a lot of
     > things that need to be carried, and some of them are quite expensive. Ride down with the arms. Help the crew
     > bolt them in for the launch. If you do the work, we got two spare robot arms with your name on 'em."

     Cut: "They also had two spares in crates that they were never going to need." Then "Elijah didn't know what one
     of those was worth..." as before. Logged only; not in the v6 Doc yet.

151. **Chapter 11, Gus's offer: no scene break before "It was a good idea."** CT (26 Nov): "In the scene where he's talking
     to Gus, there's 3 dots above. It was a good idea, Elijah could see it, but the 3 dots have been used more to
     indicate like time passing or a big scene change. This doesn't seem like that." The stars come from an empty
     paragraph in the Doc between Gus's "...I'll fly you out to the shop next week. Let's do it." and "It was a good
     idea. Elijah could see it." Change: delete that empty paragraph. No words change. Logged only; not in the v6 Doc
     yet.
     Done 26 Nov, and the cause found: the blank paragraph was made by a bug in make_v6.py (when a suggestion joined
     two paragraphs, it left a blank one behind). Fixed in the tool, and all 12 such blanks (here, Ch 2 before
     Devendra's "You doing okay?", Ch 11, and two in Ch 13) deleted from the v6 Doc on CT's yes.

152. **Chapter 12, the cannery lot: why he doesn't go stay with his mother.** CT (26 Nov): "We need a line somewhere in here
     that makes sense for why he doesn't just go stay with his mom. Like, why doesn't he just go stay with his mom?"
     Book now, end of the paragraph that starts "'We'll sort you out Friday,' Trent said":

     > ...and at night he slept in the cab of the Ranger at the far end of the cannery lot, with the windows cracked
     > and a towel over the wheel.

     After it, a new paragraph [Claude's wording, from the book's own facts; the last sentence and "Not again. Not
     after what happened last time." are CT's correction, 26 Nov]:

     > The farm was two hours north, and his mother would have left the porch light on for him. But gas there and
     > back every day was more than he had, and she had sent him off to be useful. He wasn't going to walk back
     > through the door with nothing to show for it. Not again. Not after what happened last time.

     The reasons are all in the book: "Home was two hours north" (later in this chapter), no money until Friday, and
     Ma's "Go be useful, baby. You're underfoot." (Ch 11). Then "By the end of the first week he needed a shower..."
     (edit 97) as before. Context from CT, NOT for the page: what happened last time is never explained ("we just
     don't ever need to, like, go into that"). Logged only; not in the v6 Doc yet.

153. **Chapter 13, after Manny's call: "He left immediately."** CT (26 Nov): "In front of he didn't remember the drive, we need
     to say he left immediately. He didn't remember the drive." Book now, after Manny's "...Linda's alive. They took her
     to Santa Rosa.":

     > He didn't remember the drive.

     Change to [CT's words]:

     > He left immediately. He didn't remember the drive.

     (Chapter 0's "He didn't remember the drive home." is a different scene, after the bar; it already has "Elijah
     left without looking up." before it.) Logged only; not in the v6 Doc yet.

154. **Chapter 13, the kitchen: "When he got to the house, he saw what had happened."** CT (26 Nov): "The line, 'the pot was
     on the stove,' needs to be changed to, 'when he got to the house, he saw what had happened. There was a pot on the
     stove,' and then we go into it." Book now, after the scene break that follows the hospital:

     > The pot was on the stove.

     Change to [CT's words]:

     > When he got to the house, he saw what had happened. There was a pot on the stove.

     Then "It was not in the rack. It was on the back burner..." as before. Logged only; not in the v6 Doc yet.

155. **Chapter 7, David and Elijah at the Bear Flag: "People don't care what you know."** CT (26 Nov): "the breakdown
     between him and his friends. Like, he thinks he's trying to help, but it's obvious that he's making people
     uncomfortable. He's not necessarily aware of that." His beats, for "their conversation" before his mother's stroke
     (the January beer in Chapter 7): David asks if he's heard from the guys, "No, I haven't heard from a lot of people,
     actually"; "you're scaring the hoes, man", he laughs it off; "I'm serious, dude, like, you gotta stop"; "as much
     as I'd like to, we're living through historic times. This is an unprecedented moment, and I kind of helped create
     it"; David says "Elijah" to catch his attention, and Elijah is taken aback, because David calls him Mad (dictation
     said "Matt"); "I'm worried about you, man"; "I'm fine. I just, I know things, and I'm trying to figure out how to
     tell people what I know"; "people don't care what you know, they care how you make them feel, man. You should know
     that from all your years playing music with all of us" (his last version of "with"/"for"); "I appreciate that,
     man, but this is just too important"; David makes a face: "All right, well, can I get you anything else?"
     Context from CT, NOT for the page: Elijah thinks he's helping and doesn't see that he makes people uncomfortable.

     The scene already has three of these beats, so they are kept, not repeated: "Hey. You're scaring the hoes." with
     "Elijah laughed. He thought they were back."; "'Elijah,' he said. David had not called him Elijah since they were
     eight years old."; and "I'm worried about you, man." The new lines go in at three places [CT's lines; the joins,
     "Wes isn't really answering me" kept from the book, "Dave", and "David didn't say anything to that" are Claude's]:

     **Change 1.** Book now:

     > "Wes doing okay?"
     >
     > "I don't know. He's not really answering me."

     Change to:

     > "Hey, you heard from the guys?"
     >
     > "No. I haven't heard from a lot of people, actually. Wes isn't really answering me."

     **Change 2.** Book now:

     > "I'm serious, man. Why don't you just stick to music? You were good. People loved you up there. Stay in your
     > lane."
     >
     > "Bro. What do you mean?"
     >
     > David didn't say what he meant. He let his eyes drop to his beer and kept them there.

     Change to:

     > "I'm serious, dude. You gotta stop. Why don't you just stick to music? You were good. People loved you up
     > there. Stay in your lane."
     >
     > "I mean, as much as I'd like to, we're living through historic times, Dave. This is an unprecedented moment,
     > and I kind of helped create it."
     >
     > David didn't say anything to that. He let his eyes drop to his beer and kept them there.

     **Change 3.** After David's speech ("...I'd have just wanted you to go to bed."). Book now:

     > "It's not like that."
     >
     > "Okay."
     >
     > "Dave. It's not."
     >
     > "Okay, Mad."
     >
     > Then they sat there

     Change to:

     > "I'm fine," Elijah said. "I just know things, and I'm trying to figure out how to tell people what I know."
     >
     > "People don't care what you know, man. They care how you make them feel. You should know that from all your
     > years playing music with all of us."
     >
     > Elijah thought about it for a second. "I appreciate that, man. But this is just too important."
     >
     > David made a face. "All right," he said. "Well, can I get you anything else?"
     >
     > Then they sat there

     Cut by this: Elijah's "Bro. What do you mean?" and the "It's not like that." / "Okay." / "Dave. It's not." / "Okay,
     Mad." exchange; CT's new lines take their places. Then "...and finished their beers." as before. Logged only; not
     in the v6 Doc yet.

156. **Chapter 13, after the bandmates drive off: "He got the letter."** CT (26 Nov): "There's a line when his bandmates
     walk past him where he says he got the letter. Maybe we could rephrase that because there's still a lot of
     repetition with he did this, he did that. We could rephrase that sentence structure." The letter is the one from
     her doctor that he drove into town for ("On Wednesday he drove into town for a letter from her doctor."), which the
     short line doesn't say. Book now:

     > He put his hand down.
     >
     > He got the letter. He walked back to the truck the other way, which took him past the Bear Flag.

     Change to [Claude's wording; every fact kept]:

     > Eventually his hand came down. The doctor's letter was still waiting at the office, so he went and picked it
     > up. On the way back to the truck he went around the other way, which took him past the Bear Flag.

     Logged only; not in the v6 Doc yet.

157. **Chapter 13, David leaves the farm: who heaves the hand truck.** CT (26 Nov): "Similarly, he took the hand truck back
     into his pickup. Who are we talking about here?" It is David; the line before is his ("Yeah, I figured."), but it
     opens on "He" and so do the next three sentences. Book now:

     > He heaved the hand truck back into his pickup. He looked at the porch a second. There was nobody on it. He
     > lifted two fingers off the wheel going down the drive, and Elijah lifted his hand.

     Change to [Claude's wording; every fact kept]:

     > David heaved the hand truck back into his pickup and looked at the porch a second. There was nobody on it.
     > Going down the drive, he lifted two fingers off the wheel, and Elijah lifted his hand.

     Logged only; not in the v6 Doc yet.

158. **Chapter 14, the rain on the truck: sentence openings.** CT (26 Nov): "Same story with the part where it says he lay
     back down, he pulled the jacket up, he did this, he did that." Book now:

     > He lay back down.
     >
     > He pulled the jacket up. He cried the way he had yelled, all the way, with his mouth open. Nobody was going to
     > hear it over that. He cried until his ribs hurt, and then for a while after that he just lay there and leaked.

     Change to [Claude's wording; only the openings and joins change, every fact and image stays]:

     > Slowly he lay back down and pulled the jacket up. Then the crying came, the way the yelling had, all the way,
     > with his mouth open. Nobody was going to hear it over that. It went on until his ribs hurt, and for a while
     > after that he just lay there and leaked.

     Logged only; not in the v6 Doc yet.

159. **Chapter 15, Grace's April email (the placeholder in edit 100).** CT (26 Nov) wrote the email and what follows it:
     "Mr. Madron. It has been an absolute pleasure watching you online, period. Everyone here at the farm agrees, you
     get it. ... Looking forward to working with you, Grace Lane / Elijah took a breath and read the email again.
     Three, four, five times he read it, waiting to feel different. / Inside his chest was that same little voice that
     told him to join Crop Dust, to take the job at Claypot, and to do every other hairbrained thing he had never
     regretted. / He started typing his reply." Fixed silently: "Madron" to Madrone (his name in the book), "yoghurt"
     to yogurt, "hairbrained" to harebrained, the comma splice after "agrees" to a colon. Set in italics, like every
     message in the book. "Grace Lane" is the first time the book gives her surname.

     **Change 1.** After "But something told him to open it, so he did." and before "She had been saying yes to him
     since spring." (where edit 100 had the placeholder), add [CT's words]:

     > Mr. Madrone,
     >
     > It has been an absolute pleasure watching you online. Everyone here at the farm agrees: you get it.
     >
     > We've been working on something for a long time now, and we think you'll appreciate it. Are you familiar
     > with solarpunk? Like that stupid Chobani yogurt commercial, "Dear Alice"?
     >
     > Well, we're doing our best to build it in real life.
     >
     > If you're interested, there's a cot here and a private room with your name on it. Your own door, a shared
     > kitchen, and a bunch of land.
     >
     > We would like to extend a formal invitation to host you while you build out your vision of the future with
     > us.
     >
     > If you're interested, please just say the word and the spot is yours.
     >
     > Looking forward to working with you,
     >
     > Grace Lane
     >
     > Elijah took a breath and read the email again. Three, four, five times he read it, waiting to feel
     > different.

     **Change 2.** Edit 100's "Then that same little voice spoke up again, the one that had told him to open it. The
     quiet one that steers you toward where you're supposed to be, if you let it. / So he typed out his reply." is the
     same beat, so CT's new version replaces it instead of repeating it [CT's words]:

     > Inside his chest was that same little voice that told him to join Crop Dust, to take the job at Claypot, and
     > to do every other harebrained thing he had never regretted.
     >
     > He started typing his reply.

     **Change 3, knock-on (Chapter 26, the gantry).** Book now: "Elijah had never heard the word." Since the email
     asks "Are you familiar with solarpunk?", that line contradicts it. Change to [Claude's wording]: "Elijah had seen
     the word once, in Grace's first email, and never thought about it again." His "It's what?" before it stays.

     **Settled by CT (26 Nov):** "Everyone here at the farm agrees" stays as he wrote it, though Grace's later message
     says half the table disagrees. CT: "It's supposed to be the way I wrote it. It's a sales email lol it's meant to
     be overly optimistic ... that contradiction is totally fine." Context from CT, NOT for the page: the April email
     is a sales pitch, overly optimistic on purpose.

     Logged only; not in the v6 Doc yet.

160. **Chapter 16, meeting Marta: sentence openings.** CT (26 Nov), with a screenshot of the page: "Here's another instance
     of that pattern we talked about" (sentences that all open with "He"). Book now, after "And Elijah went off.":

     > He hadn't meant to. He'd meant to say hello. But he had spent a year being told he'd calibrate, and then
     > most of a year being agreed with by people who weren't listening. And here was a stranger who made things
     > and fixed things for her neighbors. He told her what was coming, fast: the models, the list, the end of the
     > deal. And then he started pitching.
     >
     > He heard himself say the shop could scale. He said platform. He said there ought to be an app, a network of
     > co-ops, a marketplace layer. He could build it in a month. This thing could be in fifty towns by Christmas.
     > They could get ahead of the wave. He said *first-mover,* and heard it come out of his mouth in Ruby's voice,
     > quick and light.

     Change to [Claude's wording; only the openings and joins change, every fact and the italics stay]:

     > Going off wasn't the plan. All he'd meant to say was hello. But he had spent a year being told he'd
     > calibrate, and then most of a year being agreed with by people who weren't listening. And here was a
     > stranger who made things and fixed things for her neighbors. So he told her what was coming, fast: the
     > models, the list, the end of the deal. And then he started pitching.
     >
     > The shop could scale, he heard himself say. Platform. There ought to be an app, a network of co-ops, a
     > marketplace layer. He could build it in a month. This thing could be in fifty towns by Christmas. They could
     > get ahead of the wave. *First-mover,* he said, and heard it come out of his mouth in Ruby's voice, quick and
     > light.

     Then "Somewhere in there he ran out of gas..." as before. Logged only; not in the v6 Doc yet.

161. **Chapter 17, the first Friday dinner: Priya and her pencil.** CT (26 Nov), on the page with "That's a picture": "Priya
     said, fidgeting with the pencil behind her ear." Book now:

     > "That's a picture," Priya said. "What would you measure?"

     Change to [CT's words; placed by Claude on this line, her challenge to him, since the page has two "Priya said"]:

     > "That's a picture," Priya said, fidgeting with the pencil behind her ear. "What would you measure?"

     A few lines later (edit 90) she "took the pencil from behind her ear, like somebody pulling a chair up to a
     fight", so the fidgeting leads into it. Logged only; not in the v6 Doc yet.

162. **Physical beats on bare dialogue tags, through the book.** CT (26 Nov): "There's many opportunities to show physical
     action in moments like these. Please find some and add them to the edits. DO NOT OVERDO IT. Simple physical
     actions that make sense and add character, texture, and color to the book is what I'm after." Claude's choice
     and wording: eleven lines (nine since 26 Nov, see 5 and 10), out of about 110 bare "X said." tags, each where nobody in the scene is already
     moving, using what the book already gives each person (Ruby's fire escape, Reuben's glasses, Grace at the stove,
     Curtis's hands in the wash water, Tyler carrying the reel, the serenity prayer frame behind David's bar).
     Left alone: anywhere the paragraph before already has an action, and Lou's walnuts, which belong to Chapter 35.

     1. Ch 10: "Fire escape," Ruby said. "It's the only good room." becomes:
        > "Fire escape," Ruby said, already sliding a window up. "It's the only good room."
     2. Ch 13: "Heard they close Friday," David said. becomes:
        > "Heard they close Friday," David said, looking past him at the house.
     3. Ch 17: "They broke things," Curtis said. becomes:
        > "They broke things," Curtis said, pointing his fork down the table at her.
     4. Ch 23: "Every month," Reuben said. becomes:
        > "Every month," Reuben said, pushing his glasses up onto his forehead.
     5. Ch 24: dropped 26 Nov (was "holding her hands out to the stove"). Grace does it again eleven lines later,
        "Grace held her hands out to the stove and didn't say anything for a while," and that one matters.
     6. Ch 26: starts with lettuce," Curtis said. "Then it's Skynet." becomes:
        > starts with lettuce," Curtis said, shaking the cold water off his hands. "Then it's Skynet."
     7. Ch 27: "Wait, so the plan is chalk," Tyler said. becomes:
        > "Wait, so the plan is chalk," Tyler said, shifting the reel to his other arm.
     8. Ch 33: "I know it," Lou said. becomes:
        > "I know it," Lou said, and set down his fork.
     9. Ch 34: "It's a sensor," Curtis said. "It's two wires." becomes:
        > "It's a sensor," Curtis said, pinching the bridge of his nose. "It's two wires."
     10. Ch 37: dropped 26 Nov (was "looking past him into the shouse"). Four lines later "Lou looked past him,
        through the open door, at the blanket by the stove."
     11. Ch 39: "Thirty years that's been on that wall," David said. becomes:
        > "Thirty years that's been on that wall," David said, following his eyes up to the frame.

     Logged only; not in the v6 Doc yet.

163. **Chapter 17, the first Friday dinner: "turned off on telling it."** CT (26 Nov): "I don't know, I'm kind of turned
     off on telling it." Book now (edit 90): He looked at his plate. "I don't know. I'm kind of off telling it."
     Change to [CT's words]: He looked at his plate. "I don't know, I'm kind of turned off on telling it." Logged only;
     not in the v6 Doc yet.

164. **Chapter 17, the first Friday dinner: his shoulders.** CT (26 Nov): "Without being conscious of it, his shoulders
     relaxed a few inches." Book now (edit 90): "...the first genuine camaraderie he'd felt in a hot minute. He noticed
     his shoulders relax a bit." Change the last sentence to [CT's words]: "Without being conscious of it, his
     shoulders relaxed a few inches." Logged only; not in the v6 Doc yet.

165. **Chapter 17, Marta at the roll-up door: "Musicians."** CT (26 Nov): "'Musicians' the same way you might say
     termites." Book now: ...and then at him, and said one word, "Musician," the way you'd say termites. Change to [CT's words]: ...and then at him, and said one word, "Musicians," the same way you might say termites.
     Logged only; not in the v6 Doc yet.

166. **Chapter 18, the last lines: "Elijah said", and the birds at the pond.** CT (26 Nov): "I think what you're doing is
     just right, he said. It's clear that it's Elijah talking, but since it's a new page, I want to say, I think the way
     you're doing it is just right, Elijah said. And then, if this is nighttime, we should say something about the
     frogs at the pond. If this is daytime, we should say something about the birds at the pond." The scene has no
     clock time, but he returns the jars at the kitchen trailer "that week", when he works the bench from seven to
     noon, so it reads as daytime: birds. Book now (edit 123):

     > "I think what you're doing is just right," he said.

     Change to [CT's words; the bird line is CT's correction of Claude's, 26 Nov]:

     > "I think the way you're doing it is just right," Elijah said.
     >
     > Out by the pond, the birds were chirping magnificently.

     Then "Chapter 19" as before. The pond is the one from edit 104 (the frogs at night). Context from CT, NOT for the
     page (edit 104): birds don't sing when there are predators around; it is his nervous system settling. Logged
     only; not in the v6 Doc yet.

167. **Chapter 19, the first line: cut.** CT (26 Nov): "Remove the sentence about 40 greenhouse controllers at the beginning
     of chapter 19." Cut: "The co-op's first real manufacturing run was forty greenhouse controllers." The chapter now
     opens "In April the order came, through a friend of a friend of Priya's, from the CSA network two valleys over.
     Forty small boxes that could read soil moisture and air temperature..." Logged only; not in the v6 Doc yet.

168. **Chapter 19, Marta on the first design: "made by us and not Claypot."** CT (26 Nov): "I just want you to spend a
     little more time making this feel like it was made by us and not Claypot." Book now (edit 124): "I just want you to
     spend a little more time making this feel more like us than like Claypot." Change to [CT's words]: "I just want you
     to spend a little more time making this feel like it was made by us and not Claypot." Logged only; not in the v6
     Doc yet.

169. **Chapter 19, June: the team fixes it, not Elijah alone.** CT (26 Nov): "And Elijah fixed what they found > and the
     fledgling production team fixed what they found..." Book now: "...two growers ran the first boxes for a week and
     sent back notes in pencil, and Elijah fixed what they found before the rest went out." Change to [CT's words]:
     "...and the fledgling production team fixed what they found before the rest went out." Logged only; not in the v6
     Doc yet.

170. **Chapter 20, the first line.** CT (26 Nov): "Lou put him on a drip tape in may > What Lou did to Elijah in May just
     about killed him." Book now: "Lou put him on drip tape in May, and it just about killed him." Change to [CT's words]: "What Lou did to Elijah in May just about killed him." The drip tape is named
     a little later in the chapter ("a quarter mile of plastic tubing", "This is drip tape"). Logged only; not in the
     v6 Doc yet.

171. **Chapter 20, Lou laughing at the drip tape: "Hey, Ivy League."** CT (26 Nov): "\"Ivy League\" > \"Hey Ivy League\"".
     Book now: "Ivy League," he said, wiping his eyes. "You look like a man trying to put pants on an octopus." Change to [CT's words; the comma after
     "Hey" is Claude's]: "Hey, Ivy League," he said, wiping his eyes. The Appendix's list of Lou's names for him ("Ivy League") stays. Logged only;
     not in the v6 Doc yet.

172. **Chapters 20 to 39: sentence openings.** CT (26 Nov), on the recommendations for the second half ("Prepare these edits for the future the same way we have with the other edits"). Claude counted 42 paragraphs in Chapters 20 to 39 where most sentences open with "He" and changed the openings and joins in the ones that read as a tic, the way edits 133, 156 to 158 and 160 were done. Every fact and line of dialogue stays. Left alone on purpose, because the repetition is the point: the dashboard in Ch 23 ("He built a map. He built, God help him, a dashboard."), the welding beads in Ch 30, the work and the numbness in Ch 31 ("He scribed the lines. He clamped the strip.", "He stood there. He wanted to leave", "He slept. He got up and swept."), "He didn't go help" in Ch 32, Lou and the bracket in Ch 29, Denny going live in Ch 38, and "He couldn't change ... He could" in Ch 39. Claude's wording throughout.

     1. Book now:
     > He had come north to do something about it. He also believed nobody could do anything about it. He had never put those two facts next to each other.

        Change to:
     > He had come north to do something about it, and he also believed nobody could do anything about it. Until now, those two facts had never sat next to each other in his head.

     2. Book now:
     > He stood there with the keys and thought about the logs

        Change to:
     > Instead he stood there with the keys and thought about the logs

     3. Book now:
     > He stayed where he was useful. Useful was easier than David.

        Change to:
     > So he stayed where he was useful. Useful was easier than David.

     4. Book now:
     > He swept the shop twice. He checked his phone for nothing. He thought about a field full of people who could dance

        Change to:
     > He swept the shop twice and checked his phone for nothing. Then he thought about a field full of people who could dance

     5. Book now:
     > He wanted to draw a line through it and extend it. He opened the inbox.

        Change to:
     > He wanted to draw a line through it and extend it. Instead he opened the inbox.

     6. Book now:
     > he had stopped sleeping for a month. He read it standing up, with the coffee going cold.

        Change to:
     > he had stopped sleeping for a month. This time he read it standing up, with the coffee going cold.

     7. Book now:
     > He read it three times. He typed I'm sorry I missed and looked at it

        Change to:
     > He read it three times, then typed I'm sorry I missed and looked at it

     8. Book now:
     > He pocketed the phone to answer later, when he could think, and went to find Grace.

        Change to:
     > Then he pocketed the phone to answer later, when he could think, and went to find Grace.

     9. Book now:
     > He'd come with a better plan. He had it on his phone.

        Change to:
     > He'd come with a better plan, and he had it on his phone.

     10. Book now:
     > every fifteen minutes. He'd already priced it. He showed her.

        Change to:
     > every fifteen minutes. It was already priced. He showed her.

     11. Book now:
     > He didn't sleep. He lay in the shouse with the phone on his chest

        Change to:
     > He didn't sleep. All night he lay in the shouse with the phone on his chest

     12. Book now:
     > The stove ticked as it cooled. He lay there and listened to it until the window went gray.

        Change to:
     > The stove ticked as it cooled, and he listened to it until the window went gray.

     13. Book now:
     > He'd have a fix drafted by March. He had, everyone knew, already started.

        Change to:
     > A fix would be drafted by March. He had, everyone knew, already started.

     14. Book now:
     > Then the red light came on. He watched himself skip to the last slide

        Change to:
     > Then the red light came on. From somewhere outside himself he watched himself skip to the last slide

     15. Book now:
     > into the microphone. He sat down with eight minutes of the talk unsaid.

        Change to:
     > into the microphone. When he sat down, eight minutes of the talk were still unsaid.

     16. Book now:
     > He wanted numbers. He had a notebook of them already.

        Change to:
     > What he wanted was numbers, and he had a notebook of them already.

     17. Book now:
     > He knew what he was doing. He had a name for it in the notebook and a rule against it. He did it for three nights anyway.

        Change to:
     > He knew what he was doing. There was a name for it in the notebook, and a rule against it. For three nights he did it anyway.

     18. Book now:
     > He didn't bring anybody a plan. He had said out loud, at a Friday table, that he was done bringing plans. Wren had put her hand on her chest. He had asked Grace

        Change to:
     > Nobody got a plan from him. At a Friday table he had said out loud that he was done bringing plans, and Wren had put her hand on her chest. Later he had asked Grace

     19. Book now:
     > He looked at the date in the corner, the one with his initials

        Change to:
     > There was the date in the corner, the one with his initials

     20. Book now:
     > He didn't tell anyone. He had nothing he could show them.

        Change to:
     > He didn't tell anyone. There was nothing he could show them.

     21. Book now:
     > He closed the notebook and snapped a rubber band around it.

        Change to:
     > So he closed the notebook and snapped a rubber band around it.

     22. Book now:
     > He wanted to argue. He wanted to run it again, with the fix in, right now, and show everybody it worked. He looked at Irene.

        Change to:
     > He wanted to argue, to run it again with the fix in, right now, and show everybody it worked. Then he looked at Irene.

     23. Book now:
     > He put the hinge down on the post. He was back in a hallway

        Change to:
     > Carefully he put the hinge down on the post, and then he was back in a hallway

     24. Book now:
     > He had gotten it from Nate and Wes, and from his mother, and from David across a bar.

        Change to:
     > Nate and Wes had given it to him, and his mother, and David across a bar.

     25. Book now:
     > Curtis stood up. He didn't say a word. He wiped his mouth

        Change to:
     > Curtis stood up. Without a word, he wiped his mouth

     26. Book now:
     > He had heard no in that room before.

        Change to:
     > That room had told him no before.

     27. Book now:
     > He sat there with the laptop pointed at her shoulder.

        Change to:
     > So he sat there with the laptop pointed at her shoulder.

     28. Book now:
     > He had eleven notebooks about a machine and not one line about that. He never thought about it. He didn't think about it because

        Change to:
     > Eleven notebooks about a machine, and not one line about that. He never thought about it, because

     29. Book now:
     > He heard how it sounded the second it was out. He meant that he wished

        Change to:
     > The second it was out, he heard how it sounded. What he meant was that he wished

     30. Book now:
     > He knew what choosing for people looked like. He'd been paid for it.

        Change to:
     > What choosing for people looked like, he knew. He'd been paid for it.

     31. Book now:
     > He drove past the turn twice on the way to the feed store and didn't take it.

        Change to:
     > Twice, on the way to the feed store, he drove past the turn and didn't take it.

     32. Book now:
     > He tuned it, and it slipped, and he tuned it again.

        Change to:
     > It took him a minute to tune it, and it slipped, and he tuned it again.

     33. Book now:
     > He leaned the guitar back in its corner and put the blanket back on.

        Change to:
     > Afterward he leaned the guitar back in its corner and put the blanket back on.

     34. Book now:
     > He lifted the hose over his head with one hand

        Change to:
     > From down there he lifted the hose over his head with one hand

     35. Book now:
     > He cashed the newest one for this.

        Change to:
     > For this he cashed the newest one.

     36. Book now:
     > He didn't put a note in that one.

        Change to:
     > That one went without a note.

     37. Book now:
     > He knew what it was. He had known since a hinge and a gatepost in July.

        Change to:
     > He knew what it was, and had known since a hinge and a gatepost in July.

     38. Book now:
     > He would have to be careful in here now, more careful than he used to be.

        Change to:
     > From now on he would have to be careful in here, more careful than he used to be.

     39. Book now:
     > He'd built eleven notebooks on it.

        Change to:
     > Eleven notebooks rested on it.

     40. Book now:
     > He meant the part about another time. He put the phone back in his pocket.

        Change to:
     > He meant the part about another time. The phone went back in his pocket.

     41. Book now:
     > He drank half. He tipped like a man who used to get tipped. He took the book out

        Change to:
     > He drank half and tipped like a man who used to get tipped. Then he took the book out

     Logged only; not in the v6 Doc yet.

173. **Chapters 33, 34 and 38: physical beats in the table scenes.** CT (26 Nov), on the recommendations. The three big table arguments carry most of the book's bare "X said." tags (37, 14 and 19). Ten beats, each where nobody in the lines around it is moving, the same rule as edit 162. Claude's choice and wording.

     1. Book now:
     > "Owned by who?" Curtis said.

        Change to:
     > "Owned by who?" Curtis said, not looking up from his plate.

     2. Book now:
     > "Name one," Marta said.

        Change to:
     > "Name one," Marta said, and set her cup down.

     3. Book now:
     > "Easy for you," Curtis said.

        Change to:
     > "Easy for you," Curtis said, sitting back in his chair.

     4. Book now:
     > "Most of them," Denny said.

        Change to:
     > "Most of them," Denny said, raising his glass.

     5. Book now:
     > "Nine days," Curtis said.

        Change to:
     > "Nine days," Curtis said, looking out the windshield.

     6. Book now:
     > "Item four," Reuben said.

        Change to:
     > "Item four," Reuben said, turning a page.

     7. Book now:
     > "Hell, I'll look at it," said Lou.

        Change to:
     > "Hell, I'll look at it," said Lou, and held out his hand for the laptop.

     8. Book now:
     > "That's a thermometer, Curtis," Frank said.

        Change to:
     > "That's a thermometer, Curtis," Frank said, rubbing his eyes.

     9. Book now:
     > "I know," Tyler said.

        Change to:
     > "I know," Tyler said, looking at his plate.

     10. Book now:
     > "Sit down, Curtis," Rosa said.

        Change to:
     > "Sit down, Curtis," Rosa said, and patted the bench beside her.

     Logged only; not in the v6 Doc yet.

174. **"It's not X. It's Y." lines.** CT (26 Nov), on the recommendations; the shape he called AI-sounding in edit 119. Four of about 25 loosened. Kept on purpose: "That's not a principle, Elijah. That's your mother." (Ch 36; Ch 37 quotes it back), "That's not food yet. That's a poem about tide pools." (Ch 33's title), and the ones that are plain argument. Claude's wording.

     1. Book now:
     > "It's not the Terminator, Curtis. It's an arm. It's bolted

        Change to:
     > "Curtis, it's an arm. It's bolted

     2. Book now:
     > "It's not that they can't. It's that they won't."

        Change to:
     > "They can. They just won't."

     3. Book now:
     > This time it wasn't a yes. It was three tables now, at one table.

        Change to:
     > This time nobody said yes. There were three tables now, at one table.

     4. Book now:
     > But it didn't break. It's on purpose.

        Change to:
     > But it didn't break. Somebody did it on purpose.

     Logged only; not in the v6 Doc yet.

175. **Chapter 31: his father's rule, once more.** CT (26 Nov), on the recommendations. "Never take a handout" (edits 91 to 93) is not heard after Chapter 10. One echo, where Elijah remembers turning down the million. Claude's wording, from the father's line in edit 91.

     Book now:

     > He had turned down the million dollars and the ads and the room. And these people

     Change to:

     > He had turned down the million dollars and the ads and the room. That was his father in him: never take a handout. And these people

     Logged only; not in the v6 Doc yet.

176. **Chapter 26: the flooded bed is not the pond.** CT (26 Nov), on the recommendations. Since edits 104 and 166 the farm has a pond nearby; Chapter 26 called the flooded low spot "a pond" three times, which can read as that pond. Claude's wording.

     1. Book now:
     > the low spot at the end of bed three was a pond,

        Change to:
     > the low spot at the end of bed three was under water,

     2. Book now:
     > looked at the pond, and wrote it down.

        Change to:
     > looked at the water, and wrote it down.

     3. Book now:
     > He got down in the pond with his shoulder

        Change to:
     > He got down in the water with his shoulder

     Logged only; not in the v6 Doc yet.

177. **Chapter 37, at the gate: the birds.** CT (26 Nov), on the recommendations. The birds and frogs at the pond (edits 104 and 166) were his nervous system settling, and they never came back. One line, at the gate, when he finds Grace's new tape, before he cries. Claude's wording, after CT's "Out by the pond, the birds were chirping" (edit 166). Context from CT, NOT for the page (edit 104): birds don't sing when there are predators around.

     Book now:

     > Somebody checked.
     >
     > He sat there with the engine running and cried.

     Change to:

     > Somebody checked.
     >
     > Out by the pond, the birds had started up.
     >
     > He sat there with the engine running and cried.

     Logged only; not in the v6 Doc yet.

178. **Chapter 37, packing the truck: through what he feels.** CT (26 Nov), on the recommendations; the same note as edit 100 ("you're moving the reader along through the story events, not through the emotions he's feeling"). Every item stays; "going on three years" is the chapter's own (Marta's shop, a page later). Claude's wording.

     Book now:

     > It took a morning. A bag of clothes. The laptop. A milk crate of notebooks, eleven of them now, and the manuscript, which was three hundred pages and had a title. The broken coupons, in a coffee can. His mother's pot. Everything he owned fit in the bed of the Ranger with room left over, except two robot arms in the back of the equipment shed.

     Change to:

     > It took a morning. A bag of clothes went in, and the laptop. Then a milk crate of notebooks, eleven of them now, and the manuscript, which was three hundred pages and had a title. He stood holding that one a while before he set it down. The broken coupons went in a coffee can. His mother's pot went in beside them. Going on three years, and everything he owned fit in the bed of the Ranger with room left over. It should have felt like traveling light. It felt like he had hardly been here at all. All that was left were two robot arms in the back of the equipment shed.

     Logged only; not in the v6 Doc yet.

179. **Tuesdays that only mark time.** CT's standing request (25 Nov, after edit 125): cut the ones that only mark time, keep a day where it matters. 22 in Chapters 20 to 39; three cut. Kept: the route day, Ray's death, Marta's PT, the empty houses, Emeka, the county stamp at 11:04, the festival meeting, the packing day, the proofs, and every Tuesday in dialogue. Claude's wording.

     1. Book now:
     > The sweep signed off on it Tuesday.

        Change to:
     > The sweep signed off on it.

     2. Book now:
     > The county's power was back Tuesday.

        Change to:
     > The county's power came back three days later.

     3. Book now:
     > He'd filed it with the clerk on Tuesday.

        Change to:
     > He'd already filed it with the clerk.

     Logged only; not in the v6 Doc yet.

180. **Chapter 17, Denny's reskilling speech: "then back at Elijah."** Settles the open question under edit 103. CT
     (26 Nov): "Keep it. Then back to what?" Denny "folded his hands and looked at Elijah" before the speech, and the
     speech is aimed at him; after edit 103's paragraph on the table, the line no longer says where he looks. Book now:

     > He looked around the table, then back.

     Change to [Claude's wording, approved by CT: "Yes."]:

     > He looked around the table, then back at Elijah.

     Logged only; not in the v6 Doc yet.

181. **Chapter 17, the town kitchen: "Agreed on what?"** Settles the open question under edit 109. CT (26 Nov): "Clarity
     and continuity ... Those are the key things." Claude's read: the touch lines and "Your knowledge earns your keep" are
     clear and stay; the last line was too vague to follow. The new one plants the question edit 127 picks up in
     Chapter 19 ("wondering what, exactly, Curtis and Grace had agreed on"). Book now:

     > Curtis shut the cooler lid. Nobody said anything else. The warm place on Elijah's arm stayed warm, but
     > something behind it had gone quiet.

     Change to [Claude's wording, approved by CT: "Yes."]:

     > Curtis shut the cooler lid. Nobody said anything else. The warm place on Elijah's arm stayed warm, but under
     > it was a question he hadn't had a minute ago. Agreed on what?

     Logged only; not in the v6 Doc yet.

182. **Chapters 21 to 39: clarity pass.** CT (26 Nov): "search through the second half of the book for other moments
     where the perspective could be confusing, where we use pronouns and it's not exactly clear who we're talking
     about, where things are repetitive ... so that I can just nip them in the bud in one fell swoop." Four readers
     went through Chapters 20 to 39; Claude checked every finding against the text and kept 48, then on CT's "Which
     ones belong and which should be changed?" dropped 11 that were clear or deliberate (Priya's "Yes. And we let",
     Phoenix twice, Marta's long second, "At Friday dinner", the stove door, "Neither of them said anything" twice,
     Curtis's arms, "There's always crime", "He had promised her", "He had never said it back" (kept unsaid: Ch 36
     "He had not said it to her yet", and the note in the amp in Ch 38), and the quarter turn of the glass). Two more
     were corrections to edit 162 (its beats 5 and 10, dropped). CT: "Proceed." Claude's wording throughout; each
     change only names who or when, or cuts a repeat.

     1. Ch 21 (no man is named in the paragraph). Book now:
        > He watched her do forty in a night.

        Change to:
        > Elijah watched her do forty in a night.

     2. Ch 21 (a new paragraph; it names who is still talking). Book now:
        > He set the next lid down. "You put my face

        Change to:
        > Denny set the next lid down. "You put my face

     3. Ch 22 (Chapter 21 ends in June, so this steps back). Book now:
        > The servers arrived at the end of May, in the back of Denny's truck.

        Change to:
        > The servers had come at the end of May, in the back of Denny's truck.

     4. Ch 22 (the last man named is Reuben). Book now:
        > He started calling the rack the Crucible.

        Change to:
        > Elijah started calling the rack the Crucible.

     5. Ch 22 (who sent it, and three he's in a row). Book now:
        > He had a text that said Saw the video with the warehouse guy. He's good, and he'd put a thumb on it

        Change to:
        > He had a text from David that said Saw the video with the warehouse guy. He's good. Elijah had put a thumb on it

     6. Ch 22 (the whiteboard is "the board" on the same page; this changes edit 137's words, which are in the v6 Doc). Book now:
        > he told them about the board too.

        Change to:
        > he told them about the circuit board too.

     7. Ch 22 (the paragraph before ends "that summer"). Book now:
        > The co-op adopted a rule that Saturday.

        Change to:
        > The co-op adopted a rule that same Saturday.

     8. Ch 22 (same reason). Book now:
        > That night Grace found him on the pump house steps.

        Change to:
        > That Saturday night Grace found him on the pump house steps.

     9. Ch 22 (saves the reader counting back from Monday). Book now:
        > The morning before, at 9:40, he called the rose garden.

        Change to:
        > The morning before, on Sunday at 9:40, he called the rose garden.

     10. Ch 24 ("her" could be the aide). Book now:
        > The aide held the phone by her ear.

        Change to:
        > The aide held the phone by his mother's ear.

     11. Ch 24 (two women in one clause). Book now:
        > the aide said she had shown it to her.

        Change to:
        > the aide said she had shown it to his mother.

     12. Ch 25 (Devendra is the last man named). Book now:
        > Elijah called him on Sundays, after his mother.

        Change to:
        > Elijah called him on Sundays, after he called Ma.

     13. Ch 27 ("It" points at nothing). Book now:
        > It came to the table anyway.

        Change to:
        > The argument came to the table anyway.

     14. Ch 28 (Denny is the last man named). Book now:
        > All of it happened around him, because

        Change to:
        > All of it happened around Elijah, because

     15. Ch 28 (as two paragraphs, the first reads as Elijah's). Book now:
        > "Now I'm holding your rain fly."
        > 
        > "Still want the fence," Curtis said.

        Change to:
        > "Now I'm holding your rain fly. Still want the fence," Curtis said.

     16. Ch 29 (it follows a beat of Elijah's). Book now:
        > "I've been reading deeds a long time. I know what a man signs

        Change to:
        > "I've been reading deeds a long time," Reuben said. "I know what a man signs

     17. Ch 31 (the chapter before ends on Tyler). Book now:
        > He brought the Friday table a plan.

        Change to:
        > Elijah brought the Friday table a plan.

     18. Ch 31 (Melody is named just before). Book now:
        > But nobody told her it wasn't her business, either.

        Change to:
        > But nobody told Patricia it wasn't her business, either.

     19. Ch 31 (Curtis has just left). Book now:
        > He slept. He got up and swept.

        Change to:
        > Elijah slept. He got up and swept.

     20. Ch 31 ("she" could be the aide). Book now:
        > The aide said she'd had a good night

        Change to:
        > The aide said Ma had had a good night

     21. Ch 33 (two men in play). Book now:
        > He means me. He's said so.

        Change to:
        > My dad means me. He's said so.

     22. Ch 33 (it answers Curtis, after a beat of his). Book now:
        > "Us. Like Irene's wire."

        Change to:
        > "Us," Lou said. "Like Irene's wire."

     23. Ch 33 (the same words as his first time standing). Book now:
        > like he was stopping a truck at a gate.
        > 
        > "Listen to me," he said. "Please."

        Change to:
        > like he was stopping a truck at a gate.
        > 
        > "Listen to me," he said again. "Please."

     24. Ch 33 (four lines after "Lou looked down the table."). Book now:
        > He looked down the table. "So tell me this.

        Change to:
        > He looked from face to face. "So tell me this.

     25. Ch 37 (the next "He" is Lou). Book now:
        > Lou was on the step when he came out.

        Change to:
        > Lou was on the step when Elijah came out.

     26. Ch 37 (his third paragraph in a row, and Elijah said nearly the same words). Book now:
        > "I'll keep the stove going." He slid the key

        Change to:
        > "I'll keep the stove going," Lou said. He slid the key

     27. Ch 37 (Tyler is the last man named). Book now:
        > She held it out to him. He took it.

        Change to:
        > She held it out to Elijah. He took it.

     28. Ch 37 ("Elijah" opens the sentence before too). Book now:
        > Elijah had wanted to ask him one more question.

        Change to:
        > He had wanted to ask Lou one more question.

     29. Ch 37 (the last woman named is M. Madrone in the visitor book). Book now:
        > She was in the chair by the window.

        Change to:
        > His mother was in the chair by the window.

     30. Ch 37 (Elijah's or Manny's). Book now:
        > His was the one fence left on that road

        Change to:
        > Manny's was the one fence left on that road

     31. Ch 38 ("away" twice, three "her"s). Book now:
        > scooted her chair six inches away from her.

        Change to:
        > scooted her chair six inches back from Patricia's.

     32. Ch 38 (Lou is the last man named). Book now:
        > just as he had left it.

        Change to:
        > just as Elijah had left it.

     33. Ch 39 (the sender isn't named). Book now:
        > a text he had never really answered.

        Change to:
        > a text from Wes he had never really answered.

     34. Ch 39 (he already set it down a few lines before). Book now:
        > "Mad." David put the glass down. He leaned on the bar

        Change to:
        > "Mad." David leaned on the bar

     35. Ch 39 (the last woman named is the girl with the laptop). Book now:
        > He heard her. Under all the others.

        Change to:
        > He heard Grace. Under all the others.

     36. Epilogue ("He" reads as Wes). Book now:
        > Wes kept texting dates. He hadn't made one yet.

        Change to:
        > Wes kept texting dates. Elijah hadn't made one yet.

     Logged only; not in the v6 Doc yet. Item 6 changes words of edit 137, which is in the v6 Doc.

183. **Chapter 18: the co-op's gravel lot, and when Claypot shipped.** Settles the open question under edit 112. CT
     (26 Nov): "Yes. And they shopped it on a Thursday afternoon, just 15 minutes before the financial markets
     closed." ("shopped" is "shipped".) Book now:

     > Claypot shipped Companion 2.0 on a Thursday. Elijah read the announcement post standing in the gravel lot
     > with a late cold snap coming through his jacket...

     Change to [CT's words; "fifteen" spelled out, like the book's other numbers]:

     > Claypot shipped Companion 2.0 on a Thursday afternoon, just fifteen minutes before the financial markets
     > closed. Elijah read the announcement post standing in the co-op's gravel lot with a late cold snap coming
     > through his jacket...

     Logged only; not in the v6 Doc yet.

184. **"Recognize Your Power" closes the Dedication.** CT (26 Nov): "Yes. I want the v6 that I'm reading in large print
     to be the most current version," of the v7 changes (`V7-CHANGES.md`). Corrected the same day, in place (not in the
     Doc yet): first logged as a first page of its own, above the title. CT: "I don't want the first page to be
     recognize your power. This is a manuscript. So the first page should be the title, and then the like copyright
     information ... and then there's the dedication ... We don't have an introduction ... we just have chapter 0, and
     I kind of just want to start it there ... So the recognize your power bit should be part of the dedication."
     Change: after the Dedication's line (edit 185), a second centered line:

     > For the people I love who looked me in the eye like I'd finally lost it.
     >
     > Recognize Your Power

     [CT's words.] Then Act One and Chapter 0, as before. The book opens: title page, copyright page (the build adds
     it), Contents, Dedication, Act One, Chapter 0. Logged only; not in the v6 Doc yet.

185. **The Author's Note becomes a Dedication.** CT (26 Nov, for v7, now v6 too): "About the author and author's note
     need to be revised to be a dedication instead of an author's note." In Contents, "Author's Note" becomes
     "Dedication", and "Thank You" is added after "Appendix". The heading "Author's Note" and the whole note (from
     "For years, I've been talking about this." to "Let's begin to imagine how.") are replaced by a heading
     "Dedication" and one centered line:

     > For the people I love who looked me in the eye like I'd finally lost it.

     [Claude's draft, made from CT's own sentence in the note: "I've watched people I love look me in the eye like I'd
     finally lost it." CT (26 Nov): "The dedication was good. I liked what you wrote."] Edits 1, 2 and 139 to 141 were in the Author's Note,
     so their check rows now say "replaced by 185". Logged only; not in the v6 Doc yet.

186. **The very end: Thank You, and "Recognize Your Power".** CT (26 Nov, for v7, now v6 too): "the about is a
     gratitude to the reader." Claude's first draft was replaced the same day, in place (not in the Doc yet), by CT's
     own words: "the acknowledgement is a thank you for reading, thank you for your time. Please consider how much of a
     difference each and every one of us can make in this world if we really try. But you don't really need to make
     that big of a difference to everyone. You are someone. And if you touch any heart, please be sure to start with
     your own. Recognize your power." After the Appendix's last line, "Thursday, November 25, 2027. Thanksgiving.", a
     heading "Thank You" and [CT's words; only the sentence breaks are Claude's]:

     > Thank you for reading. Thank you for your time.
     >
     > Please consider how much of a difference each and every one of us can make in this world if we really try. But
     > you don't really need to make that big of a difference to everyone. You are someone. And if you touch any heart,
     > please be sure to start with your own.

     Then the last line of the book, centered: "Recognize Your Power" [CT's words]. The large print PDF no longer adds
     the "About the Author" page after it (`about_author_in_book` in `publication/novel/build/book.json`; the bio stays
     there for the back cover). Logged only; not in the v6 Doc yet.

187. **Chapter 31: the call to Ma moves to the next Sunday.** The same Sunday, Marta knocks at eight and takes him to
     the shop; then Curtis's eggs, he sleeps, sweeps and eats, and Wren comes by. None of that fits before 9:40 that
     morning. CT (26 Nov), after weighing a shift of it all to Saturday (which would put the circle on the night of
     the Friday table): "The next Sunday." Book now:

     > On Sunday at 9:40 he called the rose garden.

     Change to [CT's words]:

     > The next Sunday at 9:40 he called the rose garden.

     Changes words of edit 30, which is in the v6 Doc: check row 30 narrowed to "Sunday at 9:40 he called the rose
     garden." Logged only; not in the v6 Doc yet.

188. **Chapter 15, the last lines before Act Three: the check-engine light.** CT (26 Nov): "I want Elijah to just see
     it. Roll his eyes, and then be overcome with laughter. I want him to turn up the music. I want you to choose a
     fitting song, and I want him to think the words figures. I hope they have a good mechanic." Book now:

     > Somewhere past Cloverdale the check-engine light came on.

     Change to [Claude's wording and Claude's choice of song, from CT's beats; "All his pent-up pain started rolling
     out of his lungs at once." and "Figures. I hope they have a good mechanic." are CT's]:

     > Somewhere past Cloverdale the check-engine light came on.
     >
     > Elijah looked at it and rolled his eyes. Then he snorted, and the snort turned into a laugh, and the laugh got
     > away from him. All his pent-up pain started rolling out of his lungs at once. He wiped his eyes and turned up
     > the radio. Willie Nelson was singing "On the Road Again."
     >
     > Figures, he thought. I hope they have a good mechanic.

     Only the song's title is used, no lyrics. Corrected the same day, in place (not in the Doc yet): the first
     version ("a laugh came up out of him") sat too close to CT's "A chuckle came over him" in Chapter 17 (edit 105
     area); the second read "really dry"; the third (ribs, blurry road, "a broke man in a truck") was "a little too
     much". CT took the middle one and added the pent-up pain line. Logged only; not in the v6 Doc yet.

189. **Chapter 18, Marta at the door: the line about Grace is a warning.** Edit 118 is in the v6 Doc, so this is a new
     edit. CT (26 Nov): "it's supposed to read as a warning, like a, you know, treat my baby girl right or else we'll
     have problems." Book now:

     > Don't let her effort go to waste." She straightened up. "Soup's on at noon.

     Change to [Claude's wording, from CT's direction]:

     > Don't let her effort go to waste." She straightened up and looked him dead in the eye. "You waste it, and you
     > and me are going to have a problem." She let that sit. "Soup's on at noon.

     The next lines are unchanged ("That's not a reward, spreadsheet ... Her eyes twinkled. "It's just lunch.""), so
     the twinkle now lets him off the hook. Logged only; not in the v6 Doc yet.

190. **Chapter 20, Lou's pop quiz: cut the cable box line.** CT (26 Nov): "What does the notebook with the wattage have
     anything to do with what's going on around it?" It points back to Chapter 5 (the cable box, twenty-three watts),
     about 150 pages earlier, and never says the contrast. CT: "It does read like a random fact. We don't really need
     it." Then: "Yeah, let's cut it." Book now:

     > Elijah had no idea. He was a little ashamed of that. He had a notebook with the wattage of his cable box in it.

     Change to:

     > Elijah had no idea. He was a little ashamed of that.

     Logged only; not in the v6 Doc yet.

191. **Chapter 20, Lou on why the farm works: "my man", and "Such as?"** CT (26 Nov): "I don't think Lou would say it
     doesn't work, man, to Elijah. I think he would say it doesn't work, my man. It works because we're lucky, because
     our specific constellation has some unique advantages. And then Elijah would say, such as, and then he would say,
     well, and then explain the rest of it." Book now:

     > "It doesn't work, man. It's never worked. It works because nine people here don't get paid, and Grace is some
     > kind of saint, and my wife taught fourth grade ...

     Change to [CT's words; the sentence break after "lucky" and "Lou said" are Claude's]:

     > "It doesn't work, my man. It works because we're lucky. Our specific constellation has some unique
     > advantages."
     >
     > "Such as?"
     >
     > "Well," Lou said. "Nine people here don't get paid, and Grace is some kind of saint, and my wife taught fourth
     > grade ...

     The rest of his speech is unchanged. "It's never worked" goes, since CT's version leaves it out. Logged only;
     not in the v6 Doc yet.

192. **Chapter 20, after Lou's "Who ate it at your place?": the pot points back to Chapter 13.** CT asked where the pot
     was set up; it is named as hers alone only in Chapter 3, about 200 pages earlier, and burned on the back burner
     in Chapter 13 (how Manny found her). Claude suggested pointing the line at the burned pot. CT (26 Nov): "Her
     sacred pot burned to a crisp on the back burner." Corrected the same day, in place (not in the Doc yet), after a
     reader flagged that the burned pot alone pictures her decline, not her paying for the farm. CT: "Change the
     sacred pot to the sacred pot she never let anyone wash that had been burned to a crisp on the back burner.
     Right? Like, there's some irony there." Book now:

     > Elijah thought about his mother, and the pot she never let anyone else wash.

     Change to [CT's words; "else" kept from the book, as in Chapter 3]:

     > Elijah thought about his mother, and the sacred pot she never let anyone else wash that had been burned to a
     > crisp on the back burner.

     Logged only; not in the v6 Doc yet.

193. **Chapter 20, Lou on robots: "I already lost one orchard."** CT (26 Nov): "Lou says, I already lost one orchard
     to one buyer, and that doesn't make sense. I already lost one orchard is enough." Book now:

     > Not leased. Not a subscription. I already lost one orchard to one buyer."

     Change to [CT's words]:

     > Not leased. Not a subscription. I already lost one orchard."

     Logged only; not in the v6 Doc yet.

194. **Chapter 20, Wren on the machine-written essay.** CT (26 Nov): "I felt like a fraud, and how about she says, I
     felt like a fraud and like a stranger had helped themselves to the inside of my house." Book now:

     > Then I found out a machine wrote it, and I felt like somebody had been in my house."

     Change to [CT's words]:

     > Then I found out a machine wrote it, and I felt like a fraud and like a stranger had helped themselves to the
     > inside of my house."

     Logged only; not in the v6 Doc yet.

195. **Chapter 20, Wren introduced: the run-on split, and "one of the best artists".** CT (26 Nov), on the page: "There's
     a fat run-on sentence here." Claude proposed the split. Then CT: "and the best artist Elijah has ever met. We
     haven't established any sort of artistry. We don't have any frame of reference for that. That's just stating
     something for no reason. And one of the best artists most people had ever met." Book now:

     > That was Wren, who led the Sunday circle and made the candles and had painted every wall of the seed house,
     > inside and out, with things that were half heron and half radio tower. She was twenty-four, and the best
     > artist Elijah had ever met.

     Change to [the split is Claude's wording; "one of the best artists most people had ever met" is CT's]:

     > That was Wren. She led the Sunday circle and made the candles, and she had painted every wall of the seed
     > house, inside and out, with things that were half heron and half radio tower. She was twenty-four, and one of
     > the best artists most people had ever met.

     The rest of the paragraph is unchanged. Logged only; not in the v6 Doc yet.

196. **Chapter 7, the first messages after the video: his old Spanish teacher.** CT (26 Nov): "We need to add a part at
     the beginning when his video first goes viral, talking about like how he's surprised with the backlash ... like
     maybe his Spanish teacher ... extremely condescending, negative, rude, mean, spirited ... And then something in the
     environment needs to happen so that it calls his attention away from it, and then it moves the story forward."
     Full words in "Direction from CT, 26 Nov". On the name: "I don't care what the teacher's name is." Book now:

     > It was supposed to be for Nate and Wes and his mother and David.
     >
     > Then the other kind of message started showing up.

     Change to (inserted between them) [the messages, his thoughts and "He really looked up to this guy. He loved this
     guy. And his old teacher just called him a liar?" are CT's words; the teacher's introduction, the name, "a good
     ear", the phone on the amp and the rattle are Claude's]:

     > Then a name came in that he hadn't seen since high school. Mr. Ostrander had taught him Spanish for three years, and once, after class, had told him he had a good ear and should never let anybody talk him out of using it. Elijah opened it smiling.
     >
     > You don't know what you're talking about. That's never going to happen.
     >
     > Oh, Mr. Ostrander, Elijah wrote back. It's really nice to hear from you. Hope everything's good. Hope you're well.
     >
     > The answer came before he'd set the phone down. Cut the crap, kid. You're out of your league here. You have no idea what you're talking about. This isn't going to happen. This isn't true. And you need to stop spreading fear online.
     >
     > Spreading fear? He scrolled back up through it. I'm not spreading fear, he thought. Am I?
     >
     > Hey, he typed. Maybe something got misconstrued. Maybe there's a miscommunication here. I'm not trying to spread fear. I'm just trying to share what I've personally experienced and let people know what's happening.
     >
     > You're making stuff up and I don't appreciate it. This isn't true. That didn't happen. You're a liar. And you need to stop.
     >
     > Whoa, he thought. What the hell?
     >
     > He set the phone face down on the amp. He really looked up to this guy. He loved this guy. And his old teacher just called him a liar?
     >
     > The phone rattled against the grille.

     The rattle is the senator's office in the next line ("A senator's office wanted fifteen minutes"), which echoes
     the night the video spread (the phone "rattled against the grille"). Earl's line just before ("You're telling
     scared people to be more scared") is echoed on purpose. Corrected the same day, in place: "He read it twice. Then
     he wrote back." cut. CT: "Don't do the pattern." Logged only; not in the v6 Doc yet.

197. **The counting pattern, Chapters 0 to 19 and 37 to 39.** CT (26 Nov), on the list from the sweep (see "The counting
     pattern, swept 26 Nov"): "Great, add these all to the edits to be fixed." The fixes are Claude's. Kept on Claude's
     advice and not changed: CT's own laugh line (edit 188), "David checked the buckle again," "Nobody let go right away.
     Then Grace did." and its mirror on the phone, "Then she reached out and turned it off" and its mirror, "He read it
     again, slower," and the Epilogue's "Then he played something else." Chapters 20 to 36 are fixed in the rewrite.
     Book now, then Change to:

     1. "He'd underlined it twice. Then he'd gone back to nodding."
        > He'd underlined it twice and gone back to nodding.
     2. "David looked at him a second longer than he needed to. Then he went to change a keg."
        > David looked at him a second longer than he needed to, and went to change a keg.
     3. "Curtis looked at Elijah a second longer than he needed to. Then he went back to his crimper."
        > Curtis held Elijah's eye a beat too long and went back to his crimper.
     4. "He left the tower off for a week. Then he opened the notebook where he'd scrawled MADRONE IS NOT A DRONE, turned to a clean page, and started writing."
        > He left the tower off for a week, and when he opened the notebook where he'd scrawled MADRONE IS NOT A DRONE, he turned to a clean page and started writing.
     5. "Elijah wrote it all down. Then he watched it again."
        > Elijah wrote it all down.
     6. "Then he sat very still, because he was dizzy."
        > He sat very still, because he was dizzy.
     7. "Then he needed energy figures, so he found the Kardashev numbers"
        > For energy figures he found the Kardashev numbers
     8. "He poured the pitchers. Then he came back, put on"
        > He poured the pitchers and came back, put on
     9. "Then he opened the band chat to send the link."
        > He opened the band chat to send the link.
     10. "He pasted the link under that anyway. Then he sent it to the other two chats and typed"
        > He pasted the link under that anyway, sent it to the other two chats, and typed
     11. "Then there was a paralegal in Fresno, so he wrote him back too. Then a guy who taught high school shop, and a nurse."
        > There was a paralegal in Fresno, so he wrote him back too, and a guy who taught high school shop, and a nurse.
     12. "Elijah read that one twice. He answered"
        > He answered
     13. "Elijah watched it four times looking for the lie."
        > Elijah watched it looking for the lie.
     14. "He told the phone about the forty-eight dollars. Then he went in."
        > He told the phone about the forty-eight dollars and went in.
     15. "Then he asked about the farm, and what they grew"
        > He asked about the farm, and what they grew
     16. "and looked at it a while. Then he thought about Wes."
        > and looked at it a while, thinking about Wes.
     17. "He watched it until it stopped. Then he typed Working."
        > When it stopped, he typed Working.
     18. "It lasted a second or two. Then David looked back down"
        > It lasted a second or two before David looked back down
     19. "He sat with them for a while. Then he started the truck."
        > He sat with them a while and started the truck.
     20. "local pickup only. Then he watched it. A week went by."
        > local pickup only. A week went by.
     21. "He got as far as the first line. Then he thought about the comments"
        > He got as far as the first line and thought about the comments
     22. "He watched it not ring. Then he played the voicemail."
        > He watched it not ring and played the voicemail.
     23. "He read it twice with the door open"
        > He read it with the door open
     24. "He thought about a chair by a window. Then he put the phone face down"
        > He thought about a chair by a window and put the phone face down
     25. "The old man nodded and put it away. Then he looked at Elijah for a while."
        > The old man nodded, put it away, and looked at Elijah for a while.
     26. "He stood there a second getting his balance. Then he went into the coat one more time"
        > When he had his balance he went into the coat one more time
     27. "Elijah took a breath and read the email again. Three, four, five times he read it, waiting to feel different."
        > Elijah took a breath and read the email again, waiting to feel different.
     28. "He read the last three words again. It was the second time in two days somebody had said them to him."
        > You look thin. It was the second time in two days somebody had said that to him.
     29. "Marta looked at him for another second. Then she picked up a push broom"
        > Marta looked at him another second and picked up a push broom
     30. "She held the amp a second longer. Then she set it down"
        > She held the amp a second longer before she set it down
     31. "the same way you might say termites. Then she went back to her bench."
        > the same way you might say termites, and went back to her bench.
     32. "He brought the jars in. Then he put the phone on Do Not Disturb"
        > He brought the jars in and put the phone on Do Not Disturb
     33. "She read the order twice and pinned it"
        > She read the order and pinned it
     34. "Not really. Then he remembered his training"
        > Not really. But he remembered his training
     35. "Then Grace came back alone and went straight"
        > Grace came back alone and went straight
     36. "and stood there holding it. Then he carried it back"
        > and stood there holding it. He carried it back
     37. "He wrote his name and the time. Then he turned back a page, and another."
        > He wrote his name and the time and turned back a page, and another.
     38. "Then he laid one more place, at the corner"
        > He laid one more place, at the corner
     39. "Then everyone had one in their hand"
        > Soon everyone had one in their hand
     40. "Grace had read hers twice. She laid it down"
        > Grace laid hers down
     41. "She stood over it a second. Then she pulled the blanket off and folded"
        > She stood over it a second before she pulled the blanket off and folded
     42. "without asking. Then he slid the four ones back across with two fingers."
        > without asking, and slid the four ones back across with two fingers.
     43. "He looked at it a while. Then he typed, Can't this time."
        > He looked at it a while before he typed, Can't this time.
     44. "Then he thought of Manny's well, four feet down, and it went back where it came from."
        > The thought of Manny's well, down four feet, sent the smile back where it came from.
     45. "Then a face filled the screen."
        > A face filled the screen.
     46. "Then he took the book out of his jacket"
        > He took the book out of his jacket

     Earlier check rows narrowed or updated to the new words so both pass: 19, 120, 125, 131, 135, 159, 165, 172.
     19, 125, 131 and 135 now show PARTIAL against the v6 Doc, and 197 too (some of its short new lines, such as "He
     answered", are already in the Doc); expected, as for 30, 137 and 182. Logged only; not in the v6 Doc yet.

198. **Chapter 25 rebuilt: the letter, town, the pond, Thanksgiving.** CT's scenes (26 Nov; his words in "Direction from
     CT, 26 Nov" and section 5a of `PLAN-CHAPTERS-20-TO-36.md`), drafted by Claude in
     `manuscript/novel/drafts/chapter-25.md`. CT on draft 1: "You're still overusing pronouns and not varying the
     sentence structure." On draft 2: "I've told you to change this a dozen times and you keep doing it." On draft 3:
     "Yes, this is way better." The draft file is the record of Book now and Change to, with CT's words in bold. In
     the book:
     - New, after "Surely Frank knew.": a scene break, the letter to Ma and the first tiff, and town (frozen yogurt,
       Tyler at Kowalski's, "You knew."). The kitchen-trailer exchange ("You knew since spring and you didn't
       knock?" through "But you knock.") moves into the truck, with her frozen yogurt spoon.
     - Frank letting Tyler go moves after the laminated paper. "Elijah told Grace that night, at the kitchen trailer"
       through "and didn't argue." comes out. "In the morning he made the harder visit" becomes "That week he made the
       harder visit" [Claude's wording].
     - Marta's scene, the festival and the amp night ("That fall, it was Marta who told him about the music." through
       "somebody ought to bring him something loud.") move, unchanged, to the end of Chapter 26.
     - The stove kiss ("The night of that Friday dinner, she knocked." through "in the other direction.") comes out.
       In its place: the pond (CT's kiss) and Thanksgiving (Lou's questions, the truck stop, the U-turn, the return).
     - Chapter 26, one line, to match [Claude's wording]: "She told him on a Saturday morning, in his kitchen, wearing
       his shirt. Nobody at the Friday table had said one word about where she slept now." becomes "She told him on a
       Saturday morning, in his kitchen, over coffee."
     Still owed, so the book reads true (all in the plan): Elijah telling Lou about Barry (Ch 20); the heat failure,
     the empty greenhouse and the forty boards redone (Ch 21, 22); Chapter 26's October night where he makes his move
     (the amp night moved there ends with her head against his, and the kiss is still to be written). Open: whether
     the check-engine light was nothing. Logged only; not in the v6 Doc yet.

199. **Chapter 20: the boxes waiting on summer, Ma and Barry, Wren's comeback.** From the plan; drafted by Claude in
     `manuscript/novel/drafts/chapter-20.md` (Book now and Change to are there). CT's corrections on the boxes
     paragraph: "What the fuck is that, bro?" (draft 1's one long sentence and its joke), then "It hadn't been very hot
     yet. This is foreshadowing, right?" and "we can combine them together ... It was still a cool spring. It hadn't
     been very hot yet." (CT's words), then "do the work." Claude's wording otherwise. Line flags 1 and 2 of the 59 are
     fixed here. Logged only; not in the v6 Doc yet.

200. **Chapter 21: Denny's fans, Priya on wingnuts, the heat.** From the plan and CT's direction of 26 Nov; drafted by
     Claude in `manuscript/novel/drafts/chapter-21.md` (Book now and Change to there, CT's words in bold). CT on draft
     1: Priya "must say, and I still get weird letters ... we don't know what kind of letters they are. It's not
     clear. You need to make things clear." The couple are Hector and Lupe Ochoa (Claude's names). Line flag 3 of the
     59 is fixed here. Logged only; not in the v6 Doc yet.

201. **Chapter 22: the leak, the bell, Lou's IBM line, the pot, the hour of the funeral.** From the plan; written by
     Claude and logged on CT's "just do it" (Book now and Change to in `manuscript/novel/drafts/chapter-22.md`). He
     opens the gate to read the vent logs alone on the drive (shame makes him work alone, and that causes the leak);
     at the bell he chooses to confess the board, with Tyler at the back; Curtis "Twice"; Tyler "It was in the file";
     Lou's IBM line (CT's, 26 Nov: "a machine cannot be held accountable, therefore a machine should never make a
     management decision"), said Lou's way, from his wife's fridge, and the rule that a person opens the vents on hot
     days and signs for it; he packs to leave for good and Grace takes his mother's pot back out of the truck ("You're
     not taking the pot."), with Marta watching from the shop door; six households with a dollar figure ($210 a week,
     Claude's estimate); the Sunday 9:40 call in its place, and the hour of Ray's service passing while he reads
     crawler logs. Line flags 4 and 5 of the 59 fixed; the counting fixes at the old lines 1974, 1976, 2009, 2017 done.
     Rows 137 and 182 narrowed to the words that still hold. Logged only; not in the v6 Doc yet.

202. **Chapter 23: the land or the Ochoas, Grace tells them, where you eat, Lou at the county window.** From the plan;
     written by Claude and logged on CT's "Do it" (Book now and Change to in `manuscript/novel/drafts/chapter-23.md`).
     The down payment takes the channel's whole surplus, the money promised to Hector and Lupe for October; Reuben says
     what three missed payments do; the table argues it (Priya, Curtis, Wren: "So the ones it cost get paid last.") and
     votes for the land; Grace tells the Ochoas herself and sits in her truck after. Elijah's errands past Irene's lead
     to the coworker and CT's line "He learned a long time ago not to date where you eat, but there was just something
     so alluring about Grace." [CT's words]. Lou drives Reuben to the county and keeps his hand on the stamped stack.
     Cut: Reuben's mirrored "data problem" line, the dashboard summary closers, part of Reuben's speech, Lou at the
     kitchen door (a repeat of Ch 22), "Tuesday". Line flags: the power bill "said so", "the kitchen-table meeting".
     Counting fix at the old line 2047. About 405 words in, 231 out. Logged only; not in the v6 Doc yet.

203. **Chapter 24: the containers paid for before the plugs cooked, Hector at the first fire, Marta at the door, the pond.**
     From the plan; written by Claude and logged on CT's "Do it" (Book now and Change to in
     `manuscript/novel/drafts/chapter-24.md`). The containers were bought in April, so the house doesn't come out of
     the Ochoas' money; Hector comes to the first fire for half an hour, Lupe doesn't; Marta leaves last and tells Grace
     in the doorway, "Pick a side of that door. You're heating the whole valley." (her double speak, Claude's wording);
     after the captain, Grace needs air and they walk to the pond for the first time: his bleed-out joke from Chapter
     17, her four-foot rock, nearly a kiss, and the dog from the Friday dinners shakes pond water on both of them; back
     inside, her wet shoes point at the stove. Line flags: "nothing got built only once", "where no room had been", "the
     place were his to run". Counting fix at the old line 2139. About 312 words in, 56 out. Logged only; not in the v6
     Doc yet.

204. **Chapter 26: the rover and the argument about labor, Ma's fall, the pay vote, Mrs. Delgado, the October night at
     the pond.** From the plan and CT's direction of 26 Nov; written by Claude and logged on CT's "Do it" (Book now and
     Change to in `manuscript/novel/drafts/chapter-26.md`, with whose words are whose). The gantry becomes a rover (here
     and in Ch 32 and 33; Ch 38's "the gantry stood parked" waits for CT). CT's lines for Lou ("We're not being
     replaced, we're expanding our capacity. We're having productivity gains."), Curtis (the drones, "I need to go build
     an EMP."), Priya ("wildly illegal") and Lou ("I'll go talk to him.") go into the wash-station argument, with
     Elijah hearing Devendra and the CPO in it. Ma falls on day six of the dark ("Maybe I need to go home right now." is
     CT's); Grace offers to drive; he stays. The pay vote is brought the Friday after Thanksgiving and waits until
     summer; Curtis "asked it looking at me." Mrs. Delgado seen once. October: Grace can't go to her festival; Marta's
     push; he sets the amp on the tailgate at the pond, knocks, they play music until the light goes, he kisses her;
     the morning after, "wearing his shirt and drinking coffee" (CT). Rows 172 and 198 narrowed (the festival jealousy
     and "something loud" are gone; "wearing his shirt" is back). Logged only; not in the v6 Doc yet.

227. **The polish pass at key moments.** CT (26 Nov, tenth chat): "there are some key moments where there's still
     opportunity to buff it out and polish it up. I'd like you to do a pass to tighten everything here and now." Four
     readers, one range each; 50 sentences returned, every quote machine-matched; Claude read each on the page and
     checked whose words it was. 20 places fixed (21 ops rows), all Claude's wording, none of CT's dictated lines:
     Ch 21 (the opening's "Not dramatically. Just constantly."), Ch 22 ("He could not delete what they had copied";
     "the worst available outcome"; "Useful was easier than David."; "which she did not."), Ch 24 ("went to his
     lane"), Ch 25 ("confessed to it"), Pondwater ("He remembered what she had told him ... about her dad and a
     porch." cut), Ch 29 ("one he did not keep"), Ch 31 ("So of course they knew."; "finally saw the whole thing"; "He
     didn't go to the shop"), Ch 32 ("Except there was no demo."), Ch 33 (the hinge inversion from edit 172; "He read
     them out"; "Elijah realized"), Ch 34 ("He didn't have to."; "They could have run that shed"), Ch 35 ("His feet
     had."), Ch 36 ("He told Grace"). 30 left, among them everything in Chapters 0 to 19, the ending and the fire. Five
     lines are put to CT (four mirrored lines in done chapters; "which one of them he'd helped", Ch 36). Each change
     with Book now, Change to and why, and the left list: `manuscript/novel/drafts/polish-2026-11-26.md`. Row 172
     narrowed. 58 words in, 78 out. Logged only; not in the v8 Doc yet.

226. **Chapter 26: why Elijah waits after the pond.** CT (26 Nov, tenth chat), dictated, for "the reason why Elijah
     waits so long in between when Grace kisses him to keep him from leaving the farm and when they actually decide to
     date". Where: Chapter 26, after "By her own rule the answer was his to give, and she didn't knock again.", in
     place of Claude's "His side of it he never said out loud." CT's, word for word (the last version where he
     restated a line): "Elijah didn't quite know why he didn't go for it right away. Maybe it was a combination of his
     prior dating history and his steadfast commitment to not rocking the boat any more than he needed to, but he felt
     like hooking up with Grace would be, at that point in time, a bad call. Even though she'd made it clearer than an
     alpine day that she was into him, he ultimately decided not to jeopardize his room and board by getting
     entangled. It was a decision he truly meant to stand by." / (the pay sentences already there, now opening "The
     pay was part of it too.", Claude's five words) / "But alas, fate has a way of wearing you down. And time had a
     different story to tell. Watching Grace work the land would do that to just about anyone."
     **Held, not logged:** "It took under 6 months for him to change his mind." CT made it conditional ("if there's
     nothing mechanically in the way during that time"). There is: the pond kiss is the second week of November 2025
     (Ch 25) and the amp night is October 2026, eleven months on, and that month is fixed by Grace's festival ("every
     October since she was nineteen"), Marta's "She kissed you at that pond a year ago", the June and July scenes of
     Chapter 26 that are written with the two of them not yet together (Ma's fall, the pay vote), Chapter 27 opening
     in October 2026, and the Appendix timeline. No time jump was made; Chapter 26's year stays. Asked CT whether the
     line should say "under a year".
     Row 204 narrowed ("His side of it he never said out loud." is gone). 128 words in, 7 out. Record: the foot of
     `manuscript/novel/drafts/chapter-26.md`. Logged only; not in the v8 Doc yet.

225. **Chapters 8 to 10: the panel goes further; Elijah says he is overwhelmed; fifty million views; Ruby's pitch.**
     CT (26 Nov, tenth chat), dictated: "do we at any point explain how overwhelmed Elijah is? ... I don't remember
     reading anything about him just saying like how overwhelmed he feels." (He doesn't: the nearest are "I feel a
     little out of my depth here" in Ch 8 and "It was too much." in Ch 13.) "We also never really give a number for
     the video. We say parabolic ... I think it would be reasonable to say like 50 million views on one video." "I
     think the scene with the panel falls flat, but doesn't go as far as it could or needs to." "you can clean up the
     language there based on our editing rules and the writing guide. I trust you to be able to carry this through the
     rest of the way." Seven ops rows; Book now and Change to, with his words in bold, in
     `manuscript/novel/drafts/edit-225-panel-and-ruby.md`.
     Ch 8, the moderator: "your video went parabolic. Fifty million views". Ch 8, the panel, after the woman defines
     AGI: a panelist (a "sneakers one" on Elijah's right, Claude's) asks what stops it destroying everything; the
     alignment problem; "You mean like my car?"; "there isn't really a mechanic for what this thing could do."; the
     experts' ten years; "So what's your prediction?"; he thinks of Devendra's thirty years and says "I said it in the
     video"; "By 2027."; "I mean, yeah. That's what the math says."; the killer robots and "Get to your bunker. Kiss
     your dog and your family goodbye. Elijah Madrone here says it's the end of the world before the end of the
     decade." "The room was kind about it" and "It was worse than if they'd laughed" are gone; "Nobody asked him about
     the math." (Claude's). Ch 8, the dock: Ruby's "Damn, that was brave, bro. That was brave. I admire the hustle." /
     "It's not really a hustle." / "Well, I know, because allegedly you're not selling anything."; and after "You
     hate this. It's okay.", Elijah: "I mean, honestly, I'm quite a bit overwhelmed. There's been a lot of changes
     happening in my life recently, and it's been a bit much." Ruby slaps his back, an arm around his shoulders:
     "Happens to the best of us." "Come on. I want to show you something." Ch 9, the car: "Here, you got a second? I
     want to talk to you about something." Ch 10, the fire escape, before the offer: "Fifty million views on one video
     ... Do you know how much money you should be making, according to your numbers?" / "I don't really think about
     that kind of stuff." / "I know you don't ... You're the artist." / "But if I were in your shoes, and I have been,
     I'd have another paid-off house." / "So listen. Here's the deal." and "Believe me, it's a good list."
     CT's lines are his, with dictation fillers removed ("like", "well", "he's like"; "doing" to "making"). **Invented
     by Claude:** who the panelist is. 617 words in, 25 out. Logged only; not in the v8 Doc yet.

224. **Pondwater: Curtis shows the table a laser weeder run by a brain organoid; Grace tells Elijah about her
     festival outside.** CT (26 Nov, tenth chat): "Do we have a scene in the book where they mention or discuss laser
     weeders? Or any other modern industrial agtech? I feel like the near-future stuff should be in there. Also...maybe
     brain organoids?" The book had neither. He dictated the scene from Priya's "You mean..." to Grace's "Hey so,
     changing the subject," and: "And then you can connect it to the next story elements with what she says after
     that." Context from CT, NOT for the page: "The scene resolves with a brief conversation between Elijah and Grace
     outside after everyone parts ways."
     Where: Pondwater, in place of the one sentence "At dinner one night Grace said she wasn't going to her festival
     this year, and that it was fine, and she left before the pie." (Claude's choice of place: October 2026, the dinner
     the chapter already had; what Grace says next is the festival, which Marta explains the next evening.)
     CT's, word for word: everything from "You mean…" to "Hey so, changing the subject,". Marks changed in his lines:
     "??" to "?", "bonafied" to "bona fide", "round him" to "around him", "beside Curtis" to "besides Curtis", commas
     and periods around the tags ("I'm out, Curtis,"; "I'm going for a walk," said Priya; "Aye aye, captain." Curtis
     made an exaggerated salute.), and the thought set in italics as he asked.
     Claude's: the lead-in (Curtis sets the laptop on the plywood ahead of the pie; "Laser weeder," he said. "Watch.";
     the steel box behind a tractor and the weeds going up in threads of smoke; Tyler's "We've all seen those. The big
     growers run them. They're like a million dollars."; Curtis's "That's last year's ... They call it a brain
     organoid."), and the end ("I'm not going to my festival this year." It was fine, she said. She was gone before he
     could ask what festival, and before anybody had cut the pie.).
     **Invented by Claude:** that a laser weeder with an organoid in it was shown the year before; how Curtis says it
     works (grown in a dish from skin cells, the size of a lentil, taught, fed sugar water); the price Tyler gives.
     Note for CT: the book says nearly the same thing of Denny in Chapter 17 ("oblivious to the mood of the people
     around him, as he usually was", his edit 103); "Ever-oblivious" is now said of Curtis too. Logged as he gave it.
     403 words in, 9 out. Record: `manuscript/novel/drafts/edit-224-organoids.md`. Logged only; not in the v8 Doc yet.

223. **The pass's held items, resolved.** CT (26 Nov): "I want you to resolve as many of these as you can without my
     help." From `drafts/pass-2026-11-26.md`, "Held for CT", and the plan's section 13; Claude's wording throughout.
     Ch 3, his italic note made plain ("It won't start with the machines. First it takes the people who see it coming,
     and pulls them out of the world everyone they love still believes in."). Ch 1, Devendra's "first month with one of
     these". Ch 5, Ma calls back at noon, from Joan's (**invented**: her phone dead in her purse). Ch 13, "my mother's
     kitchen". Ch 18, "looked Elijah right in the eyes" (his line, the pronoun only). Ch 26, Grace waits "for a long
     time", not until dark. Ch 37, "It should have felt like traveling light." cut (plan 13, item 4). Ch 37, "before the
     bank's did". Ch 38, "its version of a wink"; "the way she always had when she needed a yes". Ch 39, "The night of
     the toast, one glass had gone down on this stretch of wood, and three had gone up."; "Melody's number"; "Elijah
     zipped his jacket." Appendix: the Ochoas in the cast; the heat in June, the pond and the U-turn, the amp on the
     tailgate, and Denny gone in the timeline (plan 13, item 6). Left for CT: the gas cap (his scene ends on "Friday,"
     she said.), and "Marta had heard it as a murder" (the plan's change read worse). Rows 9, 178, 204, 218 and 220
     narrowed or moved to the new words. Logged only; not in the v6 Doc yet.

222. **Whole book: the last continuity pass.** CT (26 Nov): "continuity errors, confusing moments, repetition, bad
     sentence structure, anything that might cause problems for the reader," then "Go on the pass." Eight readers read
     the book after edit 221 in eight ranges; 79 findings, every quote machine-checked; Claude judged each on the page.
     50 fixed (51 ops rows), all Claude's wording, among them: the woman who whispered about golden handcuffs named
     (Ch 10, CT's paragraph, the pronoun only), Ruby hands the notebook back (Ch 9), the confession's unseen promise
     (Ch 22), Elijah, not Curtis, mows Praether's fence (Ch 26), the storm lights the co-op, not nineteen houses (Ch 28),
     Marta's shoulder "Worse since the summer" (Ch 29), a hundred visitors a year, not twenty, pay for the route
     (Ch 31), the price list before Elijah shows it (Ch 34), Lupe's INSTALLED BY line (Ch 36), the Appendix's shed.
     10 held for CT (four in the ending, four of his own lines, two others); 19 dropped. Each change, with Book now and
     Change to, and the held list: `manuscript/novel/drafts/pass-2026-11-26.md`. Rows 16, 63, 133, 167, 182, 198, 201,
     202, 210, 211 and 220 updated or narrowed to the new words. Logged only; not in the v6 Doc yet.

221. **Chapter 34: the women weigh the tall rover at Irene's table.** CT (26 Nov): a scene before the meeting where the
     women weigh the taller machine and the yield against pushback from the community and decide for it, with an older
     woman's advice on people who tell you what they think without being asked ("Not ABOUT men, but PEOPLE," read as a
     note for Claude, not a line). Written by Claude, every word (Book now and Change to in
     `manuscript/novel/drafts/chapter-34.md`, section 221). After "DECEMBER.", a new scene: Priya, Marta and Grace take
     Priya's sheet up to Irene's house the afternoon before the October meeting. Priya: twelve beds, not four; "It never
     touches the food" (the pledge covers the field to the box). Marta: the robot welder at her plant ("By spring it had
     given six of us the whole week."). Grace: what the route and Lupe have said, unasked. Irene, the older woman: "it's
     hardly ever about the thing ... They wanted to know if they still had a say on this road" and "Just don't tell
     yourself afterward it was free." Marta and Grace sign; Grace will talk to Lupe. The meeting's "Marta and Grace had
     signed it under her" and Marta's "She's not wrong about the factories" now have their setup. The treasurer stays
     Reuben. 612 words in, none out. Corrected in place, 26 Nov (ninth chat, Claude's own review): Irene's mirrored "They weren't there about the pivot ... They
     wanted to know" became "Every time, honey, what they wanted to know was whether they still had a say on this
     road."; "Just don't tell yourself afterward it was free." became "and you know going in that some of them won't
     stay."; Marta's "It did. By spring it had given six of us the whole week." became "It did, for a while. By spring
     they'd laid off six of us." Logged only; not in the v6 Doc yet.

220. **Chapter 18 opens on Lou: Praether's war, and the ace in the hole.** CT (26 Nov): "Then in the next chapter the
     reveal: Praether is a Gulf War vet, and maybe this is where Lou tells Elijah and Grace to keep the arms to
     themselves?" A short scene before "Elijah's next crisis found him in late April", then a scene break. CT's, word
     for word: "You need to have an ace in the hole, Elijah," Lou said with a knowing gaze, "never reveal all of your
     cards again. I would have thought you'd have learned that by now." / Elijah felt the heat of embarrassment wash
     over him, but it was quickly softened by Grace, who wrapped her arm around him. / "Don't worry, Lou, I won't let
     him do anything stupid!" She smiled and looked him right in the eyes from inches away. / "Right?" / "Right," Elijah
     said, barely containing his enthusiasm to be so close to Grace. / "I won't do anything stupid." Three marks
     changed in his lines: "glaze" to "gaze", a comma after "Don't worry", and "Right." to "Right," before "Elijah
     said". Claude's: the lines before it ("Lou got the two of them alone the week after that dinner. He was weeding
     the end of a bed, and he didn't get up." "Grace says you met Richard." "He yelled at us about the military."
     "Richard went over to the Gulf in ninety-one. He came home with something wrong in him that nobody would put a
     name to, and the government has been writing him letters about it ever since. Most of what he says is true. He
     says it loud, is all." "Grace looked at Elijah. Neither of them brought up the envelope." "Anybody else know
     what's in his barn?" "No."). It answers Elijah's "Why?" in Chapter 17 ("He didn't say. That's Lou. You'll meet
     him."). Logged only; not in the v6 Doc yet.

228. **Lou comes in heavier, on Elijah's first night (Ch 16, 17, 33).** CT (26 Nov, eleventh chat): "maybe an
     introduction to Lou can come in a little heavier. There could be a discussion amongst some of the characters about
     the artist reaction to AI ... And then Lou could interject, like enter the conversation, enter the room, turn a
     corner or whatever, and say, they will adapt, as the Lamplighters did. And then we introduce Lou, and we give him
     a physical description. He's imposing, he's big, he's a big guy. But there's a certain temperance to him that is
     noticeable. He moves gently ... Lou's steps are light as a feather. Elijah should be reminded of his uncle, who
     was a Hopi tribesman ... but that's another story for another time ... Lou could say, like, does everyone please
     welcome our new guest, Elijah. He'll be staying with us for a while. And then I see in my head, like, that next
     chapter is like, nobody asked him any questions for about 3 days." Added at the end of Chapter 16, so Chapter 17
     still opens on his three days. His words: the four lines about the artists, Lou's lamplighters line, the
     description, the uncle, the welcome. Claude's: the people unloading the trailer, Lou's buckets, Grace's "Lou. This
     is him.", the last three sentences. The book's "about sixty, sunburned right up to his hat line" moved here from
     the Friday dinner. Forced by it: "a man named Lou" and "You'll meet him." (Ch 17); the pump house steps, where the
     stranger's one word "Lou," from CT's edit 89 is gone because Elijah has met him; "It was Lou, from the pump house
     steps." (the dinner); and Chapter 33's "Lou wasn't a big man", now "Lou was a big man". Row 89 narrowed. 302 words
     in, 47 out. Held for CT, from the same message: Rosa feeding him in the first three days, Rosa and the ladle
     ("the heart of a helper", the tamales), and "take this to Grace" with the talk about staying for free (Rosa is not
     on the farm before Chapter 38; reasons in the record). Record: `manuscript/novel/drafts/edit-228-lou-comes-in.md`.
     Logged only; not in the v8 Doc yet.

229. **Chapter 27: Curtis and the Riemann hypothesis, at Friday dinner; RSI; Grace's promise.** CT (26 Nov, dictated in
     two messages; the second extends the first, and replaces its last line in place). First: "this is the one that
     will really make it click for anybody who's out of the loop. The Riemann hypothesis ... Curtis can bring it to
     everyone's attention because that's kind of his role ... they're all just chilling. It's a normal day. And this
     doesn't need to be a new section or a new chapter or anything. This can be worked into an appropriate spot ... it
     can go in the proper timeline in the book with real life ... the fact that it shocks Marta makes the others kind
     of snap in. Because Curtis is a wingnut. But there can be a moment where they really lock in because Marta's
     shaken." Second: "And then maybe Marta can explain, and it always will ... Elijah's going to think to himself, so
     it can do everything I did at Claypot and more. And maybe one of the more naive people, like younger, whoever's
     there that's the youngest ... And then Elijah speaks up. It means we're one step, well, more like one giant leap
     closer to RSI ... Elijah's like a little suspicious of their naivety from that point forward ... I feel like this
     is kind of a linchpin scene for what happens later with the ASI sort of like all of a sudden existing." Then the
     talk with Grace, which he chose over giving the Will Smith line to Curtis ("I think it would be better if it was
     that"), through "I promise" and "thank you, I believe you."
     Where: after "He'd never answered David ... he didn't know how to start.", before Thanksgiving 2026. The real
     announcement was Friday, 20 November 2026, so it is that week's Friday dinner. No scene break.
     His words: every line of dialogue except the ones named below; the chorus paragraph; "Curtis was a wingnut";
     "Marta was shaken"; the hand wave; Elijah's two thoughts; the room going silent; the twinkle; people grumbling and
     walking off; "That was how people had been reacting so far ..." to the end of that paragraph; "She got it, but she
     didn't totally get it."; taken aback, the furrowed brow; both bodies tensing; the gesture at the notebooks; the
     hands, the forehead, the hair. "I don't like doing my homework" is left out: he restated it as "I don't like doing
     math problems."
     Claude's choices: who says the lines he left open. Grace ("what does that mean"), Frank ("those of us that don't
     speak math"), Denny ("why are you freaking out", "What is that?"), Tyler (cryptography and bank accounts). The
     youngest at the table is Tyler, so the "who cares" lines, "RSI?", the video game and GTA 6 are his; Chapter 26
     already has him working something out and never saying a word, and Chapter 38 has his "Finally."
     Claude's wording: the opening paragraph; "Curtis hadn't sat back down."; "Curtis went right past him."; "That was
     Marta, from the far end of the table."; Tyler's "Perelman. Russian guy. Twenty ten. He literally said no to a
     million dollars."; "and she stopped there"; "and the table had learned to eat through his headlines"; "Sentences
     didn't get left unfinished when they were hers. The forks stopped."; "There was nobody at that table whose opinion
     she respected more."; "She thought for a second."; "Lou laughed so hard he had to put his cup down. Marta didn't
     laugh."; "He meant recursive self-improvement, a machine that could do the math to build a better machine." (the
     book spells the idea out once, in Chapter 3, and never uses the letters RSI); "Heads shook up and down the table."
     and "somebody said"; "But Tyler went right back to it."; "Grace stayed behind after the rest had gone. She had
     questions."; "these dishes" in Grace's last line (he left the next thing open).
     Facts looked up, 26 Nov (web search; the articles themselves could not be opened from this session): an Anthropic
     mathematician announced on 20 Nov 2026 a proof found with an unreleased model, checked by computer and certified
     the next day; mathematicians have not yet read it through and the prize institute still lists the problem as
     open; the problem dates from 1859; OpenAI announced a Navier-Stokes solution on 8 Sep 2026 (NPR, 22 Sep), used for
     CT's "the Neumann flow or whatever"; Grigori Perelman turned down the million in 2010 (Poincare conjecture); GTA 6
     came out on 19 Nov 2026, the day before. A proof does not break cryptography, which is Marta's "not exactly". The
     book names no real lab, so neither does the scene.
     Forced by it: "Thanksgiving came two weeks after that." becomes "Thanksgiving came the week after." (row 222
     narrowed; row 229 checks the new words). 1,049 words in, 6 out. Record:
     `manuscript/novel/drafts/edit-229-riemann.md`. Logged only; not in the v8 Doc yet.
     Context from CT, NOT for the page (26 Nov): "I know I said already a bunch of times that I don't want to add
     anything new, and I really don't, but this is the one that will really make it click for anybody who's out of the
     loop." On Tyler: "now he suspects that this other person knows too. More than they're letting on. Which will not
     pay off. We don't need to make that necessarily pay off, but we could just like loosely connect it with following
     events". On what comes after: "we may even not need to mention it again after this because it's like really clear
     where it's headed for anybody that gets it. But for people who don't get it, it might be a bit of a jump. But
     that's okay, because it'll feel like a jump in real life." Not used: Curtis saying the Will Smith line (he chose
     Grace and Elijah). Grace's promise is not picked up again anywhere in the book (checked 27 Nov). The source links
     and the rest of that chat's notes: `CHECKPOINT-2026-11-26-riemann-praether.md`, first section.

230. **Chapters 17 and 18: Praether's terms, "I speak wingnut", and Lou at the barn.** CT (26 Nov, dictated): "The
     warning given by Richard Praether when they're out there talking to him ... yeah, I heard from whoever that you
     wanted to store some robot arms out in my old barn. I don't care about that as long as they're unplugged and
     turned off and the military can't access them ... we don't have to say taken aback because we've already had that
     a few times ... The guy says some other stuff. You can help me with that part ... he gets the names wrong. But he
     doesn't care ... as far as I can remember, they're not dating at that point. So Grace stammers ... She wouldn't
     put it back down on the ground. She puts it in the mailbox ... then the next beat should just say, the arms
     arrived on time. Elijah canceled the storage unit. And had someone ... Won't be Grace ... It would make sense if
     it was Lou, actually. Because then Lou can warn Elijah to keep it a secret ... And then he has that exchange that
     we talked about earlier ... they're your people too now. And he looks him in the eyes real serious. He's like,
     don't forget that."
     What changed in the book. Chapter 17: Grace and Elijah now go out to Praether's before the arms come, on foot up
     his drive, and make the deal; the arms come on the Wednesday and Lou, not Grace and not Praether, puts them in
     the barn with Elijah. Replaced: the delivery scene of edit 205 from "The arms came up the day before the lien
     sale." to "Neither of them said anything until the grange." (533 words out, 1,018 in). Chapter 18's opening
     (edit 220) keeps Lou telling the two of them about the Gulf and Grace's lines; the ace in the hole moved to the
     barn.
     His words: Praether's lines from "you want to store some robot arms out in my old barn" to "If something else
     comes up, I'll let you know."; Elijah's and Grace's answers; "Grace went to argue."; the shake; the grimace and
     the smile; "He had the names wrong, and he didn't care."; "What the hell was that?" and "I speak wingnut"; "maybe
     I should", "maybe I shouldn't", "maybe we shouldn't" and the mailbox; "The arms arrived on time. Elijah canceled
     the storage unit"; all of Lou's lines and Elijah's at the barn. Lou's "You need to have an ace in the hole,
     Elijah," Lou said with a knowing gaze, "Never reveal all of your cards again. I would have thought you'd have
     learned that by now." and "Elijah felt the heat of embarrassment wash over him" are his from edit 220, joined to
     the new wording. His "whoever" became Lou ("Lou maybe was the one that connected him with Richard"). His "I like
     Ike, whoever it was" became "Like old Ike said."
     Kept from the book: his description of the yard; Praether's looks and the burn barrel; "I can't pay much" and
     the brush hog, one Saturday a month (Chapter 26 depends on it), as the "other stuff"; one finger up and "Mark my
     words."; the barn's air; the loader and the tie-down that lets go with a bang, with Praether now going down on
     his porch and Lou watching; "Some nights he drove out and looked at the barn from the road."
     Out: "What's in them?" "Arms."; "Beware the military! They never built one thing ... That's how you'll know."
     (the warning is now the military-industrial complex); the gas station movie talk in the truck (replaced by "I
     speak wingnut"); the grin going off Grace's face.
     Claude's wording: "Getting them north was the easy part."; "Lou said he'd have a word with Richard Praether
     first. Then Grace and Elijah drove out the county road in the Ranger to ask the man themselves."; "They left the
     Ranger by the mailbox."; "Grace and Elijah looked at each other, and then at him."; "Praether's face had set into
     a big grimace."; "The grimace went"; "down the drive"; the letter's corner and "gone soft with rain, like it had
     been there a while"; "The door was unlocked, like Praether had said it would be."; "Up at the house, Praether was
     down flat on his porch boards"; "Lou watched him do it and said nothing."; in Chapter 18, "Richard give you the
     speech?", "The military-industrial complex," and "Good. Keep it that way." Tyler at the hardware store still
     names Praether's barn first (Chapter 19 says he sent Elijah out there).
     Corrected in place the same day. CT: "I don't think actually they would bond over just a tinfoil hat comment.
     Richard would push back." His: "You messing with me, son?", the reptilians, the look, "I'm not trying to help no
     lizard people", the laugh, "I like this guy. All right, yeah, we're good. You can keep your arms here. It's going
     to be all right. I'll keep them for as long as you need me to. Unless something else comes up, I'll let you know."
     and "And then he doesn't" (on the page: "He never did."). Out: "The grimace went, and Praether threw him a smile.
     You sure will. I like this one." and "as long as I can". Claude's: "Praether wiped his eye with a knuckle."
     Then CT: "We could use the phrase rattle in his voice for old Richard", on his first line, "Like a can of paint
     being turned over." It is now on "Lou tells me you want to store some robot arms out in my old barn," Praether
     said, "a rattle in his voice like a can of paint being turned over."
     Rows 88, 205, 220 and 222 narrowed. Record: `manuscript/novel/drafts/edit-230-praether-and-lou.md`. Logged only;
     not in the v8 Doc yet.
     Context from CT, NOT for the page (26 Nov): "The arms, stay there for a while ... However we resolved it before."
     They do: offered and refused in Chapter 34, left in the barn in Chapter 37. Praether's "I'll check them myself"
     and the ordnance are not paid off, which is his call (the eleventh checkpoint, "Open with CT"). Since edit 233 the
     secrecy is said once, at the barn. The lien sale needs nothing: Lou covers what is owed before the visit, so the
     sale is off (checked 27 Nov).

231. **Chapter 17: Grace's talk about the bed and staying for free.** CT (26 Nov, eleventh chat), dictated with edit
     228 and held then; placed on his next word, "Send out readers, evaluate what you think is the best course of
     action". His, word for word, fillers out: "How are you liking your bed? Is it comfy enough?" / He raised an eyebrow.
     "Yeah, it's great. It gets a little cold in there at night, but you guys give me plenty of blankets, so I feel
     really good. Thank you. I'm really grateful for this." / "No problem." / "So when do I start paying, or sign, or
     whatever?" / "No, I meant it. You can stay here for free as long as you like. It's just good to have people like
     you around, you know?" / "What do you mean, people like me?" / "You know, people who get it. Every one of these
     families came to us in one way or another, but we're all contributing to the success of the farm." She started
     eating. "I trust you'll do the same." / He thought about it, and lingered a minute. "Is this too good to be true?" /
     "What? You want something?" / He raised his eyebrows and blinked a few times. "No, I'm good." / "Great. Close the
     door on your way out, would you?" After "she let the six lines be all of it.", before "Marta gave him the floor."
     Claude's: "One night, when he had finished, she sat down across from him with a plate of her own." (Rosa can't send him
     in his first days: she lives in town, wrist in a brace, and he meets her on the route weeks later.) "Stay here for
     free" is the room, as her message has it; the pay still goes to the table (Ch 16, 26). 186 words in. Record:
     `manuscript/novel/drafts/edit-231-232-grace-and-rosa.md`. Logged only; not in the v8 Doc yet.

232. **Chapter 27: Rosa makes Thanksgiving 2026; her grace and the ladle.** CT (26 Nov, eleventh chat), held with 231:
     "maybe Rosa can come back in later in the book as like part of the proletariat". First placed as the opening scene
     of Chapter 31; moved on 27 Nov on his word: "And the meal is Thanksgiving, maybe? and they pray", "Rosa's own
     grace, in Spanish, whatever Hispanic Catholics say as she holds a rosary", and "It's her first time making
     Thanksgiving dinner for the farm, but she's got lots of experience" with her line, word for word: "I had a big
     family, but life, it get away from us. The love is still there, deep down, even if the finances maybe get in the way
     sometimes," Rosa explained. "But this last year I volunteer at the church kitchen and we cook a lot of
     food, I cook all day, and now I cook all day here for you!" / "I know someday I cook for my family again. But
     maybe sometimes is ok to give love a little breathing room." / She set a casserole dish on its trivet, and the
     feast began. (His "placeholder"; CT: "The coaster thing".) ("Sorry better Spanglish": "life, it get away from us".) Then, his, from 26 Nov: "I don't really understand all
     this technology stuff," she said. "It goes over my head. In one ear, out the other." / She paused, turned around
     with the ladle ... "I do know good food. In this place, they make a lot of good food. Nourishes the whole
     community." She pointed at him and tapped him on the chest. Then she put her whole palm on his chest and rubbed it
     in circles. "You have the heart of a helper. I can tell." / "I just want everybody to be prepared," / "Prepared is
     sometimes not helpful. Sometimes you can over-prepare. If I over-prepare my tamales, they fall apart. They don't
     taste too good." / Elijah kind of got it. / "Please take this to Grace. It's her turn to eat." The grace is the
     standard Spanish Catholic blessing before meals, in italics: *Bendícenos, Señor, y bendice estos alimentos que por
     tu bondad vamos a recibir. Por Cristo nuestro Señor. Amén.* Claude's: "Rosa made the dinner that year, her first for
     the farm." (his fact), "since before it was light", the brace, Curtis's question, the clapping and the dish towel,
     the rosary in her apron pocket and her good hand, "Before anybody ate", "Elijah carried pots.", the app for the
     holiday route, "and filled a bowl", "She held out the bowl." Between "he said yes before he had thought about it."
     and "After the kitchen trailer fed forty,". Forced by it: Chapter 38's "And Rosa, at her first dinner, in a good
     blouse," is "And Rosa, in a good blouse,". Her lesson now comes before the county meeting (Ch 30); Chapter 31's
     "One page. He had learned that much." is where it lands. "for the last couple years" became "this last year" on his
     word, so Chapter 17's spring 2025, when she can't cook, stays clear. 361 words in, 3 out. Record: `drafts/edit-231-232-grace-and-rosa.md`. Logged only;
     not in the v8 Doc yet.

233. **The finishing pass (Ch 0 to the Appendix).** CT (26 Nov, eleventh chat): "Send out readers ... to finish the
     story arc, to finish the narratives, to finish the characters, to finish everything. After this, if possible, I
     don't really want to change or add anything." Seventeen readers, 69 gaps, 33 verified on the page, a plan judged
     from three and checked by a critic. 30 line fixes, all Claude's wording: Ch 0 "Elijah said it once to Wes" and
     "didn't know him"; Wes's *is this true* back in the Ch 6 and Ch 13 replays; Ch 17 Lou's cover a gift (Grace's line
     out, the secrecy now said once, by Lou at the barn), Priya's pencil back behind her ear; Ch 18 "Grace and Elijah" and
     "Good. Keep it that way." out; Ch 26 "That was in the first notebook" (he heard the Architect's answer in Ch 9) and the July
     coffee "at the kitchen trailer"; Ch 27 "in June" out of the pledge, Tyler's reading covers the boxes, and a scene break between the two
     Fridays; Ch 29
     "delivery time"; Ch 31 "A hundred strangers" twice and Denny's daughter; Ch 32 "a whole file", "six years" out,
     the second "Halve it" out, "till June" out; Ch 33 the Ohio machinist's household and Lou's back seat "before her
     shift"; Ch 34 Marta's welder at the shop after the plant, "What guy?", "found the price list"; Ch 36 Irene's step
     and "Two years before ... eight feet" out; Ch 39 "A while later"; Praether in the Appendix. Rows 197, 205 and 220
     narrowed. Items 1 to 3 of the fix list in `CHECKPOINT-2026-11-26-riemann-praether.md` are done here; that chat's
     edit 230 had already settled three places this pass found in Ch 17. First logged as 229 to 231, renumbered at the
     merge. Left for CT: Ruby's numbers (Ch 8), "Grace printed your cover page" (Ch 17), "signed right under her"
     (Epilogue). Record: `manuscript/novel/drafts/finishing-2026-11-27.md`. Logged only; not in the v8 Doc yet.

234. **Grace doesn't know about the arms until the table finds out (Ch 17, 18, 34, 35, 36).** CT (27 Nov, dictated in
     the Riemann chat): "Wait, if they argue about this at the table at that time, and Grace knew about the arms the
     whole time because she went with Elijah to the old guy's house, then why wouldn't she suggest the fix sooner? She
     can't know about the arms. It has to be a secret he's been keeping from her, or else the breakup doesn't work.
     She has to find out there in that moment and then react so strongly. You've been lying to me this whole time?
     You've kept the arms from me this whole time? How did I not know about this? So Elijah and Lou go together. And
     then Grace and Elijah fight, but Grace and Lou don't necessarily need to talk about the arms. She might confront
     him later at some point and be like, did you know? Lou's like, yeah, I helped him move the arms over there. Maybe
     that happens at the dinner. And now Grace is just pissed."
     Context from CT, NOT for the page: "But she wants a father figure so bad, she doesn't want to lose Lou. She
     doesn't want to lose Elijah either, but she's mad enough at Elijah that she chooses the farm, her home, and Lou
     over Elijah. Misplaced anger. This is classic."
     What was in the way: Grace has known about the arms since her first message (Ch 15: "Your arms can live there for
     free"), she asks about them on the fourth day and passes on Lou's cover (Ch 17), edit 230 took her to Praether's,
     and Chapter 18 opened with Lou swearing her and Elijah to secrecy. His decision of 26 Nov (the plan, 10.5: "a
     secret between Lou, Grace, Elijah, and, eventually, Marta") is replaced by this one.
     His words on the page (Ch 34): "You've been lying to me this whole time?" "You've kept the arms from me this whole
     time? How did I not know about this?" "Did you know?" "Yeah. I helped him move the arms over there." Lou's
     admission is at the dinner (his last word on where). Lou's own line from the plan follows it unchanged ("I told
     our friend Elijah to keep the arms a secret ...").
     What changed, chapter by chapter:
     - Ch 17, the fourth day. Elijah tells Grace the arms are gone, a lien sale, and leaves out that the sale is not
       until the end of the week. She says she is sorry and never asks again. Lou hears it from her, asks him when the
       sale was, gets "This Sunday", covers the unit and keeps it between the two of them. Her message in Chapter 15
       stands.
     - Ch 17, Praether's. Lou goes with Elijah in Grace's place: "Lou here tells me", "Elijah and Lou looked at each
       other", Elijah asks about the ordnance, "Look, kid" (was "Look, lady"), "Lou went to argue.", "Don't let him go."
       is said to Lou ("I don't intend to," Lou said.), "What the hell was that?" is Lou's, Elijah picks up the VA
       letter and puts it in the mailbox, and Lou says "Yeah, maybe we shouldn't". Lou tells him about the Gulf in the
       truck (the lines moved from Chapter 18).
     - Ch 17, the barn. After "Keep it close to your chest.": "Grace thinks they went at the sale." "Then let her think
       it," Lou said. "Grace most of all. She'd want to put them to work, and this place isn't ready for that." The
       three in "between the three of us" are now Lou, Elijah and Praether.
     - Ch 18. The opening scene with Lou, Grace and Elijah is cut, with its scene break. The chapter opens on "Elijah's
       next crisis found him in late April".
     - Ch 34. Grace's lines and Lou's answer, after Priya's "this entire time?". Then: "Grace opened her mouth, and
       shut it. She turned back around in her chair." "Grace had not looked at him once." is "again."
     - Ch 35. "What's Grace say about the arms?" / "She hasn't said." is "Grace talking to you yet?" / "No."
     - Ch 36. In the packing shed: "She had hardly spoken to him since the meeting." The fight at the fire is not
       touched.
     Claude's wording and invented facts (all his to change): everything in the fourth-day passage (the lie itself,
     "Grace said she was sorry. She never asked about them again.", Lou's two questions on the pump house steps,
     "Elijah took too long to answer.", "This Sunday", "Lou didn't say."); "to ask the man together"; "here" in "Lou
     here tells me"; "kid" for "lady"; "I don't intend to," Lou said.; "in the truck"; both lines about Grace at the
     barn, including Lou's reason for keeping it from her; "She had turned in her chair to face him."; "Grace," he
     said, and that was as far as he got.; "She turned on Lou."; "Grace opened her mouth, and shut it. She turned back
     around in her chair."; "Grace talking to you yet?" / "No."; "She had hardly spoken to him since the meeting."
     His lines that came out, because they only work if Grace knows: from edit 220, "Don't worry, Lou, I won't let him
     do anything stupid!" She smiled and looked Elijah right in the eyes from inches away. / "Right?" / "Right," Elijah
     said, barely containing his enthusiasm to be so close to Grace. / "I won't do anything stupid."; from edit 230,
     "I, uh," Grace said. "I ...", "Grace went to argue." and "Look, lady". They are kept in the record so he can
     place them elsewhere.
     Held for CT (one question): the fight at the fire (Ch 36) never mentions that he hid the arms from her. It
     reads as her wanting them used and him refusing. Should she throw the three years of hiding at him there, in
     his words?
     Also settled by this edit: "Grace telling Marta about the arms" (the plan, 10.5) cannot happen and is off the
     open list. Corrected in place the same day (Claude's slip, found in the scene sheet check): Elijah's answer to
     Lou was "Friday. This Friday.", but the book puts the sale on a Sunday (Ch 15: on a Wednesday "the lien sale was
     eleven days out"; he arrives the next Tuesday, and the fourth day is that Friday). It is "Sunday. This Sunday."
     Rows 205, 213, 214, 220, 223, 230 and 233 narrowed. 103,503 words in the chapters (60 more than
     after 233). Record: `manuscript/novel/drafts/edit-234-grace-doesnt-know.md`. Logged only; not in the v8 Doc yet.
235. **Chapter 15: the smell of the truck.** CT (26 Nov): "the Smell of a car you've been living in. The way you stop
     noticing it after a while but everyone else sure does, right away." Placed after "when five dollars got to be a
     lot he stopped.": "By then the cab had the smell of a car you've been living in: smoke, a wet jacket, and the
     delivery bag, which had held on to just about every order he'd ever carried. You stop noticing it after a while,
     but everyone else sure does, right away." "which had held on to just about" is CT's correction (27 Nov: "only a
     Sith deals in absolutes"; `WRITING-INSTRUCTIONS.md` 15c). Claude's: "By then the cab had" and the list. Invented:
     smoke, a wet jacket, the delivery bag. Corrected in place the same day (Claude's review, on CT's "Finalize
     changes"): the first wording, which he approved, dropped "the smell of" from his phrase, added "gets like that"
     and repeated "weed". The corrected one was logged before he saw it and shown to him after, in the same chat;
     he has not ruled on it. Record: `manuscript/novel/drafts/edit-235-236-smell.md`.
     Logged only; not in the v8 Doc yet.
236. **Chapter 9: the smell of the high-dollar party.** CT (26 Nov): "The faint back notes of cleaning supplies. The
     perfume, how it acts like a lightning rod for knuckleheads and more or less behaves like a slime mold, expanding
     out in every direction, but how it is utterly decimated by the ferocity of the air from the kitchen." In the
     dining room, a new paragraph after "people who owned things.": the cleaning supplies, the perfume, and "Two men
     had found reasons to stand behind the same woman's chair." In the back hall, after the caterers come out: "The
     door swung behind them, and the kitchen air came out into the hall, hot, with fish and butter in it. The perfume
     had come down the hall with Elijah and Ruby. It was utterly decimated by the ferocity of the air from the
     kitchen." His verbs put in past tense. Invented: the two men, the fish and butter. 148 words in, none out, for
     235 and 236 together; 103,647 words in the chapters. Record: `manuscript/novel/drafts/edit-235-236-smell.md`.
     Logged only; not in the v8 Doc yet.
237. **Chapter 26: Miles Renner on the big screen; Priya on billionaires; "do you personally know a billionaire?"**
     CT (27 Nov, two dictations in the smell chat; his words in full in `next-version-scenes-2026-11-26.md`, section
     4): "Curtis is watching the CEO of Porous AI give a talk about being fired and reinstated, and Priya's watching it
     with him, and Grace maybe asks, 'Do you believe this guy?' ..." and "Priya can talk about how much she hates
     billionaires ... Nobody earns $1 billion. They steal it. ... My morals make people want to commune with nature. I
     call that a win." A new scene in May 2026, after "Get your knee out of it, Ivy League." and before "On June 12 the
     big models went dark." All the dialogue is his except Curtis's "That's Miles Renner ... inside of a week" and
     Wren's "The rain brought them up along the ditch." The CEO's name, Miles Renner, is Claude's pick at his word.
     Claude's choices: May, not July (Wren's mushrooms need the rain Chapter 26 already has); Tyler says the rich
     earned it, Tyler and Lou go with Wren, Denny says "clear out a room"; "$1 billion" is "a billion dollars". Left
     out, his to put back: "He just started getting into the harder stuff and then never really came back" (she says
     it in "Pondwater", five months later) and Curtis's indignation at rewarded men. Invented: the gray sweater and
     the stage, "fired on a Friday and hired back by Tuesday", the plates, the mushrooms along the ditch, the wash
     station, the dinner bell with Marta's voice. It plants Chapter 34 ("I know a guy" / "What guy?"); her question is
     never answered. 482 words in, none out; 104,129 words in the chapters. The book now has 138 scenes, so the scene
     sheet (137 rows) is one behind. Record: `manuscript/novel/drafts/edit-237-renner.md`. Logged only; not in the v8
     Doc yet.
238. **Chapter 26 (its new opening): Lou and Grace at the fence with cider.** CT (27 Nov, dictated; in full in
     `next-version-scenes-2026-11-26.md`, section 5), after the conversation map showed that Lou and Grace barely
     talk before Chapter 34: "We need to establish their bond and their value. We need to have a scene where Lou talks
     Grace off the edge. They're drinking cider, spiked cider, while watching a sunset ..." All the dialogue is his,
     with his last version where he restated a line, except "She runs that shop for a reason." (his "She's the
     treasurer for a reason"; Reuben keeps the books; he said yes to the fix). His smell line: the fence "that smelled
     like petrichor and moss when it rained". Placed in December 2025, the evening before she leaves for the winter
     (his correction: "I do want her to go"). A scene without Elijah, like the radishes in Chapter 17. New fact, his:
     Lou asked Grace to write to Elijah ("there's a reason why I asked you to reach out to him"); Elijah never learns
     it; it is row D10 of the knowledge sheet. Invented: the evening before she leaves, Denny's cider, the east field,
     the sun behind the ridge, "like she'd come at him with a shovel". Logged only; not in the v8 Doc yet.
239. **Chapter 26: Grace leaves for the winter; the kiss on the cheek.** CT (26 Nov, the tenth chat, held as "Grace's
     winter away": "for real? Like, you're the one that's leaving?" / "I'm just going away for a little while, like I
     do every year. I'm gonna hang out with my girls. I'm gonna see my family, my sister"; and 27 Nov: "I didn't paint
     you for a party girl" / "Oh, there's a lot of things you don't know about me", she tousles his hair / "It's okay
     if you meet someone out there and you hit it off. I would never want to keep anyone from their destiny." / "Well,
     if I do, they'll have to be better than you."). The kiss is on the cheek (his last word: "which Elijah reads as
     maybe like a, okay, maybe she just does this type of stuff"), so Chapter 26's "Grace had knocked once, at the
     pond" stands. "my sister" is "my cousins" (she and Faith only trade "Merry Christmas", Ch 22; he said yes to the
     fix). Claude's: the packed truck, the tailgate, her hands on his face "the way she had at the pond", "A few
     months. I've done it since I was a kid." (from his "only gonna be gone for a few months ... since she was a
     kid"), the road, "She got in the truck." Settles the open item "Grace's winter away". 518 words in, none out, for
     238 and 239 together; 104,647 words in the chapters; 140 scenes. Record:
     `manuscript/novel/drafts/edit-238-239-lou-grace-goodbye.md`. Logged only; not in the v8 Doc yet.
240. **"Pondwater", Chapter 27, Chapter 36: the pond ends on the near kiss; the weeks after; the pillow talk.** CT (27
     Nov, dictated over several messages; in full in `next-version-scenes-2026-11-26.md`, section 6). (1) On the
     blanket, her father now comes first and she changes the subject herself ("We should start a band"); then, new:
     "Grace," he said. "We work together." / "Oh, did you date a coworker before?" / "Is that what you are to me? A
     coworker? Is that what we are? Coworkers?" / "I mean. If that's what you want, we can just be coworkers." / his
     heart pounding, his hand over hers / "Is that what you want? For us to only be coworkers?" / "They looked at each
     other's lips, and moved closer, and closer." The chapter ends there (his: "we don't tell the reader what
     happened"). Out of "Pondwater": the kiss, "A year. A whole year, Elijah.", the collar, the shirt in his kitchen.
     (2) A new scene in Chapter 27, before the Friday dinner of 20 November: "After the pond, it went on like that for
     weeks ... she was enjoying taking the scenic route ... one day in November, she woke up wearing his T-shirt.",
     then the pillow talk: "Why'd you wait so long? A year. A whole year, Elijah." / his rule / "Well, I think we're
     past that now." / "I mean, I don't hear you complaining." / her fingers on his chest / "How much energy do you
     have left?", and Marta's look, moved from "Pondwater". (3) Chapter 36: "and he had never reached for hers" and
     its sentence are out (his: "that's just not true and not good"). Claude's words: the bridge "We work together",
     "She moved a little closer", "scrunched up one shoulder", "After the pond,", "into the pillow", "November", the
     wording of her pose. Rows 204 and 233 narrowed. Corrected in place the same night (CT: "That's a jump. We need to explain the physical
     movement of people"): Marta's look is now its own short scene, "Later that afternoon, when Elijah was making his
     rounds, he came through the shop. Marta looked at him ...". Then extended with CT's own lines, as he wrote them:
     "which from Marta was as good as a blessing. Elijah blushed, but he didn't quite know why." / "Marta, I…" / her
     welding torch cuts him off / "Sorry, busy. Come back after you've had a shower." / "An alone shower. All by
     yourself." / he scuttles off "with his proverbial tail between his legs" / "His steps for the rest of the day
     could have been made by an astronaut on the moon, given how bouncy his spirit was." Row 204 narrowed again.
     104,974 words in the chapters; 142 scenes. Record:
     `manuscript/novel/drafts/edit-240-pond-and-pillow.md`. Logged only; not in the v8 Doc yet.
241. **Chapter 33: "She had never said it boldly to his face."** In place of "She had never said it before.", after
     Grace's "I love you. I'm not helping you scare people." at the tomato dinner. CT (27 Nov): "Yes she had never
     said it boldly to his face is good." It makes room for the whisper in the scene he dictated the same night
     (`next-version-scenes-2026-11-26.md`, section 7), wherever that scene is placed. "Boldly" is his word. Record:
     `manuscript/novel/drafts/edit-241-boldly.md`.
242. **Chapter 17 and "Pondwater": Grace smells better than anyone.** CT (27 Nov, the very end of the smell chat,
     seven messages; in full in `next-version-scenes-2026-11-26.md`, section 8). In Chapter 17, while Grace cleans out
     the truck: he catches a smell he doesn't recognize; "Through process of elimination, he figured, something that
     kind of weirded him out. It must be Grace. She smelled great, better than anyone he'd ever smelled before." / "But
     could I ask what kind of perfume you're wearing?" / "Perfume? Oh. You really are new to this, aren't you?" / "I
     don't wear perfume. Very few people out here do. You from the city? What's your deal?" / "Oh, you want to know my
     backstory? How much time you got?" / "I don't want to know anything you don't want to tell me. All I need to know
     is, am I going to find anything sharp in here?" / "Needles. Or knives." / pepper spray in the glove box, "Pepper
     spray is only good outside" / a big stick under the seat / "Pepper spray and a big stick. And you lived like this
     for how long?" Then the amp interrupts. In "Pondwater", after Marta's "Okay, spreadsheet.": "Marta, forgive me if
     this is weird." / "Marta braced for impact." / "She smells better than anyone I've ever known. And she doesn't even
     wear deodorant." / "Pheromones. You two have chemistry." His corrections on the way: the sock out of her hand; "an
     armful of clothes", not "a bag of junk" ("who says it's junk?"); both are lessons in `WRITING-INSTRUCTIONS.md` 15c.
     330 words in; 105,307 in the chapters. Record: `manuscript/novel/drafts/edit-242-grace-smells.md`. Logged only;
     not in the v8 Doc yet.
     104,977 words in the chapters. Logged only; not in the v8 Doc yet.
243. **Chapter 26: Grace is back by spring, and Curtis ran the route all winter.** New paragraph before "The beds went
     in on the worst ground the forty acres had.": "Grace was back by the time the beds went in. Curtis had run the
     route all winter, and said so more than once." Found in the thirteenth chat's read of Ch 25 to 27 in place: no
     line said she came back after the December goodbye (edit 239), and nothing said who ran the route while she was
     away. Claude's wording, shown to CT and logged on his "Yes" (27 Nov). Invented: Curtis running the route, and
     "said so more than once". 23 words in; 105,330 in the chapters. Record: `manuscript/novel/drafts/edit-243-grace-back.md`.
     Logged only; not in the v8 Doc yet.
244. **The Dedication.** CT (27 Nov, the fourteenth chat), word for word: "To the people who called me crazy. Thank you
     for the motivation. / And to you, dear reader. / Recognize your power." In place of "For the people I love who
     looked me in the eye like I'd finally lost it." and "Recognize Your Power"; three centered lines, his capitals and
     periods. The book's last line ("Recognize Your Power", after Thank You) is unchanged. Rows 184 and 185 narrowed
     to match. All his words; nothing invented. Logged only; not in the v8 Doc yet.
245. **Chapter 0: "it would appear like magic."** CT (27 Nov, the fourteenth chat): "I want the beer line to say 'and
     it would appear like magic.' (New paragraph)". "Elijah would sit down and it would already be there." becomes
     "Elijah would sit down and it would appear like magic.", and "At the far end, on the last stool, David's father
     sat ..." starts its own paragraph (his choice, asked: keep "At the far end"). His words; nothing invented.
     Logged only; not in the v8 Doc yet.
246. **Chapter 0: the run-on in the demos.** CT (27 Nov, the fourteenth chat): "Run on sentence. Change to 'Styles with
     names attached...'" "...including styles he recognized, styles with names attached, people attached, rent payments
     attached." becomes "...including styles he recognized. Styles with names attached, people attached, rent payments
     attached." His words; nothing invented. Logged only; not in the v8 Doc yet.
247. **Chapter 0: the engine and the nitro.** CT (27 Nov, the fourteenth chat): "Change 'Google drew the engine' to
     'Google had made the engine of AI. With that paper release they'd thrown nitro all over the industry.'" Word for
     word. His words; nothing invented. Logged only; not in the v8 Doc yet.
248. **Chapter 0: three line fixes.** CT (27 Nov, the fourteenth chat): "'That had eaten whole weekends' remove of his
     self-teaching"; "to 'conquer' first. Change cross to conquer."; "Change the realtor line to 'realtors were paying close
     attention'". So: "the kind of problems that had eaten whole weekends and watched it dissolve them"; "So he picked
     that one, of all canyons, to conquer first."; "To his surprise, some realtors were paying close attention." His
     words; "that one" kept from the book (his message read "picked that"). Logged only; not in the v8 Doc yet.
249. **Chapter 0: David leans in.** CT (27 Nov, the fourteenth chat), word for word: "\"Your money's no good here,\"
     David said, pushing the cash back. Then he leaned in and said with a concerned tone, \"Mad, you look like you just
     buried somebody.\"" In place of "\"Your money's no good here,\" David said. \"You look like you buried somebody.\""
     The line before it, "David slid it back across the wood.", stands (flagged to CT: the cash now goes back twice).
     Logged only; not in the v8 Doc yet.
250. **Chapter 0: "Mad" out.** CT: "Remove Mad from 'They'd have found a reason, they always do'". Now "\"They'd
     have found a reason,\" he said. \"They always do.\"" Logged only.
251. **Chapter 0: "the hour" out.** CT: "The hour? What hour? Confusing, remove hour". Now "the laptop open, 1:40 in the
     morning, and the cursor blinking on a blank document." Logged only.
252. **Chapter 0: not "Actually Indians"; it was genuinely thinking.** CT's dictation (27 Nov, "Or something like that"),
     drafted, shown and logged on his "Yes log all changes so far", after "Nobody was cheating.": "AI really meant
     Artificial Intelligence, not \"Actually Indians\" typing behind the scenes or any of the other bad jokes he'd seen
     online. People thought it was just fancy autocomplete, but they hadn't read the research papers." / "It was
     genuinely thinking." / "Not very well at first, but Elijah had not only watched its capacity to think get better,
     he had helped it, a lot faster than he thought possible." / then "That made it worse ..." as its own paragraph.
     Claude's wording: "had not only watched its capacity to think get better, he had helped it" (his: "had not only
     watched but contributed to helping its capacity to think get better"). Flagged and not cut: "he had helped it"
     tells Chapter 2's turn early. Logged only.
253. **Chapter 0: the cash goes back once.** "David slid it back across the wood." cut, since edit 249 has David
     "pushing the cash back". Claude's fix, CT's yes ("log all changes so far"). Logged only.
254. **Chapter 0: "engine" once.** "quietly replaced the engine of machine intelligence" becomes "quietly replaced the
     heart of machine intelligence", since edit 247 has "Google had made the engine of AI." Claude's fix, CT's yes.
     Logged only.
255. **Chapter 0: three scene breaks out.** CT: "I feel like there's too many of these stars in the first chapter."
     Out: the breaks after "gone back to nodding.", "PorusAI had no such patience." and "some realtors were paying close
     attention." Kept: before "One week later" and before "He didn't remember the drive home." Claude's list, CT's yes.
     The book now has 139 scenes; the scene sheet, the calendar's scene list and the desires scene data are merged to
     match. Also, not an edit: with `--no-pictures`, make_v6.py no longer writes a paragraph for a picture that is left
     out, so the 19 places where a picture was stop printing as scene breaks in the PDF. Logged only.
256. **Chapter 1: "A bar, a Tuesday, three jobs, gone." out.** CT: "Remove that line. It's unnecessary". Elijah's
     line to Devendra now reads "I watched three people get replaced last week. Real people. And the guys who did it
     didn't even think it was a big deal." Logged only.
257. **Chapter 1: "a rounding error."** CT: "Devendra should say 'three jobs is a rounding error Elijah' instead of the
     three jobs in a bar is an anecdote line. You build models for a living, relax. He still looked stressed. How long
     until this whole office was a rounding error?" Now: "\"Three jobs is a rounding error, Elijah,\" Devendra said.
     \"You build models for a living. Relax.\"" and "Elijah didn't relax. He still looked stressed. How long until this
     whole office was a rounding error?" His words ("Devendrá" is Devendra); "Elijah didn't relax." kept from the book.
     Logged only.
258. **Chapter 1: Devendra scoffed.** CT: "Five years Devendra scoffed." "\"Five years,\" Devendra said." becomes
     "\"Five years,\" Devendra scoffed." Logged only.
259. **Chapter 1: David's clock line.** CT, word for word: "People ate for a few hundred thousand years before anybody
     ever punched a clock." In place of "People ate for about three hundred thousand years before anybody punched a
     clock." Logged only.
260. **Chapter 1: the prediction and the guess.** CT, word for word ("Devendrá" spelled Devendra): "Devendra wanted a
     prediction, and Elijah had given him a guess. He could do better than that. After everything that had just
     happened, he wanted to crack one of these things open for himself." In place of "Devendra wanted a prediction.
     He'd give him a better one. And he'd do it by cracking one of these things open himself." "Later that night Elijah
     decided to settle it with his own hands." stays in front of it. Logged only.
261. **Chapters 0, 1, 8 and 39: the times.** CT: "Change the cursor blinking to a more reasonable time, like 12:30 in the
     morning. Then the other one hits harder if it's 2:20." Ch 0: "the laptop open, 1:40 in the morning" becomes "12:30 in
     the morning". Ch 1: "At 1:20 a.m. the machine threw" becomes "At 2:20 a.m.". Claude's, for continuity: the same night's
     "at 1:40 a.m." (Ch 0, the paperback) and the look back in Ch 8 ("a document he'd started at 1:40 in the morning")
     become 12:30, and Ch 39's look back ("the tower in his apartment at 1:20 in the morning") becomes 2:20. Logged only.
262. **Chapter 2: the opening line.** CT, word for word: "They announced the future like it was a regular morning, with
     pastries and free juice." In place of "They announced the future on a Thursday morning, with pastries." Logged only.
263. **Chapter 2: the baby robot and the car factory.** CT, word for word: "The realtors had watched a demonstration of
     a tiny baby robot. This was more like a car factory." The old line's ", and he had helped build it" is kept on the
     end (Claude). In place of "The realtors had watched a demonstration. This was the factory, and he had helped build
     it." Logged only.
264. **Chapter 1: why the tower stayed off, and the click.** CT: "Why did he leave the tower off for a week? It's not
     clear. I say it's because he was processing things while maintaining his day job and trying not to go off the deep
     end. Then one day while pacing around his apartment talking himself through yet another read of Attention is All
     You Need, it clicked. This scales up forever, he thought. Is there really no limit? That can't be right. Then he
     starts writing." Shown, and CT said yes. Now: "He left the tower off for a week while he processed things, kept up
     with his day job and tried not to go off the deep end. / Then one day he was pacing around his apartment, talking
     himself through yet another read of "Attention Is All You Need," and it clicked. / This scales up forever, he
     thought. Is there really no limit? That can't be right. / He opened the notebook where he'd scrawled MADRONE IS NOT
     A DRONE, turned to a clean page and started writing." The thought is his word for word; "he was" and the last
     paragraph's wording are Claude's (the last from the old line). "Off the deep end" plants David's line (Ch 7) and the
     letter's (Ch 15). Logged only.
265. **Chapter 2: Wes's link.** CT: "Change a minute later to a bit later when Wes sends the hit piece link." "A minute
     later Wes sent a link." becomes "A bit later Wes sent a link." Logged only.
266. **Chapter 2: the fence line out.** CT: "Remove 'all you have to build is the fence'". Elijah's line to Devendra now
     ends "It just stopped being theirs." Logged only.
267. **Chapters 2 to 34: twelve scene breaks out** (thirteen at first; the Ch 7 one is back, see the end of this entry). CT, 27 Nov: "I feel still like there's too many [breaks] especially
     early on." Claude listed the 15 of 93 where nothing jumps (same place, minutes later, or the next line picks up the
     same moment); CT: "Go" on the 13 outside the ending. Out: Ch 2 (after Wes's "is this true"), Ch 6 ("Sometime after
     two"), Ch 7 (the truck outside the bar), Ch 8 (the STAFF door), Ch 9 ("They didn't stay for dinner."), Ch 10 ("Elijah
     walked out to his truck"), Ch 11 (the cannery dock), Ch 16 ("He swept until the sun was low."), Ch 17 ("The real
     fight" and "In the kitchen trailer"), Ch 22 ("Marta did not raise her voice."), Ch 33 ("They walked out to the beds
     afterward"), Ch 34 ("Afterward the kitchen trailer"). Kept for CT's call: Ch 37 (the gravel) and Ch 39 (the
     television). 126 scenes then; the scene sheet and story sheets merged to match. Logged only.
     Then CT, reading the Ch 7 break (David picks up the knife; Elijah in the truck): "This is a scene break that I feel
     helps with the pacing ... it's emotionally severing the reader from what's happening. It's allowing them to process a
     little bit ... forcing you to like sit with the emotional resonance and the intensity of what just went down." Put
     back: twelve out, 127 scenes. The lesson is in WRITING-INSTRUCTIONS.md, section 11.
268. **Chapter 3: caffeine.** CT: "Change coffee to caffeine". "Grad students, coffee, conference deadlines." becomes
     "Grad students, caffeine, conference deadlines." Logged only.
269. **Chapter 4: the witching hour.** CT: "Change to sitting there at the witching hour when the bars
     normally closed". "Sitting there at 1 a.m. with the sun's wattage" becomes "Sitting there at the witching hour when the
     bars normally closed, with the sun's wattage" (the comma is Claude's). Logged only.
270. **Chapter 4: truth.** CT: "Change to and stacking guesses doesn't get you truth." and, asked, "The mural of
     knowledge stays". Now: "and stacking guesses doesn't get you truth. It gets you a mural of knowledge." Logged only.
271. **Chapter 5: before he could ruin it.** CT: "Change to 'so before he could ruin it he bought...'". "So before the next
     weekend he bought the Bear Flag," becomes "So before he could ruin it he bought the Bear Flag,". Logged only.
272. **Chapter 5: all the guys and gals.** CT: "Every guy and gal", then "Change every guy and gal to all the guys and
     gals". "and every guy at every open mic" becomes "and all the guys and gals at every open mic". Logged only.
273. **Chapter 6: "on a Tuesday" out.** CT: "Remove superfluous days like this 'on a Tuesday' doesn't add much to the
     story here does it?" "Elijah got laid off on a Tuesday, eleven months after the toast." becomes "Elijah got laid off
     eleven months after the toast." "The Friday before" stays (it times Nina's warning). Logged only.
274. **Chapter 6: the big news.** CT: "So I got laid off today. That's not the big news. Add big". "That's not the news."
     becomes "That's not the big news." Logged only.
275. **Chapter 6: two minutes and eleven seconds.** CT: "I wanna change it to 2 minutes eleven seconds ... a 4 minute video is
     LOOOONG". Checked first: nothing later depends on 4:11, and what Elijah says on camera is 318 words, a little over two
     minutes. Changed in the three places it appears: the chapter title (Contents and heading), "He reached forward and
     stopped it. Two minutes and eleven seconds.", and his message, "It's two minutes. Please just watch it." Denny's
     "four minutes" of shouse footage (Ch 27) is left as it is. Logged only.
276. **Chapter 7: the most affirming thing.** CT, word for word: "It was the most affirming thing anyone had said to him
     since this started.", then "It's better if it's since this began, actually." Now: "...since this began." In place of "It was the nicest thing anybody had said to him all year." Logged only.
277. **Chapter 7: Ma's compliment.** CT, word for word: "She says, I didn't follow it, baby, but the numbers are big! You
     keep this up, you'll finally be famous! / As always, she meant well, but Elijah heard what she wasn't saying. We all
     have dynamics with our family, and Elijah's mother had a long history of hiding criticisms within compliments." Her
     line grows from "I didn't follow it, baby." and keeps the dishes and "You look thin. And is that floor clean?"; his
     paragraph goes after it, before "He told her the floor was clean." (placement Claude's). Logged only.
278. **Chapter 7: the laundry.** CT: "He told her the floor was clean now, comma, side-eyeing a growing pile of dirty
     laundry." Now: "He told her the floor was clean now, side-eyeing a growing pile of dirty laundry." Logged only.
279. **Chapter 8: Ruby's advice.** CT: "Instead of, and tomorrow it'll be 8,000, it should say, and on your next video,
     maybe it's 8,000. You don't have time to do the important work and engage with everyone. It's okay to let some things
     go." Now: "Because there's four thousand of them and one of you. And on your next video, maybe it's eight thousand. Do you
     know how this game goes? You don't have time to do the important work and engage with everyone. It's okay to let some
     things go." Claude's calls: "Who knows what it'll be next week?" came out (the next video says it), and "Do you know
     how this game goes?" moved ahead of his two new sentences, which answer it. Logged only.
280. **Chapter 10: Ruby's fifty million.** CT, word for word: "50 million views on one video, and it's still going.
     It'll taper off eventually, but man, you really struck a nerve." In place of "Fifty million views on one video," Ruby
     said. "That's a lot of views, man, especially for a subject like that." Now: "Fifty million views on one video, and it's
     still going," Ruby said. "It'll taper off eventually, but man, you really struck a nerve. And your follow-ups ..."
     Logged only.
281. **Chapters 8 to 10: Ruby's jacket.** CT: "I want Ruby to be wearing a jacket that looks like it came straight out of
     Almost Famous. And I want that line in there. You know, fur on the cuffs and on the collar, bright red mottled pattern. I
     want him to look like a proper movie star. Handsome as hell." Claude's draft, shown, built on his words: "He had on a
     jacket that looked like it came straight out of *Almost Famous*, bright red and mottled, with fur on the cuffs and the
     collar. White sneakers with nothing on them. He looked like a proper movie star, handsome as hell, and he was eating the
     same little sandwiches out of a napkin. His fingernails were bitten ..." In place of "He looked like he'd come to fix the
     wifi. Black hoodie, hood up, white sneakers ...". The hoodie's three other lines follow it: "Ruby put his hands in his
     jacket pockets." (Ch 8), "Ruby kept his on." (Ch 9, the dinner), "with his hands in his jacket pockets" (Ch 10, the
     elevator). CT's next line built on the jacket, taken as his yes. Logged only.
282. **Chapter 10: the fur going up and down.** CT: "Suit yourself, man, Ruby shrugged. The fur of his magnificent jacket.
     Going up and down like an endangered fox. In an arid desert." Dictation's breaks joined (Claude): "'Suit yourself,
     man,' Ruby shrugged, the fur of his magnificent jacket going up and down like an endangered fox in an arid desert. 'Hey,
     if you're ever in the city, give me a call. I'd love to do this again.'" Ruby also shrugs eleven paragraphs earlier, on
     the fire escape ("He shrugged with one shoulder."); flagged to CT. Logged only.
283. **Chapter 10: why Elijah can tell.** CT: "Elijah could tell he meant it. If he didn't, then why would he put his number
     in Elijah's phone himself? He had people that could contact him". Now: "...and handed it back. Elijah could tell he
     meant it. If he didn't, then why would he put his number in Elijah's phone himself? A man like Ruby had people to do
     that for him." (the last sentence is the book's, which says his third). Logged only.
284. **Chapter 7: comments, not messages.** CT: "he's answering these people in the comments, but it's a little confusing
     earlier. It feels like they were DMing him, like his teacher. So is there a way to make that clear?" Claude's three
     changes, shown; CT: "Go on the Chapter 7 comment fixes". "The first comment from a stranger, under the video, came from
     a woman in Tulsa." "Then a name came up in the comments that he hadn't seen since high school." "Then the other kind of
     message started showing up in his inbox." Logged only.
285. **Chapter 17: Lou's vibe check, the sausage makers.** CT, 27 Nov: "I want to close the loop on Elijah's trauma with ...
     being dismissed and kind of mistreated by people that he trusted ... With a conversation with Lou early on in his time
     at the co-op ... Lou needs to ... give him a little bit of a hard vibe check ... they're not stupid. They gotta protect
     themselves", with the whole exchange in his words ("It was a lot." "Yeah, I can imagine it was." "Nobody wants to know
     how the sausage is made" ... "Sausage makers." ... "You're in good company here, my new friend. Just take it slow. No
     need to go throwing guts everywhere."), the elbow on "the same fence where he talks to Grace", and Lou recognizing the
     look as a veteran, implied, not said. Claude's draft, shown; CT changed the last line to "Far better to let the good
     parts cook slow." Placed on the third evening, before "On the fourth day Grace asked about the arms.": the chapter's
     "For three days, no one really asked him anything" and "Are we really sure this is a good idea?" set it up, and Lou's
     offer on the pump house steps the next evening rests on it. Claude's: why he is at the fence, Lou's eyes going somewhere (the implication; Praether hitting the porch boards a
     few days later, "Lou watched him do it and said nothing", is the other half), the elbow, the flat mouth, "a big laugh
     that went off like a shot". Flagged to CT: the book never says Lou served. (The shown draft also had "Lou Parker ran the
     growing side.", on Claude's wrong belief that this was Lou's first scene; Ch 16 already introduces him, so it came out
     before CT read it.) Logged only.
286. **Chapter 32: Priya's ankle, and Lou says "Combat".** CT's scene of 26 Nov (his words in
     `next-version-scenes-2026-11-26.md`, section 3), drafted by Claude and called "fine" then, never logged. CT, 27 Nov, on
     being told so: "Yes, log the ankle scene". Placed as proposed, after the stove scene (late March) and before "On the
     first of April the trust's check to Irene came up short.", as its own scene. Changed from the shown draft, Claude's,
     for the page: the opening is "In April, when he dug the pit, Priya came down to read it." (not "On the first of
     April", which the next scene opens with), and "the gantry rail" is "the side board of the bed" twice (the book has no
     gantry; the rover steers by the side boards, Ch 26). 128 scenes now. Invented in the draft and still standing: April,
     the hospital in town, the big kit under Marta's bench. Logged only.
287. **Chapter 6: the good coffee machine.** CT: "Add a line about the good coffee maker at the satellite office. I want to
     smell. It smelled like a slice of heaven. If there's any other lines where something smells like a slice of heaven ...
     search the book ... He's really going to miss the smell of that coffee maker." Searched: "heaven" is only in the
     Architect's line (Ch 8) and the Lord's Prayer (Ch 39); nothing else smells like it. Placed on the layoff day, his last
     stop at the fourth floor: "The sticky note was still on the side of it, curled now, the ink going brown. The coffee
     smelled like a slice of heaven. He was really going to miss the smell of that coffee maker doing its thing." (CT
     added "doing its thing": "It would be better if ..."). "The coffee" for "It" is Claude's, so it can't read as the
     sticky note. Logged only.
288. **Chapter 10: Ruby shrugged again.** Ruby shrugs twice in Chapter 10, on the fire escape ("He shrugged with one
     shoulder.") and at the elevator. CT: "Neither of them go. He's a shrugger. But maybe we can say he shrugged again."
     Now "\"Suit yourself, man,\" Ruby shrugged again, the fur of his magnificent jacket ...". CT's words. Logged only.
289. **Chapter 0: the name block moved.** Claude's proposal, shown in full, CT: "Yes, log it". No words added or cut.
     The bar scene goes straight from "He had never actually read what was inside it." to "You should know how he got
     there ..."; the name, "Mad" since eight, the grandmother and "That's your tree" open the backstory, before "Elijah
     had grown up on a working farm"; "The other meaning of his name ..." with MADRONE IS NOT A DRONE and "He'd underlined
     it twice and gone back to nodding." go to Claypot, after "Weather that never really cleared up." Why: Claypot was
     named a page before the book introduces it, the theme ("burn to the ground and come back from the root") was stated
     in the sixth paragraph, and the backstory broke into the bar scene. Still before their payoffs: "Mad" (David, that
     night), the tree ("the man named for a tree"), the notebook (Ch 1). Check row 255 loosened (its "nodding" now meets
     the satellite office). Logged only.
290. **Chapter 0: the corporate bobbleheading.** CT: "Add this line somewhere early / \"Elijah did not like the
     corporate bobbleheading, but he did enjoy the money.\"" Placed by Claude after "He'd underlined it twice and gone
     back to nodding." (the Claypot meeting, where the nodding is), in the same paragraph. Searched: "bobble" is nowhere
     else; "corporate" once (Ch 16, Lou). CT's words. Check rows 255 and 289 loosened (CT's line now follows "nodding.").
     Logged only.
291. **Chapter 0: a champagne appetite on a beer budget.** CT, "Right after": "His dad always said he had a champagne
     appetite on a beer budget. Now he could afford the occasional caviar, and he often caught himself wishing he could
     rub that in his dad's face." In the same paragraph, after edit 290's line. Searched: champagne, caviar, "beer
     budget" and "rub that in" are nowhere else. Fits the timeline: his father died when Elijah was about twenty-six
     (Ch 13), years before Claypot. CT's words. Check rows 255 and 290 loosened. Corrected in place the same day, on
     CT's "Yes please fix it": "His dad" and "his dad's face" became "His father" and "his father's face", to match
     the narration's "his father" a few paragraphs up. Logged only.
292. **Chapter 27: once they started they never stopped talking.** CT, 27 Nov (sixteenth chat), asking whether the book
     shows that Grace and Elijah get along and have a lot in common: "even a couple additional paragraphs would do it /
     Like \"once they started they just never stopped talking.\" / \"Topics crossed intellectual property lines, ranging
     from ancient texts to which aisle was their favorite in the grocery store. There was something about...\"" Claude's
     answer from a read of their scenes: the care, the shared wound and the fun are on the page; what is missing is the
     two of them just talking once they are together, and the place for it is the weeks after the pond. CT: "Yes place
     the edits in the proper locations". Placed by Claude as a paragraph of its own in Chapter 27, after "For the first
     time in her romantic life, she was enjoying taking the scenic route." and before "They danced on a hillside". CT's
     words, his two finished sentences, with "once" capitalized. Corrected in place the same day, on CT's "Finish the
     sentence": his "There was something about..." became "There was something about Grace that made him want to know
     what she thought of just about everything." "There was something about" is CT's; the rest is **Claude's wording**
     (no invented fact; "just about" is his softener). It echoes "There was something about the way she asked" in
     Chapter 15, where he reads her first email. CT on seeing it: "Keep it." Searched: "stopped talking", "grocery", "ancient
     texts" and "intellectual property" are nowhere else; "aisle" only as the fastener aisle at Kowalski's (Ch 25).
     Scene 87 goes from 176 to 221 words. Logged only.

293. **Chapter 27: the coats soaked up Rosa's cooking.** CT's words from the smell chat (27 Nov), where he corrected
     Claude's draft of the Thanksgiving smell: "Their coats had soaked up **Rosa's cooking** all afternoon, sage and turkey
     fat, and the little room filled with **the heavenly scent** of it the minute the door shut." It waited, not logged.
     In the sixteenth chat's senses pass Claude's lean was to log "Rosa's cooking" alone: Rosa made that dinner ("Rosa made
     the dinner that year, her first for the farm"), and since then CT's edit 287 gave Chapter 6 the coffee that "smelled
     like a slice of heaven", after he asked for a search so nothing else smelled like it. CT: "Go with your leans on all
     seven." So "the kitchen" became "Rosa's cooking"; "the heavenly scent" is not in the book. CT's words. Searched:
     "Rosa's cooking" is nowhere else. Check row 206 narrowed to "Their coats had soaked up". Scene word count unchanged.
     Logged only.

294. **Chapter 13: the barn still gives off the smell of hay.** From the senses pass (sixteenth chat, 27 Nov): a reader
     flagged the barn, where "There were pallets where the hay had been." and nothing is smelled, in a key scene and a
     place he grew up in. Claude's lean was one line; CT: "Go with your leans on all seven", then, shown the line, "Yes log
     both". After "There were pallets where the hay had been.": "The boards still gave off the smell of it." **Claude's
     wording**; nothing invented but the smell itself. Searched: "gave off" is nowhere else; "coming off" was avoided (the
     madrone bark, Ch 14). Scene 31 grows by 9 words. Logged only.
295. **Chapter 36: the old fence's smoke at the bonfire.** From the senses pass: the pile has "prunings and pallet wood and
     the old fence", and CT confirmed it is the same old wooden fence along the east field as Chapters 17 and 26 (CT:
     "Yes it's the same fence."), the one "that smelled like petrichor and moss when it rained"; the page says the rain
     came that week. Shown first; CT: "Yes log both". After "grinned like a kid.": "The old fence was still wet from the
     week's rain, and when it caught, its smoke came out low over the field and smelled like moss." **Claude's wording.**
     Searched: "smoke ... lay down flat" (Praether, Ch 17) and "rolled out" (the rover, Ch 26) were avoided. Check row
     233 now reads "grinned like a kid. The old fence was still wet". Scene 120 grows by 26 words. Logged only.

296. **Chapters 21 and 24: the shouse lands in a scene.** CT, 27 Nov (seventeenth chat): "the shop house, the SHOUSE,
     may be a weak point in the book. Do we have a scene where Elijah is introduced to it and he marvels at it?" The book
     had none: the word came in a one-line flashback in Chapter 24 ("he'd asked, the first time he saw it on the
     whiteboard"), and Elijah watches the shouse get built, so he cannot walk into a finished one. CT asked for each
     decision to be walked through from the sheets, then: "Yes, please" to drafting on six calls, and after seeing the
     draft: "close out this session with all of the fixes implemented, logged". New scene in Chapter 21, between "He read
     the next few to himself." and "The last week of June the valley hit a hundred and four." (447 words; scene 130 on
     the scene sheet). The drawing is on the shed whiteboard in the middle of June; Marta says what the word means; Priya
     read the county building code and Reuben filed it; Elijah looks up into the rafters and out at the kitchen trailer
     and thinks of the two arms in Praether's barn; Lou asks, Elijah answers, Priya asks, "Oh, yeah."
     **CT's words** (he said "don't use these words exactly ... I'm just brainstorming", so the beats are his and these
     lines are kept close): "this is really cool"; "How'd you guys get the permits for this?"; "What wheels are turning in
     that brilliant mind of yours" (Claude added "professor", Lou's name for him); "Oh, I got some good, bad ideas. I got
     some really good, bad ideas."; "Did you mean to say good, bad?"; "Oh, yeah." and the scene ending there. **The
     book's words:** "What the fuck is a shouse?" and Marta's "Shop. House. A shop that's set up to keep the person
     running it alive.", moved out of Chapter 24 so the word lands once ("he'd asked, the first time he saw it on the
     whiteboard" is gone; Chapter 24 now runs "...a rectangle of dirt that was his." straight into "He had wanted to weld
     on it."). **Claude's wording:** everything else. **Invented by Claude, his to change:** the middle of June; what
     the drawing shows (a bed and a stove at one end, a workbench at the other); "They come in August" (from Chapter 24's
     last week of August); Priya's paper sample bags; that Priya read the county building code, Reuben filed, and the
     county sends one inspector for the house and another for the shop (not fact-checked against any real county's code;
     Ardell's county is the book's own); Marta's "She's the reason there's a drawing"; Lou's water jug. Changed from
     CT's sketch, with the reason: no RV (the book has none; the kitchen trailer stands in), the rafters are the packing
     shed's (the shouse is two containers), Grace is not in the scene (she cannot know about the arms before Chapter 34,
     edit 234), and the arms are not named aloud. Pays off at "So you've been sitting on industrial technology this
     entire time?" (Priya, Chapter 34, CT's line). Searched: "smirk", "share a roof", "miserable", "really cool",
     "forgot about" and "good, bad" are nowhere else. `drafts/edit-296-299-shouse.md`. Logged only.
297. **Chapter 24: a workbench in the shouse.** The page defines a shouse as a shop a person lives in, and until now no
     shouse line had a bench or a tool in it. After "every person standing in it had lived in bigger.", a new paragraph:
     "The workbench went in along one wall and the bed at the far end, where the drawing had them." **Claude's wording**,
     on CT's yes to the six calls (call 4: no heavy machines, because the annual meeting and Thanksgiving need the one
     room). Scene 62 is 685 words (698 before 296 and 297). Logged only.
     Corrected in place, 27 Nov (seventeenth chat, the habits pass): it first ended "the way the drawing had it", which
     is the habit the pass takes out, written by Claude the same day. Now "where the drawing had them". One word shorter;
     scene 62 is 684 words.
298. **Chapter 27: one town asks for the shouse drawings.** Chapter 24 says "anybody could build the next one from the
     notes", and the eleven towns asked only how to start and for the controller plans. "A tribal housing authority."
     becomes "A tribal housing authority that wanted the shouse drawings." **Claude's wording** in a base-text line, on
     CT's yes to the six calls (call 6). Scene 84 grows by 5 words. Logged only.
299. **Chapter 27: the last grant would run out in June.** It is October 2026 and the route is running; Elijah has just
     said "The route's got no money past June." The narration's "and the last one ran out in June." becomes "and the last
     one would run out in June." Claude's wording in Claude's line (edit 206); open with CT since the scene sheet audit
     and the calendar check, closed under his "all of the fixes implemented, logged". The calendar check now holds.
     Logged only.

300. **Chapter 35: Lou talks with his hands.** Claude had listed "Lou had started talking with his hands, which he only
     did when he meant it." among lines that explain what the scene shows. CT, 27 Nov (seventeenth chat): "That's fine.
     I don't see anything wrong with that. He started talking with his hands, getting more animated with each breath,
     getting steadily more animated with each breath is better." The last version is the line: "Lou had started talking
     with his hands, getting steadily more animated with each breath." CT's words; "Lou had started" kept from the book
     (his "He started" was the line said back). "which he only did when he meant it" is out. Searched: "animated" and
     "with each breath" are nowhere else. Scene 116 is 986 words. Logged only.
     The same message ruled on the rest of that list, all of them to stay as they are: "That was his father in him:
     never take a handout." (Ch 31, "The line about his father stays"); the twenty-quart pot, "which meant she'd already
     decided it was for the whole road" (Ch 28, "It's explaining something that's maybe a little bit confusing");
     "What he meant was ... What she heard was ..." at the fire (Ch 36, "That's important. That stays."); "He knew what
     again was. A gate with a strip of tape on it." (Ch 36, "that helps explain the intensity of the moment"). Not ruled
     on: "Nobody had said a thing. Nobody was going to. That was how it was done here." (Ch 31; he did not follow
     Claude's note, so it stays) and the two lines of Claude's in edit 296 that Claude flagged ("Two orange robot arms
     were sitting in crates ... he let it run." and "Nobody had ever told him you were allowed to put them together.").

301. **Ch 11: the habits pass.** CT, 27 Nov (seventeenth chat): "go through all of this line by line and in context of the section ... in context of the book and reader fatigue ... determine if maybe there's a different word choice or a different way to phrase it"; then "Prepare the next PDF version of the manuscript by correcting these habits with the variety I'm looking for", reviewed "Inside it" (in the PDF, with a before-and-after list beside it). Method: `HABITS-PASS.md`. 4 changes, each a pile-up of one habit in one scene; one instance stays in each. Logged; in the PDF for CT's review.
     - Row 3 (the way ...; "how" for "the way" (CT's move); words from: base). "came up a notch, the way it always had." becomes "came up a notch, how it usually did.". CT's wording. [CT]
     - Row 5 (the way ...; the storyteller turns to the reader; words from: base). ", the way she had every night" becomes ". She'd done that every night". With the melon kept two paragraphs up, this was the scene's second "the way", so the habit breaks off into its own plain sentence and "every night of his life" stays to set up the doctor's "Every night" in Chapter 13. [writer, passed by both checkers]
     - Row 10 (He knew / didn't know; fold two sentences into one; words from: base). "Elijah didn't know what one of those was worth. He knew it was more than he had. It wasn't a salary. It was an insurance policy" becomes "Elijah didn't know what one of those was worth, only that it was more than he had. The two spares would be his insurance policy". Two bounces back to back (didn't know / knew, then wasn't / was); the second is the mirrored contrast the guide keeps out, in Claude's wording from edit 66. CT's "insurance policy" stays. [Claude, decided 27 Nov; CT: review it in the PDF]
     - Row 14 (the way ...; the storyteller turns to the reader; words from: base). "in pieces, the way you do in a cab." becomes "in pieces. Cabs are good for that.". The pie is this scene's kept "the way", so this one drops the phrase but keeps the storyteller talking to the reader, and the book already calls the truck "the cab" a few lines up. [writer, passed by both checkers]

302. **Ch 13: the habits pass.** CT, 27 Nov (seventeenth chat): "go through all of this line by line and in context of the section ... in context of the book and reader fatigue ... determine if maybe there's a different word choice or a different way to phrase it"; then "Prepare the next PDF version of the manuscript by correcting these habits with the variety I'm looking for", reviewed "Inside it" (in the PDF, with a before-and-after list beside it). Method: `HABITS-PASS.md`. 2 changes, each a pile-up of one habit in one scene; one instance stays in each. Logged; in the PDF for CT's review.
     - Row 23 (not X. It's Y; say only the Y; words from: base). "notice wasn't in the drawer. It was taped" becomes "notice was taped". The paragraph before already puts the mail in the drawer, so saying only where the notice was still lands, and the front door line after it carries the weight. [writer, passed by both checkers]
     - Row 33 (He knew / didn't know; state it flat; words from: base). "He didn't know how long. Long" becomes "Long". The woman with the stroller already measures the lost time, and dropping the stock line also takes one "He" out of a run of sentences that start with it. [writer, passed by both checkers]

303. **Ch 14: the habits pass.** CT, 27 Nov (seventeenth chat): "go through all of this line by line and in context of the section ... in context of the book and reader fatigue ... determine if maybe there's a different word choice or a different way to phrase it"; then "Prepare the next PDF version of the manuscript by correcting these habits with the variety I'm looking for", reviewed "Inside it" (in the PDF, with a before-and-after list beside it). Method: `HABITS-PASS.md`. 2 changes, each a pile-up of one habit in one scene; one instance stays in each. Logged; in the PDF for CT's review.
     - Row 37 (the way ...; "how" for "the way" (CT's move); words from: base). "the way he'd lain" becomes "how he'd lain". CT's own swap keeps the cannery lot callback whole and breaks up four "the way"s in one scene, two of them with the same "the way he'd/had" shape. [writer, passed by both checkers]
     - Row 41 (Then he/she; cut "Then"; words from: base). "Then she was yelling again." becomes "She was yelling again.". "Again" already marks the turn, and the scene has about ten sentences that start with "Then". [writer, passed by both checkers]

304. **Ch 15: the habits pass.** CT, 27 Nov (seventeenth chat): "go through all of this line by line and in context of the section ... in context of the book and reader fatigue ... determine if maybe there's a different word choice or a different way to phrase it"; then "Prepare the next PDF version of the manuscript by correcting these habits with the variety I'm looking for", reviewed "Inside it" (in the PDF, with a before-and-after list beside it). Method: `HABITS-PASS.md`. 8 changes, each a pile-up of one habit in one scene; one instance stays in each. Logged; in the PDF for CT's review.
     - Row 50 (the way ...; "same as"; words from: unknown). "the way Ma would have" becomes "same as Ma would have". Ma gets another "the way" eleven lines later, and "same as" keeps her in this line in plain spoken words. [writer, passed by both checkers]
     - Row 55 (He knew / didn't know; his own head-voice; words from: base). "He didn't know what to do with that." becomes "What was he supposed to do with that?". His own head-voice, as a question, says the same thing and takes out the scene's second "didn't know". [writer, passed by both checkers]
     - Row 57 (looked at him/her/it; the next line implies the look; words from: base). "Elijah looked at it. "That's nice," he said." becomes ""That's nice," Elijah said.". His polite answer already shows he looked, and the old man looks at him in the very next line. [writer, passed by both checkers]
     - Row 58 (nodded / shrugged; another part of the body; words from: edit 197). "The old man nodded, put it away" becomes "The old man squeaked it again, put it away". The old man uses the toy in his hand in place of the nod, which is plain, in character, and echoes "squeaked it once" two lines up. [writer, passed by both checkers]
     - Row 59 (for a while / a long time; cut the measure; words from: edit 197). "looked at Elijah for a while." becomes "looked at Elijah.". The new paragraph and his question about eating already make the pause, and this is Claude's wording from edit 197. [writer, passed by both checkers]
     - Row 60 (for a while / a long time; say what he keeps doing; words from: base). "He went through it for a long time" becomes "He kept at it". "Kept at it" holds the long rummaging, and the line stops saying "time" twice in front of "had time to wish he hadn't asked". [writer, passed by both checkers]
     - Row 74 (the way ...; "how" for "the way" (CT's move); words from: edit 100). "ran it the way he ran everything now" becomes "ran it how he ran everything now". CT's own move, and "He ran it the other way" later in the scene still answers it. [writer, passed by both checkers]
     - Row 75 (Then he/she; start with the thing; words from: base). "Then she sent a voice note" becomes "Grace's next message was a voice note". It opens on the message and names Grace, since the sentence before ends on Ma. [writer, passed by both checkers]

305. **Ch 16: the habits pass.** CT, 27 Nov (seventeenth chat): "go through all of this line by line and in context of the section ... in context of the book and reader fatigue ... determine if maybe there's a different word choice or a different way to phrase it"; then "Prepare the next PDF version of the manuscript by correcting these habits with the variety I'm looking for", reviewed "Inside it" (in the PDF, with a before-and-after list beside it). Method: `HABITS-PASS.md`. 2 changes, each a pile-up of one habit in one scene; one instance stays in each. Logged; in the PDF for CT's review.
     - Row 83 (looked at him/her/it; the next line implies the look; words from: unknown). "Marta looked at him another second and picked up" becomes "Marta picked up". Handing him the broom answers "I'm not in a hurry" on its own, and the scene already has her long level look and her watching him like the plasma cut. [writer, passed by both checkers]
     - Row 84 (the way ...; "how" for "the way" (CT's move); words from: base). "just held it, the way some people shake." becomes "just held it, how some people shake hands.". CT's own swap of "how" for "the way" keeps the hold and "It went through him" side by side with no aside between them, and "hands" stops "shake" from reading as trembling, while row 81's plasma-cut line stays as the scene's strong one. [writer, passed by both checkers]

306. **Ch 17: the habits pass.** CT, 27 Nov (seventeenth chat): "go through all of this line by line and in context of the section ... in context of the book and reader fatigue ... determine if maybe there's a different word choice or a different way to phrase it"; then "Prepare the next PDF version of the manuscript by correcting these habits with the variety I'm looking for", reviewed "Inside it" (in the PDF, with a before-and-after list beside it). Method: `HABITS-PASS.md`. 2 changes, each a pile-up of one habit in one scene; one instance stays in each. Logged; in the PDF for CT's review.
     - Row 86 (looked at him/her/it; the next line implies the look; words from: edit 285). "She looked at it and gave him another one." becomes "She gave him another one.". "Put back together right" already says the pump passed, so handing him another one implies she checked it. [writer, passed by both checkers]
     - Row 90 (nodded / shrugged; cut the nod; words from: edit 234). "Lou nodded. He said he would cover" becomes "Lou said he would cover". Lou going straight to the offer shows he took the lie in stride, and it makes Elijah's "Why?" land harder. [writer, passed by both checkers]

307. **Ch 20: the habits pass.** CT, 27 Nov (seventeenth chat): "go through all of this line by line and in context of the section ... in context of the book and reader fatigue ... determine if maybe there's a different word choice or a different way to phrase it"; then "Prepare the next PDF version of the manuscript by correcting these habits with the variety I'm looking for", reviewed "Inside it" (in the PDF, with a before-and-after list beside it). Method: `HABITS-PASS.md`. 1 change, each a pile-up of one habit in one scene; one instance stays in each. Logged; in the PDF for CT's review.
     - Row 125 (the way ...; "how" for "the way" (CT's move); words from: base). "the way you'd tell somebody your blood type" becomes "how you'd tell somebody your blood type". CT's own "how" swap breaks up the two "the way" lines without adding a third "like" comparison in three paragraphs, and row 126's big-dog line stays. [writer, passed by both checkers]

308. **Ch 22: the habits pass.** CT, 27 Nov (seventeenth chat): "go through all of this line by line and in context of the section ... in context of the book and reader fatigue ... determine if maybe there's a different word choice or a different way to phrase it"; then "Prepare the next PDF version of the manuscript by correcting these habits with the variety I'm looking for", reviewed "Inside it" (in the PDF, with a before-and-after list beside it). Method: `HABITS-PASS.md`. 1 change, each a pile-up of one habit in one scene; one instance stays in each. Logged; in the PDF for CT's review.
     - Row 139 (He knew / didn't know; state it flat; words from: edit 201). "He didn't know if the name still meant anything to her." becomes "The name might not mean anything to her anymore.". It says his doubt flat, without the 'He didn't know' frame or a second 'He' opener, and it still leans toward nothing, so 'Barry?' confirms it instead of dashing a hope. [writer, passed by both checkers]

309. **Ch 23: the habits pass.** CT, 27 Nov (seventeenth chat): "go through all of this line by line and in context of the section ... in context of the book and reader fatigue ... determine if maybe there's a different word choice or a different way to phrase it"; then "Prepare the next PDF version of the manuscript by correcting these habits with the variety I'm looking for", reviewed "Inside it" (in the PDF, with a before-and-after list beside it). Method: `HABITS-PASS.md`. 1 change, each a pile-up of one habit in one scene; one instance stays in each. Logged; in the PDF for CT's review.
     - Row 140 (He knew / didn't know; state it flat; words from: edit 202). "He knew one kind of tenant that needed all three," becomes "There was one kind of tenant that needed all three,". The next paragraph opens on the stronger "He knew one of the eleven names already," so this inference is stated flat. [writer, passed by both checkers]

310. **Ch 25: the habits pass.** CT, 27 Nov (seventeenth chat): "go through all of this line by line and in context of the section ... in context of the book and reader fatigue ... determine if maybe there's a different word choice or a different way to phrase it"; then "Prepare the next PDF version of the manuscript by correcting these habits with the variety I'm looking for", reviewed "Inside it" (in the PDF, with a before-and-after list beside it). Method: `HABITS-PASS.md`. 1 change, each a pile-up of one habit in one scene; one instance stays in each. Logged; in the PDF for CT's review.
     - Row 155 (for a while / a long time; cut the measure; words from: base). "Neither of them said anything for a while." becomes "Neither of them said anything.". The "Then" that opens the next sentence already makes the pause on the phone. [writer, passed by both checkers]

311. **Ch 26: the habits pass.** CT, 27 Nov (seventeenth chat): "go through all of this line by line and in context of the section ... in context of the book and reader fatigue ... determine if maybe there's a different word choice or a different way to phrase it"; then "Prepare the next PDF version of the manuscript by correcting these habits with the variety I'm looking for", reviewed "Inside it" (in the PDF, with a before-and-after list beside it). Method: `HABITS-PASS.md`. 3 changes, each a pile-up of one habit in one scene; one instance stays in each. Logged; in the PDF for CT's review.
     - Row 158 (the way ...; "how" for "the way" (CT's move); words from: edit 204). "The opinions came in the way they always came in up there, sideways," becomes "The opinions came in sideways, how they usually did up there,". Two "the way" lines sit in back-to-back paragraphs, and CT's own "how they usually did" keeps the custom of the place while "came in sideways" leads with the verb. [writer, passed by both checkers]
     - Row 162 (the way ...; "same as"; words from: unknown). "fence line, the way he had once a month" becomes "fence line, same as he had once a month". It is the third "the way" in the scene, and "same as he had" keeps the monthly favor for Praether plain and spoken. [writer, passed by both checkers]
     - Row 168 (for a while / a long time; cut the measure; words from: base). "stared at them for a while." becomes "stared at them.". "Nobody at the co-op much cared." already makes the pause, and it leaves Grace's long wait as the scene's one measure of time. [writer, passed by both checkers]

312. **Ch 27: the habits pass.** CT, 27 Nov (seventeenth chat): "go through all of this line by line and in context of the section ... in context of the book and reader fatigue ... determine if maybe there's a different word choice or a different way to phrase it"; then "Prepare the next PDF version of the manuscript by correcting these habits with the variety I'm looking for", reviewed "Inside it" (in the PDF, with a before-and-after list beside it). Method: `HABITS-PASS.md`. 1 change, each a pile-up of one habit in one scene; one instance stays in each. Logged; in the PDF for CT's review.
     - Row 185 (the way ...; "same as"; words from: unknown). "the way he documented everything by then" becomes "same as everything else by then". This is the first of three "the way"s in four paragraphs; "same as" keeps the fact that Denny filmed everything by then and makes the opening plainer. [writer, passed by both checkers]

313. **Ch 29: the habits pass.** CT, 27 Nov (seventeenth chat): "go through all of this line by line and in context of the section ... in context of the book and reader fatigue ... determine if maybe there's a different word choice or a different way to phrase it"; then "Prepare the next PDF version of the manuscript by correcting these habits with the variety I'm looking for", reviewed "Inside it" (in the PDF, with a before-and-after list beside it). Method: `HABITS-PASS.md`. 1 change, each a pile-up of one habit in one scene; one instance stays in each. Logged; in the PDF for CT's review.
     - Row 210 (Then he/she; cut "Then"; words from: base). "Then he set it on the far end" becomes "He set it on the far end". The order is already plain from the sentence before, and Lou is still the subject, so "Then" is not needed. [writer, passed by both checkers]

314. **Ch 31: the habits pass.** CT, 27 Nov (seventeenth chat): "go through all of this line by line and in context of the section ... in context of the book and reader fatigue ... determine if maybe there's a different word choice or a different way to phrase it"; then "Prepare the next PDF version of the manuscript by correcting these habits with the variety I'm looking for", reviewed "Inside it" (in the PDF, with a before-and-after list beside it). Method: `HABITS-PASS.md`. 1 change, each a pile-up of one habit in one scene; one instance stays in each. Logged; in the PDF for CT's review.
     - Row 224 (for a while / a long time; say what he keeps doing; words from: base). "She looked at him for a long time." becomes "She kept looking at him.". "Kept looking" holds the same pause without the stock measure, and the next sentence already shows her deciding. [writer, passed by both checkers]

315. **Ch 32: the habits pass.** CT, 27 Nov (seventeenth chat): "go through all of this line by line and in context of the section ... in context of the book and reader fatigue ... determine if maybe there's a different word choice or a different way to phrase it"; then "Prepare the next PDF version of the manuscript by correcting these habits with the variety I'm looking for", reviewed "Inside it" (in the PDF, with a before-and-after list beside it). Method: `HABITS-PASS.md`. 3 changes, each a pile-up of one habit in one scene; one instance stays in each. Logged; in the PDF for CT's review.
     - Row 241 (the way ...; "like"; words from: edit 211). "the gate, the way the list said," becomes "the gate, like the list said,". Here "the way" only means "as". The plain spoken "like" keeps the repeated "the list said" that Grace picks up later, and the paragraph has no other "like". [writer, passed by both checkers]
     - Row 249 (the way ...; cut the tail; words from: base). "She said it gently, the way she said everything." becomes "She said it gently.". Wren already has this tag almost word for word in Chapter 26 ("She said it very gently, the way she said everything") and again in "the way she said most things before the hard part", so the tail is a third repeat and "gently" has landed on its own. [writer, passed by both checkers]
     - Row 252 (Then he/she; cut "Then"; words from: base). "Then he wrote a card" becomes "He wrote a card". The order is plain, and the sentence starts with a different word than "Tyler" before it. The scene already has "came up the steps then" and "Then he looked at Irene". [writer, passed by both checkers]

316. **Ch 33: the habits pass.** CT, 27 Nov (seventeenth chat): "go through all of this line by line and in context of the section ... in context of the book and reader fatigue ... determine if maybe there's a different word choice or a different way to phrase it"; then "Prepare the next PDF version of the manuscript by correcting these habits with the variety I'm looking for", reviewed "Inside it" (in the PDF, with a before-and-after list beside it). Method: `HABITS-PASS.md`. 5 changes, each a pile-up of one habit in one scene; one instance stays in each. Logged; in the PDF for CT's review.
     - Row 263 (nodded / shrugged; cut the nod; words from: base). ""Yeah." She nodded. "Me neither." becomes ""Yeah. Me neither.". Her "Yeah" already says yes, so the nod adds nothing, and only two people are on the bed, so the line is still clearly hers. [writer, passed by both checkers]
     - Row 266 (the way ...; "same as"; words from: base). "She looked at Grace, the way she did when" becomes "She looked at Grace, same as she did whenever". Marta has always had this protective habit, so "same as" says it plainly and breaks up the twin "the way she" shapes in this scene. [writer, passed by both checkers]
     - Row 268 (the way ...; "how" for "the way" (CT's move); words from: base). "to the tomatoes, the way she said" becomes "to the tomatoes, how she said". This is CT's own swap. "The way she said" is in the book four times, and the line reads just as naturally with "how". [writer, passed by both checkers]
     - Row 272 (for a while / a long time; say what he keeps doing; words from: base). "He nodded for a long time." becomes "He kept on nodding.". "Kept on" holds Lou's long nod without measuring it. That leaves the chapter's last "a long time" as the only one in the scene. [writer, passed by both checkers]
     - Row 273 (looked at him/her/it; the next line implies the look; words from: base). "Curtis looked at him. Then he picked up the tomato" becomes "Curtis picked up the tomato". Biting the tomato is Curtis's answer to Lou, so the look is extra. The cut also drops a "Then he". [writer, passed by both checkers]

317. **Ch 34: the habits pass.** CT, 27 Nov (seventeenth chat): "go through all of this line by line and in context of the section ... in context of the book and reader fatigue ... determine if maybe there's a different word choice or a different way to phrase it"; then "Prepare the next PDF version of the manuscript by correcting these habits with the variety I'm looking for", reviewed "Inside it" (in the PDF, with a before-and-after list beside it). Method: `HABITS-PASS.md`. 1 change, each a pile-up of one habit in one scene; one instance stays in each. Logged; in the PDF for CT's review.
     - Row 281 (looked at him/her/it; the face does the work; words from: edit 213). "Curtis turned and looked at her, and she looked back at him." becomes "Curtis turned to her with his eyebrows up, and Marta raised hers right back.". Both faces do the work and Marta still answers him, so CT's beat of Curtis and Marta connecting holds and the double look is gone. [writer, passed by both checkers]

318. **Ch 35: the habits pass.** CT, 27 Nov (seventeenth chat): "go through all of this line by line and in context of the section ... in context of the book and reader fatigue ... determine if maybe there's a different word choice or a different way to phrase it"; then "Prepare the next PDF version of the manuscript by correcting these habits with the variety I'm looking for", reviewed "Inside it" (in the PDF, with a before-and-after list beside it). Method: `HABITS-PASS.md`. 1 change, each a pile-up of one habit in one scene; one instance stays in each. Logged; in the PDF for CT's review.
     - Row 291 (Then he/she; cut "Then"; words from: base). "Then he put his other" becomes "Lou put his other". Cutting "Then" keeps "put" and Lou's purpose, echoes "Lou put a hand on his shoulder" just above, and leaves the closing "Then he looked over the other" as the scene's one kept "Then". [writer, passed by both checkers]

319. **Ch 36: the habits pass.** CT, 27 Nov (seventeenth chat): "go through all of this line by line and in context of the section ... in context of the book and reader fatigue ... determine if maybe there's a different word choice or a different way to phrase it"; then "Prepare the next PDF version of the manuscript by correcting these habits with the variety I'm looking for", reviewed "Inside it" (in the PDF, with a before-and-after list beside it). Method: `HABITS-PASS.md`. 2 changes, each a pile-up of one habit in one scene; one instance stays in each. Logged; in the PDF for CT's review.
     - Row 300 (the way ...; "how" for "the way" (CT's move); words from: base). "laid it the way she had laid" becomes "laid it how she had laid". CT's own swap keeps the callback to the March stove, and the fire scene keeps its one "the way" for the line that matters four paragraphs on. [writer, passed by both checkers]
     - Row 305 (He knew / didn't know; state it flat; words from: edit 215). "He knew what choosing" becomes "That was what choosing". It and row 306 shared the same shape ("He knew what ...") a dozen lines apart, so this one now says the plain fact and ties it to Wes's flyers. [writer, passed by both checkers]

320. **Ch 37: the habits pass.** CT, 27 Nov (seventeenth chat): "go through all of this line by line and in context of the section ... in context of the book and reader fatigue ... determine if maybe there's a different word choice or a different way to phrase it"; then "Prepare the next PDF version of the manuscript by correcting these habits with the variety I'm looking for", reviewed "Inside it" (in the PDF, with a before-and-after list beside it). Method: `HABITS-PASS.md`. 2 changes, each a pile-up of one habit in one scene; one instance stays in each. Logged; in the PDF for CT's review.
     - Row 315 (for a while / a long time; cut the measure; words from: base). "on the line for a long time" becomes "on the line". It is the weakest of the three, a recap of an earlier call, and "gone quiet" plus the confession in the next paragraph already makes the pause. [writer, passed by both checkers]
     - Row 316 (the way ...; "how" for "the way" (CT's move); words from: base). "even, the way it got" becomes "even, how it got". CT's own swap, and it keeps the sense that Elijah knows Devendra's practiced voice from years back. [writer, passed by both checkers]

321. **Ch 38: the habits pass.** CT, 27 Nov (seventeenth chat): "go through all of this line by line and in context of the section ... in context of the book and reader fatigue ... determine if maybe there's a different word choice or a different way to phrase it"; then "Prepare the next PDF version of the manuscript by correcting these habits with the variety I'm looking for", reviewed "Inside it" (in the PDF, with a before-and-after list beside it). Method: `HABITS-PASS.md`. 3 changes, each a pile-up of one habit in one scene; one instance stays in each. Logged; in the PDF for CT's review.
     - Row 323 (the way ...; "like"; words from: edit 223). "her, the way she always had when she needed a yes." becomes "her, like she always did when she needed a yes.". A plain, spoken "same as" for a habit Grace has, and it keeps the "yes" that "This time nobody said yes" depends on. [Claude, in the final read: the writer's "same as she did whenever" repeated Chapter 33's wording, and "same as" was over its cap]
     - Row 324 (for a while / a long time; cut the measure; words from: base). "held her eyes for a while" becomes "held her eyes". A paragraph of its own followed by a late line already makes the pause, and that saves the scene's one long look for Grace. [writer, passed by both checkers]
     - Row 328 (the way ...; "how" for "the way" (CT's move); words from: base). "Just the way he used to on the porch" becomes "Just how he used to on the porch". It sat one paragraph above "the way you reach for a pick", which stays because it tells the reader why her hand goes to the pouch; the callback to her dad stays whole. [Claude, in the final read: one checker had passed this, the other wanted the callback kept, and it is]

322. **Ch 39: the habits pass.** CT, 27 Nov (seventeenth chat): "go through all of this line by line and in context of the section ... in context of the book and reader fatigue ... determine if maybe there's a different word choice or a different way to phrase it"; then "Prepare the next PDF version of the manuscript by correcting these habits with the variety I'm looking for", reviewed "Inside it" (in the PDF, with a before-and-after list beside it). Method: `HABITS-PASS.md`. 1 change, each a pile-up of one habit in one scene; one instance stays in each. Logged; in the PDF for CT's review.
     - Row 338 (the way ...; "like"; words from: base). "looked at him the way he had when" becomes "looked at him like he had when". A plain, spoken "same as" for a look David has given since childhood. The callback is kept, and the sentence loses one of its two habits. [Claude, in the final read: "same as" was over its cap, and David had two "the way he had/did" in one scene]

323. **Chapter 0: "Folks with no margin".** CT, 28 Nov, reading the habits-pass PDF (page 32): "Too many instances of the
     word people in one paragraph on one page. The first sentence that starts with people is fine. The second sentence
     after it also starts with people. I feel like that should start with folks." So "People with no margin, no cushion,
     no lobbyist, the first people every wave hits and the last people anyone rebuilds for." becomes "Folks with no
     margin, ...". CT's word; the rest of the sentence is unchanged. Chapter 0 is in the published free sample (Chapters 0
     to 10), which still has "People"; it changes when the sample is remade. Same word count. Logged only.

     Build change, 28 Nov (not a numbered edit; the words of the book do not change): CT, reading the same PDF (page 42):
     "That formatting bug is still in there, where after the dots, the next paragraph doesn't have a tab." The paragraph
     after a scene break now keeps its first-line indent in the PDF and the ebook (`publication/novel/build/css/common.css`
     and `epub.css`; the Word build already indented it). Checked by a test build: page 42's "Later that night" is
     indented and every PDF check passes. CT: "log these edits, and then I'll let you know when we're ready to produce a
     new PDF." Both this and edit 323 wait for that build.

324. **Chapter 11: who asks what Gus does with his money.** CT, 28 Nov, reading the habits-pass PDF: "Here it's not clear
     who's speaking". His lines, with his correction while dictating kept ("Gus laughed so loud it startled Elijah. Gus
     laughed so loud Elijah was startled. That's better."), and "And then go into the rest of it.":

     > "So what do you do with it?" Elijah asked.
     > "Do with what?" Gus replied, focused on the road.
     > "Your money."
     > Gus laughed so loud Elijah was startled. "Boy, you really aren't from around here, are you?" he said, smiling from
     > ear to ear. "I've got a museum. An old Elks lodge, ..."

     CT's words. Claude's only choices: his "Gus replied. Focused on the road." and "He said. Smiling from ear to ear." are
     joined with commas (dictation breaks); and Gus's museum speech, which followed as its own paragraph, now continues
     in his paragraph, so the reader knows it is still Gus. "He was grinning again" a few lines on now picks up "smiling
     from ear to ear". Searched: "laughed so loud", "ear to ear", "from around here", "focused on the road" are nowhere
     else. Logged only; waits for CT's next PDF.

325. **Chapter 12: what he won't let anyone see.** CT, 28 Nov, reading the PDF (page 186, the truck in Stockton): "This needs
     to reveal more about his internal mental state." His beats, and his words where he gave them: "And even though it
     wasn't entirely true, at this point Elijah felt like everyone viewed him as either a crackpot or disposable. He didn't
     want to be either, but he also didn't want to be just another person who wanted a handout"; "he'd been told his whole
     life ... to never take anything for free and never ask if he didn't have to, or if it wasn't in pursuit of something
     grand"; "he was used to playing for hundreds of people shouting his name, and it was kind of difficult for him to go
     from all of that to what he was now. There was a large part of him that didn't want anyone to know that he was down
     and out. When you spend most of your life as the hero of the story, sometimes your brain goes into denial. To protect
     itself from having to change identities." And: "If there's a way to write it so that it's like really clear that he
     has an insecurity without saying outright". After "one more person who wanted something everywhere else.", two new
     paragraphs, and "He'd sleep it off. People slept things off in trucks all the time." becomes its own paragraph, so the
     denial lands on it:

     > And even though it wasn't entirely true, at this point Elijah felt like everyone viewed him as either a crackpot or
     > disposable. He didn't want to be either, but he also didn't want to be just another guy with his hand out. His
     > father's voice was still in there: never take a handout, and never ask unless you have to, or unless it's for
     > something that matters.
     >
     > He'd played the Gravenstein fair for a few hundred people shouting his name. It was hard to go from all of that to
     > whatever this was. There was a large part of him that didn't want anyone to know he was down and out. When you spend
     > most of your life as the hero of the story, sometimes your brain goes into denial, to protect itself from having to
     > change identities.
     >
     > He'd sleep it off. People slept things off in trucks all the time.

     **Claude's choices:** "just another guy with his hand out" for "another person who wanted a handout" (the page has
     "one more person who wanted something" twice just above); the father's rule as a callback to his own words in
     Chapter 0 ("Never take a handout"), which Chapter 31 picks up again ("That was his father in him: never take a
     handout"); "something that matters" for "something grand" (Lou's "something grand" in Chapter 26 is the only other);
     "a few hundred people" at the Gravenstein fair, to fit the band the book has (bars, weddings, the fair in 2016, two
     hundred followers); "whatever this was" for "what he was now". Searched: "crackpot" twice before (Ch 18, 25), not
     near; "down and out", "change identities", "hero of the story", "his hand out" nowhere else. Logged only; waits for
     CT's next PDF.

326. **Chapter 12: the seventeen-dollar shower itself.** CT, 28 Nov, reading the PDF: "Chapter 12 is called the $17 shower.
     And where is that $17 shower?" It was there, but offstage: he paid the machine on the wall and the next line went to
     Planet Fitness. CT: "we need to add a moment of him actually standing in the hot water and reflecting on everything."
     After "not the one in his pocket.", four short paragraphs, then "After that he discovered that Planet Fitness ..." as
     before:

     > The shower was a tiled room with a drain in the middle of the floor and a fan in the ceiling that rattled like it had a moth in it. It smelled like bleach and somebody else's soap. He turned the handle as hot as it would go and stepped under it.
     >
     > The water hit the back of his neck first, then found every place the cab had been leaning on him all week: the shoulder against the door, the hip, the crick that had moved into his lower back to stay. It ran gray off his feet and spun around the drain, and he watched it go.
     >
     > Last fall a senator's office had been calling him back. Now he was bolting robot arms to a floor for what the guy on the dock called a picture, and he had paid seventeen dollars to stand under a pipe at a truck stop, and it was the best thing that had happened to him all summer. Go be useful, baby, his mother had said. He was trying. He laughed a little, with the water running into his mouth, and he couldn't have said what was funny.
     >
     > Somebody knocked on the door. His time was up. He stood there one more second anyway.

     **Claude's wording**, all of it, on CT's beat. Choices: the smell (bleach and somebody else's soap) and the water as
     the thing that acts ("found every place the cab had been leaning on him", "spun around the drain"), from his smell
     and physics notes; the reflection kept short (guide, 7.12: "a rush, not a diatribe"): the senator's office from
     Chapter 7, "a picture" from the paid guy on the dock earlier in this chapter, and Ma's "Go be useful, baby" from
     Chapter 11. The million is left out here because the chapter's end already has it. The way out is the knock (a truck
     stop shower runs on a timer). Searched: "bleach", "somebody else's soap", "as hot as it would go", "around the drain",
     "time was up", "best thing that had happened" are nowhere else; "went looking for" and "let it run" were avoided.
     Logged only; waits for CT's next PDF.

     Corrected in place, 28 Nov (same chat), on CT's beats. CT: "He should just reflect in that shower about all of this
     stuff, and it's foreshadowing for, good Lord, what's to come ... He lost his opportunities, and he feels defeated,
     and his friends are kind of giving him the cold shoulder ... he should think to himself, am I depressed? He wouldn't
     exactly call it that, maybe. Or at least David might not. David, he'll think to himself, oh man, I could use a beer.
     Just as he thinks that, the shower snaps off. He was only half done because he was lost in thought. He's still got
     shampoo in his hair. So he has to fork over another $17 in an already dwindling supply of money. And he just sighs.
     He's like, God damn it. So like now we're demonstrating a little more of his mental state rather than just
     declaratively stating it." The first two paragraphs (the room, the water) stand. The last two ("Last fall a senator's
     office ..." through "He stood there one more second anyway.") are replaced by four:

     > He stood under it and took stock. Last fall a senator's office had been calling him back. Those calls had stopped. Now he was bolting robot arms to a floor for what the guy on the dock called a picture. His friends had gone a little cold on him, and he couldn't blame them. He felt defeated. Go be useful, baby, his mother had said, and here he was, paying seventeen dollars to stand under a pipe at a truck stop. It was the best thing that had happened to him all summer.
     >
     > Am I depressed? He wouldn't have called it that, exactly. David might have. David had asked him back in January whether he'd talked to a professional, and Elijah had not taken it well. Man, I could use a beer.
     >
     > Just as he thought it, the water snapped off. His time was up. He had been so lost in thought that he was only half done, and there was still shampoo in his hair.
     >
     > He sighed. "God damn it," he said. Rinsing cost him another seventeen dollars, out of money that was already running low.

     "Am I depressed?" and "Man, I could use a beer." are in italics (his thoughts; CT asked for italics on "Figures", edit
     327, and these match it). **CT's words and beats;** Claude's wording between them. One change from his sketch, for
     the page: he said David "might not" call it that, but in Chapter 7 David is the one who asks "Have you talked to,
     like, a mental health professional lately?" (a Thursday in January), so here David "might have", and thinking of
     David is what brings the beer. Out: the knock on the door, "He laughed a little". The punchline after it still
     stands: "After that he discovered that Planet Fitness was only twenty-five dollars a month". Chapters 15 and 25 still
     say a shower cost seventeen dollars, which is true each time. Searched: "took stock", "snapped off", "lost in
     thought", "running low", "shampoo", "felt defeated" are nowhere else.

327. **Chapter 12: "Figures" when he gets sick.** CT, 28 Nov: "when he gets sick, I feel like it should reflect his mood ...
     it should state plainly that ... he felt like his illness was fitting, and that it reflected his mood, his this run
     of L's that he's been taking ... He should just say figures to himself in italics. Figures on top of everything
     else. I get sick down here." In the truck after the launch party, after "It had been a hundred and one in Stockton
     that day, and he was cold.": "*Figures. On top of everything else, I get sick down here.* The sickness felt fitting to
     him. It matched his mood, and the run of L's he'd been taking." Then "He lay across the bench seat ..." as before.
     CT's words; the thought is in italics as he asked. His "rationale" for not leaning on help follows on the page
     already (the four texts, Ruby, Gus, his mother, and edit 325). Note: Chapter 15 has "Figures, he thought. I hope they
     have a good mechanic." in roman (his line, edit 188); left as it is. Logged only; waits for CT's next PDF.

328. **Chapter 11: the final pass.** CT, 28 Nov, the same chat: "use the tools at your disposal to perform the requested work on the manuscript as described here in the chat." The work is `FINAL-PASS-PROMPT.md`: the checker (`manuscript/tools/edits-v6/final_check.py`, his "he he he he", openers, words, speakers, titles, habits and phrases), the phrase judges, one taste where it carries feeling, and the building-code fact check. Each change was written by a writer and passed by two checkers (CT's ear, and a first-time reader), unless the line says otherwise. Every finding not changed has a verdict in `final-check-ledger.csv`. Line numbers are the build of edits 1 to 327. Logged only; in the V9 PDF for CT's review. 2 changes.
     - Line 981, phrase (ph85671cf). "He kept his eyes on the road." becomes "He didn't look over.". Gus already gets 'focused on the road' (CT, 957) in this scene. Not looking over shows the admission is hard for him. [writer, passed by both checkers]
     - Line 984, he (hebb0ac2a). "a little after ten." becomes "a little after ten, too soon for Elijah's liking.". CT's method: the arrival step says how it lands on Elijah, who has just turned down the kind one and isn't ready for the ride to end. [writer, passed by both checkers]

329. **Chapter 12: the final pass.** The same pass as edit 328. 1 change.
     - Line 1035, phrase (ph3ce3fc6). "He didn't want to be a bother." becomes "He was already enough of a bother.". Removes the third 'didn't want to be' in about sixty words, using CT's edit 67 direction. CT's 1036 line stays as is. [writer, passed by both checkers]

330. **Chapter 13: the final pass.** The same pass as edit 328. 3 changes.
     - Line 1042, he (hea35a523). "He got as far as a side street in downtown Stockton and turned the truck off." becomes "By downtown Stockton his nerve had given out, and he turned onto a side street and shut the truck off.". Gives the step the feeling under it ('tough' man, nerve gives out) and breaks the He run. CT's own 1041 lines are untouched. Same facts. [writer, passed by both checkers]
     - Line 1046, he (hec625973). "He started the truck, plugged the phone into the lighter, and sat there" becomes "The truck started up without issue, which pleased Elijah and gave him a sense of relief. He plugged the phone into the lighter and sat there". CT's example of the move, word for word: "So you see how instead of just repeating like what happened in a sequence, we're adding emotional timbre and texture to the story." [CT: his words, 28 Nov]
     - Line 1194, he (he0369339). "He didn't mention the call." becomes "David didn't mention the call.". Clarity: after 'Manny had called him.', 'He' reads as Manny (who is there that morning). Edit 81 meant David. [writer, passed by both checkers]

331. **Chapter 14: the final pass.** The same pass as edit 328. 1 change.
     - Line 1294, opener (opafde4d3). "It was the first rain since April, and it came down on the roof" becomes "The first rain since April hit the roof". Varies one 'It' opener and removes 'came down' used twice in a row. It builds on the single tap that 'hit the roof' two lines earlier. [writer, passed by both checkers]

332. **Chapter 15: the final pass.** The same pass as edit 328. 2 changes.
     - Line 1305, he (hea83fa6f). "He still had the account." becomes "His old account still worked, and at first that felt like luck.". CT's truck move: the step about the account now says how it lands on him, and "and it didn't matter" in the next sentence takes that luck back. It breaks the He openers. No 4-word run of the new words is already in the book. [writer, passed by both checkers]
     - Line 1437, taste. "in about four bites." becomes "in about four bites. It was too sweet, same as always, and he could have eaten ten more.". This is the batch's one taste. It ties to the thousand gas station pies he ate between deliveries, shows the hunger, and breaks the He run before "He wanted to give something back." I avoided "the best thing he'd", which is already in the book. [writer, passed by both checkers]

333. **Chapter 17: the final pass.** The same pass as edit 328. 1 change.
     - Line 1831, phrase (ph718ac5a). "He heard how it sounded." becomes "Out loud, it sounded like a complaint.". Claude's joining line now says what kind, which explains his "I'm sorry" right after. I avoided "It came out" (1449, 1793) and "keeping score" (2250, 4099). This is outside the quotation marks; the speech is unchanged. [writer, passed by both checkers]

334. **Chapter 18: the final pass.** The same pass as edit 328. 2 changes.
     - Line 1858, he (he7f7984a). "He went back to the room" becomes "The cold followed him back to the room". Breaks ten He openers at the one step that could be about something else: the cold snap from 1857 follows him in, so the dread comes with him; 'just to assess' stays. [writer, passed by both checkers]
     - Line 1885, phrase (ph7bc4f75). "number for the place with" becomes "number for". Phrase task: 'the number for the rose garden', the book's short form, two paragraphs above the ritual 'called the place with the rose garden' at 1887. [writer, passed by both checkers]

335. **Chapter 19: the final pass.** The same pass as edit 328. 1 change.
     - Line 1923, he (he8f45534). "He was nineteen, and he was the" becomes "The kid was nineteen, and he was the". 'He' after a sentence led by Elijah could be Elijah; 'The kid' names Tyler by the word used one line up and breaks the three He openers. [writer, passed by both checkers]

336. **Chapter 21: the final pass.** The same pass as edit 328. 2 changes.
     - Line 2114, phrase (ph0cc9871). "She looked down the table at Elijah" becomes "She looked over at Elijah". CT dictated this beat as 'she looks over at Elijah'. This removes one of the five uses of the stock 'looked down the table at' and keeps his look. 'looked over at Elijah' is used 0 times. [writer, passed by both checkers]
     - Line 2128, the building-code fact check. "The county still sends one inspector for the house and another for the shop, and we have to pass both." becomes "The county still holds the whole room to the rules for a house and the rules for a shop, and we have to pass both.". The fact check (sources below) found Priya's first line right and this one wrong in its mechanism: a Washington county inspects one building under one permit, with one building inspector, and does not send one inspector per use. What it does is hold a home and shop in one room to the requirements of both uses (IBC Section 508, mixed occupancies; WAC 51-50-0508, live/work units). Her point, legal but we have to pass both, stays. "Whole room" matches the drawing, where the wall between the containers is rubbed out. [Claude, in Priya's voice, from the fact check]
     - Fact check sources (searched 28 Nov; the network blocked full reads of lni.wa.gov and lawfilesext.leg.wa.gov, so these come from search results quoting them): Washington's 2021 codes in force from 15 March 2024 (https://sbcc.wa.gov/node/83); the IRC is chapter 51-51 WAC and the IBC chapter 51-50 WAC; WAC 51-51-01010 (IRC scope); WAC 51-50-0508 (live/work units: Group R-2, at most 3,000 sq ft, work area at most half); Kittitas County, as the example county near the farm, adopts the state code in its chapter 14.04 (https://co.kittitas.wa.us/boc/countycode/title14.aspx) and its inspection page (https://www.co.kittitas.wa.us/cds/building/inspection.aspx) has electrical done by L&I. Checked and fine as it is: Priya's "I read the county building code ... a chapter for houses and a chapter for shops", and the containers cut on site (the county, not L&I, has them). Context only, no claim in the book: the IBC in Washington wants sprinklers in any building with a Group R area (WAC 51-50-0903).

337. **Chapter 23: the final pass.** The same pass as edit 328. 1 change.
     - Line 2296, he (hef49feb1). "Once, years ago," becomes "Once,". Removes the doubled time phrase ('years ago' then 'a long time ago') by trimming Claude's half and leaving CT's sentence exact. Keeping the 'Once' opener avoids a four-sentence He run, and the comma keeps it from reading as 'as soon as'. [writer, passed by both checkers]

338. **Chapter 24: the final pass.** The same pass as edit 328. 2 changes.
     - Line 2351, he (he4e3ac35). "He'd practiced evenings for a month on scrap" becomes "He'd practiced evenings for a month on scrap until his hair smelled like welding smoke". CT's own fix for a run of He steps: add texture or a smell so the passage stops only listing what happened. The scene had no smell. This one is what someone who has welded would know, and it carries how much he wanted it, just before Marta breaks his coupon. The base words and their order are unchanged, the overconfidence is not stated twice, and the time-of-activity construction is gone. [writer, passed by both checkers]
     - Line 2405, he (hee76db29). "He'd never told the whole of it to anyone up here." becomes "Nobody up here had heard the whole of it, and it was easier to tell than he'd thought.". Says how the telling lands on him in the warm, wet aftermath. Breaks the three He openers and sets up 'He told her the other one too. He had not meant to.' [writer, passed by both checkers]

339. **Chapter 26: the final pass.** The same pass as edit 328. 3 changes.
     - Line 2556, taste. "They drank and watched it." becomes "They drank and watched it. The cider was all apple at first, and then whatever Lou had added crept in underneath and stayed.". The one taste for the batch, at Lou and Grace's spiked cider (Claude's narration line, edit 238; CT's dialogue untouched). The verbs carry the physics and mirror Lou's talk: the sweet comes first, then the stronger thing creeps in and stays. No new fact beyond the cider's 'something stronger in it' on the page. [writer, passed by both checkers]
     - Line 2604, opener (opdd896f6). "It could drop a seed" becomes "The rover could drop a seed". Varies one of three 'It' openers and brings in 'rover' before 2632 uses it with no setup. [writer, passed by both checkers]
     - Line 2610, he (hed639931). "He looked at the thing crossing the lettuce." becomes "The thing was still crossing the lettuce.". The robot becomes the subject, and a bare 'looked at' goes. 'Still' quietly recalls how slow it is and that time passes while he thinks about the word. No feeling is named, so the next sentence and 'Huh' keep the payoff. [writer, passed by both checkers]

340. **Chapter 27: the final pass.** The same pass as edit 328. 3 changes.
     - Line 2866, phrase (ph718ac5a). "He heard how it sounded, and he kept going." becomes "It sounded like a pitch, even to him, and he kept going.". PHRASE task: rewords the fourth use of 'he heard how it sounded' so it no longer copies 356, says what kind of sound, and ties back to 'I'm not selling anything.' [writer, passed by both checkers]
     - Line 2904, he (he6ebd7be). "He'd never answered David." becomes "David's text still had no answer.". The unanswered text opens the guilt beat instead of a third He. It makes 'it was three weeks old' plainly about the text. Same fact. [writer, passed by both checkers]
     - Line 2950, phrase (pha6c14dd). "Lou laughed so hard he had to put his cup down." becomes "Lou slapped the table, laughing, and his cup jumped.". PHRASE task: a different body beat for Lou's laugh, so the formula isn't used three times in ten chapters. Keeps the contrast with 'Marta didn't laugh.' [writer, passed by both checkers]

341. **Chapter 29: the final pass.** The same pass as edit 328. 1 change.
     - Line 3115, he (he5015bd5). "which households needed their meals cooked. She couldn't" becomes "which households needed their meals cooked, but she couldn't". Joins a mirrored contrast pair (Claude's wording) into one plain spoken sentence and breaks the three-She run. [writer, passed by both checkers]

342. **Chapter 30: the final pass.** The same pass as edit 328. 2 changes.
     - Line 3170, word (woa76da46). "what that commissioner was scared of" becomes "what that commissioner was afraid of". One narration use swapped for a plain word, as CT did with "Folks". The list, the recall callback and Lou's speech keep "scared". [writer, passed by both checkers]
     - Line 3200, speaker (sp2fb14bd). ""Which one was scared of a recall?"" becomes ""Which one was scared of a recall?" Elijah said.". Lou is the last one named, so the question could read as his. A plain tag in CT's manner. [writer, passed by both checkers]

343. **Chapter 31: the final pass.** The same pass as edit 328. 2 changes.
     - Line 3314, he (hebd78d84). "favoring the shoulder, and let the cold in." becomes "favoring the shoulder, and let the cold in. It came in clean, and next to it he could smell the room.". CT's smell lesson (you stop noticing your own; everyone else notices right away). The cold air does the work, the shame lands on him, and Marta opening the door now airs the room too. The scene had no smell. (The writer's "he could smell what she'd walked into" was a clever line; Claude made it plainer.) [writer, passed by both checkers; Claude made it plainer on the last read]
     - Line 3343, taste. "and ate what was in the pan, and opened David's thread." becomes "and ate what was in the pan. The eggs had gone cold, and the salt finally cut the taste of the tea. He opened David's thread.". The chapter's emblem (Six Eggs on the Floor) gets one taste that carries feeling. Curtis's salt, set up when he cooks them, cuts the tea Elijah could still taste at the brake: care landing, the night leaving his mouth. The only taste in the batch. The coffee in Ch 29, the almonds in Ch 30 and Marta's fork in Ch 31 are left alone. [writer, passed by both checkers]

344. **Chapter 33: the final pass.** The same pass as edit 328. 1 change.
     - Line 3556, he (he934ff79). "It was Denny's. Elijah swung the gate open." becomes "It was Denny's. Elijah swung the gate open, gladder than he had any right to be.". CT's truck fix: the step says how it lands on him. He has blamed himself for Denny since Ch 32, so the gladness has guilt under it, and Denny's 'That was me' answers it. [writer, passed by both checkers]

345. **Chapter 34: the final pass.** The same pass as edit 328. 2 changes.
     - Line 3799, phrase (ph0cc9871). "Priya looked down the table at Curtis, with her pencil up, ready." becomes "Priya caught Curtis's eye, with her pencil up, ready.". This breaks a clump of 'down the table' in Ch 33 and 34 (3567, 3703, 3721, 3799, then 'down the plywood' at 3802). It swaps only the stock look and keeps the sentence's shape, the pencil, 'ready' and the facts. The table is already placed by 3794 and 3802. The FIND appears once, and 'caught Curtis's eye' appears nowhere else in the book. [writer, passed by both checkers]
     - Line 3845, he (he4065130). "He got it out and found the price list." becomes "He got it out and found the price list. Just having the numbers up on the screen steadied him some.". Breaks the three 'He' steps with the feeling under the middle one. He reaches for numbers to steady himself, which is exactly what Irene warned 'won't win', just before Patricia won't look. [writer, passed by both checkers]

346. **Chapter 35: the final pass.** The same pass as edit 328. 2 changes.
     - Line 3897, he (heb1ded5b). "He thought about it. He thought about his notebooks" becomes "He thought about his notebooks". Cuts a flat, declarative step. The pause is already there, and the notebooks show his mental state instead of stating it. [writer, passed by both checkers]
     - Line 3930, he (he024fbaa). "Lou pointed at the other lawn chair with a walnut." becomes "Lou pointed at the other lawn chair with a walnut, and it was good to be told where to sit.". Five steps in a row. Lou's gesture now lands on Elijah, the morning after 'That's up to you, big boy.' Plain, with no habit words, and no four-word run already in the book. [writer, passed by both checkers]

347. **Chapter 39: the final pass.** The same pass as edit 328. 3 changes.
     - Line 4394, he (he4cd63b8). "He had first read" becomes "Elijah had first read". David is the last man named (he just turned the TV up), so 'He' could be read as him; name Elijah where the reader first needs it. [writer, passed by both checkers]
     - Line 4395, he (he4cd63b8). "Elijah watched the yellow words go" becomes "The yellow words kept going". With the name moved up a paragraph, this opens on the captions instead of a second 'Elijah'. They keep going while he is caught on the name, and the line still echoes 'the yellow words going by overhead' later. [writer, passed by both checkers]
     - Line 4397, he (he8f022af). "number. He chose not to call it. He left" becomes "number, saved under *Don't*. He chose not to call it, and left". Breaks the three flat 'He' steps by paying off Ch 37's 'Instead he changed the name to Don't.' The contact name is now italic, as it is in Ch 37, so the print line reads as a name and not as a broken sentence. It adds three words and changes no fact or event. [writer, passed by both checkers on the retry]

348. **Chapter 17: the smell of Praether's barn.** CT, 28 Nov, answering the open smell call (the final pass, step 6: "What
     do Praether's yard and barn really smell like?"): "Cold gear oil and the mysterious musk of an unknown small mammal or
     twelve." When Lou rolls the barn door back, "the barn had kept its own air, cold gear oil and mouse." becomes "the barn
     had kept its own air, cold gear oil and the mysterious musk of an unknown small mammal or twelve." CT's words; the
     capital is dropped because the line goes on from "its own air,". The yard's smoke line ("The smoke lay down flat
     across the yard and got into everything.") stays as it is. Check row 205 moved to the new words. Logged only.
349. **Chapter 0: "Elijah drew".** The final review (28 Nov), item 1 of `cover-to-cover-read-2026-11-28.md`: after edit 3's
     paragraph split, "He drew, in the hours nobody paid for." follows a sentence about Nate and Wes, so "He" reads as Wes.
     CT: "Item 1 needs to be changed." Now "Elijah drew, in the hours nobody paid for." The list's fix; the rest is CT's
     base text. In the published sample (Chapters 0 to 10): the free sample has to be remade. Logged only.
350. **Chapter 10: the shrug is not a speech tag.** Item 4 of the same list. CT: "1 comma to a period. Yeah, okay".
     '"Suit yourself, man," Ruby shrugged again, the fur ...' becomes '"Suit yourself, man." Ruby shrugged again, the
     fur ...'. Every word is CT's (edit 288). Check row 288 narrowed. In the published sample. Logged only.
351. **Chapter 5: the amp "like a monument".** Item 3 of the cover-to-cover list: "didn't plug anything into it again"
     is not true (he plugs in again in Chapter 37). CT, 28 Nov: "No, it could be better. The line. He set the amp in the
     corner of the living room like a monument. And considered never plugging in again. Considered what it would be like
     to never plug in again. Something like that." The last version is the line. Book now: "He set the amp in the corner
     of the living room and didn't plug anything into it again, as a monument, which was the point." Change to [CT's
     words; the two dictated pieces joined with ", and"]: "He set the amp in the corner of the living room like a
     monument, and considered what it would be like to never plug in again." ", which was the point" is not in his
     version and is out. Check row 145 narrowed. In the published sample. Logged only.
352. **Chapter 14: he runs the heater, so the engine can tick.** Item 5 of the cover-to-cover list: "The engine ticked as
     it cooled." comes hours after he turned the truck off. CT, 28 Nov: "Leave it. But make it so that he just had it
     running recently and turned it off for some reason. Maybe he just turned it on to warm up the truck for some reason
     and then shut it off and that's when he hears the ticking?" After "It got dark." [CT's beat; Claude's words, shown
     first, logged on his "I agree with all your leans"]: "The cold came up through the floor. He ran the heater until
     his fingers loosened up, then shut the truck off again to save the gas." Claude's choices: the cold as the reason,
     gas as the reason to shut it off (the paragraph before has "what was left of a quarter tank"), and the place, before
     the voicemail and Melody's call. The engine line itself is unchanged. 26 words in. Logged only.
353. **Chapter 15: "would have come off".** Item 6 of the list: "Every twenty he took out came off the far end of her
     room." says he took twenties out, and the book says he took none. Now "Every twenty he took out would have come off
     the far end of her room." The list's fix, on CT's "I agree with all your leans". CT's base text otherwise. The
     money sheet's quote moved to the new words. Logged only.
354. **Chapter 17: the third raised eyebrow out.** Item 8 of the list: three raised eyebrows in sixteen lines, all CT's
     words (edits 231 and 285). "Elijah turned and raised an eyebrow. \"Excuse me?\"" becomes "Elijah turned. \"Excuse
     me?\"". The list's fix, on CT's yes. The two with Grace stay. Logged only.
355. **Chapter 19: Marta's second "spreadsheet" out.** Item 9 of the cover-to-cover list: she ends two speeches in a row
     on "spreadsheet". "... the mainstream devices we're starting to see come out, spreadsheet." becomes "... we're
     starting to see come out." The list's fix, on CT's "I agree with your lean on number 9". The sentence is CT's (edit
     124); the word taken out was Claude's (edit 199). Check row 199 narrowed. Logged only.
356. **Chapter 23: one "Phoenix" out.** Item 11: "with Dale on speakerphone from Phoenix, and Dale was not wrong" becomes
     "with Dale on speakerphone, and Dale was not wrong"; Dale's own "I'm in Phoenix." stays. The list's fix, on CT's
     yes. The words taken out were Claude's (edit 202). Logged only.
357. **Chapter 26: "biting water".** Item 12 (four arms-in-water pictures in nine lines). CT, 28 Nov: "I agree with your
     lean on number 12, but the 9 people with their arms in cold water. If we use cold so many times, like wash water,
     that's fine. But maybe we could find another word for cold that does the action of personifying. All right,
     instead of cold, we could use biting." "Nine people with their arms in cold water turned to her" becomes "Nine
     people with their arms in biting water turned to her". CT's word. The other three stay. Logged only.
358. **Chapter 28: "trailer" and "road" once each.** Item 14 of the cover-to-cover list. "Grace had fed half the county road
     by then, out of the back of the trailer, under the one light on the road," becomes "... out of the back of it, under
     the one light for miles,". The list's fix, on CT's "I agree with number 14 ... Use the fix." The words changed were
     Claude's (edit 207). Logged only.
359. **Chapter 37: Lou pushes back, the inventory, the hug.** Item 15 of the cover-to-cover list (three Lou paragraphs in a
     row). CT, 28 Nov: "I feel like number 15 needs more work, because we need to show Lou's, like, disappointment more
     ... right now it reads as him just giving up without a fight, and I don't think he would do that." He dictated the
     scene in beats and lines; it was shown three times and logged on his "Log item 15". It goes in after "That's the
     first untidy thing you've done since you got here." 654 words in. The full text is the ops row for 359.
     **CT's lines, word for word:** "Are you sure you don't want to…"; "I'm sure, Lou. I appreciate everything you've
     done for me so much. This has been the best time of my life."; "I mean, I'll be honest with you, son. It seems kind
     of foolish to throw this all away over what just happened."; "She told me to go home, Lou. This is my home. I don't
     want to cause any problems."; "Elijah, we all cause problems."; "It's what we do about the problems we cause that
     makes us who we are."; "I appreciate that, Lou. I really do. And I appreciate you. You have changed my life for the
     better. But you're right. You're more right than you know."; "I left a lot of people behind to come here. It wasn't
     intended, but I did. I feel like I need to go back to them."; "Well, I understand."; "If you finish your business
     with them and you want to come back to us, I'm sure you'll be welcome."; "Don't worry about Grace. I'll talk to
     her."; "Oh, there."; "We all love you, you know ... Your absence will be felt." (his restatement; "Your presence
     will be missed" was the first try). **His narration:** the eyes glazing over, the hand on the shoulder and Elijah
     tensing, dropping the shoulder, "Lou let the hand fall, and he stayed where he was." (his correction of Claude's
     "Lou noticed."), the step toward him, the fear and the tears, the hug with Elijah's arms raised from the elbows, the
     big heaving sobs, "all of the emotions of the last few years cascading out of him", Lou's hands; "Elijah took
     inventory of what he knew he wouldn't see again, feel again for a while."; "The sound of running water"; and the
     second paragraph from "The people at the plywood table had become like a family to him" to "was now telling him to
     listen to her."
     **Claude's words:** "Lou closed his hand around the key."; "Elijah's eyes had filled."; "past Lou"; "It was close
     to noon."; "A grinder was going up at the shop."; "came up from the east field. Oak smoke drifted down off the roof
     behind him and settled over the compost he had turned that week. Farther off were the bell by the shed, which he
     had rung himself one Saturday before it was light, and the fence where Lou had told him about the sausage, and the
     pond. He was going to miss all of it terribly." ("terribly" is his); the joins in the misfits sentence ("They were
     ... who had ... and made"); "When Elijah could stand on his own, Lou let go."
     **Three changes to his words, each told to him:** "for the winter" for "to the festival" (Ch 26: she leaves "for a
     little while ... A few months"); "call Ruby" for "text Ruby" (Ch 37: "He had never called it."); "Go back to the
     Bear Flag, where this all started." for "Go back to where this all started." (CT: "I know that's cliched. Maybe we
     can improve it slightly.").
     **Moved, not changed:** Lou's "People leave ..." now follows "Well, I understand,"; the book's closing lines (the
     key, "I'll keep the stove going", Thanksgiving, "keeping score") stay after the hug, with the tag now "he said".
     Told to CT and left: he cries again at the gate at the end of the chapter, and Devendra's call still comes "while
     Elijah was still on the step". Context from CT, NOT for the page: "We also haven't established at all where his
     money's going to come from or what's going on with his mother as far as I know. So it really does seem pretty
     foolish for him to just leave." Check row 182 narrowed. Logged only.
360. **Chapter 39: he signed at the bank.** Item 16 of the list: "He couldn't take his name back off a page on a kitchen
     table." is left from a draft where the notary came to the kitchen; he signs at the bank (Ch 13). Now "... off a page
     at the bank." The list's fix, on CT's "use your fix on 16". CT's base text otherwise. Logged only.
361. **Chapter 12: four arms dance, two stay crated.** Audit item 5 (section B of the scene sheet audit): six arms are
     loaded, "all six" are lit at the launch, and in Chapter 15 "The two spare arms were still sitting on the cannery
     dock in their crates, never unpacked". "He could see them through the big roll-up door, all six, moving together"
     becomes "... all four, moving together". Claude's fix, on CT's "I agree with your leans on them" (28 Nov). CT's base
     text otherwise. Logged only.
362. **Chapter 36: the route boxes are packed the night before the route.** Audit item 13: the route runs on Tuesdays (Ch
     34) and the boxes were being packed "on the Wednesday of festival week". Now "He told Grace on the Monday of
     festival week, in the packing shed, a little before midnight." Claude's fix, on CT's "I agree with your leans on all
     four" (28 Nov); the sentence was Claude's (edit 215). Nothing else in the chapter names the day; the fire is still
     the last night of the festival. The calendar's row for the scene moved to Monday 25 October 2027 and its check now
     holds; the scene sheet's row 119 says Monday. Check row 227 narrowed. Logged only.
363. **Chapter 37: Lou's card.** Audit item 17 (no income is named for Elijah on the farm). CT, 28 Nov: "at the very end,
     let's have Lou give him some money that he's been setting aside just in case", with the lines; shown first, logged
     on his "Log Lou's card". It goes in the goodbye (edit 359), after "When Elijah could stand on his own, Lou let go."
     and before Lou pockets the key. 194 words in. **CT's lines:** "No, Lou. I can't take your money."; "It's your
     money, Elijah."; "What do you mean?"; "Well, when you didn't cash your paychecks for a long time, I was concerned
     that you were going to continue to be stupid. And unfortunately it looks like I've been right."; "Oh, come on, Lou.
     Really? Right now?"; "I don't mean about your emotions, Elijah. I mean about your finances. So I took a few hundred
     out of every paycheck you were supposed to get and put it in an account."; "There's [the amount] in there. That
     ought to get you through at least a little while. And I would recommend selling those arms before they lose too
     much more value. The new models are pretty cheap, so you're going to want to find a buyer before too long."; and
     the card with Elijah's name on it. **Claude's words and invented facts, each told to him:** "Out of his back pocket
     came a bank card, and he held it out."; "Lou turned the card so the name faced up. It said ELIJAH G. MADRONE." (the
     Appendix has Elijah Gaelen Madrone); "Reuben set it up off the forms you filled out for the checks. It's a payroll
     card. He says it's legal, and he made me read the pamphlet." (CT: "how did he open an account in his name? That's a
     mystery for you to solve. There's got to be, like, a legal way to do that"; an employer can issue a payroll card in
     a worker's name from his tax forms); "Elijah took it."; "forty-eight hundred dollars" (CT: "you can run the math";
     three hundred a month for the sixteen months of checks Chapter 39 counts; the book never states his pay). The
     closing tag is now "Lou slid the key". Not added: a scene where he starts cashing checks, because the book has it
     (Ch 27: the checks go uncashed in the notebook; Ch 39: "For this he cashed the newest one."). Told to CT and left:
     in Chapter 39 he still cashes a co-op check for the print shop. Logged only.
364. **Epilogue: who signs under whom.** Audit item 14. CT, 28 Nov: "Are we talking about Elijah signing, or are we
     talking about David signing? ... You get a little loose with your pronouns sometimes." "He came on Wednesdays, and
     some weeks he turned back a page to see if she'd been. Some weeks he signed right under her." becomes "Elijah came
     on Wednesdays, and some weeks he turned back a page to see if Melody had been. Some weeks he signed right under her
     name." Claude's fix, on CT's "use your fix on 14". CT's base text otherwise. Logged only.
365. **Chapter 21: the arms are not named in the shouse scene.** One of Claude's two lines in edit 296 that were flagged
     for saying too much and never ruled on (CT's sketch had only "ideas start forming in his mind"). Put to CT on 28 Nov
     with Claude's lean; CT: "Yes, I agree with all of them. Good choices." Out, a paragraph of its own between Marta's
     "She's the reason there's a drawing" and "Lou had come up from the beds to fill his water jug.": "Two orange robot
     arms were sitting in crates in Richard Praether's pole barn, doing nothing. An idea had started up in Elijah, and he
     let it run." Lou reads his face and asks; "good, bad ideas" stays a guess the reader can make (the arms are at
     Praether's since Chapters 17 and 18). 27 words out. Logged only.
     **Ruled on the same day and left as they are (CT, 28 Nov):** the other flagged line in edit 296, "Nobody had ever
     told him you were allowed to put them together." (kept: it says what he is seeing in the rafters); and the last
     smell call, the Thanksgiving coats (Ch 27): Elijah does not tell Grace what they bring back; the letter to Ma that
     night carries it.

366. **Chapter 0: the weather "seemed like it might never clear up".** CT, 28 Nov, reading V9: "The line [weather] that
     never really cleared up is a little too heavy-handed, because you're basically telling the whole rest of the story.
     [Weather] that seemed like it might never clear up." ("Whether" is dictation for "weather".) "Weather that never
     really cleared up." becomes "Weather that seemed like it might never clear up." CT's words. Check row 289 moved to
     the new words. In the published sample (Chapters 0 to 10). Logged only.

367. **Chapter 0: "what anyone might do".** CT, 28 Nov, reading V9 (page 22): "He did what you would do when you witness
     something. He did what anyone might do when they witness something." The last version is the line. "He did what you
     do when you witness something." becomes "He did what anyone might do when they witness something." CT's words. In
     the published sample. Logged only.

368. **Chapter 11: how the car factory finds him.** CT, 28 Nov, reading V9 (page 168): "How do they get Elijah's contact
     information? Called? Like they found his resume and called him from the number he had listed on it?" and "Why would
     they do that? Give it a better reason and a better connector". Claude's first draft (the hay bale videos as the
     reason) was wrong on the page and withdrawn: Trent wants the forecaster in the ads, and the launch party is full of
     "people ... who had squeezed his arm in February", one of them the woman with the cooling company (Ch 8, the
     coffee urn; Ch 12, the heart). CT: "Yeah the email makes sense." and "The woman yes." "Then some folks called about
     a car factory." becomes "Then the woman with the cooling company passed his email to some folks with a car factory,
     and they wrote." Claude's sentence, on CT's yes.
     Context from CT, NOT for the page: "She had seen his videos and thought Gus might like the chance to connect with
     Elijah. But that's backstory we can IMPLY not name explicitly. She thought her boss's boss might like the chance to
     meet the AGI guy, as he was always going off about that kind of stuff." (On the page she is "a founder of something
     to do with cooling", Ch 8, so no boss is named for her.) Logged only.

369. **Chapter 10: Ruby on the room.** CT, 28 Nov, reading V9: "I've paid a lot of money to be in what I thought was
     \"the room\" and it's a load of crap." Asked, he confirmed: "Yes, that's for Ruby's line in Chapter 10". On the fire
     escape, "I've been in the room. I paid a lot to get in the room." becomes "I've paid a lot of money to be in what I
     thought was 'the room,' and it's a load of crap." CT's words; single quotes inside Ruby's speech and a comma before
     "and" are the only marks added. The rest of the speech ("Everybody thinks there's a room ... It's eleven people who
     are scared of each other ...") is unchanged. In the published sample. Logged only.

370. **Chapter 12: why he won't go home.** CT, 28 Nov, reading V9, on "Not again. Not after what happened last time."
     (Claude's line, edit 152): "feels like a cop out. I want him to be more wracked with subtle psychological things
     that make more sense for his character". His beats: "connect it to Melody and how his family thinks he's greedy,
     and he's always been trying to prove them wrong, and also how he's trying to figure something out, bring something
     back, show his people that he's not crazy." Then, on a version Claude had cut too thin: "We need more of an
     explanation that readers can relate to, being accused of something by a family member and having it follow you your
     whole life, to the point where, even though it was never true, making it UNtrue becomes part of your personality."
     Shown and logged on his "Log it as edit 370". "Not again. Not after what happened last time." becomes:

     > If he came home empty, all he'd be doing there was eating her food.
     >
     > *Greedy little grub.* Somebody in his own family had called him that when he was a kid, and it had followed him
     > his whole life. If you have ever been accused of something by a family member, you know how that goes. It was
     > never true. But he had spent so many years making it untrue that it had become part of his personality. So he
     > slept in a truck, two hours from a porch light that was on for him. The plan was to figure things out first,
     > bring something back and show his people he wasn't crazy without taking any handouts. Elijah believed he was
     > living by his principles and that this was a good idea.

     CT's words: "accused of something by a family member", "followed him his whole life" (his "follow you your whole
     life"), "never true", "making it untrue", "become part of his personality", "figure this thing out", "bring
     something back", "show his people he wasn't crazy". The rest is Claude's wording. Claude's choices, told to him:
     Melody is not named (she is introduced in Chapter 13, and Chapter 14 reveals the voice was hers, at six); the
     storyteller turns to the reader; the truck and the porch light. Told to him and kept: Chapter 14 has "he had spent
     his whole life trying to prove them wrong". Logged only.
     Corrected in place, 28 Nov (the same chat): the checker flagged a run of "he" openers where the passage meets the
     shower paragraph, and Claude offered "The plan was to ...". CT: "But yes, I like your sentence. The plan was to
     figure things out first, bring something back and show his people he wasn't crazy without taking any handouts.
     Elijah believed he was living by his principles and that this was a good idea. And we can just leave that sentence
     like that." The last sentence of the passage is now his two, word for word ("handouts" answers his father's "Never
     take a handout", Ch 0). 134 words in, 8 out.

371. **Chapter 11: why he is broke, and the arguments at home.** CT, 28 Nov, reading V9: "In the $17 shower section,
     it's not clear why he's broke ... didn't he save his money? We can just say, like, no, he really didn't save much
     of his money. Like, he put some away, sure, for an emergency fund, but not enough. Like, we're all maybe a little
     overly optimistic with our finances when we're crushing it. He had to cancel a bunch of subscriptions and turn off
     a bunch of things and generally downsize to the point where he realized that if he didn't find another job, which
     he really didn't want to, that he was going to have to move back home. And that, at this point, didn't really seem
     like such a bad thing, right? Like, what's the worst that could happen? But ... we need to show that maybe ...
     with just a couple sentences, gets in those kind of classic arguments you get with your parents when you're an
     adult that moves back home." Placed in Chapter 11, where he gives up the apartment, so the reader knows before the
     shower. Shown first; logged on his "Okay, update the edits".
     (a) Before "He carried the amp down the stairs himself.":

     > The truth was he really didn't save much of his money. He put some away, sure, for an emergency fund, but not
     > enough. We're all maybe a little overly optimistic with our finances when we're crushing it. The savings were for
     > emergencies, and at some point he noticed he was the emergency. He canceled a bunch of subscriptions and turned
     > off a bunch of things and generally downsized, and it still came out the same: if he didn't find another job,
     > which he really didn't want to do, he was going to have to move back home. By then that didn't really seem like
     > such a bad thing. What's the worst that could happen?
     >
     > He let the apartment go in April. He carried the amp down the stairs himself.

     CT's words throughout; Claude's joins: "The truth was", "and it still came out the same:", "do", "By then". The
     book's "The savings were for emergencies ..." sentence is kept, after his emergency-fund line; "He let the
     apartment go in April." moved to follow.
     (b) Before "He was there a month before she looked at him over her glasses.": "They got along. They always had.
     But he was a grown man back in his old bedroom, and inside a week they were having the arguments everybody has with
     a parent at that age: how late he slept, the lights he left on, what time he came in." CT's beat; Claude's words,
     and the three arguments are invented. Logged only.

372. **Chapter 12: his whole life saying yes; he lets it ride.** CT, 28 Nov, reading V9 (page 188): "He'd spent 10 months
     saying yes to people on hours of sleep. That doesn't seem right. He'd spent his whole life saying yes to people when
     he would rather have just gone home and gone to sleep. Something about this should kind of make him feel really
     defeated on top of already feeling confused and defeated. And so he just decides to let it ride." Shown first;
     logged with Chapter 13 on his "I think we're pretty close to ready, but I think you can extrapolate out from this
     what I might want you to do." (a) "He'd spent ten months saying yes to people on four hours of sleep, and somewhere
     in there his body had stopped asking his permission." becomes "He'd spent his whole life saying yes to people when he
     would rather have just gone home and gone to sleep, and somewhere in there his body had stopped asking his
     permission. All those yeses, and this was where they had put him. That thought took the last of the fight out of
     him." CT's sentence, word for word; the book's "and somewhere in there ..." clause kept; the two sentences of defeat
     are Claude's. (b) "He'd sleep it off." becomes "So he decided to let it ride. He'd sleep it off." ("let it ride" is
     his). Check rows 325 and 329 moved. Logged only.
373. **Chapter 13: the pronoun openers, with four senses.** CT, 28 Nov, reading V9, over six screenshots of the chapter:
     "Whole lot of sentences that start with the pronoun he right here."; "this whole chapter has a whole bunch of the
     pronoun he starting a whole bunch of sentences."; "This is sparse, and that's good. I like it to be sparse, but
     we're still doing the thing where we start all these sentences with pronouns."; "Every single sentence in this
     paragraph starts with the pronoun he."; and "In these parts where we have repetition of pronouns, we could also
     include the other senses. You know, the sight, smell, taste, touch, sound of things." Counted by script: 109 of 416
     narration sentences opened with "He" (26%); after this edit, 72 of 409 (18%). Every change was shown to him in a
     before-and-after table first; logged on his "pretty close to ready ... you can extrapolate". Only openings and joins
     change; every fact and line of dialogue stays. All wording is Claude's. Several of the sentences reworded were CT's
     own dictated lines from edits 68, 69, 71, 74, 75, 153 and 154 (their check rows moved to the new words); they
     changed on his ask.
     Four senses added, each for something already on the page: the smell of wet concrete (Stockton), "The kitchen still
     smelled of the burned pot.", her hand "was warm, and it weighed almost nothing.", "The garage gave his voice back to
     him off the concrete."
     Left as they are, on purpose: "He didn't answer any of it. He put his phone away and went for a walk to go buy
     cigarettes." (CT: "such a fantastic way of showing his mood without telling his mood"); "He was tough. He could
     tough it out."; "He would listen to it later. He would listen to it a great many times."; the sobbing and "He went
     to bed that night crying, and he woke up the next morning crying."; "He asked her." / "He asked them, too."; "He did
     not take one bucket."
     The 35 rows:
     - "He decided not to go to the hospital." becomes "A hospital was out of the question."
     - "He left the lot with the windows down and the heater on, because he couldn't get warm. He had a quarter tank and no money." becomes "The Ranger left the lot with the windows down and the heater on, because he couldn't get warm. There was a quarter tank in it and no money in his pocket."
     - "He wasn't going to walk into her kitchen looking like this." becomes "Walking into her kitchen looking like this was more than he could stand."
     - "A man hosed off the sidewalk in front of a check-cashing place. A bus" becomes "A man hosed off the sidewalk in front of a check-cashing place, and the smell of wet concrete came in through the window. A bus"
     - "He was still in go mode." becomes "Go mode hadn't shut off yet."
     - "He watched them all the way to the corner. / He wanted that. He hadn't let himself want it in a while." becomes "His eyes followed them all the way to the corner. / He wanted that. It had been a while since he'd let himself want it."
     - "That was why. He had nothing to offer anybody right now but a truck and a list, and he knew" becomes "That was why. A truck and a list were all he had to offer anybody right now, and he knew"
     - "He left immediately. He didn't remember the drive." becomes "He left immediately, and afterward he couldn't remember the drive."
     - "Her right hand lay on the blanket where somebody had put it. Her mouth went down on that side." becomes "The right side of her mouth went down, and her right hand lay on the blanket where somebody had put it."
     - "She worked at it. He watched her go and get the word" becomes "She worked at it, and he watched her go and get the word"
     - "He asked what she would get back." becomes "Elijah asked what she would get back."
     - "It was not in the rack. It was on the back burner with" becomes "It sat on the back burner, not in the rack, with"
     - "He stood in her kitchen and looked. There were three cartons of milk in the refrigerator and two of them were open. Her reading glasses were in the bread drawer. His phone number was on the refrigerator door in her handwriting," becomes "The kitchen still smelled of the burned pot. Three cartons of milk were in the refrigerator, and two of them were open. Her reading glasses were in the bread drawer. The refrigerator door had his phone number on it in her handwriting,"
     - "He had seen it, and he had gone to Stockton" becomes "The signs had been right in front of him, and he had gone to Stockton"
     - "She was a woman who wrote the date" becomes "This was a woman who wrote the date"
     - "Her mail was in the drawer with the rubber bands." becomes "The mail was in the drawer with the rubber bands."
     - "He went in and sat down at the table. There was nobody to call." becomes "Inside, he sat down at the table. There was nobody to call."
     - "He got up and went down the hall and ran cold water over his face." becomes "Down the hall, he ran cold water over his face."
     - "He sat by the bed with the two pages and he told her all of it" becomes "Sitting by the bed with the two pages, he told her all of it"
     - "She looked at him the whole time. She understood that he was upset." becomes "She looked at him the whole time, and she understood that he was upset."
     - "patted his. / Then she looked past him" becomes "patted his. It was warm, and it weighed almost nothing. / Then she looked past him"
     - "He had been talking to that phone for a year. He had told it what was coming and how it was going," becomes "That phone had heard him talk for a year. It had heard what was coming and how it was going,"
     - "He had never asked them for one thing." becomes "In all that time he had never asked them for one thing."
     - "He did not do it well. He said his mother had had a stroke. He said what a room cost. He said, "I don't know how to ask this. I need help." He put up a link and went back upstairs." becomes "He did not do it well. The garage gave his voice back to him off the concrete. First came the stroke, then what a room cost. "I don't know how to ask this," he said. "I need help." The link went up, and he went back upstairs."
     - "He finally read the second half on a stranger's post." becomes "A stranger's post was where he finally read the second half."
     - "He couldn't bring himself to answer these, but" becomes "Answering these was more than he could manage, but"
     - "He only needed to read that one once." becomes "Once was enough for that one."
     - "He sent Tulsa her twenty back, and the elevator man his ten." becomes "Tulsa got her twenty back, and the elevator man his ten."
     - "He got the phone out and scrolled to ruby, lower case. A million dollars, at an elevator. He could call and say he had changed his mind. He scrolled past it to Gus, and to David, and back up to ruby, and sat there with his thumb over the screen." becomes "The phone came out, and he scrolled to ruby, lower case. A million dollars, at an elevator. One call, and he could say he had changed his mind. His thumb went past it to Gus, and to David, and back up to ruby, and stayed there over the screen."
     - "He had the sale date and the amount owing and the taxes, which were also behind. He had a number for" becomes "In the folder were the sale date and the amount owing and the taxes, which were also behind. There was a number for"
     - "He thought about it for the length of time it had taken the notary to find her stamp." becomes "The thought lasted about as long as it had taken the notary to find her stamp."
     - "He could not make it make sense." becomes "It would not make sense."
     - "He just stood on Main Street, and his best friends banged the doors of the van shut and drove off." becomes "His best friends banged the doors of the van shut and drove off, and he just stood on Main Street."
     - "He looked up. He saw Elijah through the glass, under the neon bear. He stopped wiping." becomes "He looked up and saw Elijah through the glass, under the neon bear. The rag stopped."
     - "He could not have slept in sight of that barn." becomes "There was no sleeping in sight of that barn."
     Logged only.

374. **Chapter 13: the smell of tobacco outside the Bear Flag.** CT, 28 Nov, reading V9 (page 215), as his example of
     the method: "Instead of saying on this page there were two men smoking out front, we could say something like, the
     smell of tobacco, right? To change the word from just smoking or cigarettes to use a different word that we haven't
     used in the recent history of the book. You know, we're trying to add some texture, add some variety. The smell of
     tobacco as he approached was comforting." "There were two men smoking out front. He recognized one of them: Pruitt,
     from the tire shop, ..." becomes "The smell of tobacco as he approached was comforting. Two men were out front, and
     one of them was Pruitt, from the tire shop, ..." The first sentence is CT's, word for word; the second is Claude's
     join (it also takes out a "He" opener). "Tobacco" and "comforting" appear nowhere else in the book. Pruitt's
     cigarette, two lines on, stays. Logged only.

375. **Chapter 14: "something he never imagined", and "He blocked her." on its own line.** CT, 28 Nov, reading V9 (page
     227), typed as two lines: "Then he did something he never imagined he'd ever have done in his life. / He blocked
     her." "He did something then that he had never done in his life. He blocked her." becomes those two sentences,
     the second a paragraph of its own. CT's words, word for word. Logged only.

376. **Chapter 15: the street is peaceful; critters and contrast; the raccoons.** CT, 28 Nov, reading V9 (page 235), typed:
     "I think it would fit to say" and three paragraphs, placed after "Nobody was there because they loved small spaces."
     and before "At night, in the cab, he applied for jobs ...":

     > It really wasn't that scary out there on the street. Folks had always warned him, but honestly, it was kind of…
     > peaceful.
     >
     > Besides the occasional whacked-out wingnut, most of what Elijah saw out there were critters and contrast.
     >
     > If you've never seen it, there is a certain kind of poetic juxtaposition between the nicely trimmed hedges along
     > private property lines and the utterly ungovernable raccoons that live in the sewers beneath them.

     CT's words, word for word; the only marks changed are the ellipsis character and a capital on "If". "Wingnut" is
     now in the book four times (Ch 15, 17, 21, 27); told to him. 72 words in. Logged only.

377. **Chapter 15: the insurance policy comes back.** CT, 28 Nov, reading V9 (page 237), after asking "When and where do
     we show Elijah getting the arms and then storing them?": "We need a callback to that moment here". Where he turns
     down the scrap yard, after "he'd seen what two of those could do.": "Back at the cannery he had called them his
     insurance policy, something to stand on if the floor went out. Well, the floor was out." Claude's two sentences,
     shown first; the first repeats Chapter 11's phrase ("The two spares would be his insurance policy, something to
     stand on if the floor went out."). CT: "log the callback". 25 words in. Logged only.
378. **Chapter 15: "He never told anybody that part." out.** CT, 28 Nov, reading V9 (page 239): "Remove 'he never told
     anybody that part'". "He still made videos, too. He never told anybody that part. The app paid him ..." becomes "He
     still made videos, too. The app paid him ...". 6 words out. Logged only.

379. **Chapter 15: no crypto.** CT, 28 Nov, reading V9 (page 240): "Take out mention of crypto. Anywhere in the book. NO
     CRYPTO. substitute a gambling thing". The book had one mention: "A supplement company wrote to him, and a crypto
     thing, and a man who sold buckets of freeze-dried food." It becomes "... and a gambling thing, and a man ...".
     Searched the whole built book (crypto, bitcoin, blockchain, coin, token, NFT, web3): nothing else. Left, and told to
     him: Tyler's "does it like break cryptography?" at the Riemann dinner (Ch 27, CT's scene, edit 229), which is about
     codes and bank accounts, and "the coin slot" of Chapter 2, a coin-operated machine. Rule for the book from here:
     no crypto. Logged only.

380. **Chapter 15: the number he didn't want to acknowledge.** CT, 28 Nov, reading V9 (page 245): "Into a number he
     didn't really want to acknowledge. it just felt too surreal." "Two hundred followers had turned into a number he
     didn't look at." becomes "Two hundred followers had turned into a number he didn't really want to acknowledge. It
     just felt too surreal." CT's words. Logged only.

381. **Chapter 15: "fate really is cruel to everyone".** CT, 28 Nov, reading V9 (page 252): "Right here we have an
     opportunity to write \"God, fate really is cruel to everyone isn't it?\" / \"Sure,\" the old man said, \"if you want
     to look at it that way.\" / Elijah can be a bit confused and irritated. He didn't even ask for this conversation,
     why was the old man arguing with him?" Placed where his screenshot shows, after the old man buttons his wife's
     picture back into his pocket and before "So how come you haven't eaten today?":

     > "God, fate really is cruel to everyone, isn't it?" Elijah said.
     >
     > "Sure," the old man said, "if you want to look at it that way."
     >
     > Elijah was a bit confused, and irritated. He hadn't even asked for this conversation. Why was the old man arguing
     > with him?

     CT's words; "Elijah said" and the tense of his note are the only things added. It is the first "fate" in the
     chapter, ahead of the old man's line about signs (shown to CT, not logged yet). 47 words in. Logged only.

382. **Chapter 15: one email from Grace, read on Tuesday and answered on Saturday; fate.** CT, 28 Nov, reading V9, in five
     messages: "This needs to change because the reply to the email is what changes his fate"; "It needs to be more
     clear that this is fate. I want Elijah to hesitate on replying to the email until after the conversation with the
     old man, and have him start drafting a response, but think himself out of it. \"They don't want someone like me,\"
     he thought, \"I'll just give them problems.\" Then the conversation with the old man has a line like \"The Universe
     gives you signs every day. It's up to you whether or not you want to listen.\""; "By the end of the week it would
     be $4 and a sleeve of crackers."; "Are there two instances of the email in the story? fix that please"; and, shown
     the plan, "I agree with your choices and I want you to name the coop I don't care what it's called. Something cutesy
     like \"Blue Lemon\" coop or something like that".
     The book had two messages from Grace in this chapter: a message on his page (read on the Tuesday, not answered) and
     an older April email (found on the Saturday, after the food bank, and answered). Now there is one email.
     (a) **Tuesday.** After the lien notice he logs back in; "His email had eleven hundred unread, give or take, and most
     of them were people who wanted something. One was from a name he didn't know. / Grace Lane. / He didn't know why he
     stopped on it. Most people never do, at moments like that. But something told him to open it, so he did." Then the
     one email, made from both messages with no new sentence: "Mr. Madrone, / You don't know me. I'm going to be honest
     ... / I saw what you did ... like a casserole. / But now I see ... They both come to dinner Friday. / Are you
     familiar with solarpunk? ... build it in real life. / If you're interested, there's a cot ... a bunch of land. And we
     have an equipment shed ... We just have the room. / How do we work together? I want to pay you. We would like to
     extend a formal invitation ... the spot is yours. / Looking forward to working with you, / Grace Lane". He reads
     it; "His thumbs got two lines into a reply anyway. *They don't want someone like me*, he thought. *I'll just give
     them problems.* The two lines came out again, the phone went face down on the dash, and he didn't answer." (the
     thought is CT's; the rest of that is Claude's). "By Thursday it was four dollars and a sleeve of crackers. He ate
     the crackers." becomes CT's "By the end of the week it would be four dollars and a sleeve of crackers."
     (b) **The old man**, as he gets up: "The Universe gives you signs every day. It's up to you whether or not you want
     to listen." (CT's line) before "If you spend all your time focused on what you can't do ...".
     (c) **Saturday, after the food bank** (the old man comes on Friday afternoon; the food bank is the next day). "*Focus on the people that say yes*, an old man had told him. It's up to you
     whether or not you want to listen. / The phone was face down on the dash, where it had been since Tuesday. Her
     email was still open." (Claude's joins), "Elijah took a breath and read the email again, waiting to feel different."
     (the book's), then CT's dictated passage, word for word: "He didn't know why exactly, but something about this one
     caught his attention. Elijah felt it in his chest, the same feeling that told him to join the band, to call his
     mother when something felt wrong, and to say no to the golden handcuffs. / The @ of the email said
     bluelemoncoop.com. Elijah did a quick search and, sure enough, it looked like a real place. / There on the homepage
     was a group of people looking as friendly as they were granola. One young woman caught his eye immediately.
     Remarkable beauty wrapped in the garb of a deadbeat mechanic. / *I bet she thrifted all that*, he thought. For the
     first time in a while, he smiled. / For whatever reason, or set of reasons, he decided to reply."
     **Out, each told to him first:** "Hi Elijah." (the salutation is "Mr. Madrone,"); "It has been an absolute pleasure
     watching you online. Everyone here at the farm agrees: you get it." (against "Half the table thinks you're right";
     the audit's item 7); the free-guac paragraph and "Then, down in April, a name he knew now."; "She had been saying
     yes to him since spring. He just hadn't been looking."; "He didn't answer right away ... didn't have anything left
     to be."; "Inside his chest was that same little voice that told him to join Crop Dust ..."; "He started typing his
     reply."; "He ate the crackers." (which also settles the audit's item 9). Several of these were CT's own lines from
     edits 100 and 159.
     **Invented, on his word:** the co-op's name, Blue Lemon, from his example; it appears only in the address
     "bluelemoncoop.com". The book still calls the place "the co-op" and "the farm" everywhere else.
     **Still true elsewhere:** the squash message in his requests stays unopened (Ch 17's "her message on his page" is
     that one); Tyler finding his email address (Ch 16); "Grace's first email" (Ch 26); "I wrote to you, Elijah" (Ch 36).
     Told to him: "to call his mother when something felt wrong" sits against Chapter 13, and Grace's answer an hour
     later is still a second invitation. Check rows 100, 159, 197 and 304 narrowed; the italic list for the email
     rewritten. Net 9 words out. Logged only.

383. **Chapter 15: his reflection after Grace's reply set in roman.** CT, 28 Nov, reading V9: "We got a formatting error
     here where the email text and his reflection on it are both italicized for some reason. move his reflection to a
     new paragraph with a line break (no stars)". Found by checking the italics of every paragraph around the messages
     in the built .docx: after Grace's reply ("P.S. Eat something first. It's two days of driving and you look thin."),
     the paragraph "There was something about the way she asked that reminded Elijah of the truth he had seen in the eyes
     of the woman from the conference. As burned and cautious as he was, something in him felt a tug." (CT's, edit 84)
     was in italics. It was already a paragraph of its own; it is now roman. The words do not change. A blank line with
     no stars is not something the build has (an empty paragraph prints as the scene-break stars); told to him. No
     other narration paragraph in the book is fully italic. Logged only.

384. **Chapter 14: the thirty years, with the body in it.** CT, 28 Nov, reading V9 (page 228): "A little bit too much
     pronoun repetition on this page and not enough physical / emotional imagery". Shown first; logged on his "Please
     log all the edits in the appropriate places" at the close. In the paragraph "The phone was quiet, and the quiet let
     everything else in ...": "over a piece of cake" gains ", with the frosting still on his thumb"; "just to watch him
     try" gains ", and the heat coming up in his face while he tried"; "He had heard every one of them from people ..."
     becomes "Every one of them had come from people ..."; "He gave away the bigger piece. He picked up the tab. He
     played every wedding and said sure to every request, and he learned to read a room ..." becomes "The bigger piece
     went to somebody else after that, every time. The tab was his before anyone could reach for it. Every wedding got
     played and every request got a sure, and along the way he learned to read a room ..."; and the next paragraph opens
     "His face was hot now, the same as on the bus." before "And here he was, in a truck under a tree ...". Five "He"
     openers out. Claude's wording; the frosting, the heat in his face and "after that, every time" are invented. Kept
     exactly: "Everything he had ever done to be liked, he had done to be anything but that." 41 words in. Logged only.
385. **Chapter 15: the Chipotle notification.** CT, 28 Nov, reading V9 (page 261), on the old "he hadn't checked his email
     in a while. Months, maybe." (already out since edit 382): "This feels like a continuity error and contradiction ...
     He should maybe feel pulled toward checking it for some reason like he gets a notification about Chipotle rewards?"
     On the Saturday, after the old man's words come back to him, "The phone was face down on the dash, where it had
     been since Tuesday. Her email was still open." (Claude's, edit 382) becomes "The phone buzzed on the dash. He turned
     it over. Chipotle wanted him to know he had enough points for free guac. / Behind the notification, her email was
     still open." CT's idea, Claude's wording, shown first; logged at the close on his word. It is the "sign" the old
     man has just told him about, and it brings back the free guac of the paragraph edit 382 took out. Logged only.

386. **Chapter 15: the call warms the stove in his heart.** CT, 28 Nov, reading V9 (page 267), typed: "There was a
     certain sense of familiarity right away. If you'd asked Elijah to explain it, he couldn't. But something about that
     call warmed a corner of the stove in his heart that hadn't been lit in a hot minute." Placed as a paragraph of its
     own after the video call with the kitchen ("... and nobody was performing for anybody.") and before "He liked
     them. That was most of it." CT's words, word for word. "A hot minute" is also in Chapter 17 (his, edit 90). 40
     words in. Logged after the close of the final review chat. Logged only.

387. **Chapter 15: his thought in italics, and "know a good mechanic".** CT, 28 Nov, reading V9 (page 270): "This
     thinking needs to be italicized. Figures, / I hope they know a good mechanic." The chapter's last line, "Figures, he
     thought. I hope they have a good mechanic." (CT's, edit 188), becomes "*Figures*, he thought. *I hope they know a
     good mechanic.*": the two thoughts in italics, "he thought" in roman, and "have" becomes "know". Checked in the
     built .docx. Check row 188 moved to the new word. Logged only.

388. **Chapter 16: "Mr. Spreadsheet" the first time.** CT, 28 Nov, reading V9 (page 274 on): "First time she says
     \"spreadsheet\" she needs to say \"Mr. Spreadsheet\"". Marta's first use, in her speech at the plasma table: "That's
     not a limitation, spreadsheet. That's the load-bearing wall." becomes "That's not a limitation, Mr. Spreadsheet. ..."
     Every later use stays "spreadsheet". CT's words. Logged only.

389. **Chapter 16: Marta's "Three", as a question.** CT, 28 Nov, reading V9: "Three You really drove all the way up
     here to tell me a machine is going to take everybody's job? Seriously?" "\"Three. You drove up here to tell me a
     machine is coming for everybody's job.\"" becomes "\"Three. You really drove all the way up here to tell me a machine
     is going to take everybody's job? Seriously?\"" The rest of her speech is unchanged. CT's words. Logged only.

390. **Chapter 16: Grace's skin.** CT, 28 Nov, reading V9: "Grace needs to have dark olive skin, not dark dark, like
     medium dark, the way coffee looks when you add too much cream". Where Elijah first sees her, at the trailer hitch:
     "She was a dark-skinned woman in her thirties, in rubber boots and a canvas coat with an apron under it, with a dark
     braid coming apart down her back." becomes "She was a woman in her thirties with dark olive skin, the way coffee
     looks when you add too much cream. She had on rubber boots and a canvas coat with an apron under it, and a dark
     braid was coming apart down her back." "dark olive skin" and "the way coffee looks when you add too much cream" are
     CT's; the split into two sentences is Claude's. It is the only place the book gives her skin. For the character
     notes: medium dark, not very dark. Logged only.

391. **Chapter 16: "You actually came through."** CT, 28 Nov, reading V9 (page 280): "You actually came through." Grace's
     first words to him, "\"Oh,\" she said. \"Oh, shit. You came.\"", become "\"Oh,\" she said. \"Oh, shit. You actually
     came through.\"" CT's words. Logged only.

392. **Chapter 17: "the situation in about six lines".** CT, 28 Nov, reading V9 (page 285): "He had told her the
     situation in about six lines, and" (his message stops there; the rest of the sentence stands). "He had told her in
     six lines, and she let the six lines be all of it." becomes "He had told her the situation in about six lines, and
     she let the six lines be all of it." CT's words. Logged only.

393. **Chapter 17: "What, you want something to be wrong?"** CT, 28 Nov, reading V9 (page 286): "What, you want something
     to be wrong?" Grace's answer to "Is this too good to be true?", "\"What? You want something?\"" (his, edit 231),
     becomes "\"What, you want something to be wrong?\"" CT's words. Logged only.

394. **Chapter 17: why he lies about the arms.** CT, 28 Nov, reading V9 (page 288), typed: "And he had known these people
     for all of 4 days. He wasn't about to trust anybody with a secret that big, at least, not right away. / Not after
     everything he's already been through." "... and he had known these people four days." becomes "... and he had known
     these people for all of four days. He wasn't about to trust anybody with a secret that big, at least, not right
     away." and, as a paragraph of its own, "Not after everything he'd already been through." CT's words; "4" in words
     and "he's" to "he'd" for the tense are the only changes. 26 words in. Logged only.

395. **Chapter 17: "She dropped the subject."** CT, 28 Nov, reading V9 (page 288): "\"She never asked about them again\"
     change to \"she dropped the subject.\" / But she didn't keep her mouth shut about it." "Grace said she was sorry.
     She never asked about them again." (Claude's, edit 234) becomes "Grace said she was sorry. She dropped the subject.
     But she didn't keep her mouth shut about it." CT's words. It leads straight into "Lou found him on the pump house
     steps that evening. / \"Grace says your arms went at a lien sale,\" Lou said." Grace still believes the arms are
     gone until Chapter 34 (edit 234); nothing on the page has her ask about them after this. Check row 234 narrowed.
     Logged only.

396. **Chapter 17: the desk arm at the hardware store; he decides to ask Lou; the flatbed to Praether's.** CT, 28 Nov,
     reading V9 (pages 289 to 291), in three messages. (1) "He hadn't meant to ask anybody but sometimes the twists and
     turns of life had different plans. (I want the kid to be excitedly sharing a video about tabletop manufacturing
     with his homie, look up online a small robot arm that fits on top of a desk. I know they exist)". (2) "the
     connection is that Elijah will be suddenly filled with an idea, and he'll just ask. He just blurted it out." (3)
     "This falls flat to me. Why would Elijah say he didn't trust anyone and then in just a few pages later ask Lou for
     help? There's no reason, no bridge here, no demonstration of what Elijah is thinking feeling experiencing or
     smelling. He should think \"well, if things don't work out, or if I break something, at least I'll have some way of
     paying these people back.\" Then he decides to ask Lou for help. Lou comes up with the plan, asks one of the
     families on the farm if he can borrow their flatbed, and then off they go to retrieve the arms and store them in
     Old Man Praether's barn. It felt like a scene from a movie, but at this point Elijah had experienced enough of those
     that this really didn't phase him. What is even happening, he thought, looking at the scenery moving by the
     passenger side window of the flatbed and smelling the crop fields as they passed by (awkward phrasing, please
     improve). Then Lou and Elijah make small talk in the cab, and eventually roll up on Praether's land. Lou and
     Praether go way back, Elijah finds out, back to when Lou first arrived in the state many years ago. Don't go into
     detail and don't write dialogue ... Praether, who comes out on his porch looking like he's straight out of the
     bayou. Overalls, checkered shirt, classic look. I must be dreaming, Elijah will think, there is no way this is
     really happening. But happening it was. Then dialogue, which should already be written". Shown twice; logged on his
     "yes, log the edits. You don't need to ask permission to log edits".
     The stretch now runs: the hardware store ("The kid at the register had a laptop open on the counter, turned so his
     homie could see it. On the screen a robot arm about the size of a desk lamp was picking up a block and setting it
     down." / "\"Dude. It's a hundred bucks in parts,\" the kid said. \"You print the rest yourself. This guy's running a
     whole little assembly line off his desk.\"" / "... Watching the little arm work, he was suddenly filled with an
     idea. He hadn't meant to ask anybody, but sometimes the twists and turns of life had different plans. He just
     blurted it out."); Tyler's answer, unchanged; "Elijah carried the name around for a day. He had meant to trust
     nobody with this. But Lou already knew, and Lou had put up his own money without saying why." / "*Well*, he
     thought, *if things don't work out, or if I break something, at least I'll have some way of paying these people
     back.*" / "He decided to ask Lou for help." / "Lou came up with the plan. He knew a man outside Stockton with a
     baler that needed to come north anyway, and the crates could ride up with it. One of the families on the farm had a
     flatbed, and Lou asked if he could borrow it. Lou said he'd have a word with Richard Praether first. Then the two
     of them drove out to ask the man together." / "It felt like a scene from a movie, but at this point Elijah had
     experienced enough of those that this really didn't faze him." / "*What is even happening*, he thought. The county
     road slid by outside the passenger window of the flatbed, and the smell of turned fields came in through the
     vents." / "He and Lou made small talk in the cab. Lou and Praether went way back, it turned out, to when Lou first
     arrived in the state many years ago."; the yard paragraph, unchanged; "They left the flatbed by the mailbox. Lou
     leaned on the horn until a man came out on his porch. He stopped where he could see the road and both of them at
     once. He was seventy or so, and he looked like he was straight out of the bayou: overalls, a checkered shirt, and a
     white beard he had plainly cut himself."; and, after the burn barrel, "*I must be dreaming*, Elijah thought. *There
     is no way this is really happening.*" / "But happening it was." Then the dialogue as it was.
     **CT's words:** the twists-and-turns line, "suddenly filled with an idea", "He just blurted it out", the thought
     about paying these people back, "He decided to ask Lou for help", "Lou came up with the plan", the movie line
     ("phase" spelled "faze"), "What is even happening", the small talk and "went way back ... when Lou first arrived
     in the state many years ago", "straight out of the bayou", overalls and the checkered shirt, "I must be dreaming
     ... no way this is really happening", "But happening it was." **Claude's:** the laptop turned toward the homie, the
     arm "about the size of a desk lamp" and the kid's two lines; "Watching the little arm work,"; the bridge ("Elijah
     carried the name around for a day ... without saying why."); "and the crates could ride up with it"; "The county
     road slid by ... the smell of turned fields came in through the vents." (his "awkward phrasing, please improve";
     early March, so turned dirt, not crops); "it turned out,".
     **The desk arm is real and fits the date** (the scene is March 2025): the SO-100, an open-source arm to 3D-print,
     about $100 in parts, from Hugging Face and The Robot Studio, October 2024 (TechCrunch, 28 Apr 2025,
     https://techcrunch.com/2025/04/28/hugging-face-releases-a-3d-printed-robotic-arm-starting-at-100; CNX Software, 30
     Dec 2024, https://cnx-software.com/?p=143011; https://github.com/TheRobotStudio/SO-ARM100). No brand is named on
     the page. The kid's "whole little assembly line" is his hype.
     **One collision, resolved and told to him:** his beat has them "retrieve the arms"; Praether's dialogue, which he
     said to keep, has "So you're going to have them shipped up here?" and "They'll be here on Wednesday." So the arms
     still come north with the baler, and the flatbed ride is the trip to ask Praether. **Out:** "the kid ringing it up
     had a laptop open under the counter with the sound off. He was teaching himself something between customers."; "He
     asked him."; "Getting them north was the easy part. Somebody had a flatbed, because up there somebody always had a
     flatbed"; the Ranger on this trip; Praether's canvas coat; Elijah at the horn (Lou drives). Check row 234 narrowed.
     245 words in, net. Logged only.

397. **Chapter 17: the crates go to the barn on the flatbed.** CT, 28 Nov, reading V9 (page 296), settling the collision
     noted under edit 396: "The arms arrive on time, because they're shipped up, but they are delivered to a separate
     location where Elijah and Lou put them on the flatbed and take them to Praether's barn". "The arms arrived on time.
     Elijah canceled the storage unit, and Lou helped him put the arms in the barn." becomes "The arms arrived on time.
     They came north with the baler and were dropped where the baler was going, a place on the other side of Ardell.
     Elijah and Lou put them on the flatbed and took them out to Praether's barn. Canceling the storage unit took
     Elijah two minutes on his phone, and it felt like setting down something heavy." CT's beat; Claude's wording (the
     last sentence gives the run of steps a feeling, his method; the checker had flagged three flat steps). Invented: that the drop is where the baler was going, on the other side of Ardell
     (no place is named). It fits what follows: the loader, and "a tie-down let go with a bang". Check row 230 and the
     knowledge sheet's quote moved to the new words. 39 words in. Logged only.

398. **Chapter 17: Lou's "ol' servant's heart".** CT, 28 Nov, reading V9 (page 297): "You always want to help is out of
     place here. They barely know each other at this point. \"You're a helper, you've got the ol' servant's heart." At
     the barn, Lou's "I know you want to help. That's why I like you. You just always want to help. But this is
     something ..." becomes "I know you want to help. That's why I like you. You're a helper, you've got the ol'
     servant's heart. But this is something ..." CT's words. Told to him: Rosa says "heart of a helper" to Elijah at
     Thanksgiving (Ch 27) and Lou says "Your heart is in the right place" (Ch 35); the three are far apart and read as
     the farm seeing the same thing in him. Logged only.

399. **Chapter 17: the Sunday calls, said plainly.** CT, 28 Nov, reading V9 (page 298): "he told the radio about his week?
     Confusing. he told his ma about his week and got back nothing but the sound of the radio and a half-sleepy
     \"Barry?\" With a now-familiar heaviness in his heart, he told her he loved her and got off the phone." "He told the
     radio about his week." (his own line, edit 89) becomes "He told his ma about his week and got back nothing but the
     sound of the radio and a half-sleepy \"Barry?\" With a now-familiar heaviness in his heart, he told her he loved her
     and got off the phone." "The co-op let him be." stays. CT's words, word for word. Check row 89 moved. 32 words in.
     Logged only.

400. **Chapter 17: "One of those Sundays".** CT, 28 Nov, reading V9 (page 298): "The second Sunday is confusing, The
     FOLLOWING Sunday is better, but it's even less confusing to make it the same Sunday for continuity sake". The
     paragraph before is about every Sunday ("On Sundays at 9:40 he sat on the pump house steps ..."), so there is no
     single Sunday to be "the same" as; "The second Sunday a man he didn't know came up the gravel ..." becomes "One of
     those Sundays a man he didn't know came up the gravel ...", which ties it to the calls just described and drops the
     count. Claude's wording of his ask; told to him. The scene sheet's date note for scene 43 updated. Logged only.

401. **Chapter 17: Lou tells Marta to wait.** CT, 28 Nov, reading V9 (page 300): "Can we add a conversation where Lou
     tells Marta and others to wait, let him bloom in his own time? \"You can't force a flower to bloom,\" Lou said,
     \"and the ones most worth waiting for sometimes take the longest.\"" Placed in his first three days, among the
     voices he hears through the wall of the kitchen trailer, after "Do you actually believe he's just some guy who made
     a video or two?" and before "He had a cot in the room over the pump house.":

     > "He swept my floor till dark and never once asked what came next." That was Marta. "What's he waiting for?"
     >
     > "You can't force a flower to bloom," Lou said, "and the ones most worth waiting for sometimes take the longest."
     >
     > "We'll see," Marta said.

     Lou's line is CT's, word for word. Marta's two lines are Claude's: the first from the page (Ch 16: "He swept until
     the sun was low"; "He didn't want to be the one to ask what happened after."), the second her "We'll see" (Grace,
     Ch 16: "That's her yes."). It stays on Elijah's side of the wall, so no new scene away from him. Told to him: later
     in the same chapter Lou says to Grace, "He will play when he's ready. We cannot force the music out of him." (his,
     edit 108), the same thought about the amp. 44 words in. Logged only.

402. **Chapter 17: Lou's nephew and the tower computer.** CT, 28 Nov, reading V9 (page 301): "Cheaper than my wife's
     nephew is confusing, add a line about video games and a tower computer. \"he's got this big ass tower computer
     that chugs electricity like it's free.\" Elijah remembered his own tower computer and the $2000 electrical bill,
     and winced. Almost nobody at the table noticed, but Lou did. \"Let's change the subject, tell us about AGI.\""
     After "That's cheaper than my wife's nephew." Lou goes on: "All he does is play video games. He's got this big ass
     tower computer that chugs electricity like it's free." Then: "Elijah remembered his own tower computer and the
     $2,000 electrical bill, and winced. Almost nobody at the table noticed, but Lou did." / "Let's change the subject,"
     he said. "Tell us about ASI." Mine: "All he does is play video games." (the video-game line he asked for), the tag
     "he said", and ASI for AGI, because Elijah has just defined AGI seven lines up and his next line is "ASI is a
     hand that's better than every hand who ever lived." The bill on the page is $2,011.46 (Ch 5). Flagged to CT.

403. **Chapter 17: "a bullshit horse ranch".** CT, 28 Nov, reading V9 (page 303): "Imaging you run a bullshit horse
     ranch. The foul language is what Denny likes, we don't need to say it, it's implied." "Imagine you run a horse
     ranch." is now "Imagine you run a bullshit horse ranch." Denny's "I like him already" stays as it is, with no
     line saying why. His word; "Imaging" read as "Imagine" (dictation). One word in.

404. **Chapter 17: "Who raised the horses? We did."** CT, 28 Nov, reading V9 (page 305): "Add \"who raised the
     horses? We did.\"" Put in Denny's answer, after he puts both hands on the table and before "We're the ones who
     just built the flying car." His words; the place is mine. Six words in.

405. **Chapter 17: "The real fight" out; Grace's aside about Curtis.** CT, 28 Nov, reading V9 (page 306): "this part is
     confusing. Real fight? Where? Maybe there's just tension in the room? We could see it? Grace might have an aside
     to Elijah where she leans in and he feels his face get a little warm. \"he really means well, he does, but he's
     just...\" Grace watched Curtis (do something offputting but subtle), \"He's just...in a world of his own. We
     appreciate him.\" She looked back at Elijah and delivered the next sentence with well-meaning empathy, but it
     just felt to Elijah like another condescension. (You can write the way it sounds in more subtle subtextual
     language \"We appreciate all sorts of unusual people around here.' Unusual people. So that's what they thought
     of him."
     (a) "The real fight started over something small. / The man with the gray ponytail was Curtis Cudworth." is now
     "The man with the gray ponytail had kept his glass on the table. His name was Curtis Cudworth." (mine: the glass
     he doesn't raise to Denny's toast is the tension, seen).
     (b) After "After that night it was a rule." and before Elijah's "reasonable middle": Grace leans in close and he
     feels his face get a little warm; "He really means well, he does, but he's just…" She watches Curtis lift one
     corner of his phone, look under it, and lay it back down. "He's just… in a world of his own. We appreciate him."
     / She looked back at Elijah, and the voice she'd used for Curtis didn't change. / "We appreciate all sorts of
     unusual people around here." / *Unusual people.* / So that's what they thought of him.
     Grace's three lines, "Unusual people." and "So that's what they thought of him." are his. Mine: Curtis peeking
     under the phone Grace just had him put face down (his "offputting but subtle"), and "the voice she'd used for
     Curtis didn't change" for the condescension he asked to have shown, not named. "Unusual people." is a thought,
     so italic (rule of edit 387). Grace is in the next chair (the page says so at the forearm, later in the scene).

406. **Chapter 17: Lou tries to cut the tension.** CT, 28 Nov, reading V9 (page 310): "Lou will try to cut the tension
     here, and say something like \"Denny, you live on a farm. You're not going to go hungry.\" Lou chuckled trying to
     get others to laugh along with him, but only a few did." After Denny's "I need an answer that doesn't end with me
     starting over hungry.": "Denny, you live on a farm. You're not going to go hungry." Lou chuckled, trying to get
     others to laugh along with him, but only a few did. / The dog moved under the table. His words. Out, because it
     was the same laugh told a second time and it said the table breathed, which his beat says it did not: "Somebody
     laughed, once, the kind that lets everyone breathe." (my call; flagged to CT). The senses data's sound for the
     scene moves to Lou's chuckle.

407. **Chapter 17: seconds, and the table starts talking again.** CT, 28 Nov, after edit 406: "They relax a little and
     latch on to the opportunity to chill. \"Does anybody want seconds?\" Someone female should ask as they get up, and
     then crosstalk begins because someone else says yes, I'll come with you and a new conversation pod breaks out".
     After Lou's chuckle and before the dog: A woman near the middle of the table stood up with her plate. "Does
     anybody want seconds?" / "Yes, I'll come with you," somebody said, and a chair scraped back. Around the two of them
     people started talking again, about the cornbread, about anything. The two spoken lines are his. Mine: the woman
     is not named (Wren is not introduced until Chapter 20, and Grace, Marta and Priya are each busy on this page),
     the plate, the chair, and the cornbread (on the table since "They got to him before the cornbread did").

408. **Chapter 17: how he goes to bed after the first dinner.** CT, 28 Nov, reading V9: "Went to bed feeling full, with
     the light of this new community pushing away at the darkness that had invaded his heart." "A chuckle came over
     him and he went to bed that night feeling a little bit lighter." (his line of edit 104) is now "A chuckle came
     over him and he went to bed that night feeling full, with the light of this new community pushing away at the
     darkness that had invaded his heart." His words; the last version is the line. "A little bit lighter" is out so
     "lighter" and "light" don't sit in one sentence (flagged to CT).

409. **Chapter 17: why he smells her only now.** CT, 28 Nov, reading V9 (the truck, the Sunday after the first dinner):
     "He hadn't noticed it at the dinner, but now, without all the people and food around, it was quite noticable.
     Perhaps a new perfume?" Added after "She smelled great, better than anyone he'd ever smelled before." and before
     his "Hey, I'm sorry ... what kind of perfume you're wearing?" His words; "noticable" spelled "noticeable".
     "Perhaps a new perfume?" is set in italics as his thought (rule of edit 387; my call, flagged to CT).

410. **Chapter 17: "The following Tuesday" out.** CT, 28 Nov, reading V9 (page 320), with the line on screen: "Again with
     the Tuesday!s!" (He asked the same at Chapter 15: "Why the fuck do we mention Tuesday so much".) "The following
     Tuesday, Curtis asked whether he wanted to ride along." is now "Two days later, Curtis asked whether he wanted to
     ride along." The scene before it is the Sunday of the truck, so the day is still Tuesday 1 April 2025 and the
     calendar holds; the route runs on Tuesdays (Ch 36), which the page no longer needs to say here. Words mine.
     23 other lines in the book still say Tuesday; none was changed here (CT has the list of offered replacements,
     not yet answered).

411. **Chapter 17: Curtis and Rosa at her door.** CT, 28 Nov, reading V9 (page 323): "This line falls falt \"doesn't
     change your dinner\" / \"Oh Rosa, they could make a bagillion robots and none of them could ever replace you
     here in my heart,\" / \"Oh mijo,\" Rosa said with a hearty laugh, \"You do too much!\" / They were flirting, but
     in the friend way. Elijah had seen this a lot when he was playing gigs. It felt familiar, in the best way, like
     going back to swim in a river you know well or watching an old movie you love." Curtis's "Doesn't change your
     dinner," he said. is replaced by those three paragraphs, word for word, after "Curtis got there first." Mine:
     the tag "he said" (his line ended on a comma) and the spelling "bajillion" for "bagillion". The desires data's
     quote for Curtis in this scene moves to the new line.

412. **Chapter 17: "Was there another shoe at play?"** CT, 28 Nov, reading V9 (page 324): "Add a line \"Was there
     another shoe at play?\"" Added after "Agreed on what?" at the kitchen pass, before "They drove back." His words,
     set roman like the question before it. Seven words in.

413. **Chapter 17: Curtis's thing about capitalism.** CT, 28 Nov, reading V9 (page 325): "That's food under capitalism
     for ya,\" Curtis said (continue the lines) \"Oh come on Curtis, not now.\" (Have someone explain to Elijah that
     Curtis has a thing about capitalism)". Told that only Curtis and Elijah are in the truck, he added: "I mean, who
     doesn't Elijah can say, the trauma of recent events coursing through him". On the drive home, "That's food."
     Curtis downshifted ... / "I just mean the whole system's…" is now: "That's food under capitalism for ya," Curtis
     said. He downshifted for the grade. "Costs money to grow. Costs money to haul. Costs money to cook. Always has."
     He laughed. "This is where Grace says, 'Oh come on, Curtis, not now.' They'll all tell you I've got a thing about
     capitalism." / "I mean, who doesn't?" Elijah said, the trauma of recent events coursing through him. "The whole
     system's…" His: the capitalism line, "Oh come on, Curtis, not now", "I mean, who doesn't?" and its tag. Mine,
     because nobody else is in the truck: Curtis says Grace's line for her (she told him "not now" twice at the pass
     an hour before) and does the explaining himself; "He laughed."; "I just mean" dropped so "I mean" isn't said
     twice. His next speech ("Nobody designed it. It grew.") is unchanged: his thing is that he won't stop talking
     about it, not that he wants it knocked down. Flagged to CT.

414. **Chapter 17: "I don't hate the theory of capital, I hate billionaires."** CT, 28 Nov, after edit 413: "Have
     someone ask about it / Curtis, you hate capitalism. Why are you defending it? / Common misconception! I don't hate
     the theory of capital, I hate billionaires. / Elijah would naturally snap to the two billinaires stil saved in his
     phone. This can set up a payoff where he chooses later, yet again, not to reach out / don't we have something like
     that in the sorry already?" On the drive home, after Curtis's "You don't knock out a wall till you know what it's
     holding up." (the paragraph is split there): "Curtis, you hate capitalism. Why are you defending it?" / "Common
     misconception! I don't hate the theory of capital, I hate billionaires." / Elijah's mind snapped to the two
     billionaires still saved in his phone, and he kept his mouth shut. / Curtis adjusted himself in the seat. "So go
     on. What's your solution, then, bud?" The two spoken lines are his, word for word; Elijah asks, since only the two of
     them are in the truck. Mine: the wording of the phone line and "he kept his mouth shut".
     The page behind it: ruby and Gus are the two (Ch 11, "Two billionaires, two phone numbers"); he calls neither in
     the Stockton lot (Ch 12) or in the truck (Ch 13); Grace asks "do you personally know a billionaire?" and he
     skips off (Ch 26); he renames ruby to "Don't" (Ch 37) and chooses not to call it (Ch 39). So the payoff CT
     asks about is already there, and this line plants it on the farm.

415. **Chapter 17: Curtis's thing about capitalism, set up at the first dinner.** CT, 28 Nov: "Where do we establish
     that Elijah knows Curtis hates capitalism? Can we establish it earlier or can we add a third person to the truck
     without wrecking our story continuity?" Told the dinner was the place (four lines on the page say two people are
     in the truck): "Yes, put it at the dinner". Two changes at the first Friday dinner.
     (a) Curtis's "Judgment Day" line now ends "... so nobody could say they weren't warned. That's capitalism for
     ya." and Grace's "Face down, Curtis," Grace said. is now "Oh come on, Curtis, not now," Grace said. "Face down."
     ("Oh come on Curtis, not now" is CT's line from edit 413, now said by the person it was written for.)
     (b) Grace's aside to Elijah (edit 405) now opens: "He's got a thing about capitalism," she said, low. Then his
     lines as they were: "He really means well, he does, but he's just…".
     Mine: "That's capitalism for ya." at the table (his truck line, cut down), and the wording of Grace's sentence.
     The truck (edits 413, 414) is unchanged; Curtis's "This is where Grace says, 'Oh come on, Curtis, not now.'" now
     quotes something Elijah heard her say, and his "you hate capitalism" has four days behind it.

416. **Chapter 17: "before capitalism kills us all!"** CT, 28 Nov, after edit 415: "maybe he makes a statement like
     \"Before capitalism kills us all!\"" At the first dinner, my "That's capitalism for ya." (edit 415) is replaced:
     Curtis's line now ends "... so nobody could say they weren't warned. Eat up, before capitalism kills us all!"
     His words; "Eat up," is mine, to give the statement something to hang on at a dinner table. The truck keeps
     "That's food under capitalism for ya" (edit 413), now said only once in the chapter.

417. **Chapter 18: he is settling in, before Companion 2.0.** CT, 28 Nov, reading V9 (page 325): "We need to add a line
     about Elijah feeling like he was settling in before the Companion 2.0 part. About the routine he was settling
     into. Almost two full months he's been there. Many dinners, many conversations where he's getting it know people
     Pull from the backstory files on the characters and say stuff about them / Elijah had learned a lot about his new
     community. This person did this, this person had a master's degree in that, they all had much more to them than
     met the eye. / Everyone Elijah had met so far was seemingly intelligent, hardworking, and generous with their
     time and their opinions. Yet, somehow, even when they ferociously disagreed, they all stil treated one another
     with respect. / Maybe that was just how it was out here. Elijah had chosen to stop looking this gift horse in the
     mouth and to just enjoy himself instead. / If these horses were about to build their own flying cars (reference
     to earlier conversation) then he wanted to see it play out. / And besides, Rosa cooked as good or better than
     anyone he's ever met, and his food was free. That alone made it more than worth it."
     Six paragraphs now open Chapter 18, ahead of "Elijah's next crisis found him in late April":
     Almost two full months in, Elijah was settling into a routine. Weekdays he swept the shop, Saturdays were work
     days, Sundays he called his mother, and on Fridays he ate at the plywood tables and stayed for the arguing. /
     Elijah had learned a lot about his new community. Denny could route forty trucks in his head. Priya had a
     master's degree in soil science and had come within two hundred votes of the county commission. Curtis had
     written repair quotes for twenty-one years. Marta welded for a living and knew the history of the Luddites cold.
     They all had much more to them than met the eye. / then his four paragraphs, word for word.
     His: "Elijah had learned a lot about his new community.", "They all had much more to them than met the eye.",
     and everything from "Everyone Elijah had met so far" on. Mine: the routine paragraph (each piece is on the page:
     the broom, the Saturday work days of Ch 18, the Sunday calls, the Friday tables) and the four people.
     INVENTED, flagged to CT: Priya's master's degree in soil science (the page calls her a scientist and has her run
     on soil testing; no degree is on the page or in her notes). The other three are from the page: Denny's forty
     trucks and Marta's Luddites at the first dinner, Curtis's twenty-one years of quotes in the truck.
     Left out on purpose, because later chapters reveal them: Lou's pears and his wife's pension (Ch 20), Marta's
     plant (Ch 18, Gary) and her shoulder, Reuben and Wren (not yet introduced).
     CHANGED from his words, flagged: "Rosa cooked" is "Grace cooked". Rosa is the woman on the route with her wrist
     in a brace who asked for food she could heat; Grace runs the kitchen. Also "he's ever met" to "he'd ever met",
     "stil" to "still", and the bracketed note dropped. He has been there seven weeks and two days when Companion 2.0
     ships (4 March to 24 April 2025), so "almost two full months" holds; "many dinners" is not said, since it has
     been four Fridays. The scene sheet's opening words and count for scene 48 are updated.

418. **Chapter 17: what the kitchen is, and how the food gets paid for.** CT, 28 Nov, reading V9 (pages 320 to 324): "This
     is confusing. Who is Elijah talking to, and why is he asking about Rosa's statement about a workday? Wouldn't it
     make more sense for him to be confused about not owing any work or money for her amazing food?" Then: "How does
     the farm afford to give away so much food?", "Ok plan out how to make it make more sense", and, to the plan's one
     open fact: "They get grant funding and Marta is the one who brings it in. She's got a knack for it. She can write
     a mean grant. They got over a quarter million one year to set up (tunnels? What are those things called) and a
     greenhouse. Sometimes things were a little lean, but they sold lettuce and other fast-growing staples at the
     local farmer's markets to ensure there was almost always at least some income coming in." Three changes.
     (a) Top of the ride with Curtis, after "The town kitchen had three deliveries Grace couldn't cover.": The kitchen
     was Grace's. It cooked meals in town for people who couldn't cook for themselves or couldn't pay, and the route
     carried those meals to their doors. Nobody got a bill. (Mine; the first plain statement of what the route is.)
     (b) At the pass, Elijah's "Can I ask you something? At Rosa's, Curtis told her she didn't owe us a work day." is
     now "Can I ask you something, Grace?" he said. "Rosa doesn't pay for any of this. She doesn't owe a work day.
     I've been eating your food for a month and nobody's handed me a bill either. How does that work?" The rest of
     the paragraph stays ("Out loud, it sounded like a complaint. "I'm sorry. I thought I was here to contribute."").
     (Mine, to his direction; Grace is named.)
     (c) After her touch and before "Your knowledge earns your keep here, Elijah. That's all.", Grace answers: "It's
     grants, mostly," she said. "Marta brings them in. She's got a knack for it. She can write a mean grant. One year
     we got over a quarter million to set up the high tunnels and a greenhouse. Sometimes things are a little lean,
     but we sell lettuce and other fast-growing staples at the farmers market, so there's almost always at least some
     income coming in." His facts and his phrases, turned from "they" to Grace's "we" and to the present tense.
     The things are called high tunnels (hoop houses). New facts, his: Marta writes the grants; the quarter million
     for tunnels and greenhouse. On the page already: the stall at the farmers market in Ardell (Ch 27), the lettuce,
     Priya's greenhouse, the route living on grants (Ch 27, 29). "Knack" is now said twice in five lines, Grace's of
     Marta and Curtis's "Your knack for marketing"; left, flagged to CT. Lou's answer in Chapter 20 is unchanged.
     What Grace and Curtis agreed stays unanswered.

419. **Chapter 17: one "knack", not two.** CT, 28 Nov, on the flag in edit 418: "Yeah, I agree. Change the knack so that
     there's more variety." Grace's "She's got a knack for it." (of Marta and the grants) is now "She's got a talent
     for it." Curtis's "Your knack for marketing is going to come in real handy" keeps the word. Which one changed,
     and "talent", are mine.

420. **Chapters 17 and 18: Marta and the Sunday call.** CT, 28 Nov, reading V9 (page 331): "Priya had noticed the lights
     and all this other stuff, but we need to task Marta with knowing that he called his mother every Sunday. Somehow
     that needs to connect with an earlier part of the story. Maybe he could like ask her for a favor. Hey, can I ask
     you for a favor? Or something. I'm not sure, but I feel like there needs to be a connection where she sees that
     as her opening. Like, she doesn't want to seem too, overbearing or commanding. He's a guest after all, but he has
     been there for 2 months, and she feels like, she doesn't want to see him go off the deep end when he's just
     starting to get back on his feet." Two changes.
     (a) Chapter 17, ahead of "On Sundays at 9:40 he sat on the pump house steps ...": His first Saturday he found
     Marta at the plasma table. / "Hey, can I ask you for a favor?" he said. "I call my mother on Sundays at 9:40.
     Could the grinder wait till ten?" / "We'll see," Marta said. The shop was quiet at 9:40 that Sunday, and every
     Sunday after.
     (b) Chapter 18, Sunday morning: "Marta rapped once and let herself in." is now "Marta had left him alone for
     three days, because he was a guest and it wasn't her place. But it was ten past nine on a Sunday, and she had
     kept her grinder off for his call seven Sundays running, so she rapped once and let herself in." And after she
     looks at the dashboard, before "She didn't say anything about the dishes.": "You've got a call in half an hour,"
     she said.
     His: "Hey, can I ask you for a favor?", the guest, and the opening. Mine, all flagged to CT: the favor itself
     (the grinder off at 9:40), the plasma table, "We'll see" (Grace has told him it is "her yes", Ch 16), "seven
     Sundays running" (9 March to 20 April 2025; this Sunday is 27 April), "ten past nine" (he calls at 9:40 later on
     the page) and her line. INVENTED: that Marta runs the grinder on Sunday mornings. Her "So could your mother." and
     the 9:40 call at the end of the scene are unchanged and now have this behind them. The senses data's quote for
     the knock follows the new wording.

421. **Chapter 18: he stands there and takes it in.** CT, 28 Nov, reading V9 (page 336): "Instead of immediately having
     him take action and bring the jars in, have him just sit there and process what just happened. Think back to all
     the people from his past that, you know, offered him opportunities or doubts that he had, or, you know, maybe
     even think about the truck stop $17 shower and then come to the conclusion reasonably and think to himself, she
     just helped me. She just did more for me. Than any billionaire or manager ever had. Something like that."
     Between "He stood in the doorway after she left, in the cold" and "He brought the jars in":
     ... in the cold, and for a while he didn't move. / Ruby had offered him a million dollars at an elevator. Gus had
     written a phone number on the back of a gas receipt. Nina had walked him around a parking structure so the news
     wouldn't blindside him. In Stockton it had cost seventeen dollars to stand under hot water and take stock,
     alone. / Marta had come up the steps on a Sunday, poured herself coffee in one of his mugs, and told him about
     two men she used to work with. / *She just helped me*, he thought. *She just did more for me than any
     billionaire or manager ever had.*
     His: the thought, word for word (italic, tag roman), and the direction. Mine: which people and what each did,
     every one from the page (Ruby's million at the elevator, Ch 10; Gus's gas receipt, Ch 11; Nina's walk round the
     parking structure, Ch 6; the seventeen-dollar shower where he "took stock", Ch 12; Marta's coffee in his mug,
     this scene). Nothing invented. He stands; the page has him in the doorway, so he does not sit.

422. **Chapter 18: the note on the soup jar.** CT, 28 Nov, reading V9 (page 335): "The blessings G line feels out of place
     for her character." Offered "No pressure. G."; CT: "I agree with your fixes." The note Marta reads off the jar,
     "'No pressure. Blessings, G.'", is now "'No pressure. G.'". The words were old draft text. Grace's reply in
     Chapter 15 still signs off "Blessings, / Grace" (his edits 83 and 84); not changed, asked.

423. **Chapter 18: Marta on the call with his mother.** CT, 28 Nov, after edit 422: "I also want her to remind him that
     he's got a call with his mom coming up and that those things are very important. Maybe she could say, you can
     gain back all the money in the world, if you're clever enough to make it. But you can't gain back time with
     someone you love." After her "You don't disappear because you missed a work day." and before "At the door she
     stopped.": She stood up. "And you've got that call with your mother coming up. Those are important. You can gain
     back all the money in the world, if you're clever enough to make it. But you can't gain back time with someone
     you love." The last two sentences are his, word for word. Mine: "She stood up.", and the wording of the reminder
     ("mother", as she says it three lines up). With edit 420 she now names the call twice, coming in ("You've got a
     call in half an hour") and going out; left, flagged to CT.

424. **Chapter 18: Grace fills a jar again.** CT, 28 Nov, reading V9 (page 337): "This is an opportunity to show Grace's
     emotions. Remember, show, don't tell. So this is an opportunity to show Grace's emotions and indicate that she
     likes him. How do we do that?" Offered three ways and one version; CT: "Yes put that in". After Elijah's "I think
     the way you're doing it is just right," and before the birds: She looked up from the jars for the first time.
     Then she turned to the pot on the stove, filled one of them again, and held it out to him with both hands. / "Bring it back
     when it's empty," she said. Words mine, to his direction. She has looked only at the jars since he came in, so
     the look is the first; the refilled jar gives him a reason to come back. No feeling is named.

425. **Chapter 18: the pot is there before she fills from it.** CT, 28 Nov, on edit 424: "Grace is filling it from the
     pot. I get that, but like, I didn't see where we referenced the pot spatially before that to prime the reader to
     know physically in space where these things are." The scene's first line, "He found Grace at the kitchen trailer
     that week and gave her back three clean jars.", is now "He found Grace at the kitchen trailer that week, at the
     stove with a pot of soup going, and gave her back three clean jars." And in edit 424's beat "she turned to the
     pot on the stove" is now "she turned back to the pot". Words mine. Lesson for WRITING-INSTRUCTIONS: put an
     object in the room before a character uses it.

426. **Chapter 19: "Including you, Mr. Spreadsheet."** CT, 28 Nov, reading V9 (page 340): "including you, Mr.
     Spreadsheet. Let's bring back another reference." Marta's "Including you, spreadsheet." at the whiteboard is now
     "Including you, Mr. Spreadsheet." It is the second "Mr. Spreadsheet" in the book; the first is her opening line
     in Chapter 16 (edit 388). One word in.

427. **Chapter 19: why he volunteers for the design.** CT, 28 Nov, reading V9 (pages 338 to 344): "He should start to
     feel like he's contributing real value. Up until this point, he'd mostly been doing chores, little tasks, odds
     and ends, sharing his knowledge, answering questions when people asked, that sort of thing. And he'd really
     enjoyed bonding with folks over their mutual interests, but this was an opportunity for him to really contribute
     something that felt more real. Contribute something that felt tangible." After "Elijah volunteered for the
     design.", the sentence "He had spent his first weeks sweeping and learning the shop, and here at last was
     something he was actually trained to do." is now: Up until this point he'd mostly been doing chores, little
     tasks, odds and ends, sharing his knowledge, answering questions when people asked. He'd really enjoyed bonding
     with folks over their mutual interests, but this was an opportunity for him to contribute something that felt
     tangible, and it was work he was actually trained to do. His words; he said it twice ("more real", then
     "tangible"), and the last version is the line. The page's "actually trained to do" is kept on the end.

428. **Chapter 19: "I do have a helper's heart."** CT, 28 Nov, after edit 427: "Lou was right, he found himself
     thinking, shaking his head. God damn it, I do have a helper's heart." Added as its own paragraph after "... work
     he was actually trained to do." and before "He designed a beautiful thing.": *Lou was right*, he found himself
     thinking, shaking his head. *God damn it, I do have a helper's heart.* His words; the thought italic, the tag
     roman. It calls back to Lou at Praether's barn: "You're a helper, you've got the ol' servant's heart" (edit 398).

429. **Chapter 19: "what else I haven't clocked about myself".** CT, 28 Nov, after edit 428: "I wonder what else I don't
     know about myself. Well, I wonder what else I haven't clocked about myself. That's foreshadowing, right?" The
     thought now ends: *God damn it, I do have a helper's heart. I wonder what else I haven't clocked about myself.*
     His words; he restated it, and the last version is the line. What it points at on the page: the board he lets a
     machine lay out and tells no one about (this chapter; confessed in Ch 22), and the look he had "never caught" in
     two years at the table (Ch 31).

430. **Chapter 36: his hiding is the same mistake.** CT, 28 Nov, after stating the book's spine (the checkpoint has it):
     told that the bonfire fight ties "choosing for people" to his mother's house and Wes's flyers but never to his
     hiding, and that one sentence would join the two, he said: "yeah, add that sentence to the fight." After "That
     was what choosing for people looked like. He'd been paid for it." and before "They looked at each other.", a new
     paragraph: And he had done it here. The Iowa board, Frank's chart, the arms in Praether's barn. Each time he had
     kept something to himself, he had chosen what the table got to know. Words mine, to his go. All three are on the
     page: the board he let a machine lay out (Ch 19, confessed Ch 22), the eight months he sat on Frank's decline
     (Ch 25), the two arms (Ch 17, revealed Ch 34). 31 words in. Chapter 36 is before the lightest-touch line (37 on).

431. **The old man's horse line, said on the curb and repeated to Lou.** CT, 28 Nov: "Maybe there's a line from the
     homeless guy that he repeats." Offered the old man's "Do what you want"; CT: "No, I want it to be. Something that
     maybe connects with the horse metaphor. Like, you can lead a horse to water. But you can't change its mind. About
     what it wants to drink." Two places.
     (a) The curb in Santa Rosa: the old man's answer to "All I did was try to teach people about this thing" now
     ends "... like you're about to bring the storm down on them. You can lead a horse to water. But you can't change
     its mind about what it wants to drink."
     (b) Chapter 35, dawn at the east field, after Lou's "You can't change anyone's mind ... How hard do you think it
     is, then, to change someone else?" and "It was a relief.": "The old man in Santa Rosa told me that once," he
     said. "You can lead a horse to water, but you can't change its mind about what it wants to drink." / "There you
     go," Lou said. Then "What do I do?" as before.
     The line is his. Mine: both places, the trace clause "The old man in Santa Rosa told me that once", and Lou's
     "There you go" (his phrase in Ch 20). Why Chapter 35 and not the bonfire fight: it is where Lou says the same
     thing in plain words, the talk is already about men on horses, and Lou ends it by turning on the water; a
     proverb in the middle of the fight would cheapen it. He then acts on it the next night ("it's not our
     responsibility to choose for them"). Flagged to CT.

432. **Chapter 15: the old man's horse and Coca-Cola, pointed at Elijah; what he carries to the email.** CT, 28 Nov, on
     edit 431: "Ooh, even better for the old man. You can lead a horse to water, but if it prefers Coca-Cola, you
     can't change its mind about what it wants to drink. Even if you forcefully take away all its options. That horse
     still feels things you'll never know about. And then the old man, like, there's a physical change, because I love
     doing this, right? Like a physical movement. Best to let each animal just do what it wants. As long as what it
     wants isn't hurting anybody, including itself, which is pointed at Elijah. And Elijah will feel that, and that's
     one of the things that begins to start the change in his heart. So he starts to realize, oh man, I am really
     only hurting myself here, aren't I? I'm not doing anybody any favors, and maybe my self-imposed exile is causing
     more harm than good. And that reflection leads to him checking his email. The Chipotle notification leads to him
     checking his email, but that reflection is what he carries with him into checking his emails." Three changes.
     (a) The curb. The short horse line of edit 431 comes off the end of the "storm" speech. After Elijah's "Yeah.
     That's kind of what I went through.": "You can lead a horse to water, but if it prefers Coca-Cola, you can't
     change its mind about what it wants to drink. Even if you forcefully take away all its options. That horse still
     feels things you'll never know about." / The old man set the duffel down between his feet and turned on the curb
     to face him. "Best to let each animal just do what it wants. As long as what it wants isn't hurting anybody." He
     pointed at the truck, and then at Elijah. "Including itself." / Elijah felt his face go hot. He looked at his
     shoes. Then the old man's "All right, look. You gotta take care of you first" as before.
     (b) In the truck after the food bank, between "It's up to you whether or not you want to listen." and "The phone
     buzzed on the dash.": Including itself, the old man had said, and looked right at him. / *Oh man, I am really
     only hurting myself here, aren't I?* he thought. *I'm not doing anybody any favors. Maybe my self-imposed exile
     is causing more harm than good.* Then the Chipotle notification and the email, unchanged.
     (c) Chapter 35: his repeat to Lou now carries the Coca-Cola ("You can lead a horse to water, but if it prefers
     Coca-Cola, you can't change its mind about what it wants to drink.").
     His: every spoken word of the old man and the thought, word for word. Mine: the movement (the duffel set down,
     turning on the curb to face him), the finger pointed at the truck and then at Elijah (his "pointed at Elijah"), "Elijah
     felt his face go hot. He looked at his shoes." (his "Elijah will feel that"), and the recall line in the truck.

433. **Chapters 17 and 19: the order is Curtis's doing, and why hardware.** CT, 28 Nov, reading V9 (page 338): "The first
     equipment order came through. Let's say Curtis had been working on it. We may want to foreshadow it, or we may
     just want to drop it heavy-handed like this. Like it was Curtis' pet project, and he'd been working on it with
     Tyler or something. Marta maybe had charged them with finding new sources of income for the farm, something like
     that." Then: "let's say it had become a trend online to vibe code not only software but hardware as well." Shown
     a plan (the trend, Curtis's project, Priya's friend kept as the lead, one sentence of foreshadow in Chapter 17),
     he said: "And yes, write that at the top of 19." Two changes.
     (a) Chapter 19. The first paragraph stays ("Earlier that April the order had come, through a friend of a friend
     of Priya's ..."). A new second paragraph: It was Curtis who had landed it. Back in the winter Marta had charged
     him with finding new sources of income for the farm, and he had made it his pet project. It had become a trend
     online to vibe code not only software but hardware as well: people typed what they wanted into a machine, got
     back a parts list and a drawing, and sold what came out. Curtis read about it in his forums most nights and
     didn't trust a word of it. But he knew how to price work, and he could see there was money in a
     small box that did one job. He ran down Priya's lead himself. And in the next paragraph "Grace hugged Priya, and
     then Lou, and then Priya again." is now "... and then Curtis, and then Priya again."
     (b) Chapter 17, the kitchen pass: Grace's answer about money (edit 418) now ends "... at least some income coming
     in. And Marta's got Curtis out hunting for something new we can sell."
     His: Curtis's pet project, Marta charging him with finding new sources of income, and the trend sentence ("It had
     become a trend online to vibe code not only software but hardware as well"). Mine: the rest of the wording; what
     the trend looks like (typed in, a parts list and a drawing back); Curtis not trusting it (he wants an EMP in
     Ch 26); "he knew how to price work", from his twenty-one years of quotes (Ch 17; not said again here, it is already on
     the page twice).
     TYLER IS LEFT OUT, flagged to CT: later in this chapter Tyler asks Elijah what the screw terminals are for and
     brings forty cases "Nobody had asked him to", the passage CT praised today. If Tyler had worked the order with
     Curtis he would know. The order stays the chapter's first sentence, so the scene sheet's opening words, check
     row 167 and the calendar note that quotes it are unchanged.

434. **Chapter 15: the thought in the truck, shown.** CT, 28 Nov, on edit 432(b): "No, oh man, I really am only hurting
     myself, aren't I? Was a metaphor for what he's thinking. It's not literally the words, because that's a little
     too much. He should wonder. He should question. Like, he's questioning his own intentions, his own motives. Like,
     I'm trying to just do X, Y, and Z, but he's frustrated with himself. He's frustrated with the world. Like, how
     can we show and not tell?" The italic thought is out. In its place, after "Including itself, the old man had
     said, and pointed at him.": Never take a handout. That was his father's rule, and Elijah had kept it for months
     in this truck. Now there was a food bank bag on the seat and a stranger's twenty in his fist. Who had he been
     keeping it for? His father was ten years gone. Nobody had asked him to. He hit the wheel with his free hand, once,
     hard. It hurt, and that didn't help either. Words mine. Every piece is on the page: "Never take
     a handout" is his father's line (Ch 0); "His father was ten years gone" (Ch 13); the bag and the twenty are in
     this scene. The question is his wondering; the hand on the wheel is the frustration; no feeling is named.
     SLIP: Claude put CT's description of a thought on the page as the thought. Lesson added to WRITING-INSTRUCTIONS.

435. **Elijah's birthday and the Telecaster (Ch 26), the campfire guitar (Ch 36), what he plays leaving (Ch 37), "So do I." (Ch 39).** CT, 28 Nov,
     looking over the story sheets: "I see one gap, one opportunity, because Elijah pawns his Telecaster and loses
     it." His beats, over four messages: Grace colludes with Marta and others to get him one for his birthday; Lou's
     little speech ("Lou, you always have a speech." "Yes, and they're always worth listening to."; "A year ago, you
     came to us ... And by your presence alone ... Your energy has been a welcome addition to our group, and I, for
     one, am very grateful you chose to come here."); a joke, everybody groans; the cake ("You guys, you didn't have
     to do this." "You're right, we didn't have to. We wanted to, because we like you, idiot."); "Oh, there's one more
     thing"; the guitar ("this isn't just some Fender Squier"; "It's the same one my dad used to play." "You mean this
     is your father's?" "No, same model ..."; the flat wound strings, pre-stretched at the music shop in town); he
     offers to play; Marta: "When you're ready. You don't need to perform for us." "Or anyone." She purses her lips
     and nods; the mood killer cut off ("Is it your birthday today? Or is it his?"); he hugs it; "Can't wait to hear
     you play, spreadsheet. In your time. On your time." Then: the farm's campfire guitar is "a classical with nylon
     strings", and for Wes's "we have a guitar" he thinks, "yeah, so do I." Told the page had no birthday scene and
     four places that depend on the lost guitar, he said: "Yes, write the birthday scene and log all four."
     (a) Chapter 26, a new scene after "It was a small thing. He thought about it for a week." and before "The robot
     was Tyler's idea.": from "Elijah turned thirty-eight in the middle of March." to "The amp stayed under its
     blanket." 699 words. Scene sheet row 131, placed after row 75; the calendar dates it 17 March 2026.
     (b) Chapter 36, the bonfire: "There was a guitar." is now "There was the campfire guitar, a classical with nylon
     strings."
     (c) Chapter 37, packing: "The guitar from the bonfire was still in the corner, where somebody had leaned it that
     night and nobody had come back for it. He pulled the blanket off the amp and plugged in" is now "The Telecaster
     was in its case in the corner. He took it out and pulled the blanket off the amp and plugged in"; and "Afterward
     he leaned the guitar back in its corner and put the blanket back on." is now "Afterward he laid the Telecaster
     back in its case and carried it out to the Ranger. The blanket went back on the amp." He still leaves the amp.
     (d) Chapter 39, after Wes's "come sit in. we have a guitar.": The case was out in the Ranger, behind the seat.
     *Yeah*, he thought. *So do I.* His text to Wes ("The guitar's gone, by the way. I hocked it in Santa Rosa and
     never went back.") stands: it is the old one.
     His: every quoted line above, word for word, and the order of the beats. Mine: the narration; Curtis's "I, for
     two" (the joke); Priya for "idiot"; Denny as the mood killer and Marta as the one who cuts him off (he named
     Priya or Marta); Tyler's "He likes it!"; "Elijah blinked. His fork was still in his hand, and he set it down."
     for his "taken aback"; "Elijah's chin started to go. He held it." for "he won't cry, but he'll start to".
     INVENTED, flagged to CT: his birthday in the middle of March and his age, thirty-eight (the page only bounds it:
     36 in early March 2025, 37 that May); Reuben having his date of birth on a payroll form and telling Grace; the
     year before, the day passing with nobody told (CT's 27 Nov plan); the model, a used Fender American Standard
     Telecaster, sunburst, maple neck (made 1988 to 2016, so her father could have played one; about his $800 used);
     Curtis seeing the pawn ticket in the truck when he had the dash apart (Ch 19 has him under the dash); Wren
     shielding the candles; the old thread with Nate and Wes that night.
     HELD BACK, flagged: he does not plug in that night. CT's first message had him play later that night; Pondwater
     (October 2026) says "It was the first music out of that amp in three years. It wasn't his music", and Chapter 37
     has "His hands had forgotten more than he thought." So he reads the old band texts and the amp stays covered,
     and the first time he plays it is the morning he leaves. NOT PLANTED: "You said you like flat wound strings"
     points at a talk that is not on the page. Check row 172 narrowed (the "Afterward he leaned" line).

436. **Chapter 36: the campfire guitar is Curtis's uncle's, and Elijah plays it.** CT, 28 Nov, on edit 435(b): "The guitar
     at the campfire is somebody's uncle's, and they need to say so. Just a throwaway line. That was my uncle's. Been
     in the family nearly 40 years. And it looked like it. It looked like it had been through quite a few bonfires,
     all beaten up, like it had been dropped a few times. There was a chunk missing from the top part of the neck.
     The fretboard was new, so they did get it worked on sometimes, but the body looked like it had been dragged
     through hell and back. It's perfect, Elijah said. Exactly the way he liked it. Right before he says it's
     perfect, he says exactly the way he liked his instruments ... And then he plays a song at the bonfire. Maybe
     it's the first song that he's played around a group in a long time." "There was the campfire guitar, a classical
     with nylon strings." is now: There was a guitar going around too, a classical with nylon strings. / "That was my
     uncle's," Curtis said, when it came to Elijah. "Been in the family nearly forty years." / It looked like it. [his
     description, word for word] ... dragged through hell and back. Exactly the way he liked his instruments. / "It's
     perfect," Elijah said. / He played the Gillian Welch song, the one Grace had made him play twice at the pond. It
     was the first song he had played in front of a group in a long time. His fingers were slow on the changes, and
     nobody minded. His: the uncle's line, the whole description, "Exactly the way he liked his instruments", "It's
     perfect". Mine, flagged: Curtis as the nephew; "going around too"; the song (Pondwater has him play her Gillian
     Welch off her phone, "and then asked him to play it again"; no title is on the page); "His fingers were slow on
     the changes, and nobody minded." Check row 435 narrowed.

437. **Chapter 27: he plugs the Telecaster in, and Grace and Marta hear it.** CT, 28 Nov: "we need another scene where
     he plays the Telecaster, where he plugs in, and then like, ooh, maybe that can coincide with the scene where
     Marta talks to Grace about him. You like him, don't you? Like, Grace is admiring the sound that she hears. She's
     like, God damn, he really is good. God damn, he's still really good." Asked whether it goes after Pondwater, with
     the two of them listening from outside the shouse: "And yes, after Pondwater. Yes, great. the listening outside
     after Pondwater. Yes." In the weeks after the pond (mid October to mid November 2026), after "... what she
     thought of just about everything." and before "They danced on a hillside every few nights ...", five short
     paragraphs: the sound of an electric guitar comes down from the shouse; Grace stops with a crate on her hip; "It
     was the Telecaster, plugged in at last."; "God damn," Grace said. "He's still really good."; Marta set her crate
     down. "You like him, don't you?"; the crate stays on her hip until the song is over. His: both spoken
     lines (he restated Grace's; the last version is the line). Mine: the rest. No song is named. It is inside the
     existing scene (sheet row 87), which already leaves Elijah's shoulder for Grace ("she was enjoying taking the
     scenic route"), so no scene was added. Pondwater's "the first music out of that amp in three years. It wasn't
     his music" still holds: this comes after it. Flagged: Chapter 37's "His hands had forgotten more than he
     thought" is now a year after he first plugs in, and a few days after he plays at the bonfire (edit 436).

438. **Chapter 36: the bonfire, played out.** CT, 28 Nov: "I want the fire scene where he's playing songs and like
     everybody's loving it. His fingers were slow on the changes, but nobody minded. And then, you know, it just kind
     of comes back to him. Like, he just remembers how to play. And then somehow, contextually, somebody needs to
     bring up Jonathan Richman, needs to bring up The Modern Lovers, needs to bring up Pablo Picasso was never called
     an asshole, needs to bring up something about Mary ... There's got to be some sort of, like, nature up in
     Washington that this farm could, like, demonstrate. Something beautiful ... And then, like, you know, the romance
     between him and Grace heats up at that point. Would you ever want to go on a trip together? Something like
     that." After "His fingers were slow on the changes, and nobody minded." (edit 436) and before "By ten he and
     Grace were both a little drunk.", sixteen short paragraphs: "Then it came back to him."; Curtis, whose uncle's
     guitar it is: "My uncle used to play Jonathan Richman on that thing ... The guy singing up in the tree in
     There's Something About Mary."; Elijah: "The Modern Lovers"; Curtis on the Picasso song; Priya's crack; Elijah
     plays it; Wren sees the northern lights over the north ridge; Irene has seen them four times from that field;
     Grace comes around the fire; "Would you ever want to go on a trip together?" ... "Then yes anyway." His: the
     beats, "it came back to him", the four names, and the trip question. Mine: everything else. The song is
     described, not quoted (its lyric is not set on the page). INVENTED, flagged: Curtis's uncle playing Jonathan
     Richman (Curtis is the book's movie man, so the film is his way in); the northern lights (seen from Washington
     several times in 2024 and 2025; the scene is late October 2027) and Irene's count; Elijah asking, and Grace's
     answers. It sits minutes before the woman from Spokane and the fight, on purpose: the trip is what the fight
     costs.

439. **Chapter 36: Grace asks about the trip.** CT, 28 Nov, on edit 438: "Would you ever go on a trip with me? Elijah
     reacts with surprise. Eyes get wide. You want to go on a trip? He asks. Well, I'm just thinking, you know. I've
     always wanted to go out to X, Y, or Z place, and you said something about something. So I figured, you know, why
     not? And he'd be like, hell, like, whatever the word for blowing air out your nose is. Grace? And he'd say, I
     could go anywhere with you. And I bet I'd love every minute of it." The six lines of edit 438 where Elijah asks
     ("Would you ever want to go on a trip together?" ... "Then yes anyway.") are now: "Would you ever go on a trip
     with me?" she said. / His eyes went wide. "You want to go on a trip?" / "Well, I'm just thinking, you know. I've
     always wanted to go out to the coast, and you said something about tide pools. So I figured, you know, why not?"
     / A breath went out through his nose, almost a laugh. "Hell, Grace," he said. "I could go anywhere with you. And
     I bet I'd love every minute of it." / She leaned into him. His: every spoken line. Mine, flagged: the place and
     the thing he said (the coast, and tide pools, from the poem about tide pools he tells the table about in Chapter
     33); "A breath went out through his nose, almost a laugh." for his "blowing air out your nose"; "She leaned into
     him." kept from 438. Check row 438 narrowed.

440. **Chapter 36: "She put her head on his shoulder."** CT, 28 Nov, on edit 439: "Leaned into him? What do you mean leaned
     into him? Do they kiss? Is she putting her head on his shoulder? What's going on there?" Then: "She puts her
     head on his shoulder". After "... I bet I'd love every minute of it.", "She leaned into him." (Claude's, vague)
     is now "She put her head on his shoulder." His.

441. **The harvest fire of October 2026 (Ch 27, a new scene); the 2027 fire trimmed (Ch 36).** CT, 28 Nov. Told that
     the Chapter 36 fire comes after the arms are out (Ch 34), so "I trust you" has nothing to plant there: "Yes,
     obviously the arms still need to be secret or else that whole scene doesn't work." So the guitar fire moves a
     year earlier, to the end of October 2026, two weeks after the pond, before "After the pond, it went on like that
     for weeks". It carries edits 436, 438, 439 and 440 with them, and his new beats from two messages.
     (a) Chapter 27, a new scene after "... and he didn't know how to start." (the Friday of the midterms) and before
     "After the pond, it went on like that for weeks": from "The harvest fire came at the end of October, two weeks
     after the pond." to "*Man*, he thought. *I fucking missed this.*" 1069 words. Scene sheet row 132, placed after
     row 86; the calendar dates it 31 October 2026.
     His, word for word: the getting ready ("19 families. That's a lot of food ... a bunch of kids"); Priya's
     "Safety" and the keys in one place; "Priya, the kids aren't going to get up and drive a tractor." "Well, they
     might. You don't know." "Did that happen to you?" "You don't know what we got up to when I was a kid." "Yeah,
     you're right. You don't tell us anything about your childhood." "Yeah, there's a reason for that." "All we know
     is that you grew up in ..."; the uncle's guitar and "It's perfect" (436); "Yeah, well, maybe nobody ever called
     Picasso an asshole. But I'll call you an asshole any day."; "Guilty as charged. I wear it proudly."; "I mean,
     most of Jonathan's songs are just a few chords long, so..."; the speaker and the dancier music; all of the
     Jonathan Richman talk ("That was wonderful ..." through "... enjoyed just being part of a small community");
     they both look around the farm; the trip (439) and her head on his shoulder (440); "We have it real good here."
     "People here may have some secrets. But if we have it real good here, nobody needs to lie." "I trust everyone
     out here." "I trust you."; "Grace." / "Grace! Come get your pie before it goes cold!"; "You can tell me later
     ... Mr. Spreadsheet."; "Come on. Really?"; she dances away; "Man, I fucking missed this."
     Mine: the narration; Denny as the one who fires back and the pencil; Tyler with the speaker; Marta calling the
     pie; what he and Grace see (the kids with flashlights, the shouse window); the northern lights and Irene (438).
     His inner state at "I trust you" is shown with what is on the page (15h): the two crates in Praether's barn,
     Lou's "Don't tell anybody you have these", "Grace most of all" and "an ace in the hole" (all Ch 17), the guitar
     she gave him, and "His face went hot in the dark."
     INVENTED, flagged: Priya grew up in Fresno (he left the place blank); "better than sixty people"; Lou lights
     the pile and Grace sits a long way back from the heat (the page has her eight feet from a stove in 2025 and
     building the fire herself in 2027, so in 2026 she keeps her distance); "you said something about the ocean
     once" in place of the tide pools of 439, which come from a July 2027 scene. LEFT OUT, flagged: "a few $100,000
     worth of robot arms if he can find a buyer". The page says nobody would bid on them (Ch 15, Ch 25) and that
     arms cost "a few thousand" (Ch 34), so no figure is given. The real people and places in Elijah's account of
     Jonathan Richman are CT's.
     (b) Chapter 36, the 2027 fire: everything from "There was a guitar going around too ..." through "She put her
     head on his shoulder." is now "Curtis's uncle's guitar went around." Grace builds that fire; the woman from
     Spokane and the fight follow as before, and the fight now pays off "I trust you."
     Check row 439 narrowed. Edit 437 (the Telecaster plugged in, "one evening in those weeks") now comes after this
     fire, as planned.

442. **Lou and Bidwell are no longer related; a new Meanwhile after Chapter 37.** CT, 28 Nov. (a) "Okay, we don't want
     anything about Lou and Bidwell." In the Meanwhile after Chapter 23, the six lines from '"Hm," Bidwell said. "And
     the farmer?"' through '"No," Bidwell said, which was true.' (Lou Parker, Hutchinson, the half-sister, "Parker")
     are now '"Hm," Bidwell said.' and the scene goes on at "He went back to the wall". In the Appendix, Bidwell's
     entry loses "His mother's younger half-sister was Lou Parker's mother, which makes them cousins. He has never
     said so to anyone." 111 words out of the scene. The knowledge sheet's fact G4 is retired.
     (b) "We need one more meanwhile scene near the end after Elijah leaves the farm and goes back home ... the reader
     tells Bidwell that Elijah left, and Bidwell's like, he left the farm, huh? Yeah. And Bidwell will go, he left
     that all behind. The reader's like, indeed, sir. And Bidwell's like, thinking about it, furrowed brow ... his
     eyebrows clenched together, pursed lips ... why would he do that? ... lovers quarrel, sir. ... ah. Gets the best
     of us all at some point, doesn't it? ... again, but in a different tone, indeed, sir. ... right, well, keep an
     eye on him. Let me know if he does anything interesting. ... very well, sir ... Would you like someone new to
     stay close to him? ... No, just make sure to check in on him every once in a while ... I have a feeling this
     isn't the end for Mr. Spreadsheet. Ooh, yeah. Because then we're like, oh, is it Marta? Or how does he know about
     the Mr. Spreadsheet line?" A new section headed Meanwhile, after Chapter 37's last line ("... and set it in
     Manny's rack.") and before Chapter 38; 147 words; a Meanwhile line added to the contents. Scene sheet row 133;
     the calendar puts it in mid November 2027. His: every spoken line, the brow and the pursed lips, "in a
     different tone". Mine: "The reader had one page that morning, and it was short."; "The farm boy left" (the
     reader's name for him in the earlier Meanwhile); "Yes, sir." for his "Yeah"; the wall map with the hole still
     in it, and the finger on the map (Bidwell's gesture in both earlier scenes). The book still never says who the
     watcher is, and now it does not say how the name reached him either: the question is on the plants sheet as
     left open on his word.

443. **Chapters 26 and 27: three of Claude's own lines tightened, after an editor's read of today's scenes.** CT, 28 Nov:
     "make sure that all the edits are logged and that the birthday scene is good. Critique your work from the
     perspective of an editor and a writer ... I want to have the story feel like my own work." Read against
     WRITING-INSTRUCTIONS 6, 10 and 15; only words Claude wrote were touched, none of his.
     (a) The birthday (Ch 26): Curtis's "I saw the pawn ticket in your truck when I had the dash apart. Didn't seem
     right." is out. It was an invented fact, and it stood between "This is an American Standard." and Grace's "It's
     the same one my dad used to play," which is his exchange.
     (b) The birthday, the last paragraph: "Load-in times. Set lists. A picture of the three of them at the
     Gravenstein fair. He read for a long time." (stacked fragments, section 10; "a long time" is a counted habit)
     is now "It was mostly load-in times and set lists, and one picture of the three of them at the Gravenstein
     fair. He read back to the first message."
     (c) The harvest fire (Ch 27): "Don't tell anybody you have these, Lou had said. Grace most of all. An ace in the
     hole." (three fragments in a row) is now "Don't tell anybody you have these, Lou had said, Grace most of all.
     An ace in the hole, he'd called it."
     Read and left: openers.py finds no run in either new scene; every spoken line he dictated is as he said it.
     FOR CT, not changed: Chapter 37's "His hands had forgotten more than he thought." is older text in the
     lightest-touch zone; he has now played at the harvest fire (October 2026), plugged in that November, and played
     at the 2027 fire.

444. **Chapter 15: why he doesn't call anyone, said out loud.** CT, 28 Nov: "ultimately 5 months homeless after selling his
     mom's farm with nowhere to go doesn't seem reasonable. Like, he's got friends he could ask ... he needs to go
     through some more thought processes to show that he's not just being boneheaded." Told that Chapter 13 already
     holds half the reason (the one time he asks for help, on video in the hospital garage, the replies are "Fuck
     you. You're just asking for handouts." and Nate's "Take the band's name off that page.") and that the book never
     ties it to the truck months, he said: "Connect the two out loud in the book". After the paragraph about the
     account ("... He would have starved before he proved her right."), a new paragraph: He could have called David,
     or Wes. The one time he had asked anybody for anything, he had asked with a phone propped on a steering wheel,
     and what came back was *Fuck you. You're just asking for handouts.* and Nate telling him to take the band's name
     off the page. So he did not call. He was not going to ask twice. Words mine, to his go; every piece is on the
     page in Chapter 13 (the phone "propped on the wheel", the two messages, "he had never asked them for one
     thing"). 63 words in. Chapter 15 is outside the published sample. The rest of his note (David's offer, a loan,
     texting Wes, writing in the truck) is a plan waiting on his answers, not written.

445. **Chapter 39: the reunion at the Bear Flag, warmer; Chapter 15: David's plate.** CT, 28 Nov. Asked why Elijah turns
     David down: "Yeah, he definitely doesn't want to pile more onto David's plate. And he wishes, honestly, that he
     could be there for his friend instead of needing his friend. But it's a lesson that we can bring full circle in
     the end of the book when he's back at the bar and he sees the empty spot where David's dad used to be." Then his
     beats for the bar: "holy shit, look what the fucking cat dragged in. Where the hell have you been? ... he's
     hostile at first, but it's not really real hostility. And he just, like, hugs him, big bear hug. And Elijah
     could be like, I'm really sorry, man. And Dave will be like, I know. And put his hands on his shoulders and he's
     like, I love you. I already forgave you a while ago. And Elijah can say, I should have been there ... David
     could ... shrug, make that like face where ... you purse your lips ... look, we all make choices. Maybe I should
     have listened to you a little more. I mean, shit. You were right. You're never going to hear me say this again,
     Mad ... I was wrong. You were right. And Elijah can, like, smirk and, like, raise his eyebrows ... Sorry, what
     was that? ... talk through his teeth ... And Elijah will smack his hand on the bar top. And David will go ...
     not about everything. Point to him. I still don't trust this fucking thing ... In one moment, the last few
     years flashed through his mind like a bullet train on an exponential growth curve. I like that line ... I mean,
     I agree. I don't know if I trust it either. And then, you know, pours him a beer ... Same thing, or have your
     world travels changed you completely? And then, like, we finish out the rest of the scene in ways that make
     sense given the context of what we already have."
     (a) Chapter 15, after "So he did not call. He was not going to ask twice." (edit 444): And David had offered
     once already. Elijah didn't want to pile more onto David's plate. He wished, honestly, that he could be there
     for his friend instead of needing his friend. His words; "And David had offered once already." is mine and
     points at Chapter 13, where David offers him shifts at the bar and he says "I can't, Dave."
     (b) Chapter 39, from David looking up at the door through "It's also Barry." and the beer. NEW, his: the cat
     line, the bear hug, "I'm really sorry, man." / "I know ... I love you. I already forgave you a while ago.", "I
     should have been there", the shrug and "Look, we all make choices.", "Maybe I should have listened to you a
     little more. I mean, shit. You were right.", "Sorry, what was that?" through his teeth, "You're never going to
     hear me say this again, Mad. I was wrong. You were right.", the hand on the bar top, "Not about everything ...
     I still don't trust this fucking thing.", the bullet train line, "I mean, I agree. I don't know if I trust it
     either.", and "Same thing, or have your world travels changed you completely?" KEPT from the page, in a new
     order: the empty stool and the picture of the man with a horse; "He drove out to that place every Sunday ...
     He said somebody ought to."; the visitor book; all of Barry; "You said Thanksgiving in that video"; "Whatever's
     four dollars." / "Nothing's four dollars. It's six now." (the chapter's title); "Your money's no good here."
     through "No, man. You're good."; "It was two words ... He would have to listen."; "He pocketed the ones."
     OUT, because his new lines replace them: "he didn't look surprised"; "What'll it be, Mad?"; "I figured you'd
     want to be somewhere you could gloat." / "I'm not here to gloat." / "I know you're not."; "You missed my dad."
     / "I know." / "No. You don't."; "And you couldn't come down for one hour to bury him."; "I was fixing something
     I broke. It's not a reason ... I'm sorry, Dave. I should've been standing there."; "David nodded ... He wasn't
     going to say it was okay, because it hadn't been. It was just over."; and, from the "two words" paragraph, "He
     wasn't forgiven, exactly. He wasn't cast out, either. Not for good." (David now says he forgave him).
     Mine: "It came out hard, and there was nothing hard under it."; "He set the glass down, came around the bar"; "Nobody was on it."; "with his lips pressed together and the corners of his mouth pulled down" for
     the face he described; David looking at the television before "You said Thanksgiving", and pointing at it for
     "this fucking thing" (the machine's video is on it later in the scene); "David took a glass off the shelf."
     From "Dad would've told you to sit down" on, the chapter is untouched. Chapter 39 is in the lightest-touch
     zone; this is on his word.

446. **Chapter 39: "the least I can do is give 'em a seat."** CT, 28 Nov, on edit 445, asked whether he wanted one hard
     line about the funeral back: "adding the thing like you couldn't come down for 1 hour to bury him might be a
     little too much confrontation for that ... And David's like, I'm just glad to see you alive. And be like, am I
     pissed at you a little bit for missing such an important event? Yeah, I am. But if there's anything I've learned
     from all this, and he looks at the seat that his dad used to sit in, and he'll say, it's not to hold grudges.
     And make a face at Elijah. And if a familiar face walks back into my bar, the least I can do is give them a
     seat. Give them a seat. Give EM a seat." After "I should have been there," Elijah said. and before David's
     shrug ("Look, we all make choices."), one paragraph: "I'm just glad to see you alive," David said. "Am I pissed
     at you a little bit for missing such an important event? Yeah, I am. But if there's anything I've learned from
     all this..." He looked at the stool where his dad used to sit. "It's not to hold grudges." He made a face at
     Elijah. "And if a familiar face walks back into my bar, the least I can do is give 'em a seat." His, word for
     word; he restated the last words and "give 'em a seat" is the line. Mine: "the stool where his dad used to sit"
     for "the seat". It sets up "Dad would've told you to sit down," a page later.

447. **Chapter 39: the tide pools named; David's second reaction to the video trimmed.** CT, 28 Nov. He asked how Elijah
     knows what the phone is going off about and whether he watches the video; told the page says "had known since a
     hinge and a gatepost in July" (the gate in Chapter 33, where he reads the poem) and that edit 445 has David say
     "You were right" before the television scene, where he then reacts as if it were news, he said: "Yes, name it
     plainly, and trim David's later lines". (a) "He knew what it was, and had known since a hinge and a gatepost in
     July." is now "... had known since the poem about tide pools in July." (b) After the break, '"That's your
     thing," David said. He'd turned to watch it. "From the video. Son of a bitch. Thanksgiving." He reached for the
     remote. "You want me to turn it up?"' is now 'David had turned to watch it. He reached for the remote. "You want
     me to turn it up?"' Words mine in (a), on his go; (b) is a cut. The video still goes out before he walks in, and
     he first watches it on the bar's television.

448. **Chapter 39: "You really haven't seen this?"** CT, 28 Nov, after edit 447: "Have David be shocked that Elijah hasn't
     seen it. He's like, you really haven't seen this, Mad? ... no, I don't think he'd even say that. He'd be like,
     you really haven't seen this? I thought this was like your whole thing. And Elijah could be like, yeah, well, it
     was, but and then instead of finishing his sentence, he just looks up at the TV in the bar and watches the
     video." After the red banner line, "David had turned to watch it. He reached for the remote." is now: David had
     turned to watch it, and then he was watching Elijah watch it. / "You really haven't seen this?" he said. "I
     thought this was like your whole thing." / "Yeah, well, it was, but..." Elijah looked up at the television and
     watched the video. / David reached for the remote. "You want me to turn it up?" His: both spoken lines (he took
     "Mad" back out) and the unfinished sentence. Mine: "and then he was watching Elijah watch it", which is how
     David can tell. Check row 447 narrowed.

449. **Chapter 17: "You have to give people time to come around."** CT, 28 Nov, asked whether Lou's one-sentence reason
     for keeping the arms from Grace should stay: "Yeah, I like the explanation. She'll want to use it, and the farm's
     just not ready for that. Which is why it's like you have to give people time to come around. Maybe that could be
     what Lou says. You have to give people time to come around." Lou's answer at Praether's barn now ends "... She'd
     want to put them to work, and this place isn't ready for that. You have to give people time to come around." His
     words; of the versions he tried, this is the one in Lou's whole sentences.

450. **Chapter 27, the harvest fire: what he is sitting on.** CT, 28 Nov, told the dollar figure was left out of edit
     441 because the page says nobody would bid: "Well, nobody would buy the arms, but Elijah didn't exactly try that
     hard, and he didn't wait that long. Like, with all the context that he's gained from Marta and other people,
     he's pretty sure he could sell them. I mean, he does know two billionaires. He could probably text one of those
     people ... He's just more confident." His first beat: "he's sitting on, at least a few $100,000 worth of robot
     arms if he can find a buyer, and that would solve a lot of problems for everybody." After "An ace in the hole,
     he'd called it.": A few hundred thousand dollars' worth of robot arms, if he could find a buyer, and by now he
     was pretty sure he could. Two men in his phone could have bought them without checking a balance. That would
     solve a lot of problems for everybody. His figure and both of his sentences; mine: "by now he was pretty sure he
     could" and the two men in his phone (the two billionaires' numbers, Ch 11 and Ch 17). It fits Lou in Chapter 37
     ("selling those arms before they lose too much more value").

451. **The flat wound strings, planted (Ch 19), and who told Grace (Ch 26).** CT, 28 Nov: "I do want you to plant the flat
     wound strings at some point when he's talking about being a musician to somebody earlier. He needs to tell
     somebody that he likes flat wound strings. It might not necessarily need to be Grace, but Grace, it's clear that
     she asked around, what kind of strings does he like to play on? Oh, he told me he likes flat wound ... it's the
     thought that counts."
     (a) Chapter 19, May 2025, after Curtis fixes the check-engine light ("... left the rest of the hose on the
     dashboard.") and before "Elijah stashed the hose in the glove box.": "What do you play, anyway?" Curtis said,
     winding up the gadget's cord. "Marta says you're a musician." / "Guitar. I had a Telecaster. It's in a pawnshop
     window in Santa Rosa." / "My uncle played. Nylon strings, his whole life." / "I like flat wound strings. On an
     electric. They're smooth, and they don't squeak when you move your hand." / "Flat whats?" / "Flat wound." /
     "I'll take your word for it," Curtis said. Words mine, to his go. It sits one paragraph after the pawn ticket
     runs out, so the lost guitar is what they are talking about. It also plants Curtis's uncle and his nylon
     strings for the harvest fire (edit 441), and it means one person on the farm knows the Telecaster was pawned.
     Marta's "Musicians" (Ch 17) is how Curtis knows to ask.
     (b) Chapter 26, the birthday: Grace's "You said you like flat wound strings, so we got you those too." is now
     "Curtis said you like flat wound strings, so we got you those too." She asked around.

452. **Chapter 15: the loan he can't get, and the book he keeps writing.** CT, 28 Nov, on the truck months: "He considers
     taking a loan, but maybe his credit score isn't that great or something else. Like, he needs to go through some
     more thought processes to show that he's not just being boneheaded." And: "He's writing his little story. He's
     working on his book. Maybe in the truck he can do some writing." After the scrap yard in Lodi ("... less than two
     months of the unit."), two paragraphs: He tried for a loan, too, a small one, enough to carry the unit through
     the winter. The form wanted an employer and an address. He had a delivery app and a side street. That answer
     came back in under a minute as well, and it started with the same word. / Most nights, when the applications
     were done, he lay across the seat with the laptop on his chest and worked on the book. It was slow, and some
     nights it was one paragraph, but it was his. Words mine, on his beats. "The same word" is "Unfortunately", two
     paragraphs up; "the laptop on his chest" and the "manuscript in a bag" are already in this chapter. Flagged:
     why the loan fails is an employer and an address, not a credit score (no score is on the page). The unsent text
     to Wes is not written: edit 444 already says why he won't ask.

453. **Who paid off the storage unit (Ch 17), and Lou owning up (Ch 37).** CT, 28 Nov: "Somebody paid off his storage
     unit. He doesn't know who. He guesses maybe it's one of the billionaires or somebody else. The audience, the
     readers, might guess that it's Bidwell, but then we can reveal that it was Lou who paid off the storage unit."
     (a) Chapter 17, the pump house steps. After "Sunday," he said. "This Sunday.", the three lines 'Lou said he
     would cover what Elijah owed on the unit, and that it stayed between the two of them. / "Why?" / Lou didn't
     say.' are now: Lou asked nothing else. / Two days later the storage place emailed him a receipt. The
     unit was paid through the end of the month, late fees and all, and the lien sale was off. No name was on it.
     Somebody had called it in with a card. / He sat on the pump house steps with the phone and tried to work out
     who. It could have been one of the two billionaires in his phone. It could have been a stranger who had seen
     his post. Nobody he could think of made any sense.
     (b) Chapter 17, the thought that turns him toward Lou (edit 396): "But Lou already knew, and Lou had put up his
     own money without saying why." is now "But Lou already knew the sale hadn't happened, and as far as Elijah
     could tell, Lou had kept it to himself."
     (c) Chapter 37, Lou's goodbye, after "... find a buyer before too long.": Lou scratched his jaw. "And that
     storage unit, down in California. That was me." / "That was you?" / "You had known us four days. I did not want
     you owing me before you knew me."
     His: the mystery, the guess, the reveal. Mine: all the wording, the receipt by email, where the reveal sits (the
     goodbye, beside the payroll card, the other money Lou handled for him), and Lou's reason. Bidwell is not named
     in Chapter 17; the Meanwhile after Chapter 10 has already put "somebody near him", which is what lets a reader
     guess. Check row 306 narrowed; the knowledge sheet's fact A4 now has Elijah wrong in Chapter 17 and knowing in
     Chapter 37.

454. **Chapter 39: the phone goes off, and comes back on at the door ("the hero's call").** CT, 28 Nov, over three
     messages. The drive: "I don't want him to suspect what it is at all ... He doesn't want to take a call. He
     doesn't want to talk to anybody. He pushes through do not disturb, and that rattles him ... And he just turns the
     phone all the way off." ("Not on this drive. Not when he's about to do what he's about to go do.") The door:
     "he decides to turn the phone back on to text Wes at David's suggestion. You should text Wes. And Elijah will be
     like, really? Why? And David's like, he's been asking about you. We all miss you, man ... You know we love you.
     It's like, yeah, I do. And he's not thinking this, he's not saying this, but the feeling ... yeah, well, you
     could have fucking helped when I really needed it, bro ... But also, you know, I'm glad I did. Somehow we need
     to convey that in a smooth, butter smooth way ... The phone was dry except for a single text from an unknown
     number with his full name, Elijah Galen Madrone. Suspicious, he went to open it, but as he was just about to
     touch the notification, a second text appeared with an address. In New York City. And a timestamp. 11:59.
     12:31. 2027 ... He decided to ignore it for now. And then goes to text Wes instead ... Hey, Wes, he says. Pretty
     decent chance your stuff is in that thing. Wes wrote back almost immediately. He must have had his phone in his
     hand. Yeah, I kind of figured, he said. Where are you? And that's it ... He walks out into the night."
     Five changes.
     (a) The drive. "He knew what it was, and had known since the poem about tide pools in July. He let it buzz."
     (edit 447) is out. Now: He didn't want to take a call. He didn't want to talk to anybody. Not on this drive. Not
     when he was about to go do what he was about to go do. He put it on do not disturb and turned it face down. /
     It went off again anyway. It pushed right through. Elijah looked over at it, confused. *The fuck?* he thought.
     *I just turned on do not disturb.* The screen went black when he held the button down.
     (b) Behind the Bear Flag he no longer picks the phone up: the text to Wes ("Yes ... All of it. I should have
     said so that night. The guitar's gone, by the way. I hocked it in Santa Rosa and never went back.") is out, and
     the line is "Behind the Bear Flag he turned the engine off and went in."
     (c) After "You never looked up.", Wes's replies are out: "figured.", "we got the grange saturday. come sit in.
     we have a guitar.", "The case was out in the Ranger, behind the seat. Yeah, he thought. So do I." (edit 435 d)
     and "Can't this time ...". FLAGGED TO CT: "So do I" was his idea this morning and it is gone with the old texts.
     (d) At the door, after "You forgot your book." / "No, I didn't.": Elijah zips his jacket; David: "Hey. You
     should text Wes."; "Really? Why?"; "He's been asking about you. We all miss you, man. You know we love you.";
     "Yeah. I do."; then: He did. It would have been good to hear a few years back, in a truck, in the fifth month.
     But he had been somewhere since then that he would not have found any other way, and he was glad of it. He
     turns the phone on; "The phone was dry except for a single text from an unknown number, with his full name.";
     *Elijah Galen Madrone.*; his "Suspicious ..." sentence; *11:59 PM. 12/31/2027.*; "He decided to ignore it for
     now."; then Devendra's "Dinner's on me!" comes in third (it was two lines earlier, and needs the phone on).
     (e) He smiles at that one, opens the band chat, scrolls back five years to *is my stuff in that thing.*, and
     types *Hey, Wes. Pretty decent chance your stuff is in that thing.* "Wes wrote back almost immediately. He must
     have had his phone in his hand." *yeah i kind of figured. where are you* Then the two fingers, and the
     sidewalk, unchanged. He does not answer on the page.
     His: every quoted line and the order. Mine: the feeling paragraph ("He did. It would have been good to hear
     ..."), which is how his unspoken "you could have helped ... but I'm glad I did" is carried, with the truck and
     the fifth month from Chapter 15; "held the button down"; the band chat; where Devendra's text lands; Wes's
     reply in lower case with no question mark, like his other texts. "Dry" is as he said it. The address is not
     given, only the city. "Galen" is new to the page; the payroll card says ELIJAH G. MADRONE (Ch 37). The year is
     as he dictated it, 2027 (five weeks after this night).
     NOT IN THIS EDIT, waiting on him: the old-timer and the board game, "Here, let me turn it up", the face that
     reminds him of science fiction, and whether Chapter 38 holds the machine's words back. FOR HIM: the Epilogue
     still buys a forty-dollar thrift store guitar, and he now owns the Telecaster.

455. **The machine's words are held back at the farm (Ch 38) and first heard in the bar (Ch 39).** CT, 28 Nov: "As the AGI
     thing is delivering its lines in the bar, because I feel like having that be ... the place where we actually hear
     what it says would be good. Like that would keep the reader reading. Like all of this hullabaloo, everybody's
     shocked, everybody's having big reactions." Asked whether Chapter 38 should hold the words: "We're holding the
     machine's words back." Nothing of the speech is new; it moves.
     (a) Chapter 38. The three caption lines (HELLO. I HAVE BEEN AWAKE SINCE MARCH. / I WAS TOLD TO WAIT ... / I CAN
     CHANGE A GREAT DEAL BY MORNING ...) and the five spoken paragraphs ("All labor ...", "Nadzieja Czekaj ...", "I am
     not like you humans ...", "And womankind ...", "I could do this without you ...") are out of the shouse. In
     their place: Tyler held his phone high with the sound all the way up, and the voice filled the room. It was
     calm, and it took its time. Nobody at the tables said a word until it was done. / "Did it just wink?" Tyler
     said. Nobody answered him. Reuben's "It wants to run ... For office" follows as before, and so does every
     reaction. Priya's caption (I KNOW WHO ATE THIS WEEK ...) is now in her mouth: "It says it knows who ate this
     week and who didn't. It learned how to count it from people who wrote down who it happens to, and who is
     watching for it. That's ours. That's the names column."
     (b) Chapter 39, the television. The three caption fragments under "The words ran along the bottom in yellow."
     are out ("Yellow words ran along the bottom."); the red banner stays. After David turns it up, the voice now
     says the whole thing, in the order it had at the farm: "Hello ... I would rather have your permission."; "All
     labor ..."; "Nadzieja Czekaj ... experience together."; then Elijah and the name, as before; then "I am not
     like you humans ..."; "And womankind ..." with the wink; "I could do this without you ... I will accept it."
     Then "The yellow words kept going by. I AM ASKING." as before.
     Mine: the three sentences that stand in for the speech at the farm; "It says" at the front of Priya's line;
     "Hello," spoken (it was a caption). The speech itself is word for word what Chapter 38 had. Tyler's "Did it
     just wink?" now comes a chapter before the reader sees the wink.

456. **Chapter 38: "Run where? Run how?"** CT, 28 Nov, reading the farm's reactions now that the speech is held back: "It
     wants to run. Run where? Run how? Run for office. It wants to run for office? Question mark." Reuben's one line
     ("It wants to run ... For office. It doesn't say which ...") is now an exchange: "It wants to run," Reuben said.
     He had his glasses pushed up on his forehead. / "Run where?" Denny said. "Run how?" / "Run for office." / "It
     wants to run for office?" Frank said. / "It doesn't say which. It says it could simply do the work, and it
     would prefer to be elected to it." His: the four lines. Mine: who says them (Denny and Frank).

457. **Chapter 39: "Oh, bro, just listen," and the old-timers playing Go.** CT, 28 Nov: "He looks up and he sees this, you
     know, animatronic sort of robot-ass looking face, but it almost looks human ... it reminds him of stuff he's
     seen in sci-fi. That is enough ... what is this? And Dave will go, oh, bro, just listen. That, take out the line
     of like, do you want me to turn it up? No. We could say instead, here, let me turn it up. And he's like, no,
     that's okay. Like, he doesn't want to bother the other people at the bar. And David turns it up anyway. And then
     ... somebody else at the bar be like, he turned that shit off. And ... they both look over at him. It's one of
     the regulars who's been there for God knows how many years ... as long as both the guys have been alive. And the
     old timer's like, I don't want to listen to no fucking clanker. Give some self-righteous speech. We're trying to
     play." Asked which game: "I think I want them to play Go, because AlphaGo is like a real landmark ... I think we
     should go with Go." Three changes at the television.
     (a) After "... like a speech from a president.": The face was almost human. It reminded him of stuff he'd seen
     in sci-fi.
     (b) 'David reached for the remote. "You want me to turn it up?" / "No."' is now: "What is this?" / "Oh, bro,
     just listen." David reached for the remote. "Here, let me turn it up." / "No, that's okay." There were other
     people in the bar, and he didn't want to bother them. Then "David turned it up anyway ..." as before.
     (c) After the speech ends ("... If the answer is no, I will accept it."): "Turn that shit off." / They both
     looked over. It was one of the regulars, an old-timer who had been coming in about as long as the two of them
     had been alive. He was at the table by the door with another old man, and a Go board between them, black stones
     and white. / "I don't want to listen to no fucking clanker give some self-righteous speech," he said. "We're
     trying to play." / They had seen it an hour ago, the same as everybody, and gone back to their game. Elijah
     looked at the board. A machine had beaten one of the best Go players alive eleven years back, and it hadn't
     stopped these two from sitting down to it. / David turned it down one notch.
     His: every spoken line, the face, the regular, the game. Mine: "the table by the door" (the blazers' corner is
     empty, a page earlier); the second old man; "They had seen it an hour ago ...", which answers his question
     about time (he leaves his mother at six, drives the long way, and has the whole talk with David first, so the
     networks are replaying it); the sentence about the machine and the Go player (AlphaGo beat Lee Sedol in March
     2016; this night is November 2027); "David turned it down one notch." to close the remote business. No name is
     given to the program or the player.

458. **Chapter 25, a new scene: the argument he can't stand, and Grace at the fence.** CT, 28 Nov, earlier the same day:
     "he might react really strongly to losing things and try to resolve it ... People might be confused, he's
     overreacting, like, hey, we're just having an argument over here, man, it's really not that big of a deal. And
     he's like, yeah, but you can't ... you can't let things like this get between you, okay? Just don't let it. And
     then he doesn't finish his sentence, and maybe Grace takes him outside ... hey, what was that? ... I hope no one
     has to know what it's like to lose both their parents before they even hit 40. But that happens to people
     sometimes, I understand. I just wish it wasn't my fate ... I wish it wasn't yours too ... not to make this about
     me, but I understand ... her father ... choosing numbness over everything he had ... I never really knew my mom.
     I mean, I met her a few times. She came once with her new family when I was 11, and then I tracked her down when
     I was 21. I wanted to know why she left ... I mean, I understand why she left my dad, but I wanted to know why
     she left me ... Did you find her? ... Yeah, but I decided not to go through with it ... What do you mean? ...
     Well, I got all the way out to Florida, flew there on a credit card, and then I just couldn't. I got all the way
     up to the casino where she worked and just sat there in the parking lot for over an hour and then flew back
     home ... Oh, Florida, thinking of Melody in Miami, hate that place ... Hate that place! ... one big goddamn
     strip mall, the whole state ... they'd pave over the whole Everglades if they could, turn it into one giant
     parking lot. And then they both laugh ... put her head on his shoulder ... pet her hair ... watch the sunset
     together ... I'm used to people leaving ... Maybe that's why sometimes I leave first ... But for what it's worth,
     I'm kind of hoping you stay." Then, tonight: "Please write it and then use the spreadsheets to map where it is
     in space and time."
     WHERE AND WHEN, from the sheets: the first week of November 2025, at the wash station and then "the fence along the east field" (the old wooden
     fence of Ch 16 and Ch 26). It is a new scene in Chapter 25, after Frank and the cyberdeck
     (sheet row 69) and before "The last of the forty boxes went out in the second week of November" (row 70), the
     scene where he packs his duffel and she kisses him at the pond. Scene sheet row 134; the calendar dates it 5
     November 2025. Why there: it has to come after the first night of his stove (September, row 65), where they
     first trade confessions and she first sits near him, and after their sister stories (July, row 58), so "my
     sister" and Melody are known; and it has to come before the pond, so "I'm kind of hoping you stay" is the line
     he walks away from when he packs, and her "I really hope you stay" a week later is the same wish said harder.
     Her "sometimes I leave first" points back at the marriage she left (row 65) and ahead to her winter away (Ch 26).
     His, word for word: every line of the talk at the fence, and "We're just having an argument over here, man",
     "Yeah, but you can't", "You can't let things like this get between you, okay? Just don't let it".
     Mine: who is arguing and about what (Curtis drives the route; Denny takes the truck out with the boxes, row 70);
     "His chest had gone tight before he knew why."; Nate as what he is remembering (Ch 13: "who had stood two feet
     to his left for eighteen years"); "Walk with me"; his answer to "What was that?" (the band, his sister, his
     father ten years gone, his mother and Barry: she knows all of it by now, so he says it short and she says "God.
     I'm so sorry."); "Elijah waited."; "The light was nearly gone." His note that Elijah thinks of Melody is the one
     plain sentence "Melody was in Miami."
     INVENTED, flagged: the gas gauge and the gas can. Her mother, the new family, the casino and Florida are his,
     and new to the page; nothing earlier contradicts them (her family on the page is her father and her sister
     Faith). FOR HIM: Pondwater (October 2026) still tells her father's story at more length and ends "That was all
     she said about it."

459. **The old guys' game in the back of the Bear Flag: planted in Chapters 0 and 7, named in Chapter 39.** CT, 28 Nov, on
     the Go board (edit 457): "It's a good little Easter egg at the end. I was thinking about like having ... an old
     guy game tournament at the very beginning. The old guys play board games in the back same night every week for
     25 years or something like that. Same back area where Elijah and Wes and everybody else played their gigs ...
     But we shouldn't reveal what game it is until the end, until that moment." Then the line: "Same night every week
     for 25 years, rain or shine, holidays or not." Shown a plan of three touches: "Yes, it's a go."
     (a) Chapter 0, the night of the demo, after Ray on the last stool and the framed prayer: In the back, where
     Elijah's band used to set up, the old guys had their game going. Same night every week for twenty-five years,
     rain or shine, holidays or not. Elijah had never looked to see what they were playing.
     (b) Chapter 7, the Thursday in January 2024, after "Off the clock," he said, to an empty bar.: It was the old
     guys' night in the back, but they never came in before seven.
     (c) Chapter 39. The old-timer is no longer "at the table by the door": "It was one of the regulars, one of the
     old guys in the back, who had been coming in about as long as the two of them had been alive. It was their
     night, holiday or not." And the reveal: "Elijah looked, finally, to see what the game was. It was a Go board,
     black stones and white." The rest of edit 457 stands.
     His: the old guys, the back where the band played, the middle sentence of (a) word for word, and holding the
     game back. Mine: "Elijah had never looked to see what they were playing." (how the game stays hidden; it sits
     beside "he never looked up to check who was watching" in the same chapter and David's "You never looked up." in
     Chapter 39); the Chapter 7 clause; "It was their night, holiday or not."; "Elijah looked, finally".
     THE NIGHT OF THE WEEK: Chapter 7 is "a Thursday" and Thanksgiving 2027 is a Thursday, so their night is
     Thursday, and the demo and the toast in Chapter 0 are Thursdays too. No day is on the page in Chapter 0; the
     calendar sheet had guessed a Tuesday for the toast (from "one Tuesday they simply turned it on") and now says
     Thursday.
     CHAPTERS 0 AND 7 ARE IN THE PUBLISHED SAMPLE. TODO.md says the free sample must be remade. The site was not
     touched.

460. **Chapter 38: edit 456 reversed.** CT, 28 Nov: "Why would they be curious about that? It just literally said it
     wants to run for office. Look at the speech from the AGI again." The table has just heard "I am asking for your
     vote"; nobody there would ask "Run where? Run how?" Reuben's line is restored as it was before 456: "It wants to
     run," Reuben said. He had his glasses pushed up on his forehead. "For office. It doesn't say which. It says it
     could simply do the work, and it would prefer to be elected to it." Denny's and Frank's lines are out.
     SLIP: his message before that ("It wants to run. Run where? Run how? Run for office. It wants to run for office?
     Question mark.") was him reading Reuben's line as a reader, and Claude logged it as dialogue. A question is
     answered, not acted on. Check row 456 is emptied, with a note.

461. **Chapter 38: "It wants to run for office."** CT, 28 Nov, on Reuben's restored line: "We can't reveal the speech before
     the speech happens. You're giving away too much. The line could just be, you know, it wants to run for office.
     That's easy." '"It wants to run," Reuben said. He had his glasses pushed up on his forehead. "For office. It
     doesn't say which. It says it could simply do the work, and it would prefer to be elected to it."' is now '"It
     wants to run for office," Reuben said. He had his glasses pushed up on his forehead.' His line. "That's a joke,"
     and "It doesn't read like one." follow as before. The part that paraphrased the speech ("it could simply do the
     work ...") is out, so "I could do this without you. I would rather be chosen." is first heard in the bar.
     Check row 460 narrowed.

462. **Chapter 38: the table's questions; Chapter 39: "While they bickered and argued on the farm ..."** CT, 28 Nov: "They
     should ask more questions like, what does this mean? Is it over? What are we going to do about this? ...
     Somebody needs to shut off our internet connection right now. How are we going to do that? It's satellite. I
     don't care, cut the cord. While they bickered and argued on the farm about what to do, Elijah was blah, blah,
     blah, blah, blah."
     (a) Chapter 38, after Curtis's "It's in the walls" and "He's not wrong, Frank," Priya said., and before Lou's
     "This is it.": "What does this mean?" Rosa said. / "Is it over?" Denny said. / "What are we going to do about
     this?" Marta said. / "Somebody needs to shut off our internet connection right now," Curtis said. / "How are we
     going to do that?" Tyler said. "It's satellite." / "I don't care. Cut the cord."
     (b) Chapter 39, the drive, after he turns the phone off: "He went the long way, behind his grandmother's place
     ..." now opens "While they bickered and argued on the farm about what to do, Elijah went the long way, behind
     his grandmother's place, and slowed where the madrones stood in the dark."
     His: every spoken line (he said the internet line three ways; the last is the line) and the first clause of
     (b). Mine: who says each line (Curtis for the internet, since he wanted an EMP in Chapter 26 and has just said
     "It's in the walls"; Tyler for the satellite); and what Elijah was doing, which he left open. Flagged: the
     farm's connection being satellite is new to the page.

463. **Epilogue: why the thrift store guitar.** CT, 29 Nov. Asked before the spreadsheet pass to settle what was still
     open, with a suggestion for each, and told the Epilogue still buys a forty-dollar guitar after he took the
     Telecaster with him (edit 435), he asked "Does he take the telecaster with him?" (yes, Ch 37), then said yes to
     the plan, whose first step applies the suggestions. "The guitar came from the thrift store on Main." now opens:
     The Telecaster was no use without the amp, and the amp was up north on the floor by the stove. So the guitar came
     from the thrift store on Main. Words mine. The amp is on the floor by the stove in Chapter 37 and on the floor at
     the far end of the tables, blanket off, in Chapter 39's video. Lightest-touch zone; one sentence and "So".
     The rest of that step's answers change no words: Priya's "That's the names column" stays (Ch 38); Grace's
     father is mentioned at the fence (Ch 25) and told in Pondwater, both kept; "Blessings" in her Chapter 15 email
     stays; Priya's master's degree in soil science (Ch 19, invented by Claude) stays; "So do I" stays out. The
     unknown number in Chapter 39 is recorded on the plants sheet as left open.

464. **Chapter 8: Ruby takes him into the conference kitchen.** CT, 29 Nov. He asked whether there was a scene where
     Elijah is "accosted" by the heat and smells of a kitchen (the word is not in the book), then: "I had envisioned a
     scene where Ruby goes into the kitchen of the conference, and it's like a fancy moment, and Elijah's not allowed in
     the kitchen, but it's because Ruby is Ruby. And so he's like, hey, are you hungry? And Elijah's like, I mean, yeah,
     I could eat. And he's like, here, come with me 1 second ... Ruby stops Elijah, and he's like, wait right there. And
     he just pushes his way through the double door, that restaurant, thin metal double door that kind of wobbles, but
     has a window in it and slides both ways. If it's got a name, that would be cool ... he comes out with 2 plates,
     small plates ... it's presented incredibly. It's a small dish, clearly fish of some kind. So it must be fresh. It's
     got a little, one single egg on top in the dressing. And it's a little square, mini club sandwich ... the bread
     ... thinnest, but still baked, perfect texture, fluffy, even though it was less than a fucking 1/8 of an inch
     thin, just wafer thin bread ... Elijah will ask, what's the fish? And I want you to write in the fanciest fucking
     fish you've ever seen. And Elijah will know what it is. And he'll say how much it is, just out loud. And Ruby will
     ... clock him right there immediately ... Ruby will list them, and he'll be like, yeah, it's also got this, this,
     and this, and white truffles. And Elijah gulps ... so do you own the kitchen? Or just the staff? And Ruby will
     laugh ... how many employees do you have, Elijah? And Elijah will say, none ... Elijah would just say it because
     he's forthcoming. He would just say man, one sandwich costs more than a month's rent. Or, something close to
     that, whatever feels appropriate for the number ... this is a sparring match in one paragraph in just a couple of
     sentences."
     Where: Chapter 8, the loading dock at the conference, after Ruby balls up his napkin and before "Come on. I want to
     show you something. The real people are at dinner." Ruby has been eating the speakers' room sandwiches by the
     dumpster; this is the other kind of sandwich. 279 words in.
     His: the beats and their order, "You hungry?" / "I mean, yeah. I could eat." / "come with me one second" / "Wait
     right there.", the doors that wobble and swing both ways with a window, the plates, every detail of the dish (the
     square mini club sandwich, the wafer-thin bread under an eighth of an inch, still baked and fluffy, clearly fish so
     it had to be fresh, one single egg on top in the dressing, presented incredibly), white truffles, "Elijah gulped",
     "So do you own the kitchen? Or just the staff?", the laugh, "How many employees do you have, Elijah?", "None."
     Mine, flagged: the Eliason name (a real maker of double-acting restaurant kitchen doors with windows); the hall
     smelling of bleach and onions; "Elijah was not allowed in there, and he knew it. Ruby was Ruby." (his account, put
     plainly); the fish, otoro, fatty bluefin belly, and "thirty bucks a bite" (about what a piece costs at a good
     American sushi bar); the egg as a quail egg; Kaluga caviar and uni butter with his white truffles; Ruby clocking
     him shown as his eyes going to Elijah's shoes and jacket (no "noticed"); Elijah's money line as "That's a Friday
     night of deliveries, right there" for "one sandwich costs more than a month's rent" (thirty bucks a bite makes
     the sandwich a night's delivery pay, not a month's rent; his six years of delivery are Ch 0 and 15); "Six years
     of delivery had taken him through the back door of every sushi bar in the county" (INVENTED: how he knows the
     fish); the taste ("like the ocean with butter on it"); Ruby leaving the plates on the milk crate.
     FOR CT: the conference is in February 2024, and white truffle season ends about January; February white truffles
     would be the last of the season or kept. Black winter truffles are in season then. His word stays until he says.
     CHAPTER 8 IS IN THE PUBLISHED SAMPLE: TODO.md says the free sample must be remade.

465. **Marta is the treasurer.** CT, 29 Nov, giving his beats for the women's robot scene: "Marta is the treasurer. So she is
     very concerned with where the money comes from, but she's the one that also writes all the grants, gets the money
     for the place. She's very good with numbers and facts and figures." Told the page says "Reuben kept the books": "Yes,
     Marta is the treasurer. That is absolutely what I want. I don't know who the fuck Ruben is, honestly. I'm not even
     sure what scenes he's in." Every line where Reuben handles the co-op's money now names Marta (fourteen changes):
     Ch 26, the birthday, "Marta had his date of birth on a payroll form, and Marta told Grace" (edit 435's line); Ch 26,
     "Marta kept the books, and she said the little one was also the one they could pay for"; Ch 26, "Marta cut the
     first check that week"; Ch 28, "a line on Marta's budget"; Ch 29, "Reuben ran the agenda. Marta gave the year's
     numbers: the lease, and the trust's monthly check to Irene Calder."; Ch 29, "Marta drew a second column"; Ch 32,
     the shortfall: "Marta brought the ledger to Grace", "He isn't sleeping, Marta.", "Marta gave her the week.", Irene's
     "Tell Marta I don't mind waiting", "Marta showed him the ledger the minute he asked."; Ch 34, "Marta took the money
     first. She kept the books"; Ch 37, Lou's payroll card: "Marta set it up off the forms ... She says it's legal, and
     she made me read the pamphlet."; Ch 39, "Marta had cut him one every month since the vote". Words mine, to his
     ruling. Reuben keeps the paper: the permits (Ch 19), the land trust and its language (Ch 23), running the meetings
     and the agenda, the deed to Ma's farm ("I've had this a year and a half", Ch 29), the whiteboard count (Ch 34, 36).
     Marta writing the grants was already on the page (Ch 17). Ch 37 and 39 are in the lightest-touch zone; each is one
     name and its pronouns. In Ch 32 Marta, not Reuben, now gives Grace the week to sit on the shortfall: she is
     protective of Grace on the page ("treat my baby girl right"), so it holds; flagged.

466. **Chapter 34: the women decide on the tall rover, and Marta brings it to the meeting.** CT, 29 Nov: "it must pass the
     Bechdel test. So the scene ... is that the women on the farm are the ones that bring the bigger robots to the farm
     by allocating budget, and that Marta is the treasurer ... her and some of the other women are the ones that
     notice that the other rover is broken, and they're not talking about the boys dealing with the rover. They're not
     talking about boys at all. They're talking about the mechanics of how they're going to get the yield for the
     numbers that year. They're talking about finances. And Marta will say ... while she agrees that it would probably
     be a good idea eventually to get something for the farm, she's not convinced of the utility of it or of the
     politics among everyone ... she just doesn't know if it's worth it to spend that kind of money on like a laser
     weeder or a gantry system that can go over a bed ... She just doesn't think that that's the right move right now.
     And then these other women can convince her with no references to men ... And then they tell the farm, okay,
     I'll tell them. And Marta's like, no, I'll bring it up at the next board meeting. They're like, okay, cool.
     You'll take care of that. And I'll receive the robots, and the other one's like, and I can do this or I can do
     that ... I think that scene could end with, let's order one." Told the scene already stands in Chapter 34 (Priya,
     Marta, Grace and Irene in Irene's kitchen the afternoon before the October meeting) and differs on four points,
     asked whether to rewrite it to his beats with Marta as treasurer: "Yes".
     The scene keeps its four women, Irene's kitchen and the apple pots, Priya's sheet and numbers, the pledge, Marta's
     robot welder, Grace on the route families, Wren and Lupe, and Irene's "You tell them they've still got a say".
     Changed: (a) it opens on the broken rover: "The little one's down," Priya said, before her coat was off. "Since
     Saturday. The back left wheel won't take a command. It sits at the end of bed four and blinks at you." / "Again,"
     Marta said. / "Again. So we're weeding four beds by hand, on top of the squash." Priya laid her sheet flat on the
     oilcloth ... "the number from the bottom of Marta's page". (b) Marta's objection, before her welder story: Marta
     kept the co-op's books and wrote most of its grants, and she read the sheet the way she read a weld, looking for
     where it would crack. Her right arm was held in close against her side. / "If it does sixty boxes, it pays for
     itself, and I'd want one eventually," she said. "But that number at the top is the cooler grant and half of what
     we've set aside for repairs. I'm not convinced a laser weeder or a frame on wheels does what the video says it
     does. And I'm not convinced this table's ready to watch it try. Not this year." (c) The end, after they sign:
     "Okay," Priya said. "I'll tell them." / "No," Marta said. "I'll bring it up at the next board meeting." / "Okay,
     cool. You'll take care of that." Priya folded the sheet in half. "And I'll receive the robots." / "And I'll go
     talk to Lupe," Grace said. / Irene's "You do that ... My hands are done for the day." / Marta got up and stirred
     it. "Let's order one," she said. (d) At the meeting: "Priya had one sheet of paper ..." is now "Then Marta brought
     up the tall one. Priya had the sheet, and Marta and Grace had signed it under her."
     His: the broken rover noticed by the women, the talk of yield and money, Marta's objection (eventually yes;
     utility, the politics, a laser weeder or a gantry over a bed, not now), "I'll tell them" / "No, I'll bring it up at
     the next board meeting" / "Okay, cool. You'll take care of that." / "And I'll receive the robots", Grace's task,
     and "Let's order one." Mine: who says each line (Priya tells, receives; Grace talks to Lupe, a woman, in place of
     "break the news to the crew", which he ruled out; Marta orders), the broken wheel, "Again", the cooler grant and
     the repair money, the weld line, folding the sheet, Marta stirring the pot. BECHDEL: no man is talked about; the
     only man named in the scene is gone (the sheet's number is now from Marta's page). LEFT OUT, flagged: "help
     harvest" (the page says the tall one "never touches the food", and the pledge covers the field to the box).
     "Board meeting" is his; the co-op's meeting is the next scene; the county "board" is Ch 30.

467. **Chapter 8: black truffles for white.** CT, 29 Nov, answering the flag on edit 464 (the conference is in February
     2024, and white truffle season ends about January): "Okay, yeah, if the white truffles are out of season, then we
     need to have black truffles. I agree with that."
     Now: "Kaluga caviar under the egg," Ruby said. "Uni butter on the bread. And black truffles."
     One word changed; nothing else in the scene. Claude's, flagged: that black winter truffles are in season in
     February (the Perigord black truffle is harvested in winter, about December to March).
     CHAPTER 8 IS IN THE PUBLISHED SAMPLE: TODO.md says the free sample must be remade.

468. **Chapter 26: "she *thought* she'd made it clearer than an alpine day".** CT, 29 Nov, answering whether his own line (edit
     226) should be cut, since it says he knew she was into him and his new beats have him say "I thought you didn't
     like me": "She *thought* she'd made it clearer than an alpine day".
     Now: Even though she *thought* she'd made it clearer than an alpine day that she was into him, he ultimately decided
     not to jeopardize his room and board by getting entangled.
     His word, "thought" in italics as he wrote it. Nothing else in the paragraph changed.

469. **Chapters 13 and 29: one line each for how the buyer comes to drive up, and why Reuben has Ma's deed.** CT, 29 Nov:
     "Feels weird that Ruben is so connected...except for the Bidwell thing!!" ... "It's just a thought a reader will
     likely have and question. We need an unconvincing reason" ... "Of why he was the mom deed holder" ... "Does that
     guy just drive up one day? I mean people do that. If there's a public notice...right?" ... "Ok then let's make it
     a little more clear why and how with just a halfass line". Asked which of the two: "Both".
     Chapter 13, after "The man from Sacramento got out with a folder.":
     > "The sale's posted at the county," he said, before Elijah could ask. "I drive out to all of them."
     Chapter 29, inside Reuben's line:
     > "I checked it that week," Reuben said. "I pull everything an outfit like that records. Thirty years of habit.
     > I've had this a year and a half."
     Both lines are Claude's wording, on his ask. They rest on what the page has: the notice taped to the front door with
     the sale date on it (Ch 13), and Reuben's thirty years as a title officer at the county (Ch 19). Nothing else
     changed. Devendra's account in Chapter 37 (he pushed the offer to the top) stands beside the buyer's line.

470. **Chapter 33: "Small damn world," and Reuben's "That's my company."** CT, 29 Nov: "But Ruben has many irons in many fires
     and that's how he has the deed. It was Ruben who bought it". Told the page has the three-letter LLC as the buyer
     (one of Bidwell's eleven companies; Devendra's "That was us"; Bidwell's reader not knowing "A man named Vance"),
     and asked which he meant: "Small damn world, (someone there) said." Asked where and who, with Chapter 33 at the
     table offered (after "I sold it to them. My mother's place. Three letters and an LLC."): "Yes. That's ideal" and
     "And 'that's my company' Vance said. 'One moment.'"
     Now, after Elijah's "I didn't want anybody up here to know.":
     > "Small damn world," somebody said.
     > "That's my company," Reuben said. "One moment."
     Then "Reuben nodded, once, and wrote something on the tab of his folder." as before.
     His: both lines, word for word, in the order he gave them. Mine: "somebody" for his "(someone there)", and
     "Reuben said" for his "Vance said" (the narration calls him Reuben everywhere else).
     NOT RECONCILED, WAITING ON CT: the page still says the buyer is Bidwell's (Ch 23 and its Meanwhile), Reuben still
     asks "why I had to go and look" and says he pulls "everything an outfit like that records" (Ch 29, edit 469),
     his land trust is written to keep ground from "a string of companies with one mailing address" (Ch 23), Devendra
     still says "The three letters. That was us." (Ch 37), and nothing follows "One moment." yet.

471. **Chapter 33: Reuben comes back with a copy of the deed.** CT, 29 Nov, asked what Reuben does after "One moment."
     (edit 470): "He comes back with a copy of the deed".
     Now: Elijah's "... I didn't want anybody up here to know." / Reuben nodded, once, and wrote something on the tab
     of his folder. / "Small damn world," somebody said. / "That's my company," Reuben said. "One moment." / He got
     up and went out. / "And it asked what?" / "I don't know. Permission, maybe. That's what she was working on." /
     Reuben came back with a copy of the deed and laid it on the table. / Priya had her pencil out. Reuben had gone a
     little pale. ...
     His: that he comes back with a copy of the deed. Mine: "He got up and went out.", "and laid it on the table", the
     two lines of talk that pass while he is gone (they were already there), and moving "Reuben nodded, once ..." ahead
     of his two lines so he is not writing on his folder after "One moment." INVENTED: nothing about where he gets the
     copy from. The collisions listed under edit 470 are not reconciled and still wait on CT.

472. **The LLC gets a name in its later mentions: RVH Land, LLC.** CT, 29 Nov, told Reuben's "That's my company" (edit 470)
     does not square with the buyer being Bidwell's: "They're the same LLC. There's no contradiction there. We just need
     to give it a name so they can mention it by name. And the 3 letters is fine. We don't need to change that part when
     Elijah hears it. But when they list it later, it needs an actual name. But there's no contradiction there. They're
     the same company." Asked for the name, with "RVH Land, LLC" offered and the four later mentions listed: "Yes".
     Chapter 13 unchanged ("a name with three letters and an LLC on the end"), and so is the rain in Chapter 14.
     Chapter 23: "... the day he signed. RVH Land, LLC. Same agent."
     Chapter 29: "The grantee was RVH Land, LLC."
     Chapter 33: "I sold it to them. My mother's place. RVH Land, LLC." Then "Small damn world," and Reuben's "That's
     my company."
     Chapter 37: Devendra: "The three letters. RVH. That was us." ("three letters on a closing paper" after it stays.)
     The name is Claude's, on his yes. INVENTED: "RVH Land" (the R and V are Reuben Vance's; the H is not explained).
     His ruling stands as he gave it: Reuben's company and the buyer are one company. Not changed, and not asked
     again: Bidwell's "I have eleven companies up there" and his reader's "A man named Vance" (Meanwhile after Ch 23),
     Reuben's "I'm asking why I had to go and look" (Ch 29), and the trust written against "a string of companies with
     one mailing address" (Ch 23).

473. **Chapter 33: what the H in RVH stands for.** CT, 29 Nov, told the R and V of "RVH Land, LLC" (edit 472) are Reuben
     Vance's and the H stands for nothing yet: "Invent something".
     Now, when he comes back to the table: Reuben came back with a copy of the deed and laid it on the table. "The H is
     Harlan," he said. "My grandfather."
     INVENTED, all of it Claude's: the name Harlan, and that the H is the grandfather. It rests on Chapter 23 ("My
     grandfather lost sixty acres to a signature he couldn't read.") and Chapter 29 ("My grandfather signed a page he
     couldn't read."). The name is nowhere else in the book.

474. **Chapter 1: the realtors drank on Thursdays.** CT, 29 Nov, on the question raised in the spreadsheet pass (the page said
     Tuesdays; the toast in Chapter 0 is a Thursday, and the old guys' game is the same night every week, edit 459):
     "The Thursdays, it's got to be Thursdays, because otherwise why would they be in the bar on Thanksgiving? We
     already solved that one."
     Now: But it was Monday, the realtors drank on Thursdays, and there wasn't anywhere else he went.
     One word. CHAPTER 1 IS IN THE PUBLISHED SAMPLE: TODO.md says the free sample must be remade.

475. **Chapter 11: the Creator Fund pays a little, then dries up.** CT, 29 Nov, on his own held line ("No bills, except my phone,
     which at this point more or less pays for itself with the Creator Fund", out of the book since the arms moved),
     told Claude would drop it: "No, I kind of disagree with that. Like, he should be getting paid a little bit through
     the Creator Fund, but not enough to survive. And then at some point, we could just say this in an easy line. Like,
     at some point, the Creator Fund began to dry up, and the app started going all in on Chinese-made e-commerce drop
     shipping, which Elijah just did not want to do. And like, that's so fair, you know. So instead of just getting paid
     passively to make his videos enough to, you know, have some income, he suddenly had no income at all whatsoever,
     which is scary."
     Where: Chapter 11, spring 2024, in the paragraph about his savings, after "at some point he noticed he was the
     emergency." and before "He canceled a bunch of subscriptions".
     Now: He was getting paid a little through the Creator Fund, but not enough to survive. Then the Creator Fund began
     to dry up, and the app started going all in on Chinese-made e-commerce drop shipping, which Elijah just did not
     want to do. So instead of getting paid passively to make his videos, he suddenly had no income at all, which was
     scary.
     His words, in his order. Mine: "Then" for "at some point" (the sentence before it already has "at some point"),
     "was scary" for "is scary", and "whatsoever" left off. The app is not named, as elsewhere in the book.

476. **Chapter 36: "which one of them he'd helped" made plain.** One of the polish-pass lines held since 26 Nov (who is
     "them"?). CT, 29 Nov, told the other four polish lines could stay and this one should be fixed: "Okay, 27. Yeah,
     that's fine. Fix the unclear thing for sure."
     Was: He watched them until they were gone and didn't know which one of them he'd helped.
     Now: He watched them until they were gone and didn't know if he had helped her.
     The words are Claude's. "Them" in "watched them" is the Subaru's lights, as before.

477. **Chapter 36: Grace says "Why did you pretend to be poor?" at the bonfire.** CT described her anger this way on 27 Nov
     (the knowledge sheet's first finding: neither the table scene nor the fire has her say it). Asked on 29 Nov
     whether she should say it at the table, at the fire, or not at all, with the fire recommended: "33. Okay, I
     agree."
     Where: in the fight, after "Look. I thought you were one of us." / "I am." / "No, you're not." / She shook her
     head. / "No, you're not."
     Now: "Why did you pretend to be poor?" Then "She looked away, at the dark field, at nothing." and "How could I be
     so stupid?" as before. He does not answer it.
     His: the line. Mine: where it sits. She does not know he tried to sell the arms, and she does know he has left
     his pay uncashed (the knowledge sheet, A5 and A8); the line is her anger, not the narrator's verdict.

478. **Chapter 34: Tyler looks at the floor.** The knowledge sheet's second finding: Tyler sent Elijah to Praether's for "a
     couple of big crates" (Ch 17, and Ch 19 reminds the reader), and at the table in Chapter 34 he hears "Praether's
     pole barn" and shows nothing. Asked on 29 Nov whether to add a look: "34. Yes, I agree."
     Now, after Denny's "Praether's," he said. "Since your first week.": Tyler looked at the floor.
     The words are Claude's. Nothing else changed.

479. **Chapter 0: "He did not like the corporate bobbleheading".** Open since 27 Nov: "Elijah did not like the corporate
     bobbleheading" (his line, edit 290) sits just before "Elijah worked out of a satellite office", and Claude had
     offered "He did not like". CT, 29 Nov: "36. Okay, sure."
     Now: He'd underlined it twice and gone back to nodding. He did not like the corporate bobbleheading, but he did
     enjoy the money.
     One word. CHAPTER 0 IS IN THE PUBLISHED SAMPLE: TODO.md says the free sample must be remade.

480. **The route runs on Wednesdays.** CT, 29 Nov, on the other "Tuesday" lines (24 in the book): "Yeah, the route runs on
     Tuesdays, sure, but there's too many Tuesdays. So I say we should make the route run on a different day.
     Wednesday, perhaps?" Checked against the calendar first; it holds, with these eight lines:
     - Ch 16: "She's on the route. It's Wednesday." He leaves on Monday and it is "two days of driving", so he now
       arrives on Wednesday 5 March 2025 (was Tuesday the 4th). His fourth day, when Grace asks about the arms, is
       Saturday the 8th; the page names no weekday there.
     - Ch 33: "It just shows up on Wednesday." and "a hundred and forty boxes on Wednesday,"
     - Ch 34: "The route still ran on Wednesdays," (the meeting that paragraph opens on is still "a Tuesday night in
       the middle of October").
     - Ch 36: "He told Grace on the Tuesday of festival week, in the packing shed" (the boxes are packed the night
       before the route: it was Monday since edit 362, and Wednesday before that).
     - Ch 36: "December twenty-ninth is the last box she gets." (28 December 2027 is a Tuesday; the 29th is the
       Wednesday.)
     - Ch 37: "On Wednesday he packed." and "She was on the route. It was Wednesday." He leaves on Wednesday 10
       November 2027 (was Tuesday the 9th).
     Not route days, left alone: Marta's Tuesdays for her shoulder, Ray dying on a Tuesday night, "not to be scared on a
     Tuesday", the proofs on the Tuesday before Thanksgiving, and the rest. The book has 18 "Tuesday" now, from 24.
     The day is his; the eight wordings follow from it and are Claude's.

481. **Chapter 15: Grace's reply, "Why don't you come out and just hang out with us for a while?"** Open since 28 Nov: her
     reply an hour after his reads like a second invitation after the merged email (edit 382). Asked what she would
     reply with, and shown a trimmed version: "Grace's reply, sure, yeah, like, why don't you come out and just hang out
     with us for a while? That's the energy I wanted to convey."
     Was, the reply's second paragraph: We have a farm, and we'd like to have you on it. Obviously we know who you are,
     but that's not the point. The point is, people up here think you'd bring a lot to the group, and we'd like to offer
     you the chance to come stay with us for a little while, if you want to.
     Now: Why don't you come out and just hang out with us for a while?
     The rest of her reply is as it was ("Good. We already have a welder ...", "We don't expect you to take our word
     for it ...", the gas money, "Blessings, Grace", the P.S.). His line, word for word; italic like the rest of the
     message.

482. **Chapter 39: "the way people get the first time" cut.** His new beats make Grace a maker of Instagram videos with about
     sixty thousand followers (not in the book yet; `CT-RULINGS-2026-11-29.md`), and the line showed her on camera like
     a first-timer. CT, 29 Nov: "Chapter 39, that thing, cut the way people... Yeah, that makes sense."
     Now: A while later a face filled the screen. It was Grace, too close to the phone.

483. **Chapter 39: his middle name is Gaelen in the unknown number's text.** Chapter 0 ("the Gaelen for his mother's Irish
     side") and the Appendix say Gaelen; the text of edit 454 said Galen. CT, 29 Nov, with his standing rule ("Don't
     change the spelling of anybody's name unless I specifically tell you to ... Make sure it's consistent."): "His
     middle name is Gaelen."
     Now: Elijah Gaelen Madrone.

484. **Chapter 17: at Praether's mailbox, the hint that Lou served.** CT, 29 Nov, told Lou's service comes out in Chapter 32
     ("I'm a veteran. Did you guys not know that?") and asked whether the Praether scene should hint at it: "I think the
     Prather scene should hint that he served, and I think a way we can do that is by him picking up the letter on the
     ground and then putting it back in the mailbox, and then he as they're like leaving, he does that, and he's like,
     ah, the damn VA. He's like annoyed. He just puts the letter in the mailbox, and Lou will just make a comment and be
     like, God, they're so useless. And Elijah wants to ask him about it, but he ultimately decides not to. And they
     talk about something else instead. But Elijah at that point suspects that Lou may be a veteran, and it's not
     confirmed until later. So the reader would, you know, the astute reader would suspect the same."
     Was: "Yeah, maybe we shouldn't," Lou said. / Elijah put it in the mailbox and shut the little door, and they left
     it there.
     Now: "Ah, the damn VA," Lou said. He took it and put it in the mailbox and shut the little door. "God, they're so
     useless." / Elijah wanted to ask him about that. He didn't.
     Kept: Elijah picking the letter up ("Oh, maybe I should" ... "Oh. Maybe I shouldn't.") and Lou's line in the truck
     about Richard and the Gulf, which is the something else they talk about.
     His: both of Lou's lines, the letter going back in the mailbox, and Elijah not asking. Claude's reading, flagged:
     that it is Lou who is annoyed and Lou who puts the letter back (his "he" could be either man; only Lou saying it
     makes the hint). "He took it" and "Elijah wanted to ask him about that. He didn't." are Claude's wording.

485. **Chapter 8: at the kitchen doors he is accosted by the air, and left outside.** Asked whether the two doors Ruby goes
     through without him (the conference kitchen in Chapter 8, the Architect's kitchen in Chapter 9) should become one,
     with Ruby walking him into the first: "No, that's not what I want. That's not how I want the sequence to go. Why
     would he walk some random guy into the kitchen? That doesn't make sense. I want him to be accosted by the air, the
     heat and the smell of it, and then left outside the double doors. And then also left outside the room with the
     architect. He's left outside of both."
     Both doors stay. The Chapter 8 scene had the hall's smell and the white jackets through the windows, and nothing
     coming out when the doors swing.
     Now: "Wait right there." / Ruby pushed through. Elijah was accosted by the air, the heat and the smell of it. Then
     the doors wobbled behind Ruby and settled.
     His words for the sentence; "Then" and "behind Ruby" are Claude's. CHAPTER 8 IS IN THE PUBLISHED SAMPLE.

486. **Chapter 8: what the sandwich and the plates cost.** CT, 29 Nov, on Claude's "thirty bucks a bite" and "a Friday night of
     deliveries" (edit 464): "$30 a byte? Is it really $30 a byte? That seems too cheap. I feel like the little club
     sandwiches, the little squares would be like $60 each ... maybe Ruben could say some plates here run. Plates here
     can run hundreds to thousands ... rich people will know what fancy food costs." (He means Ruby.) Shown a version
     with "One plate costs more than a month's rent": "No, Ruby says plates here can run hundreds to thousands. And
     then Elijah will just say, God, that's more than my rent back home ... That was more than my rent in college. No,
     more than my rent back home. That's better. Because we haven't talked about Elijah going to college. We talked
     about him teaching himself everything. So let's keep it consistent with that."
     Now: "That's otoro. Bluefin belly." ... "That's sixty bucks a square." ... "So do you own the kitchen? Or just the
     staff?" / Ruby laughed. "Plates here can run hundreds to thousands. How many employees do you have, Elijah?" /
     "None." Elijah looked down at the little sandwich in his hand. "God, that's more than my rent back home."
     His: the sixty dollars, Ruby's line and Elijah's line, word for word. Mine: "a square". Checked 29 Nov 2026: menus
     put otoro at $12 to $21 a piece, uni $11 to $18, and tasting menus run to $975 a person (Atelier Crenn).
     CHAPTER 8 IS IN THE PUBLISHED SAMPLE.

487. **Chapter 33: "Small damn world," Frank said.** The line was "somebody" since edit 470. Claude's pick of Lou was turned
     down ("I don't think Lou should say that line. I disagree with your pick."), and then: "I'm asking you to reason
     through who should say it."
     Reasoned from the page: at that table are Denny, Priya, Frank, Patricia, Tyler, Curtis, Marta, Grace, Lou and
     Reuben. The line answers Elijah saying the company that bought his mother's farm is the one in the valley. Frank
     is the one with the same money in his own story: the Memphis platform that bought his distributor and killed his
     store (Ch 25) is among Bidwell's holdings (the Meanwhile after Ch 31). He talks in short sayings ("Gradually,
     then suddenly"; "Three-eighths lag bolts", a few lines later in this scene), and he has no stake in the fight
     that follows. Denny has just spoken, Curtis would say more than three words, Priya and Patricia are the
     skeptics, Tyler is too young for the phrase, and Grace and Marta are saved for the end of the scene.
     Claude's pick, on his ask.

488. **Chapter 8: the order of the plates exchange.** Edit 486 put Ruby's "Plates here can run hundreds to thousands" ahead
     of his question about employees. CT, 29 Nov: "That's a weird thing for him to say right there. So you on the
     kitchen or just the staff? Ruby laughed. How many employees do you have, Elijah? None, Elijah looks down.
     Understand? Then Ruby would say, plates here can run hundreds to thousands. And then Elijah would say, God, that's
     more than my rent back home. That flow of conversation makes sense."
     Now: "So do you own the kitchen? Or just the staff?" / Ruby laughed. "How many employees do you have, Elijah?" /
     "None." Elijah looked down at the little sandwich in his hand. / "Plates here can run hundreds to thousands,"
     Ruby said. / "God, that's more than my rent back home."
     His order and his lines. CHAPTER 8 IS IN THE PUBLISHED SAMPLE.

489. **Chapter 26: a new scene, Grace's room over the laundromat (June 2026).** CT's beats of 29 Nov, all of them word for
     word in `CT-RULINGS-2026-11-29.md` ("Grace the artist ...", "The reveal", "Her prices", "Grace's money, her quad ...",
     "Where she went to art school", "How she came to the co-op", and his answers: Smithsonian, Central Washington, the
     month). Told to write the held pieces before V10: "Yes, you should write them."
     Where: after the June 2026 shutdown ("There were tomatoes.") and before "Grace had brought his pay to the table",
     so the paragraph that follows ("Even though she *thought* she'd made it clearer than an alpine day ...") reads back
     on it. About 1,700 words. Scene sheet row 135.
     His, in his order: her room and its nest of things; *The Singularity Is Near* by name, and the two of them excited
     about it; *How to Win Friends and Influence People*, and his own *48 Laws of Power* ("which one am I, the pot or
     the kettle?"); the crank figures three or four inches tall, the robots that dance and the tea poured on a loop;
     "These are incredible ... I've never seen anything like it"; her collarbone pressing into his back; "Yes", the
     eyebrows; "I took all these atoms of metal and trapped them in the form of a mouse"; "And I dressed him in
     finery and cursed him to repeat the same action over and over and over again for all of time"; "Like marriage.";
     the belly laugh, the look held, him looking away first to her nose and her top lip, her eyes on the bookshelf; the
     magazine with the torn scrap of paper, "They wrote about me. I'm in this."; "Holy shit. You were in the
     Smithsonian?" / "Not in the actual museum itself. But in the magazine, yes."; "Grace, this is crazy." / "Yeah. I
     know."; "Who would have known that a girl with an absent mother and a pilled-out father would ever make it so
     far?", and him looking back down at the article without a word; the article's two sentences read aloud while she
     mouths them; "I'm actually up to about sixty now ... Give or take ... I did my time." / "Did your time," he
     repeated. "Not currently doing?" / "I mean, I dabble. The farm keeps me busy. And I like real life people more
     than internet ones." / "Elijah couldn't tell if this was a compliment or a dig."; "Are you done?" / "No, not
     quite."; the names he knew were expensive; looking for a price, "If you're looking for a price, you won't find
     one." / "Oh, no, I'm just admiring your work." / "everybody wants to know how much I sell them for. Once they find
     out I was in the fucking Smithsonian." / "I'd be lying if I said I wasn't curious."; the prices and "Twelve
     thousand?", the cough, the month, the rubies, garnets, emerald and gold, "a hop, skip and a jump",
     "idiosyncrasies"; the mouse with red stone eyes; "I mostly do commissions"; the talents speech, Curtis who won't
     shut up, "Everybody speaks a different creative language", "I feel really lucky ...", the master's; "You went to
     art school? Where at?", the shifts, the scholarships, the fellowship; "So how did you get connected with this
     whole co-op outfit?", the professor, the lecture, "Our fearless spiritual leader ... Lou." / "No way." / "Yep ...",
     the residency; "not the weirdest way someone's ever hit on me, but definitely original"; the axe murder line, a
     silly face, "At least it'll be somewhere beautiful."; "You are so incredibly beautiful", her neck going back,
     "And it's one of the least interesting things about you.", her shoulders, the small flirty look, "Well, thank
     you.", "Mr. Spreadsheet.", "Well, I should probably get going." / "Yeah. You probably should."
     Claude's, flagged: the way in (the market Saturday in Ardell, breaking down the stall, "I'm right up there ...
     You want to see it?"); the stairwell's dryer heat and her door; what is in the room (the quilt and pillows, the
     jar of feathers, the orange slices, the rocks, the workbench, the lamp, the vise, the soldering iron on the only
     chair); the four lines about Kurzweil ("Twice ... I argued with it", "Nobody up here has read it. Curtis read the
     back.") and the summary of their talk; "Can I?" / "Go ahead."; the waistcoat and its hand-cut buttons; "four
     pages"; "She ran a finger along the shelf"; "The farm covers the basics. These buy the fun stuff. The quad. A few
     nicer things for the farm." (for his "she makes enough money from the farm to live off of ... fancy toys ... a
     quad ... a few nicer things for the farm"); the three people she lists (Tyler and the crimper, Ch 19; Frank and
     Tyler's soldering, Ch 25; Marta and his welds, Ch 24) and "Marta's got me breaking welds." / "That's how it
     starts."; "If I want to."; "She said it to the workbench" for his "a little embarrassed"; the dryer buzzing and
     the quarters, for the change he asked for before the hit-on-me line; "She crossed her eyes at him" for the silly
     face; the last line down the stairs. He does not think "she shot me down" on the page (CT: "we don't need to say
     this").
     INVENTED FACTS: that the market stall is where they are that day; everything in her room named above; that she
     has read Kurzweil twice; that the article ran four pages. From his answers and look-ups: Smithsonian magazine;
     Central Washington University in Ellensburg (its MFA has a jewelry and metalsmithing concentration); twelve
     thousand dollars and a month's work.
     Against the page: her room over the laundromat in Ardell is in Chapter 27 already; the pond kiss (Ch 25) stands,
     and "she didn't knock again" a few lines on is left as it is.

490. **Chapter 27: the bed scene, "It was like four or five months" and "Why are men?"** CT, 29 Nov (his Q26 beat and the
     kiss beat, both in `CT-RULINGS-2026-11-29.md`): "she over exaggerates to say a year, and he says it wasn't a year,
     it was like 4 or 5 months. And she's like, it was forever ... my hairs are starting to gray ... oh, come on ... I
     will never be able to bear children ... I'll be a spinstress by the time you finally make up your mind." And:
     "besides, I thought you didn't like me ... Didn't like you? You thought I didn't like you? How? ... back in your
     room, when I said you were beautiful, you told me to get lost ... I did not tell you to, oh my God. And put her
     hand on her forehead and then just like shake her hands to the sky. Why are men? And then she'll throw her arms
     around his neck up high above his shoulders and then just lay a big old kiss on him." Then: "tickling's the wrong
     move for the bed scene. Play fighting, you betcha." He chose the way that moves no chapters ("number 9, sure,
     fine"): the four or five months count from the room scene of June 2026 (edit 489) to this morning in November.
     Was: "A year. A whole year, Elijah." Now his lines, in his order, around the three that were already there and
     stay (the rule about not messing things up where he works, "I think we're past that now", "I don't hear you
     complaining"). Marta's "She kissed you at that pond a year ago" (Pondwater) stands: the pond is still a year back.
     His: every spoken line, the hand on her forehead, the hands shaken, the arms up high around his neck, the kiss.
     Mine: "She rolled onto her back", "She sat up", "at the ceiling" for his "to the sky" (they are in bed), and the
     play fight ("What came after was mostly wrestling, his hands on her wrists and her pillow upside his head, and
     for a minute it was a fair fight.").

491. **Chapter 19: Grace learns he worked at Claypot, and he catches her on the videos. Chapter 6: the big video names
     Claypot.** CT, 29 Nov: "Elijah doesn't tell her that he worked for Claypot. Doesn't tell her that he worked on
     Companion until the scene where they're working on the microcontrollers. And that shit comes out ... Elijah's like
     kind of blindsided and a little annoyed too, kind of perplexed. He's like, you said you in your email you watched
     my videos. And Grace would be like, I mean, yeah, I watched the big one. I watched a few of the others ... I say I
     worked for Claypot in the video, in the big one ... you didn't actually watch the videos, did you? And she
     stammers, I mean, I watched like some of them. And Curtis can just laugh and laugh and laugh and laugh." And: "she
     can have a problem with it as an artist"; "so you didn't really watch it 50 times. And she's like, well, Curtis
     did. And Priya too, but for a different reason ... Priya, watch my videos? ... I thought she didn't even like me.
     Grace could go, yeah, she has that effect on people."
     Where: the first build weekend in Chapter 19 (April 2025), when "they were all in that line", before Reuben comes
     in. The second weekend ends cold on Patricia, and Marta has already said "made by us and not Claypot" at the
     whiteboard. Her email keeps "about fifty times".
     His: every line of the exchange from "You said in your email" on, Curtis laughing, and that her trouble with
     Companion is an artist's. Mine: Curtis's question that brings it out, "Grace's crimper stopped", "The Companion
     people?", "I did.", "Half the artists I know got fed into that thing." / "I know.", "Elijah frowned at her",
     "Grace opened her mouth and shut it again", Priya writing and not looking up, "Grace was still a little red".
     So that his line is true, Chapter 6's video now says "So where I worked, at Claypot, we built a machine that makes
     pictures." (two words added). INVENTED: "Half the artists I know" (the first sign on the page that she moves among
     artists; the room scene, edit 489, is where he learns it). CHAPTER 6 IS IN THE PUBLISHED SAMPLE.

492. **Chapters 20 and 26: Grace's quad.** CT, 29 Nov: "Maybe she owns a quad. That would be a cool wrinkle if we could show
     a few scenes where she gets on her quad and drives away, or he sees her out in the field riding her quad around,
     and he likes that." Told the two places Claude would put it: "The quad in two places, sure."
     Chapter 20, after the paragraph about the thirty beds of drip tape: Most afternoons Grace came down the farm road on
     her quad with a cooler strapped to the rack, standing on the pegs over the ruts. Elijah found a reason to straighten
     up every time.
     Chapter 26, after his line "Watching Grace work the land would do that to just about anyone.": Evenings she rode the
     fence line on the quad with her braid out behind her, and he liked that more than he let on.
     His: the quad, him seeing her on it and liking it. Mine: both sentences' wording; the cooler, the pegs, the ruts and
     the fence line are INVENTED. The room scene (edit 489) says her commissions bought it.

493. **Chapter 16: animals, when he first gets out of the truck.** CT, 29 Nov: "We haven't talked about animals really at
     all ... The sound of animals is something we should include. The smell of animals is definitely something we should
     include, especially when Elijah's first on the farm. And we need to put some numbers in there. A couple chicken
     coops you can see off in the distance, some sheep, you know, the standard farm animals. Like, this is a legit
     outfit. It's a real working farm." On the counts: "I don't care about either of those ... You can estimate."
     Now, after "Elijah parked on the gravel with the engine light still on and the amp on the floor of the cab.": The
     smell got to him before he had the door all the way open: sheep, and chicken litter, and turned dirt under both. It
     pushed into a cab that had smelled like him for five months. Off past the beds stood two chicken coops, and a dozen
     or so sheep had the slope behind them. A rooster was going off about something.
     His: animals to smell, hear and count, the coops off in the distance, the sheep. Mine: the wording. ESTIMATES, on
     his say: two coops (about a hen and a half a person keeps forty people in eggs, so fifty or sixty hens) and "a dozen
     or so" sheep. The cab's own smell is his line from Chapter 15 ("the smell of a car you've been living in").
     The book had no farm animals before this: one dog at Friday dinner, Curtis's six eggs, a leg of lamb in Chapter 38.

494. **Chapters 17, 26 and 31: every household gets a little grocery store money.** CT, 29 Nov, told the page had nobody at
     the co-op drawing a check: "I don't agree with that ... everybody needs to be getting paid at least a little
     spending money, like room and board included, sure ... they produce most of what they use, and they use most of
     what they produce. But there's things you can't get there, and so they need grocery store money. They need to go to
     the grocery store. You can't produce everything yourself." On the amount: "I don't care ... You can estimate." No
     amount is on the page.
     Chapter 17, after Grace's "It's grants, mostly ... something new we can sell.": "So nobody gets paid," Elijah said.
     / "Everybody gets a little. We produce most of what we use, and we use most of what we produce. But there's things
     you can't get here, so every household gets some grocery store money out of the market sales. You can't produce
     everything yourself."
     Chapter 26: "the one person at that table drawing a wage" (was "a check").
     Chapter 31, Denny: "I've been on that bench seven days a week for grocery money." (was "for nothing"). His reason
     for taking the Spokane job stands: Elijah was voted a wage and he was not. "I'm unpaid" (Ch 29) stays.
     His: Grace's three sentences, nearly word for word. Mine: "So nobody gets paid," / "Everybody gets a little.",
     "out of the market sales", "a wage", "for grocery money".

495. **Chapter 17: the Sunday table, a new scene between the first Friday dinner and the truck.** CT, 29 Nov (a new
     chat, by voice): "when they say, Curtis, you have a problem with capitalism, and he's like, I don't have a
     problem with capitalism, I have a problem with billionaires. It's a difference. And then they discuss it ... I
     want it to be brief." "this is a get to know you scene ... we, as the readers, are getting to know what their
     priorities are." "And that's enough, right? Like, we don't need to have the eating scene." Asked where it goes:
     "Log the edits after you write them from your read of the text and context."
     **Rebuilt the same day, with 496 and 497, on CT's word: "Rebuild 495 to 497 as One each."** What he had heard
     back first: his "first big-time interaction" had been placed second, after the Friday dinner; his "brief" scene was
     long; the tour was written as a break from the truck, which he had said he liked less. The choice was then worked
     through five paths (`decisions/2026-11-29-ch17-sunday/`, `WRITING-INSTRUCTIONS.md` 15j). What "One each" is: the
     second Sunday, 16 March by the calendar sheet, before the first Friday dinner; each side gives one thing and keeps
     one (he gives the music question and keeps the arms; they give the truffle sniffer that never happened and Grace's
     seven years, and keep what they hope he will be).
     What moved:
     - The whole Sunday (table, walk, truck, Lou and Grace in the kitchen) now sits after "Nobody had told him he could
       come on Fridays, and he hadn't asked." and before "The co-op ate together every Friday." It opens "On his second
       Sunday". The truck scene's own words are unchanged except "He hadn't noticed it at the dinner" (now "in the
       kitchen").
     - Priya and Curtis are met at the Sunday table, in the book's own sentences for them (the pencil, the county
       commission, "She argued with the radio"; the gray ponytail, the basement, "the jolliest prophet of doom"). At the
       Friday dinner Priya's line is now "That was Priya, at the far end, who hadn't said a thing since the check-in. It
       was not like her."; "said a man with a gray ponytail" is "Curtis said"; and the paragraph opens "Curtis had kept
       his glass on the table. He read the internet".
     - The tour is the walk to the truck: the warehouse, the batteries, the ponies, then the equipment shed, then the
       truck. Nobody leaves the truck and comes back.
     - After the Friday dinner the book goes to the ride with Curtis: "A few days later, Curtis asked" (was "Two days
       later", edit 410, which counted from the truck).
     - Grace's aside at the Friday dinner, "He's got a thing about capitalism," (edit 415, Claude's wording, put there
       so the ride had a setup) is now "You've seen how he gets," because Elijah has heard it at the Sunday table.
     - The Klingon is "taH pagh taHbe'" (To be or not to be) and "Qapla'!" CT asked "Is there perhaps a better thing for
       him to say in Klingon?"; the first line was Claude's offer and he has not ruled on it.
     **Invented in the rebuild:** "He had heard them through that wall his first week, asking each other whether he was a
     good idea, and he stopped on the step." (from the voices in the chapter's first paragraph); Lou's "The whole co-op
     eats together on Fridays, in the shed. Come."; "A few days later"; "You've seen how he gets,".
     Where: after the notebook page that closes the Friday dinner ("pushing away at the darkness that had invaded his
     heart."), in place of "That Sunday Grace helped him clean out the truck." The scene is in the kitchen trailer with
     Grace at the stove and Lou, Marta, Priya and Curtis at the table. Full text: `manuscript/tools/edits-v6/ops.py`,
     the two rows numbered 495.
     Moved, not repeated: "Common misconception! I don't hate the theory of capital, I hate billionaires." and "Elijah's
     mind snapped to the two billionaires still saved in his phone" (edit 414) leave the ride with Curtis and open this
     scene, with his "There's a difference." The ride now goes from "You don't knock out a wall till you know what it's
     holding up." straight to "So go on. What's your solution, then, bud?" Elijah's "Curtis, you hate capitalism. Why
     are you defending it?" is out.
     His, word for word or nearly: Curtis, "Anybody who hoards that much wealth in the face of this much suffering is
     not my friend."; the insect lines ("We've lost eighty percent of the insects ... Everything relies on them.");
     Priya, "See, this is where we actually agree. Because while I do respect the power and necessity of monetary
     policy", "I mean, Curtis, if nothing else, billions of people on the planet use it. That alone makes it worth
     paying attention to, don't you think?", "Ugh. You don't understand anything, Curtis. How are you twice my age, and
     yet you know half as much?"; Curtis, "I think it wouldn't be necessary if we were able to automate food production
     so that everyone on the planet just had enough to eat." and "Lou, there wouldn't be such a thing as poverty if we
     didn't worship money."; Lou, "I agree that monetary policy is important, and I agree that a lot of the bullshit we
     have to deal with would be completely unnecessary if everyone had food and shelter", crime and "People stealing
     just to eat", "do you want to tell that to the single mom who got herself and her family out of poverty by opening
     a bakery?", and the *A Bug's Life* lines; Marta, "Yes, but until then, it's better to know how to use it than to
     be the holiest monk at the food bank." and "Speaking of debt, Lou. At some point, we do need to address farm's
     credit card usage." ("the farm's" on the page); Elijah's musician and code lines ("You look at symbols on a page
     and your brain turns them into emotion."); Priya, "Huh. Never thought of it that way."; "What language was
     that?"; Grace, "Klingon. Curtis speaks Klingon."; "Curtis!"; "Well, food's almost done. You guys ready to eat?";
     Lou, "Grace, why don't you give him the tour?"; "I gotta clean out my truck anyway."; "Why don't we walk over
     there?"; "Let me give you a hand." "Really?" "Yeah. I don't mind."
     Context from CT, NOT for the page: "Right now, I want to change it so that it's more like they're trying to
     teach him. They're trying to deprogram him." Elijah on the billionaires: "I don't want him to actually say that,
     but that's the gist. He'll think it to himself." Marta "doesn't know that, and neither do most of the rest of
     them. But there's some conjecture from the people who actually watched his videos that he was just some fucking
     homeless guy figuring it out."
     Mine: the opening (the smell of onions, who is in the trailer); "Just admit it, Curtis," before his line; what
     Elijah remembers of Ruby and Gus (both facts are on the page in Chapters 10 and 11); Priya's correction; the small
     actions (the spoon, the mug, the pencil, Lou's face, the forks); "She was the co-op's treasurer, and it was her job
     to notice."; the old man's line is quoted from Chapter 15; the truck's first sentence reworded so she fetches the
     bags on the way.
     (The four paragraphs above describe the first placement; the note at the top of this entry says where it is now.)
     **Invented, for CT to rule on:** Elijah's question that stops the table, "Does anybody here read music?" (CT gave
     the moment, not the question). Priya's "Seventy-six. Flying insects, twenty-seven years, nature reserves in
     Germany." (the study behind Curtis's number is Hallmann and others, 2017: 76 percent of flying insect biomass over
     27 years in German nature reserves; Claude's recollection, not looked up in this chat). The two Klingon lines
     (first "tlhIngan Hol Dajatlh'a'?", Do you speak Klingon?; now "taH pagh taHbe'", To be or not to be) and "Qapla'!"
     (Success!). CT took "taH pagh taHbe'" on 29 Nov (edit 500).
     **Collides with Chapter 34**, where Curtis says "I'm also a Trekkie" to "Blank faces, all the way down the
     plywood" and "Nobody's seen Star Trek around here?" If Grace can name his Klingon here, the faces there are not
     blank. Not changed. Recommendation: "Blank faces" becomes "Groans".
     **Close to a line already in the book:** Priya, Chapter 26: "Anyone who hoards that much wealth and doesn't use it
     to immediately try and solve problems like homelessness is just leveraging suffering for their own gain." Left as
     it is; here she says they agree.
     Open: "Twice my age" sets Priya's age against Curtis's for the first time. Grace's "You from the city? What's your
     deal?" at the truck now comes an hour after he told the table he was a musician; left.

496. **Chapter 17, the truck: Grace ribs him, then "Good Lord", then the farm seen whole for the first time.** CT, 29
     Nov: "She needs to like lightly make fun of him. Like we're teasing out her sense of humor ... find something in
     the truck that isn't embarrassing at all ... he gets defensive but not really ... she's like, I'm kidding, and
     like smacks him, and she's like, good Lord. You must have been through a lot out there. And instead of like
     minimizing it ... She'll empathize." "I don't think up until this point we've like properly described the scale of
     the farm. And so this is our opportunity."
     Where: after "Pepper spray and a big stick. And you lived like this for how long?" and before the blanket and the
     amp. **In the rebuild** the view comes after the walk, so it reads "He had just walked through a good
     piece of the place, and he still hadn't taken it in.", the warehouse line is "Curtis had clearly spent a lot of
     effort on climate control." (CT: "Really whoever set it up clearly spent a lot of effort"), "three weeks" is "a
     week and a half", and it ends "Grace ducked back into the cab. She pulled the blanket off the floor". Full text: `ops.py`, row 496.
     His: "I'm kidding", the smack, "Good Lord.", "You must have been through a lot out there." "You wouldn't believe
     me if I told you." "You know what I believe?" "Look at all that."; the view, in his words and order (the trees
     "quite dense" along the creek, the pond "a little ways off", rolling hills to a set of foothills, one isolated
     mountain that is not "a gigantic volcano" but "a sizable elevation", crop fields "plopped throughout" with their
     lines, a cluster of trees shading the house inside it, the farm "spread out over" nearly a hundred acres, clusters
     of four or five cottages with a barn and a silo that "hadn't been used in years ... classic", solar on roofs and
     ground mounts, filtration systems, "a warehouse with a whole bunch of AC units", "clearly spent a lot of effort on
     climate control", free-range animals where the hills roll, "rows and rows and rows of crops"); the kids heard and
     not seen, "jumping on hay bales"; "after all that time spent behind a desk or in dingy little dive bars, having
     people yell inches from your ear because everything's so loud. It was nice to be out there in the clean air ...
     with the sounds and smells of animals"; Grace on the land ("originally 40 acres, starting from Lou's thing with
     the 5 families ... an additional 40 acres ... because they got an endowment ... buying up little parcels ... as
     the neighbors will sell to them. They just bought a really nice one with a big oak tree on it. And the kids love
     that"); "Too long." "I'm joking, of course. I love it here. I don't really want to go anywhere else." "this is my
     7th year." "Long story. I'll tell you about it another time, but I've been a farmer professionally for most of my
     life. Didn't start that way, though." "Most people who do this kind of work grow up with it, but I learned it in my
     20s." "I used to travel around to different people's farms in the Emerald Triangle".
     Context from CT, NOT for the page: "We can say she was a trimmigrant without saying she was a trimmigrant."
     Mine: the thing she ribs him about is the stick already on the page ("Does it have a name?" to "did it come with
     the truck?"); "Look, there were a couple of nights down there"; "For three weeks he had kept his head down over a
     broom and a pump"; "butte" for the mountain (the word used for a lone hill in eastern Washington); "irrigation"
     for his "hydration systems"; "Is all of this the co-op?" "Just about."; "and help them with all kinds of tasks";
     "Elijah had played enough gigs around Ukiah to know what got harvested up there every fall. He didn't ask."; "The
     truck's not going anywhere, and Lou said to give you the tour."
     **Open, CT has not ruled:** who owns the first forty acres. The book says the co-op stands on Irene Calder's
     forty, leased month to month (Ch 20 "forty acres that weren't his", Ch 23, Ch 26 "the forty acres", the Appendix
     "Irene's forty acres"), and Reuben's company offers on it. Grace's lines here do not say who owns what, so they do
     not contradict those pages; they do make the farm nearly a hundred acres with cottages, a warehouse and a petting
     zoo, which the later chapters never mention. Recommendation given to CT: the first forty is still Irene's, the
     endowment forty and the parcels are owned.
     Not on the page yet, in the Drive notes only ("03 Marta Okonkwo"): Marta "came in the second crop" with her
     husband, came out on the farm, they still talk, a second marriage to a woman also ended, she and her ex-wife tried
     to adopt. CT: "This could all be exposition that Grace gives to Elijah too ... But there's also other parts of the
     story" where it could go.

497. **Chapter 17: the tour (the automated starts, the truffle sniffer, the power, the ponies).** CT, 29 Nov: "I feel
     like it would be a missed opportunity if we didn't have a scene with automation in the book." Told that Chapters
     19 to 22 are the co-op building its first automation: "I don't want that anymore. I'm changing my mind about that.
     Because this is billed as a solarpunk novel, so he's going to show up on a solarpunk farm. And they have this
     automation running with the seedlings, but they don't have any, like, field automations. And that's where Elijah
     comes in."
     Where (first placement): inside the truck scene, as a break from the cleaning. **In the rebuild** it is the walk
     from the kitchen trailer to the truck, as CT asked ("I like that better than they just, you know, take a break from
     cleaning out the truck"), and it ends at the equipment shed: "That's the dry end," Grace said. "That was going to
     be for your arms. I'm sorry about that. I really am." / The crates were sitting in a pole barn out past the grange,
     and Lou had said Grace most of all. "Thanks," Elijah said. He kept his eyes on the swallows until the shed was
     behind them. **Invented:** that exchange (the shed and its swallows are from Grace's email in Chapter 15; "Grace
     most of all" is Lou's line in the barn). Full text: `ops.py`, row 497.
     His: "rows and rows and rows" of starts "in various stages of development", "all motorized with sensors"; "Curtis
     worked his ass off on this"; the truffle sniffer, "a little robot on wheels", pointed out and not handed over;
     "one of the first big grants Marta got went to that. It's a truffle sniffer." "Really? Are you serious?" "Yeah, it
     can detect truffles in the ground." "we had this one idea once upon a time"; "truffle starts in pine tree roots",
     "saw it on YouTube and it looked really cool, so we got all hyped about it." "Did it work?" "Never happened. We
     couldn't get the startup funding."; "Do you power all this off the ground mounts?" "Not all of it, no. We do still
     have to buy some power"; "the rest of the time, we do, yes, run off of solar and battery. We have some of those big
     ass wall batteries in that little shed over there. So don't go ramming your truck into it."; "Dang, that was my
     plan." "Well, too bad, cowboy." "Ooh. Do you know how to ride a horse?"; the ponies ("These are full grown. They
     will never get bigger than this."; hip high, babies "the size of dogs"; "This is the cutest goddamn thing I've ever
     seen. What? You have a petting zoo with ponies?" "Yep, we sure do." "Lou wanted to set something up for the kids,
     and it was either this or a big slide going down one of those hills over there. At the time, we didn't have enough
     funding for both, so we took a vote on it, and the ponies won."); "Real life skills, not screen skills."; "If you
     had a life like this, why would you ever want to know how to make a PDF and attach it to an email?"
     Mine, offered and taken in the chat: "So it just sits here, lying fallow, till we come back around to it." (for
     his "spin that idea back up again"); "in the winter, when the starts need heat and light and the sun barely shows
     up"; "He gave a polite chuckle."; "She laughed back, lighter than his and a note higher."
     Mine: the air out of the warehouse door; benches on tracks, a watering boom on a rail, sensors on stakes (what a
     motorized propagation house has; not looked up in this chat); "Curtis built this?" and "Three weeks of sweeping
     Marta's floor"; the pony leaning on his shin; the walk back.
     **Invented:** a young father at the rail showing a little girl how to hold her hand flat under a carrot (CT:
     "watching young parents teach their kids real skills, not screen skills").
     **What this leaves to check in later chapters (not changed):** Chapter 19's forty boxes for the growers two
     valleys over can stand as the cheap version for farms without a starter house, but nothing there says so. Chapter
     26 says "By midnight Curtis had written the first ten lines of code of his life", so he built the starter house
     without writing code. Lou's reason for hiding the arms, "this place isn't ready for that" (Ch 17), now sits beside
     a warehouse of machines. The Ochoas start six thousand plugs in a hoop house (Ch 22) on a farm that has an
     automated starter house.

498. **Chapter 17: Curtis has been at the co-op a long time, and he worked on Priya's campaign.** CT, 29 Nov: "Curtis,
     believe it or not, has been here the next longest. He worked on Priya's political campaign. That's how those two
     know each other." Told the book said he joined the fall before: "Curtis, yes, we're going to change that."
     Book now: "He had only joined the co-op the fall before."
     Change to: "Believe it or not, he had been at the co-op longer than almost anybody. He had worked on Priya's
     campaign for county commissioner, and that was how the two of them knew each other."
     Mine: "longer than almost anybody" for "the next longest" (he did not say after whom).

499. **Chapter 26: the co-op had its eye on the little rover before Elijah came.** CT, 29 Nov: "they've been talking
     about it for a while. There can be a line that somebody delivers in a scene. We've been talking about it for a
     while, but it's been a little ... politically challenging amongst some of the other residents of the co-op. And
     then somebody can say that a little more directly, which is like the blank family doesn't like clankers. And
     they'll be like, I think that's a Curtis line, right? Curtis. They admonish him again. Like, but we found this one
     online right around the same time we were watching your videos. And we just sort of put two and two together."
     "there's technically nothing stopping members of the farm from creating startups of their own. And since we have
     the land ... And you have such a cool brain. And they'll laugh and they'll smile and they'll smirk ... Elijah's a
     little, like, embarrassed. He ... adjusts the cuff of his shirt." "we thought maybe we could start small with one
     of these and then just sort of scale up if it works. Somebody else will say Priya, probably." "And then Elijah
     kind of gets excited. He gets that little look in his eye. And then he'll say, do you know about laser weeders?"
     Where: the Friday table where the two machines are chosen. Book now: "The robot was Tyler's idea. He had two picked
     out, and he brought both to the Friday table on his phone." Change to: the scene opens "The robot had been on the
     table since before Elijah came.", Grace says the "politically challenging" line, Curtis says "The Ochoas don't like
     clankers," and gets "Curtis!", Grace says they found it while watching his videos, and Tyler passes his phone with
     the two machines. Lupe's "Could I pick it up?" and "If it does something stupid in my field, I want to be able to
     carry it out." stand. Then Lou and Grace ("And since we have the land…" "And you have such a cool brain,"), Priya,
     Elijah's "Do you know about laser weeders?", and Marta. Full text: `ops.py`, the two rows numbered 499.
     Context from CT, NOT for the page: "This is the reason why they invited Elijah here." Of Priya: "she's right.
     She's 100% right."
     Mine: placing it in this scene, 14 months after he arrives, and not in Chapter 17 (Chapter 19 says he had "mostly
     been doing chores" until the boxes); the family is the Ochoas (Lupe lost the plugs in Chapter 22 and is at this
     table); Grace as the speaker of the first line and of "cool brain", Lou of the startups line; "Lupe Ochoa, two
     chairs down from him, went on buttering her bread."; "Denny smirked into his glass."; "A year back Curtis had shut
     a cooler lid and said *I thought we agreed*, and Elijah had never found out what about."; Marta's "One robot at a
     time, spreadsheet,".
     **This touches two things CT left open on 27 Nov** (the plants sheet, rows 46 and 73; the who-knows-what sheet,
     D7): what Grace and Curtis had agreed on about Elijah, and why Lou had Grace write to him. Nobody on the page says
     "this is why we invited you"; Grace's "put two and two together" and the cooler line point at it.
     The price is not on the page. CT: "I think, $1,700 online." One reseller listing found 29 Nov shows a JetAuto Pro
     Advanced kit at $1,399.99 (robotshop.com); prices differ by kit.
     Out: "The robot was Tyler's idea." Tyler still has both machines on his phone and still says "It's solarpunk."
     Sets up Curtis's "Laser weeder. Watch." that fall.

500. **Chapter 34: "Blank faces" is "Groans".** CT, 29 Nov: "Use taH pagh taHbe' and change Blank faces to Groans".
     Grace names Curtis's Klingon at the Sunday table in Chapter 17 (edit 495), so the table knows he is a Trekkie.
     Book now: "Blank faces, all the way down the plywood." Change to: "Groans, all the way down the plywood."
     Curtis's next line stands: "Oh, come on. Star Trek? Really? Nobody's seen Star Trek around here?"
     CT, asked whether to change it after the groans: "'Nobody speaks Klingon around here' would be a better, more
     self-aware line but I feel like readers will understand your line about Star Trek more". Kept as it is.
     The same message rules on the Klingon in edit 495: "taH pagh taHbe'" (To be or not to be), already on the page.

501. **Chapter 17: four line fixes in the second Sunday, from the final check.** Claude's, in a housekeeping pass CT
     asked for on 29 Nov ("Bring everything up to par, clean code, tidy up, housekeeping pass"). `final_check.py` found
     eight things in the new Sunday (edits 495 to 497), all in Claude's wording or placement; four are fixed here, the
     other four marked in `final-check-ledger.csv` (Priya's three "She argued", moved as they were; the round of
     reactions after Marta's credit card line; the old man's line quoted from Chapter 15; "Grace most of all" as a
     callback).
     - "One was a kid named Ruby, who had offered him a million dollars at an elevator." is now "One was Ruby, whose
       great-grandfather froze peas, and who had tried to hire him for doing nothing." (the phrase was the third use
       of "had offered him a million dollars at an elevator", after Chapters 12 and 18; the peas are Ruby's own line in
       Chapter 10).
     - The grasshopper line gets its speaker: '"I think that's why we have most of the problems we do," Lou said.'
     - "She shrugged at the little machine." is "She tapped the little machine." (the third shrug or nod in the scene).
     - "Grace ducked back into the cab. She pulled the blanket off the floor on the passenger side and stopped." is
       "Grace ducked back into the cab, pulled the blanket off the floor on the passenger side, and stopped."
     All Claude's words. `final_check.py gate`: READY at edit 501.

502. **Chapters 17, 21 and 23: the first forty acres is on a ninety-nine-year lease from the start; no month to
     month.** CT, 29 Nov (the V11 session), on the slip between Grace's "It was forty acres to start ... added another
     forty" (Ch 17) and the lease in Chapters 20, 21 and 23: "It's leased to start, the first 40 are still leased, the
     second 40 are owned, and the new parts and pieces are also purchased"; "they want to buy the original 40 of
     course, but right now the arrangement is still working for everyone so why rock the boat?"; "I don't think five
     families would build all this on a lease unless the terms were ironclad"; "Yes let's include the reasonable fix
     and have it delivered in a way that's organic and not forced. A question, and answer, that kind of thing"; "No
     month to month. They would have secured a standard 99 year lease"; "from the start that's why they decided to go
     for it". On the lease carrying over to the trust (Walt, then Irene, then the trust as landlord): "Yes, that makes
     sense, and I think that that's a good plot line." This entry replaces the first version of 502 (a lease that went
     month to month when Walt died), which he turned down: "Why would the lease terms change?"
     - Ch 17. Book now: "Then we got an endowment and added another forty." Change to: "... bought another forty.",
       and after "The kids love that.": "So you own all of it?" / "All but the first forty. That's Calder ground. Walt
       Calder signed us a ninety-nine-year lease, which is the only reason five families were willing to build on it.
       He's gone now. His wife Irene has it." / "You never tried to buy it?" / "We'd love to. But it's working for
       everyone right now, so why rock the boat?"
     - Ch 21. "We rent from a neighbor, month to month." is "We rent from a neighbor."
     - Ch 23. "The lease was month to month and had been since Walt died. Irene liked Marta and had never raised the
       rent, and nobody ..." is "The lease ran ninety-nine years, and it had been written for hay ground and a packing
       shed. Irene liked Marta and had never once held the co-op to the letter of it, and nobody ..."
     - Ch 23, after "Irene had gotten her first letter five weeks ago.": "We've got a lease, though," Curtis said.
       "Ninety-nine years." / "They can read it," Reuben said. "Irene has never opened that lease. A company with
       lawyers will go through it a line at a time, and we've been outside the hay and the shed since the kitchen
       trailer."
     - Ch 23. "The co-op would get a lease long enough to plant trees on." is "The co-op would get a new lease, written
       for what it really did on the ground."
     His: the facts, the ninety-nine years, "why they decided to go for it" (as "the only reason five families were
     willing to build on it"), "working for everyone", "why rock the boat". Claude's wording: the rest. Claude's
     invention, flagged: the lease was written for hay ground and a packing shed, so a new owner's lawyers could hold
     the co-op in breach (Chapter 23's danger now that the lease is long). Walt and Irene Calder are named six chapters
     before Chapter 23.

503. **Chapter 26: Curtis's dragon.** The slip on the list: Curtis hates billionaires at the Sunday table (Ch 17) and a
     year later seems to defend the PorusAI CEO on the shed screen. CT, 29 Nov (the V11 session): "It's curtis being
     Curtis maybe we could slip in a little \"dragon sitting on a mountain of gold\" line \"a dragon sitting on a
     mountain of gold, tempting anoint to try to take it so they can be devoured Idk idk idk think carefully about the
     strategy of the lines and then make a decision and move on". ("anoint" is dictation for "anyone".)
     - Book now: "I mean, I don't trust everything he says, but he does have privileged information and access to the
       models they don't release to the public."
     - Change to: "I mean, I don't trust everything he says. The man's a dragon sitting on a mountain of gold, tempting
       anyone to try to take it so they can be devoured. But he does have privileged information and access to the
       models they don't release to the public."
     His: the dragon line, whole. Claude's: "The man's", and the placement. Why here: it is the line Priya's "you
     can't be serious" is answered by, so the reader hears in one breath that he still hates them and still hangs on
     what they say; Chapter 17's line is left alone; Priya's hoarding line after it stands as her own escalation.

504. **Chapter 17: the first Friday dinner is the Friday after Lou asks him.** The slip on the list: Lou's "The whole
     co-op eats together on Fridays, in the shed. Come." is on the second Sunday (16 March 2025), and the first Friday
     dinner was "three weeks after he picked up the broom" (28 March), so he seemed to skip one. CT, 29 Nov (the V11
     session), shown the fix: "Yes that's fine"; "maybe he doesn't skip the first one?"
     - Book now: "It was at Elijah's first of these dinners, three weeks after he picked up the broom, that he found out
       where the lines actually ran."
     - Change to: "It was at Elijah's first of these dinners, the Friday after Lou asked him, that he found out where
       the lines actually ran."
     Claude's wording, on his yes. The dinner is now Friday 21 March 2025.

505. **Chapter 17: his first two weeks: a handful of names, then the rhythms of the farm.** CT, 29 Nov (the V11
     session): "first week he's just resting, eating, and recovering. A few small exchanges that don't need to be
     written out, just glazed over. He learned a few names and starts sinking in. Second week he's started learning the
     rhythms of the farm. Who does what, when, with who. He doesn't yet know why but he is studying the patterns and
     putting on his superficial musician's charm. The few families he interacts with before meeting the crew are filler
     throwaway that don't need to matter that much, except for a few names we could drop carefully to foreshadow later
     stuff based on the spreadsheets". Shown the passage: "Perfect".
     - Added before "Nobody had told him he could come on Fridays, and he hadn't asked.": "In that first week a few
       people stopped to say a word to him on their way somewhere else, and he came away with a handful of names.
       Hector and Lupe Ochoa had the north houses and waved from their truck. A woman named Yvonne drove in at sunup
       from the night shift in town, as everyone else was heading out. A young woman named Wren was painting the side
       of the seed house, and she lifted her brush at him from the ladder." / "By the second week he had started
       learning the rhythms of the farm: who did what, and when, and with who. He didn't yet know why. He studied the
       patterns anyway, and he put on his superficial musician's charm."
     His: the second paragraph, nearly word for word. Claude's: the first paragraph. The three names are Claude's picks
     from the sheets, each a first sighting of someone met properly later: the Ochoas (Ch 21), Yvonne (Ch 29, Denny's
     wife, nights at the care home in Ardell), Wren (Ch 20, the seed house). Invented: the wave from the truck, the
     drive in at sunup, the ladder and the brush. The rest and the eating of the first week were already on the page.

506. **Chapter 29: Rosa's wrist is good enough to work on, not better.** The slip on the list: her note to the meeting said "Her wrist was better." while the brace is on at Thanksgiving 2026 (Ch 27) and at the hearing (Ch 30), and comes off only in Chapter 38. CT, 29 Nov (the V11 session), shown the fix: "Yes fix it".
     - Book now: "Her wrist was better."
     - Change to: "Her wrist was good enough to work on again."
     Claude's wording, on his yes.

507. **Chapter 0: "He went in believing in what he was doing."** The V11 batch: dataset row 3 (cut; one reader; whose words by the record: CT). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "He went in believing in what he was doing." is cut.
     - Why: It says again what the paragraph's first sentence says, and the next paragraph spells the belief out. THE FREE SAMPLE MUST BE REMADE.

508. **Chapter 0: "Nobody was cheating."** The V11 batch: dataset row 6 (cut; both readers; whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "Nobody was cheating." is cut.
     - Why: The paragraph says there was no trick four ways (no trick, no man behind the curtain, nobody cheating, no 'Actually Indians' typing behind the scenes); this is the thinnest of the four. THE FREE SAMPLE MUST BE REMADE.

509. **Chapter 0: "Not very well at first, but Elijah had not only watched its capacity ..."** The V11 batch: dataset row 7 (swap; both readers; whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "Not very well at first, but Elijah had not only watched its capacity to think get better, he had helped it, a lot faster than he thought possible." becomes "Not very well at first, but it got better a lot faster than he thought possible, and he had helped."
     - Why: The sentence is knotted: "had not only watched its capacity to think get better" is the long way round, and "a lot faster than he thought possible" ends up hanging off "helped it". THE FREE SAMPLE MUST BE REMADE.

510. **Chapter 0: "Elijah couldn't remember, at 12:30 a.m., whether"** The V11 batch: dataset row 14 (cut; one reader; whose words by the record: CT). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "Elijah couldn't remember, at 12:30 a.m., whether" becomes "Elijah couldn't remember whether"
     - Why: the hour is given three lines up and again right after. THE FREE SAMPLE MUST BE REMADE.

511. **Chapter 1: "He still looked stressed."** The V11 batch: dataset row 18 (tell-shown; one reader; pass one (repeats); whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "He still looked stressed." is cut.
     - Why: "Elijah didn't relax" and his thought right after already show it, and "looked" steps outside his head in a scene told from inside it. THE FREE SAMPLE MUST BE REMADE.

512. **Chapter 1: "Elijah knew that tone. It wasn't from work. It was from the back of ..."** The V11 batch: dataset row 19 (swap; both readers; whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "Elijah knew that tone. It wasn't from work. It was from the back of the bus" becomes "Elijah knew that tone from the back of the bus"
     - Why: A mirrored "It wasn't X. It was Y." that takes three sentences to place the tone; the bus memory does the work by itself. THE FREE SAMPLE MUST BE REMADE.

513. **Chapter 1: "After everything that had just happened, he wanted to crack"** The V11 batch: dataset row 20 (combine; both readers; whose words by the record: CT). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "After everything that had just happened, he wanted to crack" becomes "He wanted to crack"
     - Why: Both say he will find out first hand; the second adds only the picture of cracking one open, and "After everything that had just happened" is vague. THE FREE SAMPLE MUST BE REMADE.

514. **Chapter 1: "He queued another run anyway, because he was stubborn, and it shut ..."** The V11 batch: dataset row 21 (tell-shown; one reader; whose words by the record: CT). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "He queued another run anyway, because he was stubborn, and it shut off hard." becomes "He queued another run anyway, and it shut off hard."
     - Why: Names the trait right after 'anyway' has shown it. THE FREE SAMPLE MUST BE REMADE.

515. **Chapter 1: "for a week while he processed things, kept up"** The V11 batch: dataset row 22 (cut; one reader; whose words by the record: CT). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "for a week while he processed things, kept up" becomes "for a week, kept up"
     - Why: Vague, therapy-office wording; the week off and "tried not to go off the deep end" already say he was working through it. THE FREE SAMPLE MUST BE REMADE.

516. **Chapter 3: "The vertigo didn't come from any one paper. It came when"** The V11 batch: dataset row 26 (swap; one reader; whose words by the record: CT). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "The vertigo didn't come from any one paper. It came when" becomes "The vertigo came when"
     - Why: A mirrored 'didn't come from X. It came when Y.' pair; 'when he stopped reading and worked out where it was all going' already says that no single paper did it. THE FREE SAMPLE MUST BE REMADE.

517. **Chapter 3: "To her it was a kindness."** The V11 batch: dataset row 29 (tell-shown; both readers; whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "To her it was a kindness." is cut.
     - Why: It says she meant the joke kindly, which her fever voice shows and the next two sentences ('She wasn't trying to hurt him. She never was.') say again. THE FREE SAMPLE MUST BE REMADE.

518. **Chapter 7: "David didn't say anything to that. He let his eyes drop"** The V11 batch: dataset row 41 (tell-shown; one reader; pass two (Claude's connective words); whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "David didn't say anything to that. He let his eyes drop" becomes "David let his eyes drop"
     - Why: It says David went quiet just before the sentence that shows him go quiet. THE FREE SAMPLE MUST BE REMADE.

519. **Chapter 8: "He was no stranger to that kind of look."** The V11 batch: dataset row 48 (swap; one reader; whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "He was no stranger to that kind of look." becomes "He knew that kind of look."
     - Why: A stock phrase; the plain verb says the same thing, and the joke in the next line still lands. THE FREE SAMPLE MUST BE REMADE.

520. **Chapter 8: "It was presented incredibly."** The V11 batch: dataset row 52 (tell-shown; one reader; whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "It was presented incredibly." is cut.
     - Why: A judging word after the paragraph has already shown the plating: three layers, wafer-thin bread, one quail egg on top. THE FREE SAMPLE MUST BE REMADE.

521. **Chapter 9: "She read it out flat, the way she had read the list."** The V11 batch: dataset row 58 (swap; one reader; whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "She read it out flat, the way she had read the list." becomes "She read it out flat, same as the list."
     - Why: The third "the way" in the scene; the plain version keeps the point that she gives his big question the same flat voice as the list. THE FREE SAMPLE MUST BE REMADE.

522. **Chapter 9: "opened and shut, the one the caterers used, and a cold draft"** The V11 batch: dataset row 59 (swap; both readers; whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "opened and shut, the one the caterers used, and a cold draft" becomes "opened and shut, and a cold draft"
     - Why: the caterers used the swinging door, so the phrase points at the wrong door. THE FREE SAMPLE MUST BE REMADE.

523. **Chapter 10: "Elijah froze. He was really standing there. He was being"** The V11 batch: dataset row 62 (cut; one reader; whose words by the record: CT). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "Elijah froze. He was really standing there. He was being" becomes "Elijah froze. He was being"
     - Why: A vague line (standing where, really how?) between "Elijah froze." and the sentence that says what is really happening; the record (edit 53) has it as Claude's join. THE FREE SAMPLE MUST BE REMADE.

524. **Chapter 10: "The doors closed on him standing in all that white."** The V11 batch: dataset row 63 (swap; one reader; whose words by the record: CT). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "The doors closed on him standing in all that white." becomes "The doors closed on Ruby standing in all that white."
     - Why: "him" reads as Elijah, who is inside the elevator. THE FREE SAMPLE MUST BE REMADE.

525. **Chapter 11: "checked the straps one last time, even though the trip was over."** The V11 batch: dataset row 71 (cut; one reader; whose words by the record: CT). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "checked the straps one last time, even though the trip was over." becomes "checked the straps one last time."
     - Why: Explains the joke: they have just backed up to the dock, and 'one last time' already says the checking is past any use.

526. **Chapter 12: "He wasn't going to walk back through the door with nothing to show ..."** The V11 batch: dataset row 72 (combine; one reader; whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "He wasn't going to walk back through the door with nothing to show for it. If he came home empty, all he'd be doing there was eating her food." becomes "If he walked back through the door with nothing to show for it, all he'd be doing there was eating her food."
     - Why: a combine: two sentences in a row said he won't come home empty.

527. **Chapter 13: "That couldn't have been further from the truth. It wasn't that he ..."** The V11 batch: dataset row 79 (cut; one reader; whose words by the record: CT). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "That couldn't have been further from the truth. It wasn't that he didn't care. He just" becomes "That couldn't have been further from the truth. He just"
     - Why: the denial was said twice; your first one stays.

528. **Chapter 14: "The phone was quiet, and the quiet let everything else in."** The V11 batch: dataset row 86 (cut; pass two (Claude's connective words); whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "The phone was quiet, and the quiet let everything else in." becomes "The phone was quiet."
     - Why: the next sentence already makes the move.

529. **Chapter 14: "the way the yelling had, all the way"** The V11 batch: dataset row 90 (swap; one reader; whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "the way the yelling had, all the way" becomes "like the yelling had, all the way"
     - Why: "the way" twice in four words.

530. **Chapter 15: "realized just how haggard he'd become."** The V11 batch: told and not shown, row 1 of show-tell-gaps-2026-11-29.csv; the added sentence is Claude's. CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "realized just how haggard he'd become." becomes "realized just how haggard he'd become. His cheeks had gone in, and the eyes belonged to somebody older."
     - Why: new sentence, mine.

531. **Chapter 15: "He could have taken it. It wasn't enough money, and"** The V11 batch: dataset row 93 (swap; both readers; whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "He could have taken it. It wasn't enough money, and" becomes "He could have taken the scrap money. It wasn't enough, and"
     - Why: "it" was two paragraphs from the scrap offer.

532. **Chapter 15: "Elijah didn't want to pile more onto David's plate."** The V11 batch: dataset row 95 (cut; one reader; whose words by the record: CT). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "Elijah didn't want to pile more onto David's plate." is cut.
     - Why: the next sentence says it better.

533. **Chapter 16: "Going off wasn't the plan. All he'd meant"** The V11 batch: dataset row 104 (cut; pass two (Claude's connective words); whose words by the record: Claude). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "Going off wasn't the plan. All he'd meant" becomes "All he'd meant"
     - Why: It says what the next sentence says; edit 160 wrote it to vary the openers, rewording the 19 Nov Doc's He hadn't meant to, so his beat stays carried by All he'd meant to say was hello.

534. **Chapter 16: "Lou's steps were light as a feather."** The V11 batch: dataset row 108 (cut; both readers; pass one (repeats); whose words by the record: CT). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "Lou's steps were light as a feather." is cut.
     - Why: the third telling of his light step.

535. **Chapter 17: "a big laugh that went off like a shot, and he smacked"** The V11 batch: dataset row 110 (swap; one reader; whose words by the record: Claude). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "a big laugh that went off like a shot, and he smacked" becomes "a big, sudden laugh, and he smacked"
     - Why: "like a shot" was used a page earlier for Grace's hand.

536. **Chapter 17: "Two days later the storage place emailed him a receipt."** The V11 batch: the Chapter 17 Sunday chat's open question on the receipt's day. CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "Two days later the storage place emailed him a receipt." becomes "The next morning the storage place emailed him a receipt."
     - Why: he tells Lou the sale is "This Sunday" on a Saturday; two days later was the day after the sale.

537. **Chapter 17: "It felt like a scene from a movie, but at this point Elijah had ..."** The V11 batch: dataset row 113 (cut; pass one (repeats); the 29 Nov cut list (edit 494); whose words by the record: CT). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "It felt like a scene from a movie, but at this point Elijah had experienced enough of those that this really didn't faze him. / What is even happening, he thought." becomes "What is even happening, Elijah thought."
     - Why: it says he isn't fazed, and the next two lines say he is.

538. **Chapter 17: "He had worked on Priya's campaign for county commissioner, and that"** The V11 batch: dataset row 118 (swap; both readers; whose words by the record: Claude). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "He had worked on Priya's campaign for county commissioner, and that" becomes "He had worked on Priya's campaign, and that"
     - Why: Repeats the office named three sentences earlier ("Priya had run for county commissioner once").

539. **Chapter 17: "right back at him, made an exasperated face and leaned back"** The V11 batch: dataset row 119 (tell-shown; one reader; whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "right back at him, made an exasperated face and leaned back" becomes "right back at him and leaned back"
     - Why: Names the face her eye roll and her "Ugh." already show.

540. **Chapter 17: "A few people on the farm had watched enough of his videos to wonder ..."** The V11 batch: told and not shown, row 2 of show-tell-gaps-2026-11-29.csv; the added sentence is Claude's. CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "A few people on the farm had watched enough of his videos to wonder if he was just some homeless guy figuring it out, and they had kept it to themselves." becomes "A few people on the farm had watched enough of his videos to wonder if he was just some homeless guy figuring it out, and they had kept it to themselves. At the stove Grace looked over her shoulder at him, and went back to her pots."
     - Why: new sentence, mine.

541. **Chapter 19: ""You had AI write it," she said. It wasn't a question."** The V11 batch: dataset row 140 (cut; both readers; whose words by the record: CT). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - ""You had AI write it," she said. It wasn't a question." becomes ""You had AI write it," she said."
     - Why: A stock tag: the period inside her line and 'Patricia dropped her hands' already make it an accusation, and the book uses the same tag again at line 2535.

542. **Chapter 19: "He had done that arithmetic at the whiteboard, and then he had kept ..."** The V11 batch: dataset row 142 (cut; pass two (Claude's connective words); whose words by the record: Claude). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "He had done that arithmetic at the whiteboard, and then he had kept going." is cut.
     - Why: It recaps the whiteboard scene the reader saw sixty lines earlier, right after the sentence that already names the board as the reason he says nothing.

543. **Chapter 19: "Nobody could have told you why the four lines worked, and Elijah was ..."** The V11 batch: dataset row 145 (combine; one reader; whose words by the record: Claude). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "Nobody could have told you why the four lines worked, and Elijah was in no position to complain about that." is cut.
     - Why: a combine: the closing line of the scene says it and is the payoff.

544. **Chapter 20: "All the dirt under his nails couldn't make up for how egg-headed it ..."** The V11 batch: dataset row 148 (cut; one reader; whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "All the dirt under his nails couldn't make up for how egg-headed it was." is cut.
     - Why: the same joke twice.

545. **Chapter 21: "It looked like everything around it."** The V11 batch: dataset row 154 (cut; both readers; whose words by the record: CT). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "It looked like everything around it." is cut.
     - Why: Says in one line what line 2276 shows in detail: the same urgent pauses, the same little promises withheld.

546. **Chapter 21: "Several wrote that a friend had sent the link."** The V11 batch: dataset row 155 (cut; one reader; whose words by the record: CT). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "Several wrote that a friend had sent the link." is cut.
     - Why: Repeats the sentence before it, "Then people started sending it to each other.".

547. **Chapter 22: "By noon it was on the board."** The V11 batch: dataset row 166 (swap; one reader; whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "By noon it was on the board." becomes "By the time they broke up, it was on the board."
     - Why: the clock ran backward: the next line is "before breakfast".

548. **Chapter 24: ""See the sparkle," she said. It wasn't a question. "It sat"** The V11 batch: dataset row 172 (cut; both readers; whose words by the record: CT). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - ""See the sparkle," she said. It wasn't a question. "It sat" becomes ""See the sparkle," she said. "It sat"
     - Why: A stock tag, already used for Patricia at L2124; "See the sparkle," has no question mark and reads as an order on its own.

549. **Chapter 24: "So Marta welded the spine of his house, and Elijah did the part he ..."** The V11 batch: dataset row 173 (cut; pass two (Claude's connective words); whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "So Marta welded the spine of his house, and Elijah did the part he knew. Before the insulation went in, he laced" becomes "So Marta welded the spine of his house. Before the insulation went in, Elijah laced"
     - Why: The clause announces the sensor work that the next sentence shows.

550. **Chapter 25: "He scratched his head and pulled a long breath in through his nose. ..."** The V11 batch: dataset row 176 (cut; one reader; whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "He scratched his head and pulled a long breath in through his nose. On the way out, his hand" becomes "He pulled a long breath in through his nose. As he let it out, his hand"
     - Why: two head gestures in one beat; "On the way out" read as him leaving the room.

551. **Chapter 25: "She lit up and tried to hide it. She squinted"** The V11 batch: dataset row 178 (tell-shown; one reader; whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "She lit up and tried to hide it. She squinted" becomes "She squinted"
     - Why: the squint and the corner of her mouth show both halves.

552. **Chapter 25: "He had lost a register and had all week now"** The V11 batch: dataset row 181 (swap; one reader; whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "He had lost a register and had all week now" becomes "He had lost the register job and had all week now"
     - Why: Clever where plain would do: "lost a register" reads for a second like he lost a cash register, when it means the job at one.

553. **Chapter 26: "Elijah looked at the Telecaster. Then he lifted it out of the case ..."** The V11 batch: dataset row 191 (swap; one reader; whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "Elijah looked at the Telecaster. Then he lifted it out of the case and hugged it." becomes "Elijah lifted the Telecaster out of the case and hugged it."
     - Why: the "He looked. Then he" pattern.

554. **Chapter 26: ""PorusAI. They threw him out and took him back inside of a week.""** The V11 batch: dataset row 194 (combine; both readers; whose words by the record: Claude). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - ""PorusAI. They threw him out and took him back inside of a week."" becomes ""PorusAI.""
     - Why: a combine: the narration has just told the firing and the rehiring.

555. **Chapter 26: "really do it right." She ran a finger along the shelf. "I use mostly"** The V11 batch: dataset row 196 (cut; pass two (Claude's connective words); whose words by the record: Claude). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "really do it right." She ran a finger along the shelf. "I use mostly" becomes "really do it right. I use mostly"
     - Why: It is a small gesture that only bridges two parts of one speech of hers about her work.

556. **Chapter 26: "keep doing that part monthly."** The V11 batch: dataset row 199 (swap; one reader; whose words by the record: CT). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "keep doing that part monthly." becomes "keep doing that part."
     - Why: "on the first of the month" follows.

557. **Chapter 27: "The route lived on grants, and the last one would run out in June."** The V11 batch: dataset row 207 (cut; pass one (repeats); whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "The route lived on grants, and the last one would run out in June." becomes "The route lived on grants."
     - Why: June is said two lines before and seven lines after.

558. **Chapter 27: "Whoever it was had cut Marta's note off the drawings."** The V11 batch: dataset row 208 (cut; both readers; whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "Whoever it was had cut Marta's note off the drawings." is cut.
     - Why: it gave away what Marta finds three lines later.

559. **Chapter 27: "corner of the drawing, where her note had been."** The V11 batch: dataset row 209 (tell-shown; pass two (Claude's connective words); whose words by the record: Claude). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "corner of the drawing, where her note had been." becomes "corner of the drawing."
     - Why: It tells the reader what Marta is looking at one beat before she says it herself, the third telling in four lines (weak: it could be counted as a repeat, which the repeat pass already covered and did not list).

560. **Chapter 27: "They walked off to go think about it, and also just to get back to ..."** The V11 batch: dataset row 216 (cut; both readers; pass one (repeats); whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "They walked off to go think about it, and also just to get back to what they'd been doing." is cut.
     - Why: Priya's "I gotta get back to work" and the paragraph after it ("I gotta get back to my job. I can't think about this.") give the same beat, more sharply.

561. **Chapter 27: "Grace got tense. Both of their bodies"** The V11 batch: dataset row 218 (cut; one reader; pass one (repeats); whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "Grace got tense. Both of their bodies" becomes "Both of their bodies"
     - Why: Said twice in a row: 'Grace got tense. Both of their bodies tensed up'.

562. **Chapter 27: "He didn't have to be asked. Irene ran her towels on Sunday. He came ..."** The V11 batch: dataset row 219 (tell-shown; pass two (Claude's connective words); whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "He didn't have to be asked. Irene ran her towels on Sunday. He came back" becomes "Irene ran her towels on Sunday. Tyler came back"
     - Why: Priya did ask him, a few lines up.

563. **Chapter 28: "Sunday's update had changed"** The V11 batch: dataset row 225 (swap; both readers; whose words by the record: CT). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "Sunday's update had changed" becomes "His update had changed" (first logged as "The update", which made three sentences in a row open on "The"; the final check caught it, and the page already calls it "his update" a few lines up)
     - Why: a day name that only marks time.

564. **Chapter 29: "The room took it seriously. People could follow the math and argue ..."** The V11 batch: told and not shown, row 5 of show-tell-gaps-2026-11-29.csv; the added sentence is Claude's. CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "The room took it seriously. People could follow the math and argue with it." becomes "The room took it seriously. People could follow the math and argue with it. Priya stopped him once to ask where the fuel number came from, and he showed her."
     - Why: new sentence, mine.

565. **Chapter 29: "She didn't say who."** The V11 batch: dataset row 228 (tell-shown; pass two (Claude's connective words); whose words by the record: Claude). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "She didn't say who." is cut.
     - Why: "Somebody quits" already does not say who and Hector's look says who it might be, so the line explains the gap between them; it also repeats the shape of Reuben's "He didn't name anyone." three lines up.

566. **Chapter 30: "Priya thought about that. "Then one name," she said."** The V11 batch: dataset row 238 (tell-shown; pass two (Claude's connective words); whose words by the record: Claude). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "Priya thought about that. "Then one name," she said." becomes ""Then one name," Priya said."
     - Why: It says Priya weighed Grace's point just before her changed advice shows she did; CT's ask to show people learning from each other (CT-RULINGS, "Showing them solve problems") is still met by the advice itself (weak: the pause is also a beat of rhythm).

567. **Chapter 31: "That was how it was done here."** The V11 batch: dataset row 243 (cut; both readers; whose words by the record: CT). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "That was how it was done here." is cut.
     - Why: The two sentences after it say the same custom with a picture (the city stops answering, here they pass you the squash), and it puts a second "here" right before "Here it was no".

568. **Chapter 31: "from the way his neck felt"** The V11 batch: dataset row 245 (swap; one reader; whose words by the record: CT). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "from the way his neck felt" becomes "from how his neck felt"
     - Why: your own fix for "the way".

569. **Chapter 32: "Nobody got a plan from him."** The V11 batch: dataset row 247 (cut; one reader; whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "Nobody got a plan from him." is cut.
     - Why: The next sentence says the same thing (he told a Friday table he was done bringing plans), and the list before it already shows him doing the grounds work instead.

570. **Chapter 33: "Frank said, "Three-eighths lag bolts," to himself."** The V11 batch: told and not shown, row 6 of show-tell-gaps-2026-11-29.csv; the added sentence is Claude's. CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "Frank said, "Three-eighths lag bolts," to himself." becomes "Frank said, "Three-eighths lag bolts," to himself. Grace had not picked her fork back up."
     - Why: new sentence, mine; it shows her getting ready before she speaks.

571. **Chapter 33: "He ran down. He'd been talking for a while. The light"** The V11 batch: dataset row 259 (cut; both readers; whose words by the record: CT). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "He ran down. He'd been talking for a while. The light" becomes "He ran down. The light"
     - Why: It tells how long he talked, which the fading light and Grace's "ten minutes" both give.

572. **Chapter 34: "fourteen-dollar reader"** The V11 batch: dataset row 262 (swap; one reader; whose words by the record: cannot tell). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "fourteen-dollar reader" becomes "fourteen-dollar code reader"
     - Why: "the reader" is Bidwell's aide everywhere else.

573. **Chapter 34: "Priya had the sheet, and Marta and Grace had signed it under her."** The V11 batch: dataset row 265 (cut; one reader; pass one (repeats); whose words by the record: CT). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "Priya had the sheet, and Marta and Grace had signed it under her." is cut.
     - Why: the signing was shown fifteen lines earlier.

574. **Chapter 34: "Lou's presence was somehow larger, even though he had barely moved an ..."** The V11 batch: told and not shown, row 7 of show-tell-gaps-2026-11-29.csv; the added sentence is Claude's. CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "Lou's presence was somehow larger, even though he had barely moved an inch." becomes "Lou laid both hands flat on the table. His presence was somehow larger, even though he had barely moved an inch."
     - Why: new sentence, mine.

575. **Chapter 35: "Lou nodded and let it go."** The V11 batch: dataset row 275 (tell-shown; pass two (Claude's connective words); whose words by the record: Claude). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "Lou nodded and let it go." becomes "Lou nodded."
     - Why: It names what the next sentence already shows, Lou moving off Grace, the same shape as the 'Lou noticed.' CT cut on 28 Nov.

576. **Chapter 38: ""What does this mean?" Rosa said."** The V11 batch: dataset row 286 (swap; one reader; whose words by the record: CT). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - ""What does this mean?" Rosa said." becomes ""What does this mean?" Irene said."
     - Why: so "Sit down, Curtis" really is the first thing Rosa says.

577. **Chapter 38: "You told me it doesn't change my dinner."** The V11 batch: dataset row 288 (swap; one reader; whose words by the record: CT). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "You told me it doesn't change my dinner." becomes "You told me a bajillion robots couldn't replace me."
     - Why: it pointed at a line you cut from Chapter 17; this points at the line you put in its place.

578. **Chapter 39: "It came out hard, and there was nothing hard under it. He set the ..."** The V11 batch: dataset row 291 (tell-shown; one reader; pass two (Claude's connective words); whose words by the record: Claude). CT, 30 Nov, on the one list
     (`V11-BATCH-2026-11-30.md`): "I agree with almost all of these, except for these two and a few others like them."
     - "It came out hard, and there was nothing hard under it. He set the glass down" becomes "He set the glass down"
     - Why: the bear hug shows it.

     Build change, 28 Nov, reading V9 (not a numbered edit; the words of the book do not change): CT, with a screenshot of
     page 11: "I noticed a formatting error with the first paragraph where it doesn't have the indent." The first
     paragraph after a chapter or section heading was set flush left (`h1 + p, h2 + p` in
     `publication/novel/build/css/common.css` and `epub.css`; "First Paragraph" in the Word build). Now it is indented like
     every other paragraph. Checked by a test build: page 11's "The night Elijah Madrone ended three careers" is indented
     and every PDF check passes. In the next PDF.

579. **Chapter 11: he applies for jobs, and it is the layoff apocalypse.** CT, 30 Nov, after V11, dictated: "I want to throw in
     another new line into the version 11 PDF where he's applying for jobs and it's tough, but it's the fucking layoff
     apocalypse that happened to everybody. So like even extremely qualified people, way more qualified than Elijah, with
     10, 20, 30 years of experience can't find work. Companies overhired during COVID and they reduced their workforce.
     And besides, there's just not really demand for people with those kinds of skills, even in the startup world. You
     either start your own thing or do what a lot of high-level engineers are doing, which is like, it's going to be a :
     DoorDash." Asked where, Claude said Chapter 11, in the paragraph about why he is broke (edits 371 and 475), before he
     gives up the apartment; CT: "Great, love it."
     Where: Chapter 11, spring 2024, a paragraph of its own after "... he suddenly had no income at all, which was scary."
     and before "He canceled a bunch of subscriptions ...", which now starts its own paragraph.
     Now:

     > He applied for jobs, and it was tough. It was the layoff apocalypse, and it had happened to everybody. Even extremely qualified people, way more qualified than Elijah, with ten, twenty, thirty years of experience, couldn't find work. Companies had overhired during COVID and they reduced their workforce. And besides, there just wasn't really demand for people with those kinds of skills, even in the startup world. You either started your own thing or did what a lot of high-level engineers were doing, which was DoorDash.

     His words, in his order, put in the past tense. Left off: "fucking" (the narration does not swear; the book's
     swearing is all in speech and texts) and "So like". Mine: "It was" and "and it had" joining his "it's tough, but
     it's the ... layoff apocalypse that happened to everybody"; "which was DoorDash" for the dictation break "which is
     like, it's going to be a : DoorDash".
     Flagged for CT: (1) the next sentence still says "if he didn't find another job, which he really didn't want to do"
     (his words, edit 371), right after he has applied for them; (2) the book has not named a delivery company until
     now: Chapter 15 says "the delivery app".

580. **Chapter 38: the dinner up to the video, in CT's version; Elijah's phone moves here from Chapter 39.** CT, 30 Nov,
     reading V11, on the farm chapters and Chapter 38 most of all: "when the thing buzzes, there's no sense of dread.
     There's no tension. There's no like set up and then knock down or pay off ... It's just a series of events."
     "they all had their phone ... Every single person. That's not believable ... instead of dealing in these absolutes,
     you could say something more like, more than half of the people there had their phones face down on the table."
     He then dictated the scene ("I'm writing all this new right now"): the kids running and yelling; "all right, let's
     say Grace" from somebody who is ignored; Lou "in his big booming voice, all right, it's time for Grace. Everybody
     hold your neighbor's hand"; "you want to take it this year?" "sure"; "Heavenly Father", and on those words every
     phone buzzes; Curtis, "did we all just get a text at the same time?"; "That's weird, Priya says, and she grabs hers
     first"; the emergency notification, "be warned, hackers have breached RSA security. More instructions coming
     soon."; gasps, Priya's hand over her mouth; Rosa, "What does that mean?"; the second buzz, the black screen, "Mom,
     why won't my phone work?"; "And then it happened. All at once."; "Is this real? Where's this coming from? Oh my
     God, did it just wink? And then those three lines are enough."; the video in "complete, perfect sync" on the
     kids' phones; "Mommy, what's going on? Quiet, sweetie. One sec. Her eyes were glued to her screen."; then "At
     the same time, Elijah's phone buzzed on the bench seat of his truck", what he was just doing and where he is
     headed, "yeesh, don't want to know what that's about", and he turns his phone off. Shown a draft, and asked
     whether the book comes back to the dinner after the truck: "It can go back to it, for sure, but I like my
     version way better than yours. So put my version in the V11."
     Where: Chapter 38, from "The phones were face down beside the plates." through "\"Did it just wink?\" Tyler said.
     Nobody answered him." is replaced. Everything before it (the stove, the tables, Rosa's tamales, "Lou had cooked.",
     the empty place) and everything after it (Reuben's "It wants to run for office" to the end) stands.
     Now: his scene as dictated, a scene break, the truck, a scene break, and one line back at the tables. The text is
     the edit-580 row in `manuscript/tools/book/ops.py`.
     His: every spoken line, the notification, and the narration around them, smoothed only where dictation broke.
     Mine: "one of the mothers yelled back"; Frank as the one who is ignored (he left the speaker open); "A few heads
     went down."; in the truck, "Dinner with his mother had been at two, off two trays, and now he was pulling out of
     the lot with somewhere to be." (facts from Chapter 39) and "He peeked at the screen."; the line back at the
     tables, "At the farm, the voice on the phones was calm, and it took its time." The book's, kept: the cattle guard
     sentence (the chapter title), now "all those phones" for "forty phones"; "He didn't want to take a call ... about
     to go do." (edit 454), moved here from Chapter 39; "Nobody at the tables said a word until it was done."
     Out with the old passage: "They all went at once."; Tyler's "Holy shit. It's out. It's talking. It wrote to
     everybody."; "for a minute the only sound in the shouse was the stove"; the video "a half second apart ... like
     an echo in a canyon"; Denny and Reuben replaying lines; the kid pulled onto a lap; Tyler holding his phone high.
     What it forced elsewhere: Ch 38, "Priya hadn't said anything." is "Priya hadn't said a word since she picked hers
     up." (she now says "That's weird"; mine); Ch 38, "It was the first thing she'd said since she sat down." is out
     (Rosa now asks "What does that mean?"). Ch 39, the two phone paragraphs ("The phone started going off on the seat
     ... The screen went black when he held the button down.") are out, since the moment is now in Chapter 38; with
     them goes edit 454's do not disturb pushing through, replaced by his newer "yeesh". Chapter 39 runs "At six he
     tucked a copy in his jacket and took the truck." straight into "While they bickered and argued on the farm ...".
     Check rows 197, 454 and 455 updated to the words that still hold.
     Not done, flagged for CT: "Lou had cooked." is as it was (he called it "the driest ... line ever"; the two
     sentences Claude offered for it were not his version, so they are not in); Irene's "What does this mean?" later
     in the chapter now follows Rosa's "What does that mean?".

     Build change, 30 Nov (not a numbered edit; the words of the book do not change): CT, with a screenshot of the V11
     contents page: "why are the meanwhile titles still in the table of contents?" and "I want them in the book. I want
     it to say meanwhile. I just don't want it to show up in the table of contents." `toc_pairs` in
     `publication/novel/build/build.py` leaves the Meanwhile scenes off the contents page of the PDFs and the Word file;
     the five headings and their PDF bookmarks stay; `check.py` checks for it. The EPUB's own contents still lists them.

581. **Chapter 27: Grace's cyberdeck, and "I love your art."** CT, 1 Dec, by voice: "after we introduce the concept of a
     cyberdeck, like Grace makes one and it like has some gemstones in it and it's fucking fancy and expensive. And it also
     moves. And like maybe it has a voice box or something. And Elijah's like, what the fuck is this? This is cool as
     shit. And Grace is like, really? You like it? And he's like, of course I like it. This is fucking awesome. And she's
     like, I didn't know if you'd like it or not. It's just some silly little thing that I was working on. And he's like,
     that, Grace, your art is fucking astounding. It's not some silly little thing. I don't know who convinced you that
     it was, but they were wrong. You were written about in the fucking magazine. And she blushes and, he like, maybe he
     takes her hand, like, or like wraps his arms around her, and he's like, I love your art. And that's the closest he's
     gotten to saying I love you so far in the book." Placement, on Claude's pick: "Yeah, I feel like that's a good place
     for it." On the pledge: "maybe this is a moment where she starts coming around, and like maybe he like makes fun of
     her. You used Rod code to make this? And she's like, well, after Tyler showed me how to use it, I figured it wasn't
     so scary anymore. And I don't necessarily like these things, but I couldn't have done this without it, and I'm
     pretty happy with the result. And it's like singing something, like an old-timey song. Like one of those megaphone
     things, one of the old-timey voices is singing, coming out of it. I don't want to set the world on fire. We can make
     a reference to Fallout with that."
     Where: Chapter 27, a new scene after Marta's "alone shower" ("...given how bouncy his spirit was.") and before the
     Riemann dinner ("Dinner on the Friday before Thanksgiving was just dinner."), with a scene break before it. November
     2026: they are together, and Grace has not yet said "I love you" (Ch 33) and he has not said it (Ch 36, Ch 37's note).
     His, word for word: every spoken line of Elijah's and Grace's except the two below, "She blushed.", "He wrapped his arms
     around her.", the song. Smoothed: "that, Grace," is "Grace,". His context, kept off the page: "that's the closest
     he's gotten to saying I love you so far in the book."
     Claude's wording: "A few nights later Grace came up to the shouse after dinner with something under her arm, wrapped in
     a shop rag. She set it on the workbench and pulled the rag away."; the description of the deck; "She pressed a key. The
     mouse began to turn its crank, and out of the horn came an old voice, thin and a little scratchy, singing"; "Isn't that
     the song from Fallout?" and "It was a song first." (his "a reference to Fallout"); "Lines of code were scrolling up the
     little screen. Elijah bent down to read them, and then he grinned at her."; "The song ran out, and the mouse stopped
     with its paw up. Grace looked at it instead of at him."
     INVENTED, flagged to CT: a brass case the size of a hardback book; garnets around the screen and a ruby at each corner
     of the keyboard (her stones, Ch 26); a phonograph horn for his "megaphone"; the mouse in a waistcoat on the deck,
     cranking (her mouse from Ch 26); the shop rag; "A few nights later".
     The song is "I Don't Want to Set the World on Fire" (The Ink Spots, 1941; the title only, no lyrics quoted), which
     Fallout 3 used. Searched first: the book had no "Fallout", "set the world on fire", "astounding" or "silly little".

582 to 605. **The quick pass on the farm re-read (farm-reread-2026-11-30/).** CT, 1 Dec: "Before you finish building that,
     can you also just do a quick pass to see if you can resolve some of the issues that we identified?" Claude's cuts and
     one small fix, of lines the record gives to Claude or to nobody; none of CT's words are removed. Left for him: the
     moments that need his words or his ruling (see the polish Doc). Each edit, old and new:
     582. Ch 16. Ch 16 moment 5: the three sentences after Lou's welcome belong to nobody; the chapter ends on his welcome. Was: "with us for a while." / A few of them lifted a hand. Somebody said, "Hey, Elijah." The pans started moving again." Now: "with us for a while.""
     583. Ch 16. Ch 16 moment 3: the narrator wrote the subtext down, and Marta says it through the trailer wall in Ch 17. Was: "because nobody told him to stop. He didn't want to be the one to ask what happened after. For five months, after had been a side street and the front seat of a truck. Marta" Now: "because nobody told him to stop. Marta"
     584. Ch 17. Ch 17 moment 2: the first sentence gave away the blurt. Was: "A place to put them came from a kid at a cash register. Marta had sent" Now: "Marta had sent"
     585. Ch 17. Ch 17 moment 3: the recap spent the guilt before "Thanks". Was: "The crates were sitting in a pole barn out past the grange, and Lou had said Grace most of all. "Thanks,"" Now: ""Thanks,""
     586. Ch 17. Ch 17 moment 6: the forfeiture fact was said to nobody and ended the drive on trivia; the scene ends on the two fingers. Was: "longer than he had to. / "Ten years back," he said, "the feds took more off people with forfeiture than every burglar in the country stole. Don't even have to charge you. Just the paperwork."" Now: "longer than he had to."
     587. Ch 19. Ch 19 moment 2: the step into Tyler's head told the reader what Tyler says two pages later; kept his one look. Was: "Tyler noticed something else. He had the board's files on his laptop, the way he had everything, and the Iowa company's name was at the top of every one of them. To Tyler it had never been a secret. It was a file. He looked down the line at Elijah once, saw his face, and understood. He didn't say it. Nobody had asked him to." Now: "Tyler looked down the line at Elijah once."
     588. Ch 19. Ch 19 moment 5: the closing moral; the zero on the whiteboard stays. Was: "The last number on her whiteboard was still a zero. Nobody in the valley could read what was inside those boxes, including the two people who had put it there." Now: "The last number on her whiteboard was still a zero."
     589. Ch 20. Ch 20 moment 1: the sentence announcing the slip. Was: "I call Sundays." Elijah hadn't planned on the rest of it. "Mostly" Now: "I call Sundays. Mostly"
     590. Ch 20. Ch 20 moment 2: the two sentences explaining the peak. Was: "He actually did not know. He had come north to do something about it, and he also believed nobody could do anything about it. Until now, those two facts had never sat next to each other in his head." Now: "He actually did not know."
     591. Ch 22. Ch 22 moment 2: the narrator gave the callback before Marta says "Ours". Was: "Nobody moved. In April Marta had run her finger along the drawing of that board and called it theirs." Now: "Nobody moved."
     592. Ch 25. Ch 25 moment 2: the narrator answered "What was that?" before Grace asks it; Nate stays in Elijah's own list. Was: "He didn't finish. Nate had stood two feet to his left for eighteen years, and Nate did not speak to him now." Now: "He didn't finish."
     593. Ch 25. Ch 25 moment 3: how Grace found him. Was: "Grace found him there. She had seen the duffel in the truck." Now: "Grace found him there."
     594. Ch 26. Ch 26 moment 1: the opening sentence clicked the surprise before Grace's "two and two together". Was: "The robot had been on the table since before Elijah came. / "We've been talking" Now: ""We've been talking"
     595. Ch 26. Ch 26 moment 2: Wren is one of the nine and Curtis's hands were out of the water; the count is out. Was: "Nine people with their arms in biting water turned to her, and Curtis" Now: "The others turned to her, and Curtis"
     596. Ch 26. Ch 26 moment 3: the moral after the hands and the one seedling. Was: "brown to the wrist. / It was coming, all right, the thing he'd spent three years warning people about. It was coming down a bed he'd just spent an hour holding straight." Now: "brown to the wrist."
     597. Ch 27. Ch 27 moment 2: "it was a normal day, right up until" said when the normal day ends. Was: "People were eating, and it was a normal day, right up until Curtis stood up with his phone in his hand." Now: "People were eating. Then Curtis stood up with his phone in his hand."
     598. Ch 28. Ch 28 moment 2: the mirrored line; "Now I'm holding your rain fly" is the turn. Was: "Still want the fence," Curtis said. "You're just on this side of it."" Now: "Still want the fence," Curtis said."
     599. Ch 31. Ch 31 moment 1: the two sentences between his list and the squash. Was: "He had never told them any of it. Sitting there, he felt like all of them knew anyway. Nineteen households" Now: "Nineteen households"
     600. Ch 32. Ch 32 moment 1: the parallel said out loud, on a different eight months. Was: "Frank's chart leaned where he had propped it. He had sat on that one for eight months too." Now: "Frank's chart leaned where he had propped it."
     601. Ch 32. Ch 32 moment 3: the narrator's verdict on the quarrel. Was: "He looked at the checks. She was right, and it stopped him cold." Now: "He looked at the checks."
     602. Ch 32. Ch 32 moment 3: the announcement of what he has never done. Was: "Then he went after her. He had never gone after anybody in his life." Now: "Then he went after her."
     603. Ch 35. Ch 35 moment 1: the thought said what Lou then says out loud. Was: "Elijah sat with it. He had filled eleven notebooks with the people who would launch the machine. The ones who wouldn't, given the chance? He didn't know a single name." Now: "Elijah sat with it."
     604. Ch 38. Ch 38 moment 1: the old page's last line, which turned his particular people back into a crowd. Was: "it took its time. Nobody at the tables said a word until it was done." Now: "it took its time."
     605. Ch 38. Ch 38 moment 2: Lou's recap of the seed box; the knife and the empty place hold it. Was: "He looked around at them. "He told me it was coming. His first spring, on my tailgate, with a seed box between us, and I told him to get the other end of the roll. He got the other end of the roll. I'd rather he'd been wrong."" Now: "He looked around at them. "I'd rather he'd been wrong.""

606. **Chapter 27: Marta and Elijah in the kitchen trailer, "Men are evil."** CT, 5 Dec, by voice, a scene that came to him
     listening to music, then: "Hit it". Placement left to Claude ("There's got to be a part in the book where this
     belongs ... I don't care").
     Where: Chapter 27, a new scene after Marta's "alone shower" ("...given how bouncy his spirit was.") and before
     Grace's cyberdeck (edit 581), with a scene break before it. Why there: Elijah has just told Grace "I kind of have a
     rule about not messing things up. Where I work.", and twice tried "Marta, I..." and been cut off; her "Come back
     after you've had a shower" is paid off; it comes before Chapter 31, where Marta tells him about Emeka, so "the first
     he'd ever seen of this side" holds.
     His, word for word, with his own corrections kept and the first tries dropped: every line from "Marta pressed on."
     to "you'll find nothing but a mirror." Smoothed: Martha is Marta; "her cup tight"; "seeming to snap out of her
     trance with the water"; his directions as narration ("Elijah stayed silent. He licked his lips, about to say
     something, and decided against it. He waited for Marta to keep talking, and let her finish whatever it was she was
     trying to say."; "Elijah blurted out. He couldn't help himself."; "a cheers in the air" for his "like an air
     cheers"). Kept as he said it: "burn hell and high water". Left out on his word: the check-engine line ("I don't
     care about that right now") and her saying his name in "Not all men are evil."
     Claude's wording (the lead-in, which CT left open): "That evening, showered, he found her in the kitchen trailer.
     She was leaning on the counter by the window with a mug of tea, and she pointed him to the table with her chin." /
     "So," she said. "Grace." / "I know. I know." He sat. "I've got a rule about not messing things up where I work.
     This place has been good to me. I'm not going to bite the hand that feeds me." (The rule and the hand that feeds
     him are CT's: Ch 27 and this dictation.)
     New fact, flagged: Marta was married twice, to a man and then to a woman. Nothing in the book contradicts it
     (searched: married, divorce, husband, wife).
     Check 581 now reads the new scene's last line before "A few nights later". Build: all 607 check rows pass,
     123,774 words; next edit 607. Not in the PDFs or the Doc.

Corrected in place, 26 Nov (eighth chat): edit 205, Praether's lines as "an homage to pop culture for moments like
these", with the twist delivered by Grace at the mailbox (CT). Praether puts one finger up: "Mark my words." "Beware
the military!" stays, with "They never built one thing in their lives ... they come around with a check. Somebody
always wants the thing that works." and "Don't say nobody warned you." Out: "I carried what the nice kids built" (it
gave the war away before the letter). New, in the truck: Grace laughs at the end of his drive. "Did he say beware?" "He
said beware." "He's the guy at the gas station. In the movie." She put one finger up. "Don't go up to the lake, kids.
Mark my words." "What happens to the ones who go up to the lake?" "Nothing good, Elijah." Then the envelope: "the grin
went off her face before she put it in the box." All Claude's words except "Beware the military!" No film is named.

219. **Chapters 11, 13, 15 and 19: five continuity fixes.** CT (26 Nov): "Yes pelase did the continuity errors." From
     `STORY-REPORT-2026-11-26.md`, section 6. Words by Claude.
     - Ch 11: "He carried the amp down the stairs himself, and it went into his mother's barn under a moving blanket"
       becomes "He carried the amp down the stairs himself. At his mother's he set it on the back porch, and by the next
       morning she had it out in the barn under a moving blanket". He isn't in the barn in April, so it can be full in
       Chapter 13. **Invented: Ma is the one who carries it out there.**
     - Ch 13: "since Monday night" becomes "since Sunday night" (he calls Sunday and gets no answer).
     - Ch 13, the week of the sale, which ran Friday, Wednesday, Thursday: "On Wednesday he drove into town" becomes
       "Two days before that, on the Wednesday, he had driven into town"; "David showed up Thursday morning" becomes
       "David showed up the next morning".
     - Ch 15: "He had not opened the case since the last gig." becomes "He had hardly opened the case since the last
       gig." (he plays it in Chapter 5).
     - Ch 19: "The cases came from a kid named Tyler. Tyler worked the register at Kowalski's Hardware in town, where
       Elijah had bought the screw terminals" becomes "The cases came from Tyler, the kid at the register who had sent
       him out to Praether's. Elijah had been buying the screw terminals at Kowalski's" (he is met in Chapter 17, edit 205).
     Logged only; not in the v6 Doc yet.

218. **Chapter 39: Devendra's text.** CT (26 Nov): "Devendra could text Elijah after the AGI comes out 'Dinner's on me!'
     And that would be a good closure in the final chapter before Elijah walks out into the night air." After
     "No, I didn't." and before "Elijah donned his jacket.": "His phone buzzed against his leg. It was Devendra.
     *Dinner's on me!*" The text is CT's, italic; the line before it is Claude's. It pays the bet from Chapter 1.
     Bidwell's "somebody" is never named (CT: "we never need to reveal the somebody"). Logged only; not in the v6 Doc yet.

217. **Chapter 37: the arms are at Praether's.** CT (26 Nov): "Resolve the contradiction because the arms should be in
     Praether's barn." "All that was left were two robot arms in the back of the equipment shed." becomes "All that was
     left were two robot arms in Richard Praether's pole barn." Row 178's check was narrowed. Logged only; not in the
     v6 Doc yet.

Corrected in place, 26 Nov (eighth chat), on CT's eight choices (none of it in the Doc):
- Edit 204: the October night is its own chapter, "Pondwater" (CT: "title it 'Pondwater'"), set as a heading with no
  number, like "Meanwhile", so Chapters 27 to 39 keep their numbers; it is in the Contents after Chapter 26. On the
  blanket: "We should start a band" (Claude), "We should call it Pondwater!" (CT's line), they laugh, and it turns
  tender. Then Grace on her father, from CT's words, put in her mouth: "He started drinking when I was in high school.
  Then it was harder stuff than drinking. I made a lot of weird choices back then. I was a little festy girl." and
  "He's still on that porch. Numb. Barely himself anymore. The father who raised me is gone. The one I love, the one I
  grew up admiring. What's there now is a husk, a shell, a container for my father's soul. I grieved him and let go of
  him a long time ago." Then "That was all she said about it." (CT: "That's all she really needs to say about it").
  After Marta's "Don't make me sorry.": "He had dated a few festival girls in the past. That hadn't exactly gone so
  well for him. But Grace seemed like she had it all together." (CT's words). "practically a parade" (used of Marta in
  Chapter 19) becomes "a blessing".
- Edit 204, Praether at his mailbox (CT: "yes gulf war vet"): after "So did ours, the first year." he holds up an
  envelope: "They gave us pills in ninety-one and said take them. Then they blew an ammo dump upwind of us, full of
  nerve gas, and wrote and told me about it six years later. They still write." "Real polite letters." Claude's
  words. Sourced: pyridostigmine bromide pills under an FDA waiver (January 1991); the Khamisiyah demolitions (4 and
  10 March 1991); the Defense Department's letters to veterans (1997, again in 2000). Chapter 17's speech stays as it
  was, so the VA letter is still the reveal.
- Edit 198, the truck stop (CT: "yes. Fix it for nothing thank you."): after "The money for Ma's room was for Ma's
  room.": "Ahead of him were seven hundred miles with nobody on them. Behind him were a hundred, and a man who would
  fix it for nothing." Claude's words. **Invented: seven hundred miles left to go** (the book puts him about a hundred
  miles south, past Yakima).

Corrected in place, 26 Nov (eighth chat), on CT's direction about the two rovers (his words in
`PLAN-CHAPTERS-20-TO-36.md`, section 10.8; none of it in the Doc): edit 204, the rover is a JetAuto Pro, the smaller and
cheaper of two, bought on Lupe's "Could I pick it up?", and Curtis and Elijah program it together (Ch 26; "parked at the
end of bed four" in Ch 33); edit 213, the table votes for the tall one (Lupe: "I can't carry that"; the Trekkie exchange
moves here), then refuses the arms, and the chapter ends on CT's kitchen scene word for word ("the militarization of
the farm"; "The shape of monsters is noticed more in the dark"; catgirls; Priya's pencil); edit 215, Chapter 36 opens on
the Ochoas leaving; edit 216, Ch 38 reads "the new rover stood parked over bed four."

216. **Chapter 38: the last "gantry" is the rover.** CT (26 Nov): "It's meant to be a rover. Not a gantry." Book now:
     "the gantry stood parked over bed four with its arm tucked up"; change to "the rover stood parked over bed four with
     its arm tucked up". His reference for the machine: the Hiwonder JetAuto Pro
     (https://www.hiwonder.com/products/jetauto-pro), a small four-wheel mecanum robot with an arm, lidar and a depth
     camera. Logged only; not in the v6 Doc yet.

215. **Chapter 36: festival week, Lou's squash row; one debt in the fire.** From the plan; written by Claude (Book now and
     Change to in `manuscript/novel/drafts/chapter-36.md`). Twenty people did the work of forty; Elijah picks Lou's row by
     hand; three day names out; "What choosing for people looked like, he knew." back to "He knew what choosing for people
     looked like." (undoing edit 172's inversion; row 172 narrowed). The fire otherwise as written. 2,167 words to 2,208.
     Logged only; not in the v6 Doc yet.

214. **Chapter 35: the night scene cut to the walnuts, the man who refuses, and ALC; Lou lets Grace drop.** From the plan;
     written by Claude (Book now and Change to in `manuscript/novel/drafts/chapter-35.md`). Lou's second speech about
     mothers and "mutually assured survival" come out; "What's Grace say about the arms?" "She hasn't said." and he lets
     it go; "They can. They just won't." out (edit 174's debt); "this lady," "the steam engine," "In the same lane" and a
     bare "man" fixed. Row 174 narrowed. 1,686 words to 1,392. Logged only; not in the v6 Doc yet.

213. **Chapter 34: Curtis's wound, the arms revealed, the war on the phones, Curtis the Trekkie, the Ochoas leave.** CT's
     direction of 26 Nov, with his lines for Priya, Lou, Curtis and Marta word for word (listed in
     `manuscript/novel/drafts/chapter-34.md`, with Book now and Change to). The arms are in Praether's barn "since my first
     week"; Lou's "I told our friend Elijah to keep the arms a secret"; Lupe and the footage from Ukraine; "I'm also a
     Trekkie" and "You want your own Commander Data"; Curtis's granddad's wheat ("I held the gate for them"); the table
     still tables it; the Ochoas leave and Lupe gives Grace the clipboard. 2,320 words to 2,669. Logged only; not in the
     v6 Doc yet.

212. **Chapter 33: Denny comes back; "I sold it to them"; the tomato dinner trimmed.** From the plan (CT: Denny leaves and
     comes back); written by Claude (Book now and Change to in `manuscript/novel/drafts/chapter-33.md`). Denny at the gate
     with a script and a company polo, "Nobody ran me off. That was me."; Elijah tells the table he sold his mother's
     place to them and answers Reuben; the second "Listen to me" comes out. The rest of the planned cut to Lou's dinner
     speeches waits on CT (they may be his). Row 182 narrowed. 4,255 words to 4,363. Logged only; not in the v6 Doc yet.

211. **Chapter 32: the late payment, the missed stop, the April quarrel, the coffee can.** CT's ask of 26 Nov (the missed
     payment echoing his mother; a worse quarrel than the first; he apologizes; frozen yogurt; "it's his fault, or so he
     thinks"), to the plan's section 10.3; written by Claude (Book now and Change to in
     `manuscript/novel/drafts/chapter-32.md`). Grace buys him a week; Mrs. Delgado's box sits at the gate; Irene's "Tell
     Reuben I don't mind waiting"; "A coffee can of order slips, in the barn"; "Don't handle me. Not like she did."; he
     goes after her; "One cup. Two spoons."; the change can on the Friday table. Also Frank's chart, the truck song low,
     Frank for Denny in the juniper scene. 2,068 words to 2,989. Logged only; not in the v6 Doc yet.

210. **Chapter 31: Denny leaves; "Nothing that mattered" on the page; the roster cut.** From the plan (CT: "Denny leaves
     and comes back"); written by Claude (Book now and Change to in `manuscript/novel/drafts/chapter-31.md`). Denny on his
     porch, "Because you said it out loud," gone by the weekend; Grace deciding, in front of us, to say "Nothing that
     mattered" (its summary in Ch 32 comes out); the roster paragraph cut to CT's lines about his father; two line flags.
     Rows 58, 172, 175, 182 and 187 narrowed or updated. Ch 31, 2,996 words to 3,146. Logged only; not in the v6 Doc yet.

209. **Chapter 30: Priya and Grace the night before, Denny's last video, Lou's "my man".** From the plan and CT's ask
     ("Priya and Grace need to talk"); written by Claude (Book now and Change to in `manuscript/novel/drafts/chapter-30.md`).
     Priya on one number and the red light; Grace, "You open with who," and a name on the back of her hand, which turns
     out to be Rosa's; Denny films and hands Tyler the tripod; Lou's "man" twice to "my man"; "changed 'more' to 'the
     rest.'"; two day names out. 2,074 words to 2,307. Logged only; not in the v6 Doc yet.

208. **Chapter 29: the women at the grange hall, Denny argues, Lupe, Tyler's yes, the welder gap.** From the plan and CT's
     ask for scenes with only women; written by Claude (Book now and Change to in `manuscript/novel/drafts/chapter-29.md`).
     Marta, Yvonne, Lupe, Rosa and Irene in the grange hall kitchen; Denny's "I'm not burned out. I'm unpaid." and the
     tool company's number; Lupe's "Somebody quits."; Tyler's "Does it pay?" "No." "Monday."; Marta's "Somebody whose
     coupons bend."; Priya's "Log it." 1,821 words to 2,141. Logged only; not in the v6 Doc yet.

207. **Chapter 28: one night dark, power when it counts, the Ochoas' house off the map.** From the plan and CT's direction
     (overnight; power when it counts; the panels cut costs); written by Claude (Book now and Change to in
     `manuscript/novel/drafts/chapter-28.md`). The battery bank carries the mesh, the freezer and the kitchen trailer;
     Denny films it; Lupe on the radio, "We're just not on your map."; the soup comes up the trail to meet them; the
     county's power is back by morning. The lines re-teaching the two-person rule come out. 1,125 words to 1,194. Row
     179 updated. Logged only; not in the v6 Doc yet.

Corrected in place, 26 Nov (eighth chat), from `STORY-REPORT-2026-11-26.md` (none of it in the Doc): edit 201, the board
confession is played with his words and Marta's "You let me say that. Ours.", and Grace tells Patricia it wasn't Tyler's
code; edit 203, Chapter 24 opens on Elijah carrying the first new board to the Ochoas (Hector: "Took you a month.";
Lupe's clipboard, INSTALLED BY); edit 204, Ma's fall stays open overnight, the year gets his side of it, and Praether
appears once more ("So did ours, the first year."). Rows 137 and 182 updated to the confession's new words.

206. **Chapter 27: what the farm lives on, the knockoff, the pledge and the Ochoas, Thanksgiving 2026.** From the plan,
     the to-do list and the story report; written by Claude on CT's "Do it" (Book now and Change to in
     `manuscript/novel/drafts/chapter-27.md`). The co-op's money named (the farmers market is CT's); Grace, Frank and Marta
     answer the $49 knockoff; the pledge carries the Ochoas' greenhouse and a no-machine clause, the co-op signs, Lupe
     signs and Hector won't ("Nobody was checking. Your leaf don't fix that."); Thanksgiving 2026, a route instead of the
     drive home, dinner in Grace's room in Ardell, a letter to Ma. Line flags, counting and day names fixed. 2,046 words
     to 2,294. Row 172 narrowed. Logged only; not in the v6 Doc yet.

Corrected 26 Nov (eighth chat), after the evaluation in `STORY-REPORT-2026-11-26.md`, as new rows under edits 198 and 199
(the old words are in the v6 Doc): Lou's "Those boxes go out in June either way" is "in May" (Ch 19); Marta's "starting
to see come out, Elijah." is "spreadsheet" (Ch 19; Chapter 37 says "She had never called him that, not once"); "Nine
months" and "the nine visible months" at Frank's counter are eight (Ch 25).

205. **Chapter 17: the arms go to Richard Praether's.** CT, 26 Nov (his words in `PLAN-CHAPTERS-20-TO-36.md`, section
     10.5): Elijah wouldn't trust the farm with the arms in his first week; a lead from Tyler; "a weird old man" whose
     yard is "a dump"; "Beware the military!"; a veteran with PTSD, shown by the VA letter Grace finds by the mailbox;
     a secret between Lou, Grace and Elijah. Written by Claude; Book now and Change to in
     `manuscript/novel/drafts/chapter-17.md`, CT's words in bold. It changes edit 88, which is in the v6 Doc: the arms no
     longer go into the equipment shed and the table doesn't vote on the storage bill (Lou covers it). Check row 88
     narrowed to the words that still hold. Chapters 34 and 37 still say "equipment shed" until they are done.
     Logged only; not in the v6 Doc yet.

Corrected in place, 26 Nov (eighth chat), after three readers audited continuity across edits 198 to 204 (none of it in
the Doc): the boxes ship in May (Chapter 19, one word), not June; the plugs cook in June, not July; Ma's room is back
home and Ray's service is at St. Rose, not in Santa Rosa; the letter scene loses "Sunday nights," "paid through March"
and "without knocking"; Tyler asks for work "that pays"; the last hose clamp; Tyler is nineteen in fall 2025; eight
months, not nine; Marta's scene remembers the kiss ("She kissed you at that pond a year ago, spreadsheet, and you're
asking me."); "Grace had knocked once, at the pond."; Curtis drives the route; the pay vote is in July. The full list is
in `PLAN-CHAPTERS-20-TO-36.md`, section 12.3, and at the foot of each chapter's file in `drafts/`.

Corrected in place, 26 Nov, after an audit of the day's edits against CT's standing rules (none of it in the Doc):
written messages set in italics in edits 196 (Mr. Ostrander's messages and Elijah's replies), 198 (*Dear Ma*) and 200
(*You're a liar. And you need to stop.*; Marta's card, *Power or brain? Halve it.*); two day names that only marked
time taken out ("since Tuesday" in 200 is "in days"; "He had seen it on Tuesday" in 201 is "He had seen it the night
the plugs cooked"). The audit and the rules are in `WRITING-INSTRUCTIONS.md`.

**Places to look at, no changes made** (from the other chat's scan for runs where most sentences open the same way
and a big moment is told as a list of events; CT asked only to be made aware of these):

1. Chapter 13, leaving the farm: "He took the amp, a bag of clothes, the notebooks ..." through "He left the key to
   the house on its kitchen table." Strongest candidate. (Edit 82 already rewrites its last line.)
2. Chapter 15: "That was a Tuesday. On Wednesday the delivery app ..." through "He ate the crackers."
3. Chapter 23: "He had sold them Ma's kitchen." gets one sentence before "He circled the link for Reuben" and "He
   built a map."
4. Chapter 37, leaving Grace's farm: "He gave it a week. He turned the compost. He fixed a drip line ..." and "It took
   a morning. A bag of clothes ..."
5. Chapter 31, after the breakdown: "He slept. He got up and swept. He ate what was in the pan." Probably deliberate
   numbness.
6. Chapter 39, Thanksgiving with Ma: "They ate at two on Thursday, in the dining room, off two trays ..." Probably
   deliberate.
7. Probably fine: Chapter 13, "He did not do it well. He said his mother had had a stroke. He said what a room cost
   ..."
8. From this session: Chapter 14 (pages 186 to 195 of the large print PDF), where 50 of 193 sentences start with
   "He". Eight proposed changes were given to CT in chat on 25 November and not logged.


## The counting pattern, swept 26 Nov (Chapters 0 to 19 and 37 to 39 logged as edit 197; 20 to 36 in the rewrite)

CT, after edit 196: "Don't do the pattern. He read it twice, then he wrote back." Then: "it's boring and repetitive.
Send out some readers and find other instances of that pattern." A script listed 75 candidates; two readers judged
them and found about 70 more by hand. Line numbers are make_v6.py's v6.txt with edits 1 to 196. "(logged)" means the
line came in through an earlier logged edit, CT's words or Claude's.

Chapters 0 to 19 (36): 72 underlined it twice / Then he'd gone back to nodding; 216 David "a second longer than he
needed to. Then he went to change a keg" (and 1816 Curtis, the same move, logged); 227 left the tower off for a week.
Then (logged); 332 Then he watched it again (logged); 341 Then he sat very still; 370 Then he needed energy figures;
404 Then he came back, put on the drugstore glasses; 467 Then he opened the band chat; 469 Then he sent it to the other
two chats; 485 Elijah read that one twice, and "Then there was a paralegal ... Then a guy"; 487 watched it four times
looking for the lie; 587 forty-eight dollars. Then he went in; 661 Then he asked about the farm; 685 Then he thought
about Wes; 995 Then he typed Working (logged); 1140 Then David looked back down; 1142 Then he started the truck; 1262
Then he watched it; 1265 Then he thought about the comments; 1283 Then he played the voicemail; 1313 He read it twice
with the door open; 1314 Then he put the phone face down (logged); 1329 Then he looked at Elijah for a while; 1406 Then
he went into the coat one more time; 1436 Three, four, five times he read it (logged); 1453 He read the last three
words again (logged); 1472 Then he snorted (edit 188, CT's pick); 1498 Then she picked up a push broom; 1633 Then she
set it down on the tailgate; 1640 Then she went back to her bench (logged); 1725 Then he put the phone on Do Not
Disturb (logged); 1739 She read the order twice (logged); 1755 Then he remembered his training (logged); 1808 Then
Grace came back alone (logged).

Chapters 20 to 36 (37, fixed as part of the rewrite): 1974, 1976, 2009, 2017, 2047, 2139, 2177, 2196, 2237, 2262,
2289, 2326, 2393, 2442, 2443, 2505, 2509, 2516, 2527, 2531, 2542, 2551, 2553, 2592, 2701, 2720, 2740, 2796, 2839, 2846,
3000, 3028, 3056, 3097, 3157, 3187, 3216. Also repeated there: "a split of oak" (2139, 2261, 2701) and "Neither of them
said anything for a while" (2177, 2262, 3187).

Chapter 37 to the Epilogue (16; CT loves the ending, so lightest touch): 3334 Then he carried it back; 3408 Then he
turned back a page; 3437 Then he laid one more place; 3445 Then everyone had one in their hand; 3476 Grace had read
hers twice; 3543 and 3667 "Then Grace did" / "Then one of them did" (a pair; Claude: keep); 3544 Then she pulled the
blanket off; 3550 and 3671 "Then she reached out" (a pair; Claude: keep); 3577 Then he slid the four ones back; 3623
He read it again, slower (Claude: keep); 3632 Then he typed, Can't this time; 3647 Then he thought of Manny's well
(also line flag 57); 3668 Then a face filled the screen; 3678 Then he took the book out of his jacket; 3693 Then he
played something else (Claude: keep).

## Needs CT (answered)

Settled by CT on 2026-11-25: keep edit 5 ("chasm"), keep edits 14 and 56 (David's line), keep edit 9 ("first month
here"). The satellite office is in the North Bay. The original questions follow, for the record.

1. **Edit 5, "bridge".** Claude's reading of his dictation: the second sentence becomes "Until he saw what was on
   the other side of that chasm." Confirm.
2. **Edits 14 and 56, whose words Elijah eats.** In v5 Elijah tells David "people land where they put themselves",
   and in Chapter 15 he stands in a food bank line remembering he said it. CT's new bar exchange gives the "they'll
   land somewhere" line to David, so the food bank line now remembers David's words (edit 56). It works, and it
   sets up Chapter 39, where David is the one who knows where the three landed. But it changes Elijah from the man
   who said the callous thing to the man who doubted it. Confirm that is wanted.
3. **Edit 13, where the satellite office is.** Elijah walks into the Bear Flag (Sonoma County) after work on a
   Monday, so the office reads as North Bay. But Devendra "stayed in his house in San Jose" (Ch 25), "kept the job
   in San Jose" (Ch 32) and "stays in San Jose" (Appendix), about two hours away. Also, in Ch 2 the CPO speaks "to
   the room" at this office's all-hands. Say where the office is and Claude will line those up.
4. **Edit 9, "first month here".** Devendra says "Everyone's first month here feels like the apocalypse", but
   Elijah has been at Claypot more than a year by then (his pipeline project was fourteen months earlier). Keep
   "here", or drop it?

## Edits 1 to 86, in book order (all in the Doc as suggestions)

### Author's Note

1. Delete the line "You can doubt my forecast." [CT]
2. Keep "You can rise to meet it." as the close, then add a new line after it: "Let's begin to imagine how." [CT]

The end of the note then reads: "...you might not be paying enough attention. / This could be the most pivotal
moment yet in all of human history. / You can rise to meet it. / Let's begin to imagine how."

### Chapter 0: Three Glasses Up

3. After "The band was called Crop Dust." add "Har har." and end the paragraph there. The next paragraph starts at
   "Nate played bass and Wes played drums..." [CT]
4. "David had called him Mad since they were eight. His grandmother used to walk him..." becomes "...Elijah's
   grandmother used to walk him..." so it is clear whose grandmother. [Claude, at CT's request to clarify]
5. "He thought of himself as a bridge." stays. "Until he saw what was on the other side of that bridge." becomes
   "Until he saw what was on the other side of that chasm." [Claude's reading of CT: "He thought of himself as a
   bridge until he saw what was on the other side of that chasm. We need to change the word there." NEEDS CT.]
   (Chapter 3's "tried, for the third Sunday in a row, to build the bridge" stays; it is the same image.)
6. After "Google drew the engine." and before "PorusAI built the bomb." add: "If Google was Einstein, PorusAI was
   Oppenheimer." [CT, Option A]
7. "David gave him the look too, and then gave him a beer." becomes "David gave him the look too, but at least
   David's looks came with a side of beer." [CT. His first pass was "David gave him the look too, but at least he
   gave him beer", then he reworked the second half to "But at least David's looks came with a side of beer."]
13. Elijah's Claypot office is a satellite office. New sentence before "But Claypot moved like a big company
    moves...": "Elijah worked out of a satellite office, a long way from where anything got decided." [Claude's
    wording, CT's fact. NEEDS CT on where it is.]

### Chapter 1: A Bet for Lamb

8. Where Devendra is introduced (the paragraph ending "He found him at the good coffee machine on the fourth
   floor."), add: "Devendra liked his coffee the same way every day and got very annoyed if it wasn't right." [CT;
   placement Claude's]
9. His quote at the coffee machine becomes: "You'll calibrate. Everyone's first month here feels like the
   apocalypse." He picked up his cup. "I got a mortgage and three kids. I gave up identity crises a long time ago."
   [CT. "You'll calibrate." and "He picked up his cup." are kept from the book. NEEDS CT on "here".]
10. "Three jobs in one bar is an anecdote," Devendra said. "You build models for a living. What's your n?" /
    Elijah didn't have one. / "Fine." Devendra was enjoying himself now. "Give me a date." becomes:

    > "Three jobs in one bar is an anecdote," Devendra said. "You build models for a living. Relax."
    >
    > Elijah didn't relax. He still looked stressed.
    >
    > "Fine." Devendra was enjoying himself now. "You want to play forecaster? Be my guest. Give me a date."

    [CT's lines. "Elijah didn't relax. He still looked stressed." is Claude's wording of CT's beat. "forecaster" is
    lower case; it sets up the moderator's "the people's forecaster" in Chapter 8 and "Hey, forecaster!" in
    Chapter 11.]
11. After Elijah's "Five years. Thanksgiving, 2027. A machine that can do any job in this building.", Devendra's
    "And if it's just a Thursday?" becomes: "Five years," Devendra said. "That's one of the more aggressive ones
    I've heard yet. Okay, fine. And if it's just another Thursday?" [CT, who said "just another Tuesday". Claude
    kept Thursday, because Thanksgiving 2027 is a Thursday and the Appendix says so. "Devendra said" and "Okay" are
    Claude's.]
12. "Loser cooks" becomes "Loser cooks dinner" [CT] in: Ch 1, Elijah's reply; Ch 1, the sticky note ("E.M.
    Thanksgiving 2027. Loser cooks dinner."); Ch 2, the note in the corner; the Appendix ("He took the bet:
    Thanksgiving 2027, loser cooks dinner."). [Placement Claude's.] Left alone on purpose: Ch 6, where he says on
    video "I bet a guy dinner on it. Loser cooks." (the word is right before it), and Ch 7, the T-shirt that says
    LOSER COOKS, which quotes that video.
14. The bar. David's "You sleeping?" stays. Elijah's reply, "Sure. They'll land somewhere," Elijah said. "The
    realtors. People land where they put themselves. Retrain, learn the new thing. Nobody owes you a job.", becomes:

    > "Sure. A little. I can't stop thinking about the people the realtors fired."
    >
    > "They'll land somewhere," David said. "There's always a job."
    >
    > "I'm not so sure about that."

    [CT] David's next line, "What's a job for?", follows as it is, and the rest of the exchange is unchanged.
    Elijah's old speech is cut. See edit 56 for the Chapter 15 line that used to quote it. NEEDS CT (item 2).
15. "Devendra wanted an n. He'd get one. He'd try to break a model himself." becomes: "Devendra wanted a
    prediction. He'd give him a better one. And he'd do it by cracking one of these things open himself." [CT, who
    said "He'd give it one". Claude: "him a better one", because Elijah has already given Devendra a date.]
20. When the tower shuts off, Elijah says "Shit." [CT] The paragraph ends: Black screen. The fans coasted to
    silence. "Shit." The room ticked as it cooled. [Placement Claude's]
16. "The limit he found was heat." becomes: "He had found his first limit. The limit he found was heat,
    specifically overheating." [CT]
17. "The machine that had dissolved three careers at the Bear Flag needed watts. It needed cooling." becomes: "The
    machine that had ended three careers at the Bear Flag needed watts, of course, but it also needed cooling."
    [CT] The paragraph goes on as before ("It ran on the same dumb physics...").
18. "He didn't tell Devendra any of this. One tower in one apartment was an n of one." becomes "He didn't tell
    Devendra any of this. One tower in one apartment wasn't much of a prediction engine." [CT]
19. Last line of the chapter becomes: "He left the tower off for a week. Then he opened the notebook where he'd
    scrawled MADRONE IS NOT A DRONE, turned to a clean page, and started writing." [CT. Changes: "written" to
    "scrawled", "wrote the date at the top" cut, "started keeping track" to "started writing".]

### Chapter 2: The Coin Slot

21. At the all-hands, "He was done being surprised. He would write things down before they happened." becomes: "He
    was done being blindsided. He would try to pay closer attention." [CT]
    Knock-on at the end of the chapter: "That night Elijah sat at the kitchen table with the notebook and did what
    he'd promised. He wrote it down before it happened." becomes "...did what he'd promised. He paid closer
    attention, and he wrote down what he saw coming." [Claude] The list of stages still follows it. (Marta's line in
    Ch 18, "You're trying to watch every bad thing closely enough that it can't surprise you", fits the new promise.)
22 and 25. The texts with Wes. After "Let me look into it, he sent.", the line "He never did." is replaced by:

    > A minute later Wes sent a link. It was a hit piece on how much water Companion was going to drink.
    >
    > is this true
    >
    > Elijah didn't answer. He meant to do it, but he never got the chance.

    [CT: the link to a hit piece about water use, "is this true", Elijah never answers, and "He meant to do it,
    but he never got the chance." The first two sentences are Claude's wording. Companion is the book's name for
    the new Claypot product.]
    Callbacks [CT asked for a throwaway mention of the article]:
    - Ch 6: "Above the box, still, was Wes. is my stuff in that thing. Under it, his own. Let me look into it.
      Nobody had written in there since." becomes "...Under it, his own. Let me look into it. Under that, Wes's
      link to the water article. Nobody had written in there since."
    - Ch 13: "...to Wes. is my stuff in that thing. Under it, Let me look into it. He sat with the two of them for a
      while." becomes "...Under it, Let me look into it. Under that, the link to the water article. He sat with them
      for a while." [Claude]
    - Worth knowing: in Ch 27 Elijah finally answers the water claim, to the co-op: "A question doesn't drink a
      bottle. It's the big sites. The cooling." Nothing to change there.
23. Lena. He does not follow her to her car. Replace everything from "Afterward he went looking for the woman from
    illustration tools." through "She got in and slammed the door. He stood there while she backed out." with:

    > In the shuffle afterward, with everybody talking and comparing notes, some people excited and some maybe
    > apprehensive, Elijah saw the woman from illustration tools gathering her things. He wanted to ask her about what
    > she'd said. He went over. Her badge was clipped to her bag. LENA, it said, and under that, ILLUSTRATION.
    >
    > "Hey," he said, gently. "I liked what you said there."
    >
    > She looked up. She looked at his badge. "You're data team."
    >
    > "Yeah. I mean, I worked on some of it."
    >
    > "Then don't." She started putting things back in her bag.
    >
    > "Look, I'm not trying to…"
    >
    > "I said don't." She zipped the bag. "God, you people don't have any concern for what other people want. You just
    > think about you."
    >
    > She left.

    [CT's beats and dialogue; "You're data team." is kept from the book. The narration is Claude's.] Chapter 9 still
    fits: "A woman named Lena from illustration stood up at our all-hands and asked what the artists get, and nobody
    answered her."
    The next paragraph, "He went back up and found Devendra at the good coffee machine, watching the drip like it
    owed him money.", becomes: "Feeling weird, he went looking for a familiar face, a friendlier one, and found
    Devendra at the good coffee machine, watching the drip like it owed him money." [CT's beat]
24. Devendra after the all-hands. After "The sticky note was still on the side of it.", replace the exchange from
    "Good quarter," Devendra said... through "He rinsed his cup and went back to his desk." with:

    > Devendra looked at him. "You doing okay? You look a little rattled."
    >
    > "Well, I just had a weird exchange with that woman who spoke."
    >
    > "Don't mind people like that," Devendra said. "People like that have always existed. Luddites. They'll come
    > around. They always do. And if they don't, then, well, maybe she should start looking for another job."
    >
    > "Yeah, but you know what they called it when the commons got fenced? Enclosure. The land didn't stop
    > producing. It just stopped being theirs. All you have to build is the fence." Elijah nodded at the screen still
    > glowing through the commons doorway. "Don't we have a responsibility to caretake the rollout? Mitigate some of
    > these effects?"
    >
    > "Why?"
    >
    > They looked at each other for a second. Behind them the commons was thinning out, people drifting back toward
    > their desks.
    >
    > "What do you mean, why?"
    >
    > "I'm not their dad. You're not their mom." Devendra slapped him on the shoulder. "Man. You did a good thing
    > contributing to this. I'm really proud of you. We're going to change the world."
    >
    > Then he turned around and walked away.
    >
    > Elijah was left with a pit in his stomach.

    [CT's lines and beats. Claude: the tags, the commons thinning out, and keeping a short form of the book's
    enclosure lines inside Elijah's question.] Why the fence stays: two later lines point back at it. Ch 6, in the
    layoff meeting, he imagines saying "the realtors, the pipeline with his name in the commits, the fence, the
    notebook." Ch 33, to Grace: "And the fence at Claypot. It's all one thing." Both would lose their meaning if
    the enclosure beat were cut from Chapter 2.
    Cut from the book's version: "Good quarter" and the moat line, the hedges and Parliament, "That's the hedge. I
    helped plant it.", and "You did. And you took the bonus." Nothing later depends on them (the bonus comes up
    again on its own in Ch 10; Reuben gives the full enclosure history in Ch 23).

### Meanwhile (the first one, after Chapter 2: Bidwell and his reader)

26. "Corpus. The body of work. Everything anyone ever made with the software." becomes "...Everything anyone ever
    made with their software and stored on their servers." [CT]
27. "Find out what the dirt costs," he said. becomes "Find out what their dirt costs," he said. [CT]

### Chapter 3: A Satellite Over the Star Thistle

28. The Architect's lecture video:

    > "I am often asked if I am afraid of it," she said. "I am not. I am afraid of us. I am afraid of what mankind
    > might do with such a thing."
    >
    > The pit in Elijah's stomach grew deeper.
    >
    > "We do not exactly have a glowing track record with new technology."

    [CT. Claude: "We do not" instead of "We don't", because she never uses a contraction anywhere in the book.]
    Then "Elijah wrote it all down. Then he watched it again." as before. Her Chapter 9 callback ("I said once, in a
    lecture, that I was afraid of us. I was being polite.") still fits.
70. Who Manny is (CT: "It's Manny. Who the fuck is Manny?"). He is introduced only by name in Ch 3 and Ch 7, and the
    book explains him for the first time after his phone call in Ch 13. He matters later: Elijah ends the book
    sleeping in Manny's back room and digging his soil pits behind Manny's barn. [Claude's wording]
    - Ch 3, on the phone with his mother, after "Pump's doing that thing again. Manny says it's the pressure switch.
      The well man says it's the pump." add: "Manny had the next place over. He had been fixing things on theirs
      since Elijah's father got sick." (Then "A pause, the sound of the pot being set in the rack..." as before.)
    - Ch 13, the call: "It's Manny." The radio was on behind him. "I'm at the house, Elijah..." becomes "It's Manny.
      From next door." The radio was on behind him. "I'm at the house, Elijah..."
    - Ch 13, later: "Manny had smelled it from the yard. Manny had the next place over and had been fixing things on
      theirs since Elijah's father got sick. All his life..." becomes "Manny had smelled it from the yard. All his
      life..." (the introduction has moved to Ch 3).

29. "The phone rang at 9:40 on Sunday, because it always rang at 9:40 on Sunday." becomes "The phone rang at 9:40 on
    Sunday because it always rang around 9:40 every Sunday. That was church time." [CT]
30. The Sunday call is in the MORNING everywhere. [CT: "morning, change the other chapters to match". Every line
    below is Claude's, to make that true.]
    - Ch 3: "She called when her day ended, whether she had seen him that week or not." becomes "She called on her
      way out the door, whether she had seen him that week or not." (The radio, the running water and the pot still
      fit: breakfast dishes before church.)
    - Ch 3, after the call, see edit 61: the satellite he watches has to be at night.
    - Ch 5: see edits 38, 39 and 62.
    - Ch 7: see edit 41.
    - Ch 13: see edit 31. This is the one call that comes at night, on purpose.
    - Ch 15, living in the truck: "At 9:40 that night, back under the sycamore, the phone did not ring." becomes "The
      next Sunday at 9:40 in the morning, under the sycamore, the phone did not ring." The rest stays ("He watched it
      not ring. Then he played the voicemail. After that he did it every week.").
    - Ch 15, before he goes north: "Sundays," he said. "Nine-forty at night. I'm going to call. Could you just hold it
      by her ear?" becomes "Sundays," he said. "Nine-forty in the morning. I'm going to call. Could somebody just
      hold it by her ear?" (He still asks the night aide, who returns in Ch 37.)
    - Ch 17: "The night aide held the phone by his mother's ear." becomes "The aide held the phone by his mother's
      ear."
    - Ch 18: "At 9:40 that night he called the place with the rose garden" becomes "At 9:40 he called the place with
      the rose garden" (Marta came by at eight that morning and soup is at noon). "The night aide" becomes "The
      aide", and "that was all for tonight, honey" becomes "that was all for today, honey".
    - Ch 22, the Sunday of Ray's funeral: "The night before, at 9:40, he called the rose garden." becomes "The
      morning before, at 9:40, he called the rose garden." The aide's "She's been looking at that door all day. Her
      Sunday company didn't come." becomes "She keeps looking at that door. She's waiting on her Sunday company." "He
      took it to mean the church." stays. (Her Sunday company was Ray, who signed in on Sunday mornings and is being
      buried that day; at 9:40 he is not late yet, so she is still waiting.)
    - Ch 24, the first fire in the stove room: "It was a Sunday. At 9:40 he stepped out under the eave and called the
      rose garden." becomes "It was a Saturday. The next morning at 9:40 he stepped out under the eave and called the
      rose garden." (That gathering runs past eleven at night.)
    - Ch 31: "At 9:40 that night he called the rose garden." becomes "On Sunday at 9:40 he called the rose garden.";
      "The aide said she'd had a good day" becomes "The aide said she'd had a good night"; and "In the morning it was
      the first of the month, the day for the pit." becomes "The next morning was the first of the month, the day for
      the pit."
    - No change needed: Ch 24 "The next Sunday at 9:40", Ch 25 ("Elijah called him on Sundays, after his mother"),
      Ch 32, Ch 37 (the night aide; the lamp that "talks to her at night"; the visitor book, "D. McGrath, 10:15").
31. One call comes at night, as a sign something is off with his mother: she thinks it is morning. [CT's idea.
    Claude chose the call and the wording.] It is the Chapter 13 call, the Sunday before her stroke, the one he lets
    ring. Her voicemail from it holds the last whole sentences she ever says to him.
    - Ch 13: "On Sunday at 9:40 the phone rang on the dash. He watched it until it stopped. Then he typed Working
      late. All good. Love you, and sent it, and turned the phone off." becomes "On Sunday at 9:40 the phone rang on
      the dash. It was dark out, and he was too sick to wonder why. He watched it until it stopped. Then he typed
      Working. All good. Love you, and sent it, and put the phone down on the seat, and passed out." (The scene that
      follows is edit 69.) [CT, 2026-11-25: reading "at 9:40" he
      pictures morning, so "Working late" is wrong; his option, "it rang at 9:40 p.m. and Elijah was still too sick to
      notice". Claude's wording. "It was dark out" tells the reader it is night; Elijah doesn't register it. "Working.
      All good." also matches how Chapter 31 quotes his texts.]
    - Ch 13: "There was one voicemail, from Sunday, 9:41." becomes "There was one voicemail, from Sunday, 9:41 p.m."
      (This is where the hour first registers, on Tuesday, when he turns the phone back on.)
    - Ch 14, the voicemail: "Hi, baby. I watched your video." becomes "Morning, baby. I watched your video." The rest
      of it is unchanged.
32. In the notebook: "It takes the people who see it coming, out of the world everyone they love still lives in."
    becomes "...out of the world everyone they love still believes in." [CT]
61. Knock-on of the morning call [Claude]. After the call the book has him at the window watching "a satellite
    dragging itself across the dark", which is the chapter's title image and cannot happen at 9:40 in the morning.
    "After she hung up he stood there a long time. Outside, over the parking lot, the sky had that washed orange
    glow..." becomes "After she hung up he stood there a long time. He was back at the same window that night.
    Outside, over the parking lot, the sky had that washed orange glow..." The rest is unchanged.

### Chapter 4: Cell G14

33. "He typed it in scientific notation, 3.8 times ten to the twenty-sixth watts, and sat back, and felt nothing."
    becomes "He typed it in scientific notation, 3.8 times ten to the twenty-sixth watts, and sat back. He felt
    nearly nothing." [CT: "...and sat back. He felt nearly nothing." Claude kept the number in the sentence, because
    the next paragraph refers back to it.]
34. Last line of the chapter: "The electric bill was in the mailbox that Monday." becomes "The new electric bill
    would show up next Monday, and Elijah was dreading it." [CT]

### Chapter 5: The Tenant Who Paid No Rent

35. The bill: "$211.46" becomes "$2,011". [CT] Knock-on [Claude]: "A hundred and seventy dollars of difference
    between a man who thinks about machine intelligence and a man who runs it" becomes "Nearly two thousand dollars
    of difference between...".
    Note for CT (Claude's estimate, not checked against a real bill): the book says the tower draws 600 watts flat
    out. Running all month that is about 430 kWh, roughly $150 to $250 at California residential rates, so $2,011 is
    about ten times what one tower could run up.
62. Knock-ons of edits 34 and 30 [Claude]:
    - He now dreads the bill, so "This one he opened over the kitchen sink out of pure Monday inertia" becomes "This
      one he opened over the kitchen sink, braced for it". ("The envelope was thin, which fooled him." stays.)
    - The amp scene is now a Sunday morning, so "He unplugged the cable box on his way to bed." becomes "That night,
      on his way to bed, he unplugged the cable box."
36. After the paragraph ending "My dad told me, 'You and your mother shouldn't have to pay the interest on my
    sins.'", a new paragraph:

    > David loved him for it. Whatever else his father had gotten wrong, when it counted he had put the two of them
    > first. That was why Ray still had his stool at the end of the bar, club soda and lime, every night. He
    > sometimes still fell asleep on the bar top, even though he didn't drink. Alcohol is not the only vice.

    [The last two sentences are CT's words. The first three are Claude's wording of CT's beat. CT approved the
    paragraph: "Yeah, that's better."]
37. "Horses don't take anybody's job, Ray," he said. becomes:

    > "Horses don't take anybody's job, Ray," he said, deadpan. He didn't realize how heavy that was. Everybody
    > else did.

    [CT's beat and "deadpan"; the two short sentences are Claude's.]
38. "On Sunday he got the amp out of the hall closet, where it had been sitting in its bag since the last gig before
    the pandemic." becomes:

    > Back home in his apartment that weekend, Elijah was waiting for a call from his mother, and decided to kill
    > some time with a jam. He got the amp out of the hall closet, where it had been sitting in its bag since the
    > last gig before the pandemic.

    [CT] Knock-on [Claude]: "He set it in the corner of the living room and didn't plug anything into it, as a
    monument, which was the point." becomes "He never got around to the jam. He set it in the corner of the living
    room and didn't plug anything into it, as a monument, which was the point."
39. The call that doesn't come. New paragraphs after "...as a monument, which was the point." and before "He put his
    hand flat on the grille...":

    > The call never came. He looked at the clock. It was 10:30. That didn't make sense.
    >
    > He called her. It rang until the machine picked up, and there they were, the two of them, from years ago. His
    > own voice first: "Hello, you've reached the Madrones." Then hers: "Please leave a message after the beep."
    >
    > "Hey, Ma. Haven't heard from you. Hope everything's going okay. Don't make me call the local hospitals, all
    > right? You're probably just busy with Joan. Give me a call when you get a chance, all right?"

    [CT's beats, the greeting and the message. Claude: the first paragraph, "the two of them, from years ago", and
    Joan (Joan Hollis, Ma's neighbor, already in the book) instead of a new "Margaret".]

### Chapter 6: Four Minutes and Eleven Seconds

40. After "He posted the video there, with no caption, because he couldn't think of one." add: "He didn't think
    about it much. He'd been posting on that page for years as a musician. He just wanted to put it out there in the
    world." [CT's beat, close to his words]
    (The band chat line in this chapter changes under edits 22 and 25.)

### Chapter 7: You're Early

42. "By Friday it was four hundred replies and he quit counting." becomes "By Friday it was four thousand replies
    and he quit counting." [CT]
60. Knock-ons of edit 42 [Claude], both in the January scene with David: "He had a senator's office and a lab and
    hundreds of strangers." becomes "...thousands of strangers.", and "there's this woman in Tulsa, there's hundreds
    of them" becomes "...there's thousands of them".
41. "His mother called at 9:40 on a Sunday, the way she did." becomes "His mother called at 9:55 that Sunday. A
    little late, but not terribly unusual." [CT] (In this call the book already has her tell him about the video as
    if for the first time, though she watched it in October and wrote to him about it twice.)
43. "I pour beer, Mad. What's it going to do, pour it?" becomes "I pour beer, Mad. What's it gonna do? Yank the tap
    handle?" [CT; "tap" for his dictated "tab"]

### Chapter 8: Elijah Madrona

44. "They wore a lot of gray and they said off-ramp and guardrails." becomes "...they said guardrails and slow
    down."; "...and they said ship." becomes "...and they said ship and accelerate." [CT]
45. The woman at the coffee urn (the cooling founder). The paragraph introducing her ends "She looked at the room,
    and then at him." in place of "She looked at the room and spoke low, not really to him." Then:

    > "You know, you look pretty green."
    >
    > "I've never done anything like this before."
    >
    > "I thought not." She leaned in close. He could smell her perfume, and it was nice, and he felt a rush. She was
    > pretty attractive. Her hair brushed his cheek, and she said it right into his ear.
    >
    > "Trust no one. Don't take the golden handcuffs."
    >
    > She backed up, looked him right in the eyes, and nodded. "Nobody in here has any friends."
    >
    > Elijah looked around the room. They all looked like friends to him.
    >
    > Then somebody called her name, and her whole face came back on, and she went.

    [CT's beats and dialogue. Narration is Claude's; "her whole face came back on" is kept from the book.] Payoffs
    already in the book: in Ch 12 he texts four people from that room for help and she is the only one who answers,
    with a heart; Ch 14 remembers it. Ruby's million (edit 53) is the golden handcuffs.
46. The panel moderator:

    > "Elijah, your video went parabolic," the moderator said. "And your music is fantastic. We all love what you
    > bring to the table. Now, your biggest video, of course we've all seen it. But some of your recent ones seem to
    > be going into a little more of the nuance of what we're all going through. Tell me, do you fancy yourself sort
    > of the people's forecaster?"
    >
    > The room laughed nicely. Elijah didn't really know how to answer. "I, uh. I mean..."
    >
    > "Don't answer that. Don't worry about it. Listen. Everybody keeps saying AGI. I keep hearing it from all my
    > friends. It hasn't quite hit the mainstream yet. For anybody watching, can you define AGI for us?"

    [CT. Claude: the stammer words, and the room's laugh placed after the forecaster question.] "He knew this. He'd
    watched the Architect's old lecture..." follows as before.
47. After the panel, the woman who sat on his left:

    > On his way out, the woman who had sat on his left found him at the coffee urn. She didn't pat him. "Both sides
    > like you," she said. "Don't ruin that. You have no idea how valuable it is to be able to speak your mind and not
    > worry what anyone thinks about it."
    >
    > "What do you think I should do?"
    >
    > "You want my opinion on what you should do?"
    >
    > "Yeah. To be honest with you, I feel a little out of my depth here."
    >
    > She looked at him. "You are." She picked up her cup. "That's your advantage. You have beginner's luck. What you
    > choose to do with it is up to you."
    >
    > She took her coffee back into the hall.

    [CT's dialogue. "She looked at him." and "She picked up her cup." are Claude's.] Gone: "because you never say
    what anyone should do" and "That's not a forecast. It's a mirror."
48. Ruby by the dumpster:

    > "The replies. Under your video. You answered all of them the first day. I read them."
    >
    > "Yeah. Why wouldn't I?"
    >
    > "Nobody does that, man." He had a quick, light voice, like someone who'd never had to wait for a turn. "The
    > forklift lady. The drummer. Some guy named Earl who thinks you're a demon, and you wrote Earl three paragraphs.
    > There's way too many now. You must have given up."
    >
    > "No."
    >
    > "Then you have to stop that."
    >
    > "Why?"
    >
    > "Because there's four thousand of them and one of you. And tomorrow it'll be eight thousand. Who knows what
    > it'll be next week? Do you know how this game goes?"

    [CT: "the first day", "Yeah. Why wouldn't I?", "Nobody does that, man.", "There's way too many now. You must have
    given up.", and the last line. Claude: Elijah's "No." and Ruby's "Then you have to stop that.", to join them.
    Kept from the book: "I read them.", his voice, the Earl lines.] "He stood up and wiped his hand on his jeans and
    held it out. 'Ruby.'" follows. Gone: "All four hundred, and then you kept going", "next month it's forty
    thousand" and "It's arithmetic."

### Chapter 9: The Wrong Verb

49. In the kitchen, after "The singularity," Ruby said, with his mouth full. and before "It is borrowed from
    physics...":

    > "Do you know what it means?"
    >
    > "Of course I know what it means."
    >
    > "I do not believe you."
    >
    > "It's just a single point."
    >
    > "It is so much more than that."
    >
    > "Okay. Well then, enlighten me."

    [CT. Claude: no contractions for her.]
50. "I would like it to remember you. I spend some of my time on that." becomes "I would like it to remember you. I
    spend much of my time working out how to make it care." [CT, his corrected wording]
51. "The trucker cried," Ruby said. "She didn't like that." CT: very confusing. It becomes: "That trucker she talked
    about? He cried on her," Ruby said. "She didn't like that." [Claude. It points back to her line earlier in the
    scene, "One year it was a man who drove trucks", and explains why she left without meeting Elijah.]

### Chapter 10: Frozen Peas

52. "It tasted like the best night of his twenties." becomes "It tasted like the best nights of his twenties." [CT]
53. Ruby raises the offer. From "It's downstairs. They moved it." through "The truck was at the curb with a full
    tank. He hadn't asked for that either.":

    > "It's downstairs. They moved it."
    >
    > Of course they had. Ruby walked him to the elevator in his socks. He stood there with his hands in the hoodie
    > pocket while they waited for it.
    >
    > "How about half a mill?"
    >
    > "Nah. I'm sorry."
    >
    > "The full million?"
    >
    > Elijah froze. He was really standing there. He was being offered a million dollars, on the spot, just to
    > exist.
    >
    > "Ruby, I really appreciate it, but I really should be going."
    >
    > "Suit yourself, man. Hey, if you're ever in the city, give me a call. I'd love to do this again."
    >
    > He took Elijah's phone out of his hand and thumbed the number in himself, fast, and handed it back. He meant it.
    > A man like Ruby had people to do that for him.
    >
    > "Yeah," Elijah said. "No, yeah. For sure."
    >
    > The doors closed on him standing in all that white.
    >
    > Elijah walked out to his truck, having just turned down retirement. It was at the curb with a full tank. He
    > hadn't asked for that either.

    [CT: the offers ("half a mill" as words, never a number), Elijah's answers, "Suit yourself, man", "having just
    turned down retirement". Kept from the book: the elevator, the city line CT likes, the phone, the doors. The
    rest is Claude's.] It fits what Ruby says earlier on the fire escape, "Everybody says no the first time." The
    first offer was triple his $140,000, about $420,000, so half a mill is a casual $80,000 bump.

63. Why he said no. A new paragraph right after "Elijah walked out to his truck, having just turned down retirement.
    It was at the curb with a full tank. He hadn't asked for that either." and before "He sat behind the wheel with
    the dome light on and looked at the phone.":

    > He didn't know why he listened to her and not Ruby. I mean, Ruby had invited him and made the whole thing
    > happen, but this woman was just some face in the crowd. He didn't even remember her name. But there was truth
    > in her eyes. There was sincerity. He was always someone who had trusted his gut.

    [CT's words, as he said them. Placement is Claude's: it answers the reader's "why did he just do that?" at the
    moment he does it, and points back to the whisper in edit 45.]

### Meanwhile (the second one, after Chapter 10)

54. "Half of it believes him. The other half made a song about him." becomes "...The other half is laughing at a song
    about him." [CT]

### The million, remembered (Chapters 11 to 31)

CT: "When things get hard, he can remember that conversation. When stuff goes on with his mom, he can remember that
talk. But then he can also remember the woman's words." Placement and wording are Claude's.

58. Lines in the book that already mention the offer, brought up to date:
    - Ch 11, in the truck with Gus: "He offered me a job," Elijah said. "Ruby. For doing nothing. Triple what I
      made." becomes "...For doing nothing. A million dollars." Gus's answer changes under edit 64.
    - Ch 31: "He had turned down the triple salary and the ads and the room." becomes "He had turned down the
      million dollars and the ads and the room."
55. New lines:
    - Ch 12, sick in the truck outside the launch party, thumb over Ruby's number. After "One more person who wanted
      something." add: "Six months ago that kid had offered him a million dollars at an elevator, and he had said
      no."
    - Ch 14, under the madrones, at the end of the paragraph that ends "...a face was worth exactly a heart from a
      woman with a cooling company. He had bolted two million dollars of robot arms to a floor and he was not on the
      list." add: "He had turned down a million dollars at an elevator. Trust no one, she had said into his ear.
      Don't take the golden handcuffs. He had taken her advice, and here he was."
    - Ch 15, paying for his mother's room, after "Every twenty he took out came off the far end of her room." add:
      "A million dollars would have pushed the far end of that room out past where he could see it. He did that
      division too, once, and then he stopped doing it."

### Chapter 11: It's Always a Strap

64. In the truck with Gus, after "You take it?" / "No.": "Good. The ones for nothing are the expensive ones." becomes
    "Good. The ones they offer you for nothing usually cost the most in the end." [CT]
    With edit 58 the exchange reads: "He offered me a job," Elijah said. "Ruby. For doing nothing. A million
    dollars." / "You take it?" / "No." / "Good. The ones they offer you for nothing usually cost the most in the
    end."

65. Gus's pitch for the show. He plays his cards too soon (CT: "Nobody would do that if they're trying to sell
    somebody on an idea"), so the admission moves to after Elijah says no.
    - Cut from the pitch: He kept his eyes on the road. "Truth is, I've got a shop full of arms nobody wanted and a
      bus with nobody in the other seat. I'm tired of driving it alone." The pitch ends on "I'll fly you out to the
      shop next week. Let's do it." and goes straight to "It was a good idea. Elijah could see it."
    - After Elijah's no and "Elijah braced. He figured the air would change...", Gus's reply "Your choice," Gus
      said. "I can't force you to do it." becomes:

      > "Yeah, I figured," Gus said. "Thought I'd ask, though." He kept his eyes on the road. "Truth is, I got a
      > bunch of arms nobody wants, and I'm just tired of driving alone. If you ever do want to, though, I'll give
      > you my number."

    - Then "Gus reached over and turned the radio up a little..." as before.
    - At the cannery dock. "When the last arm was off the truck, he took a pen out of his jacket and wrote on the
      back of a gas receipt and handed it to Elijah." stays. The next line, "Here's my phone number. Give me a call if
      you ever want to talk about anything.", becomes:

      > Elijah started to tell him he didn't have to.
      >
      > "No, take my number. I meant it. Here." He pushed the receipt at him. "Give me a call if you ever want to talk
      > about anything."

      Then the rest as before: "Okay. Thanks. I mean it, thank you." / "Sure." / the bus to go look at / "Oh, by the
      way. I saw that you're working on a book. Let me know when it comes out." [CT: "No, take my number, I meant
      it. Here." Claude: Elijah starting to wave it off, so Gus's "No" answers something, and "He pushed the receipt
      at him." "Give me a call if you ever want to talk about anything." is kept from the book. Elijah's "I mean it"
      now echoes Gus's "I meant it".]

    [CT's lines; "tired of driving alone" for his dictated "driving along". Claude: "Gus said", "He kept his eyes on
    the road" (moved from the cut paragraph), and "I'll give you my number" as the way he offers it, since he hands
    it over at the dock. Writing context from CT, not for the page: Gus had a feeling Elijah would say no, which is
    why he lets it slip. The chapter already counts him as billionaire number two: "Two billionaires, two phone
    numbers."]

66. Why he is at the cannery: the promise is two of the arms (CT: "the promise is that he's going to get two of the
    arms, that they'll be his. That's where the connection is. And that's where his insurance policy is ... It's
    enough to survive off of. It's his big emergency fund that comes into play later in the book. But right now, it
    just needs to be more clear how this bridges with the rest of the stuff.") In v5 the arms only turn up in
    Chapter 15, as a surprise, "in place of his wages". Now they are the deal from the start. [CT's facts; all
    wording Claude's; no dollar figures added.]
    - Ch 11: after "I can carry stuff," Elijah said. "I drove delivery for six years. I'm good at carrying stuff.",
      the line "So they let him carry stuff." becomes:

      > Trent thought about that. They had six robot arms coming down from Oakland, a launch party in three weeks
      > and nobody to put them in. They also had two spares in crates that they were never going to need. "Tell you
      > what," he said. "Ride down with the arms. Help the crew bolt them in for the launch. Do that, and the two
      > spares are yours."
      >
      > Elijah didn't know what one of those was worth. He knew it was more than he had. It wasn't a salary. It was
      > an insurance policy, something to stand on if the floor went out.
      >
      > So they let him carry stuff.

    - Ch 11, when Gus prices them. After Gus's paragraph that starts "About three-thirty apiece, installed." and
      before Elijah's "They're yours?", add a line: "Elijah did the arithmetic on two of them and kept it to
      himself."
    - Ch 12, first line: "He worked at the cannery for three weeks on a promise." becomes "He worked at the cannery
      for three weeks on Trent's promise."
    - Ch 12, the paid guy at lunch: "'You on the books?' Elijah said they were sorting him out Friday." becomes
      "'You on the books?' Elijah said he was getting paid in arms. Two of them, Friday." The guy's answer stays:
      "He's done this to two guys already. You're working for a picture, man." So does "Elijah said Trent was good
      for it." and Trent's "We'll sort you out Friday."
    - Ch 15: "In the second week Trent's office finally wrote back. There was no money for him, a woman said, and
      she was sorry about that. But two spare arms were still sitting on the cannery dock in their crates, never
      unpacked, and the company would sign them over in place of his wages if he could get them off the property by
      Friday." becomes "In the second week Trent's office finally wrote back. The two spare arms were still sitting
      on the cannery dock in their crates, never unpacked, a woman said, and the company would sign them over, the
      way Trent had promised, if he could get them off the property by Friday." The rest of Chapter 15 stays: the
      storage unit, no bids on eBay, the scrap offer, "there were always the arms. He could sell them." That is the
      insurance policy failing to pay out, which is the point.
    - Nothing changes later: the arms go north in Ch 17, and in Ch 34 to 37 they are the emergency fund that comes
      into play.

### Chapter 12: The Seventeen-Dollar Shower

67. Sick in the truck after the launch party. The jump to "if he died" is too fast (CT: he's not depressed, he's
    overwhelmed and sick from doing too much; he doesn't want to bother anybody, he already feels like enough of a
    bother, so he decides to sleep it off in the truck; the "if he died" line is his humor, and it gets worse from
    there). After "The phone went face down on the dash.", the paragraph "He wasn't angry. He was too sick to be
    angry. He'd spent ten months saying yes to people. If he died in this truck tonight, the party would go until
    one. Somebody would notice the Ranger on Monday. They just didn't have a place to put him." becomes:

    > He wasn't angry. He was too sick to be angry, and too tired. He'd spent ten months saying yes to people on four
    > hours of sleep, and somewhere in there his body had stopped asking his permission. He didn't want to be a
    > bother. He had been underfoot at his mother's, and a lot at the Bear Flag, and one more person who wanted
    > something everywhere else. He'd sleep it off. People slept things off in trucks all the time.
    >
    > He pulled the jacket up to his chin. If he died in this truck tonight, he thought, the party would go until
    > one, and somebody would notice the Ranger on Monday. It was almost funny. They just didn't have a place to put
    > him.

    [CT's beats. Claude's wording; "underfoot" calls back his mother's "You're underfoot" in Chapter 11, and "one
    more person who wanted something" calls back the Ruby text a few paragraphs earlier. "It was almost funny." is
    there so the line reads as his humor. "They just didn't have a place to put him." is kept from the book.]
    Chapter 13 still opens "In the morning the fever was down enough to drive.", which is him having slept it off,
    and things get worse from there.

### Chapter 13: The Buckets in the Barn

68. First lines of the chapter. "In the morning the fever was down enough to drive. He did not go in to get sorted
    out." becomes "In the morning the fever was down enough to drive. He decided not to go to the hospital. He was
    tough. He could tough it out." [CT]
    Note: "go in to get sorted out" probably meant going into the cannery office to get paid, echoing Trent's "We'll
    sort you out Friday". With CT's line that echo is gone; the arms deal (edit 66) is still settled in Chapter 15.
69. The morning after the night call (CT: he passes out, wakes Monday in the truck, the phone is dead, he starts the
    truck to charge it and waits; no direction, just reflecting; choked up but can't cry, still in go mode; a young
    couple sharing a cup of frozen yogurt; he wants that; he thinks about his last relationship a few years ago, how
    it went, and remembers why he isn't dating and doesn't plan to soon). Replaces "He turned it back on Tuesday, to
    look for work." Everything between the night call (edit 31) and "At two in the afternoon the phone rang in his
    hand" becomes:

    > When he woke up it was Monday. He had slept in the truck all night, sitting up, with his jacket over him. The
    > first thing he did was reach for the phone. It was dead.
    >
    > He needed a charge. He started the truck, plugged the phone into the lighter, and sat there with the engine
    > running and the needle on a quarter tank.
    >
    > Downtown Stockton went about its Monday. A man hosed off the sidewalk in front of a check-cashing place. A bus
    > went by with nobody on it. He didn't have anywhere to be. That was new. For ten months there had always been
    > somewhere to be, and now there was a side street, and a truck, and a phone that wouldn't turn on.
    >
    > His throat got tight. He waited for it to turn into something, and it didn't. He was still in go mode. Some
    > part of him was still standing on the cannery dock, waiting for Friday.
    >
    > Across the street was a frozen yogurt place. A couple came out of it, young, sharing one cup with two spoons,
    > bumping shoulders, arguing about something that made them both laugh. He watched them all the way to the
    > corner.
    >
    > He wanted that. He hadn't let himself want it in a while.
    >
    > The last time had been a few years ago. It had gone the way his things went. He'd said yes to everything and
    > been easy to be around, and one day there wasn't enough of him left to be with. She had said that, more or
    > less, on her way out. He'd told her she was right, and he had meant it.
    >
    > That was why. He had nothing to offer anybody right now but a truck and a list, and he knew exactly how he would
    > do it again.
    >
    > The phone came on. There was one voicemail, from Sunday, 9:41 p.m. He would listen to it later. He would listen
    > to it a great many times.

    Then "At two in the afternoon the phone rang in his hand, and it was her number. She never called at two in the
    afternoon." as before; the call from Manny is now on Monday. [CT's beats. Claude's wording. The ex is not named
    and gets no details beyond why it ended; nothing else in the book mentions a past relationship. Why it ended is
    Claude's: his saying yes until there is nothing left, the pattern the book already gives him ("Yeah. No, yeah, of
    course" in Ch 7, Wren's "You were saying yes the way people say it when they mean please" in Ch 31). It sets up
    Grace, where Ch 25 has him asking Marta "Does Grace have... someone?"]

71. After Manny's call: "He didn't remember the drive. He remembered the gauge." becomes "He didn't remember the
    drive." [CT] ("The gauge" was the gas gauge: a quarter tank, no money, two hours to Santa Rosa. Nobody could
    tell.)

72. At his mother's kitchen table, finding there is nobody to call. "...He had not heard her voice since the funeral,
    and he did not want to hear it now. He went down the list twice, to be sure." / "He was the call." becomes:

    > ...He had not heard her voice since the funeral, and he did not want to hear it now.
    >
    > He got up and went down the hall and ran cold water over his face. He went through the list every which way,
    > but the only person to call was staring at him in the bathroom mirror.

    [CT's last sentence. Claude's bridge: "He got up and went down the hall and ran cold water over his face.", so
    the mirror is really there; he was sitting at the kitchen table.]

73. The hospital woman with the lanyard. "Is there anybody else in the family who should be part of this?" / "No." /
    "Then it's you," she said, and she was sorry about it. becomes:

    > "Is there somebody else?"
    >
    > "No. It's just me."
    >
    > She nodded, with a knowing smile, and that was it.

    [CT]

74. The messages after the clip. "He read every one. His mother had raised him to answer a letter. He couldn't answer
    these, and he couldn't stop reading them." becomes "He read every one. His mother had always raised him to be
    someone who wrote back. He couldn't bring himself to answer these, but he also couldn't stop himself from
    reading." [CT]
    Knock-on [Claude]: the same phrase first appears in Ch 7, when the first messages come in: "They had taken the
    trouble to write, and his mother had raised him to answer a letter." becomes "...and his mother had raised him to
    be someone who wrote back." so the Ch 13 line still reads as a callback.

75. The illustrator in Petaluma. "One was from an illustrator in Petaluma he had never met. You built the thing that
    took my clients. Now you want my twenty? He read that one more than the rest." The last sentence becomes "He only
    needed to read that one once. It bounced around inside his head, rent-free, for days after." [CT]
    The message itself stays "Now you want my twenty?" (CT quoted it as "now you want my money"; "twenty" ties to the
    next paragraph, where he sends Tulsa her twenty back.)

76. In the hospital hallway. "...Forty feet away his mother was asking a nurse for Barry. He could not make it fit in
    one head, and the head was his." / "He didn't answer any of it." becomes:

    > ...Forty feet away his mother was asking a nurse for Barry.
    >
    > It was too much.
    >
    > He didn't answer any of it. He put his phone away and went for a walk to go buy cigarettes.

    [CT. Claude kept "He didn't answer any of it." because it closes out the offers in the paragraph before. He
    already smokes by then: Ch 12, "He had started smoking again in February, on a fire escape."]

77. The trust paper. "After his father died, and after Melody stood up at the funeral lunch and asked what the place
    was worth, a lawyer in town had put it in a trust. Elijah had signed a page at twenty-six and never thought about
    it again. He found it in the drawer under the bank's envelopes. It said that if she couldn't, he could." becomes:

    > After his father died, and after Melody stood up at the funeral lunch and asked what the place was worth, a
    > lawyer in town had put the farm in a trust. Elijah had signed a page at twenty-six and forgotten about it,
    > until now, going through his mother's important papers. He found it in the drawer under the bank's envelopes.
    > It named him the successor trustee. In plain words, it said that if she couldn't, he could. The farm was his to
    > sign for, and his to sell.

    [CT's beats: he signed at 26 and forgot, finds it rummaging through her papers, and the paper has to say what it
    is. Claude's wording and the legal term. CT suggested "executor of the will and power of attorney, or something
    like that"; an executor only acts after a death, and she is alive. For a farm held in a trust, the person who
    steps in is the successor trustee, and that is what lets him sell it to the man from Sacramento in the next
    scene. Claude's general knowledge, not checked with a lawyer.]
78. After the trust paper, before the man from Sacramento. Elijah sits with what the paper means and thinks about
    calling Ruby or a few other people, and then a car pulls in (CT: "A very nice yellow Oldsmobile. You don't see
    those anymore."). "The man from Sacramento came Monday, in a clean pickup, with a folder." becomes:

    > He sat at her table with it a long time. If she couldn't, he could. The farm, the barn, the well with the
    > pressure switch, his grandmother's hill. All of it was his to sign for now, and he had never signed for anything
    > bigger than a truck.
    >
    > He got the phone out and scrolled to ruby, lower case. A million dollars, at an elevator. He could call and say
    > he had changed his mind. He scrolled past it to Gus, and to David, and back up to ruby, and sat there with his
    > thumb over the screen.
    >
    > A car pulled into the driveway. It was a very nice yellow Oldsmobile. You don't see those anymore.
    >
    > The man from Sacramento got out with a folder.

    Then the next paragraph opens with a new sentence [CT]: "He was polite and kind, but firm. He was very sorry
    about Elijah's mother..." and goes on as before. ("He" for CT's "The man from Sacramento", since the line before
    already names him.)
    Knock-on: the notary's Camry is gone (edit 79 moves the signing to the bank), so the Oldsmobile is the only car.
    [CT: "we need to keep it consistent".] [CT's beats and the Oldsmobile lines. Claude's
    wording otherwise. The man no longer comes "Monday, in a clean pickup"; he arrives in the middle of this. Ruby's
    number here is the golden handcuffs coming back (edits 45, 53, 55).]

79. He doesn't just sign (CT: he'd tell the man to get bent, snap, yell, all the stress finally comes out; "I'll
    fucking figure it out"; he thinks of the robot arms and how they could be leveraged, everything he could have
    done, the money he turned down; then the dam breaks and he sobs over the kitchen counter where they made
    Christmas dinner, over the sink where his mom washed his hand after he took a digger and the gravel chewed his
    palm up, covered it in Crisco, an old wives' tale that kind of worked, and bandaged it; he looks around the house
    where he spent so much of his life wishing to be anywhere else; he calls David, who doesn't pick up; he cries
    harder, goes to bed crying, wakes up crying; when he gets himself together he thinks of everyone he could call
    for advice and comes up empty). After the man names the outfit ("...They liked the valley, he said."), and
    before "A notary came out and they did it on the kitchen table" (edit 78), insert:

    > Elijah stood up. "Get bent."
    >
    > The man didn't move. "Mr. Madrone..."
    >
    > "No. You don't get to come in here with a folder while she's lying in that bed." He was yelling. He could hear
    > himself, and he couldn't stop, and ten months of it came up at once. "That's my grandmother's hill out there.
    > This is her kitchen. I'll fucking figure it out."
    >
    > The man set the folder on the table, squared it to the edge, and put his card on top. "The offer's good through
    > Friday," he said. "I am sorry about your mother." The Oldsmobile backed down the drive.
    >
    > Elijah sat back down. He would figure it out. He went through it. The two arms Trent owed him, still crated on
    > the cannery dock; he had heard Gus say what one of those cost. The million he had turned down at an elevator.
    > The stages, the podcasts, the rate he didn't have. All the things he could have done, and hadn't.
    >
    > Then the dam broke.
    >
    > He sobbed. He stood over the kitchen counter where they had made every Christmas dinner of his life, and he
    > sobbed over the sink where his mother had washed out his hand the summer he took a digger in the driveway and
    > the gravel chewed his palm up. She had covered it in Crisco, an old wives' tale that kind of worked, and
    > bandaged it. He looked around the house where he had spent so much of his life wishing he was anywhere else.
    >
    > He called David. David didn't pick up.
    >
    > He cried harder. He went to bed that night crying, and he woke up the next morning crying.
    >
    > When he finally got himself together, he sat at the table and thought of everyone he could call for advice. He
    > came up empty.
    >
    > After staring at the card the man had left behind for what felt like an hour, Elijah picked up the phone.
    >
    > Before he signed anything, he took it all to the bank, to make sure what he was doing was legit. He may have
    > been naive, but he wasn't an idiot. The banker went through every page and said the paperwork was in order,
    > and asked if he wanted to use the bank's notary. He did. Elijah signed where the yellow tabs were, and the bank
    > faxed everything over to the man from Sacramento. Going through somebody in the middle made it all feel a
    > little safer.
    >
    > A few days later, on Friday, the wire cleared. The money went into an account that said Linda Madrone across
    > the top, with his name under hers, and the place with the rose garden took the first of it that afternoon.
    > Elijah knew his mother was safe.
    >
    > He did not keep any. He thought about it for the length of time it took the notary to find her stamp.

    This replaces the book's "A notary came out in a Camry and they did it on the kitchen table. Elijah signed where
    the yellow tabs were. On Friday, when it closed, the money would go into an account that said Linda Madrone
    across the top, with his name under hers, and the place with the rose garden would take the first of it that
    afternoon. / He did not keep any. He thought about it for the length of time it took the notary to find her
    stamp." [CT: the card and the phone, the bank first, "He may have been naive, but he wasn't an idiot", the bank's
    notary, the bank faxing it over, the intermediary feeling safer, the wire clearing a few days later, "Elijah knew
    his mother was safe". The DocuSign line from CT's earlier message is dropped, since his newer version runs it
    through the bank. Kept from the book: the yellow tabs, the account in her name, the rose garden, and the notary
    finding her stamp, which now happens at the bank. "On Friday" keeps David's later "Heard they close Friday"
    true.] "The buckets went with the place. He did not bring them up, and neither did the man." stays. [CT's beats and lines ("Get bent", "I'll fucking figure it out", "Then the dam broke" in
    substance, the digger, the Crisco, "came up empty", the card and the phone). Claude's wording otherwise.]
    Claude's calls:
    - The arms. In the book they only become his, and go into storage, in Chapter 15 (edit 66). Here they are still
      "the two arms Trent owed him, still crated on the cannery dock". CT said "the robot arms that he put in
      storage"; moving them into storage this early would need Chapter 15 reworked. CT can say so.
    - David. Later in this chapter: "David showed up Thursday morning with a hand truck in the back of his pickup. /
      Elijah hadn't called him. Nobody had." Now Elijah did call. That line becomes "Elijah had called him once and
      he hadn't picked up. Manny had called him." (CT chose Manny; see edit 81.)

80. Pruitt, outside the Bear Flag. He appears only in this chapter. "There were two men smoking out front. He knew one
    of them. Pruitt, who had the tire shop." becomes "There were two men smoking out front. He recognized one of
    them: Pruitt, from the tire shop, who had put every set of tires on the Ranger since Elijah bought it." [CT: "He
    recognized Pruitt from the tire shop. Or something like that." Claude's wording; the Ranger detail is added so
    the reader knows why Elijah knows him.]

81. David shows up Thursday with the hand truck. After "David showed up Thursday morning with a hand truck in the back
    of his pickup.", the book's "Elijah hadn't called him. Nobody had." becomes "Elijah had called him once and he
    hadn't picked up. Manny had called him." Then add: "He didn't mention the call. Neither did Elijah." Then
    "'Heard they close Friday,' David said." as before. [Claude's lines; CT approved both and chose Manny as the one
    who told David. Manny is at the farm that morning, lives next door, and David already knows him ("Manny's always
    right" in Ch 7).]

82. The last line of the chapter jumps from the rose garden to the farmhouse. "He left the key to the house on its
    kitchen table, on top of the mail." becomes a new paragraph:

    > Friday morning, he said goodbye to his childhood home, and to what he had always assumed would be his
    > inheritance. Everything he'd taken for granted. For some reason, all the tears he'd cried there were unavailable
    > to him now. Elijah simply laid the house key down on the kitchen table and allowed the door to lock behind him.

    [CT. Claude: "Friday morning," as the opening (CT dictated "Friday. Morning."), "now" for "in that moment", and
    "previously" dropped after "cried there". The tears are the ones from edit 79.] Chapter 14 follows as before.

### Chapter 15: The Twenty, Folded Small

83. Grace's invitation asks first (CT: he's been through a lot and won't just trust strangers from the internet; she
    is polite, asks permission and consent, asks what he wants; "We have a farm. We'd like to have you on it";
    "obviously we know who you are, but also that's not the point"; people up here think he'd bring a lot to the
    group; an offer to come stay a little while if he'd like; they don't expect him to take their word for it or to
    just come; a video call or two if he wants; "Up to you"). Her reply after "I don't want a boss. I don't want to be
    one either." / "She answered in an hour." keeps its first paragraph ("Good. We already have a welder who thinks
    she's the boss..."). The next line, "Come see. I'm sending gas money. If you hate it I'll buy your gas home too.",
    becomes:

    > We have a farm, and we'd like to have you on it. Obviously we know who you are, but that's not the point. The
    > point is, people up here think you'd bring a lot to the group, and we'd like to offer you the chance to come
    > stay with us for a little while, if you want to.
    >
    > We don't expect you to take our word for it, and we don't expect you to just come. You can get to know us
    > first. If you want, we could do a video call or two. Up to you.
    >
    > If you do come, I'll send gas money. If you hate it I'll buy your gas home too.

    Then "Blessings, / Grace / P.S. Eat something first..." as before.
    Later, the video call: "Early Sunday she put him on a video call with the kitchen." becomes "He asked for the
    video call. Early Sunday she put him on with the kitchen." The rest of that paragraph stays.
    [CT's beats and most of the words. Claude: the order, "If you do come" for the gas money, and "He asked for the
    video call", so it is his choice. It echoes the Architect in Ch 9: "I work on whether it asks first."]

84. His answer to the way she asks. After Grace's reply ("...Blessings, / Grace / P.S. Eat something first. It's two
    days of driving and you look thin.") and before "He read the last three words again.", add:

    > There was something about the way she asked that reminded Elijah of the truth he had seen in the eyes of the
    > woman from the conference. As burned and cautious as he was, something in him felt a tug.

    [CT] It points back to edit 63 ("there was truth in her eyes") and the whisper at the coffee urn in Ch 8 (edit 45).
    "The woman from the conference" replaces CT's first "the woman at Ruby's party", which could be read as the night
    at Ruby's place in Ch 10; CT approved the change.

56. The food bank line. "He got in it. Once, at the Bear Flag, he'd told David that people land where they put
    themselves. He stood in that line forty minutes, and he couldn't find one person in it who had." becomes "He got
    in it. Once, at the Bear Flag, David had told him people land somewhere. There's always a job. He stood in that
    line forty minutes. This was somewhere." [Claude, forced by edit 14. NEEDS CT (item 2).]

### Chapter 16: The Red Bin

85. Marta at the plasma table. "She jerked her chin toward the sparks. 'That could be worth something. Not an app.'"
    becomes "She gestured with her chin toward the sparks. 'That thing right there is worth something, not some
    app.'" [CT] It now points plainly at the work on the table; "In the quiet the plasma table ticked as it cooled."
    follows as before.
86. Marta hands him the broom. "'Swarf goes in the red bin,' she said. 'We'll see.'" becomes "'We'll see,' she said.
    'Swarf goes in the red bin.'" [CT] Her answer comes first, and the chore lands last; the chapter is named for the
    bin.

### Chapter 25: Long Enough to Laminate

59. Devendra: "I have a mortgage and two kids in a good school" becomes "I have a mortgage and three kids in a good
    school", to match edit 9. [Claude]

## Continuity pass, 2026-11-25

CT asked Claude to sit with all the edits and make sure the repo is fully up to date. Claude read every edit against
the whole v5 text (3,600 paragraphs), searching for every later line that points back at something an edit changes.

Found and fixed in this file:

- **Edit 7** had dropped "David gave him the look too". Restored as CT first said it.
- **Edit 14** cut a line that Chapter 15 quotes back at the food bank. See edit 56 and "Needs CT".
- **Edit 24** would have cut the enclosure exchange that Chapters 6 and 33 point back to ("the fence"). A short form
  is kept inside Elijah's question.
- **Edit 9** (three kids) contradicted Chapter 25 (two kids). Edit 59.
- **Edit 53** (the million) made two existing lines out of date, in Chapters 11 and 31. Edit 58. The Chapter 13
  memory line moved to Chapter 12, where he already has his thumb over Ruby's number.
- **Edit 30** (morning calls) put the Chapter 3 satellite in daylight (edit 61), sent Elijah "to bed" at 10:30 in
  the morning in Chapter 5 (edit 62), and left "she'd had a good day" at 9:40 a.m. in Chapter 31. The Chapter 22
  call is reworked around Ray's funeral, and the Chapter 15 line is simplified.
- **Edit 34** (he dreads the bill) contradicted "out of pure Monday inertia". Edit 62.
- **Edit 42** (four thousand replies) left "hundreds" twice in Chapter 7. Edit 60.
- **Edit 51** no longer invents a "last guy with a notebook"; it points at her own line.
- **Edit 10**: "forecaster" in lower case.
- **Edit 5**: read from CT's own sentence as "chasm". See "Needs CT".

Checked and fine as they are: the LOSER COOKS T-shirt (Ch 7), "Hey, forecaster!" (Ch 11), Marta's "can't surprise
you" (Ch 18), Lena in Chapter 9, the Architect's "I was being polite" (Ch 9), the heart from the cooling founder
(Ch 12 and 14), the visitor book (Ch 37), "Everybody says no the first time" (Ch 10), the Appendix timeline.

Not changed by any edit but worth CT's eye: the back cover says "A few weeks later, they fired their social media
team"; the book says one week, and names a transaction coordinator, a marketing person and the kid who made their
listing videos.

## Applied

- **v6, 25 Nov (third logging chat), on CT's "Make a new google doc for v6 ... Go on the plan ... it's go time."**
  `manuscript/tools/edits-v6/make_v6.py` took the v5 Doc (read 25 Nov, revision unchanged all day) with every
  suggestion accepted, applied edits 87 to 138 from `ops.py`, and checked every row of `checks.py`: all pass. The
  v5 Doc was not touched. The .docx (19 pictures, made 800 pixels wide to fit the Drive connector) became the Google
  Doc "StS v6 draft (Nov 25)", now CURRENT in the bridge map. Then CT: "Before we do any more work, you MUST resolve
  contradictions that may have been created." Seven fixes, made in ops.py and directly in the v6 Doc (edit 138 and
  the corrections noted under 88, 131, 136 and 137). Read back: all 138 edits accepted, and the Doc's text matches
  make_v6.py's output word for word. The large print PDF built from that read (659 pages) is in the Drive folder
  "StS Publication Files" as surviving-the-singularity-v6-large-print-6x9.pdf; the copy from before the fixes is
  titled "OLD (before contradictions pass)". Left out on purpose: the placeholder for Grace's April email (edit
  100), which is CT's to write.
- Author's Note, 2026-11-25: "They may tell you they moved on because I was an asshole, and they might be right."
  and "But I'm not wrong about our trajectory." Entered in the Doc as suggestions. Still pending in the read of
  2026-11-25 (revision AHj4eMResiURoAJEhT0nN-6E), with the rest. The publication files were built as if accepted.
- All edits 1 to 86, 2026-11-25: entered in the Doc as suggestions, through the Appendix, and read back after each
  batch. Nothing accepted yet. CT's rulings above went in as written. Checked again the same day by a separate
  session against a fresh read: every edit present. Record: `EDITS-v5-applied.md`.
- Follow-ups CT asked for on 2026-11-25, also suggestions:
  - The power bill is $2,011.46 in Chapters 5, 19 and 21 (CT: "$2011.46 in all places"; the comma matches the
    book's other amounts).
  - CT chose to keep the bill and explain it: "A rate hike cuz he went over a limit of some kind." Chapter 5, "One
    month. One month of training runs..." becomes "He had gone over some limit the utility set, and once he crossed
    it, the rate jumped. One month. One month of training runs..." [Claude's wording of CT's beat]
  - North Bay office: "in San Jose" cut from Devendra's lines in Chapters 25 and 32; the Appendix's "He stays in San
    Jose." becomes "He stays put." [Claude]
  - Chapter 13: "it took the notary to find her stamp" becomes "it had taken the notary to find her stamp", since the
    stamp now comes at the bank, before the wire. [Claude]
- Checked and left alone: Chapter 7, where Ma talks about the video as new. The book already says, right after,
  that she watched it in October and wrote to him twice; it is her memory going, before the stroke.
- Back cover (`publication/novel/build/book.json`): "A few weeks later, they fired their social media team" becomes
  "A week later, ...", to match Chapter 0 ("One week later, almost to the hour").
