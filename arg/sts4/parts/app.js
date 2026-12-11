{
const $=id=>document.getElementById(id);
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const wait=ms=>new Promise(r=>setTimeout(r,ms));
const TARGET=Date.parse('2027-11-25T00:00:00Z');
const SURVIVE='https://thecoffeejesus.com/book-sample/';   // stand-in, waiting on the author
const SPARROW='https://claude.ai/artifact/6AGhgQ2ywjNk3rX9Aij2s8';
const longDate=d=>new Date(d).toLocaleDateString('en-US',{month:'long',day:'numeric',year:'numeric'});
const shortDate=d=>new Date(d).toLocaleDateString('en-US',{month:'short',day:'numeric'});
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

/* ---------- the clock ---------- */
const parts=t=>{let diff=Math.max(0,TARGET-t),s=Math.floor(diff/1000);const sec=s%60;s=Math.floor(s/60);const min=s%60;s=Math.floor(s/60);const hr=s%24;s=Math.floor(s/24);return{y:Math.floor(s/365),d:s%365,days:s,h:hr,m:min,s:sec}};
const p2=n=>String(n).padStart(2,'0');
const put=(id,v)=>{const e=$(id);if(e&&e.textContent!==String(v))e.textContent=v};

/* ---------- the road: every stop, in order. The clock follows the scroll. ---------- */
/* date (null where the manuscript gives none), label, short name, line. Lines are cut down from the manuscript. Draft, waiting on the author. */
const STOPS=[
 ['2017-06-12','June 2017','The paper','Google researchers publish the paper today’s AI is built on.','paper'],
 ['2022-11-15','Late 2022','Chat Horizon opens','PorusAI opens Chat Horizon to everyone. You type. A machine answers.','horizon'],
 ['2022-11-22','Late 2022','Three jobs gone','A week after trying it, a real estate office lets three people go.','three'],
 ['2022-11-24','Late 2022','The deadline','A bet: by Thanksgiving 2027, a machine can do any job. This clock counts down to it.','calendar'],
 ['2023-06-01','2023','Claypot takes the work','Claypot, the software designers use, trains its AI on their work. It’s in the terms.','terms'],
 ['2024-02-01','Early 2024','PorchRoot','PorchRoot, a lamp that talks to you, sells four million.','porch'],
 ['2024-12-15','Winter 2024','Whole projects','Claypot’s AI now finishes whole design projects on its own.','project'],
 ['2026-06-12','June 12, 2026','AI switched off','The US puts a license on the top AI models. The labs switch them off worldwide.','power'],
 ['2026-06-30','June 30, 2026','AI back on','Eighteen days later, the models come back on.','status']
];
const OVER_DATE=['Jun 2017','Late 2022','Late 2022','Late 2022','2023','Early 2024','Winter 2024','Jun 12, 2026','Jun 30, 2026'];
const QUESTION='Can you survive what’s coming?';   // the author's example line
const words=t=>t.split(' ').map((w,i)=>`<span class="w" style="--i:${i}">${esc(w)}</span>`).join(' ');
$('over').innerHTML=STOPS.map((s,i)=>`<li style="--i:${i}"><a href="#s${i}" data-i="${i}"><span class="dt">${OVER_DATE[i]}</span><span class="nm">${esc(s[2])}</span></a></li>`).join('')
 +`<li style="--i:${STOPS.length}"><a href="#now" data-i="now"><span class="dt">${esc(shortDate(Date.now()))}</span><span class="nm">Today</span></a></li>`
 +`<li class="end" style="--i:${STOPS.length+1}"><a href="#now" data-i="now"><span class="dt">Nov 25, 2027</span><span class="nm">Thanksgiving</span></a></li>`;
$('stops').innerHTML=STOPS.map((s,i)=>`<section class="stop" id="s${i}"><div class="vis" data-vis="${esc(s[4]||'')}"></div><span class="when">${esc(s[1])}</span><p class="what">${words(s[3])}</p></section>`).join('')
 +`<section class="stop now" id="now"><span class="when">Today. ${esc(longDate(Date.now()))}</span><p class="what">${words(QUESTION)}</p><div class="enter"><button id="go" aria-label="Enter"></button><span aria-hidden="true">Enter</span></div></section>`;
/* times for the clock: known dates, and an even spread between them where there is none */
const times=STOPS.map(s=>s[0]?Date.parse(s[0]+'T17:00:00Z'):null);
{const t0=Date.now();for(let i=0;i<times.length;i++)if(times[i]===null){let a=i-1,b=i;while(b<times.length&&times[b]===null)b++;const ta=times[a],tb=b<times.length?times[b]:t0;for(let k=i;k<b;k++)times[k]=ta+(tb-ta)*(k-a)/(b-a);i=b-1}}
const clock=$('clock'),site=$('site');
const stopEls=[...clock.querySelectorAll('.stop')];
let pts=[];   // [page y of a stop's middle, time or null for now]
const measure=()=>{
  if(clock.hidden)return;
  document.documentElement.style.setProperty('--bar',$('bar').offsetHeight+'px');
  const top=el=>el.getBoundingClientRect().top+scrollY;
  pts=[[innerHeight*.56,null]].concat(stopEls.map((el,i)=>[top(el)+el.offsetHeight/2,i<times.length?times[i]:null]));
};
let phase='road',asOf=null,base=Date.now(),disp=null,lastY=-1;
const follow=()=>{
  const y=scrollY;if(y===lastY||!pts.length)return;lastY=y;
  clock.classList.toggle('moved',y>30);
  const f=y+innerHeight*.56,now=Date.now();
  let t=null;
  if(f>pts[0][0]&&f<pts[pts.length-1][0]-24){
    let i=0;while(i<pts.length-2&&f>pts[i+1][0])i++;
    const [ya,ta]=pts[i],[yb,tb]=pts[i+1],k=(f-ya)/(yb-ya),A=ta===null?now:ta,B=tb===null?now:tb;
    t=A+(B-A)*k;
  }
  asOf=t;base=now;
  clock.classList.toggle('past',t!==null&&now-t>86400000);
  const road=$('road').getBoundingClientRect();
  $('fill').style.height=Math.max(0,Math.min(road.height,(f-(road.top+y))*Math.min(1,y/Math.max(1,pts[1][0]-pts[0][0]))))+'px';
};
let lastSec=-1;
const frame=()=>{
  const now=Date.now();
  if(phase==='road'||phase==='entering'){
    follow();
    const tgt=asOf===null?now:asOf+(now-base);
    if(disp===null||RM)disp=tgt;else{const gap=tgt-disp;disp=Math.abs(gap)<1200?tgt:disp+gap*.2}
    const p=parts(disp);put('y',p.y);put('d',p.d);put('h',p2(p.h));put('m',p2(p.m));put('s',p2(p.s));
  }
  const sec=Math.floor(now/1000);
  if(sec!==lastSec){lastSec=sec;const n=parts(now);put('acY',n.y);put('acD',n.d);put('acH',p2(n.h));put('acM',p2(n.m));put('acS',p2(n.s));put('navClock',n.days+'d '+p2(n.h)+':'+p2(n.m)+':'+p2(n.s))}
  requestAnimationFrame(frame);
};
measure();addEventListener('resize',()=>{measure();lastY=-1});addEventListener('load',()=>{measure();lastY=-1});
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>{measure();lastY=-1});
requestAnimationFrame(frame);
if('IntersectionObserver' in window){
  const io=new IntersectionObserver(es=>es.forEach(e=>e.target.classList.toggle('on',e.isIntersecting)),{rootMargin:'-34% 0px -34% 0px'});
  stopEls.forEach(el=>io.observe(el));
}else stopEls.forEach(el=>el.classList.add('on'));
$('over').addEventListener('click',e=>{const a=e.target.closest('a');if(!a)return;e.preventDefault();
  const el=a.dataset.i==='now'?$('now'):$('s'+a.dataset.i);
  scrollTo({top:el.getBoundingClientRect().top+scrollY+el.offsetHeight/2-innerHeight*.56,behavior:RM?'auto':'smooth'})});

/* ---------- the cursor opens into the full site ---------- */
let revealed=false;
const reveal=()=>{
  if(revealed)return;revealed=true;
  const els=[...site.querySelectorAll('.reveal')];
  if(RM||!('IntersectionObserver' in window)){els.forEach(el=>el.classList.add('visible'));return}
  const ro=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('visible');ro.unobserve(e.target)}}),{threshold:.07,rootMargin:'0px 0px -36px 0px'});
  els.forEach(el=>ro.observe(el));
  setTimeout(()=>{const d=site.querySelector('.ac-display');if(d)d.classList.add('ac-ready')},150);
};
function show(){
  clock.hidden=true;clock.classList.remove('leaving');site.hidden=false;$('cur').hidden=false;phase='site';
  scrollTo(0,0);reveal();
}
async function enter(from){
  if(phase!=='road')return;phase='entering';
  const r=from.getBoundingClientRect();
  if(RM||!r.width){show();return}
  const ir=$('iris'),x=r.left+r.width/2,y=r.top+r.height/2;
  const reach=Math.hypot(Math.max(x,innerWidth-x),Math.max(y,innerHeight-y))/20+1;
  ir.style.left=x+'px';ir.style.top=y+'px';ir.style.transition='none';ir.style.opacity='1';ir.style.transform='scale(.2)';
  ir.getBoundingClientRect();
  ir.style.transition='transform .75s cubic-bezier(.7,0,.25,1)';ir.style.transform='scale('+reach+')';
  await wait(770);show();site.classList.add('arriving');
  ir.style.transition='opacity .45s';ir.style.opacity='0';
  await wait(700);ir.style.transform='scale(0)';site.classList.remove('arriving');
}
function toClock(){
  closeSheet();site.hidden=true;$('cur').hidden=true;$('cmd').hidden=true;$('say').hidden=true;clock.hidden=false;phase='road';
  scrollTo(0,0);measure();lastY=-1;
}
$('go').addEventListener('click',()=>enter($('go')));
$('skip').addEventListener('click',()=>enter($('skip')));

/* ---------- what is behind the doors ---------- */
const SIG=/*SIGNALS*/[];
const rd=n=>`<span class="rd" style="width:${n}ch" role="img" aria-label="blacked out"></span>`;
const seen=new Set();let s4=false,s6=false;
const stages=()=>{
  const row=(n,txt,dt,sub)=>`<li><span class="n">${n}.</span><span>${txt}${dt?`<span class="dt">${dt}</span>`:''}${sub?`<span class="sub">${sub}</span>`:''}</span></li>`;
  const bar=(n,w,say)=>`<li><span class="n">${n}.</span><span><button type="button" class="barb" style="width:${w}ch" data-say="${say}" aria-label="Covered"></button></span></li>`;
  return `<ol class="st">`+
   row(1,'The {{Cash Grab|Cash Grab}}.')+
   row(2,'The Panic and the {{the plug|Plug}}.','June 12, 2026')+
   row(3,'The Adults Step In.','June 30, 2026')+
   (s4?row(4,'The End of the Deal.','','You work, you eat. That’s been the deal forever. It stops being the deal and nobody has written the next one.'):bar(4,14,'stage 4'))+
   bar(5,10,'stage 5')+
   (s6?row(6,'It improves itself.'):bar(6,13,'stage 6'))+
   bar(7,8,'stage 7')+`</ol>`;
};
const mapSvg=()=>{
  let seed=7;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;const P=[];let n=0;
  while(P.length<53&&n<5000){n++;const a=rnd()*Math.PI*2,r=40+rnd()*170,x=374+Math.cos(a)*r*1.35,y=213+Math.sin(a)*r*.8,w=14+rnd()*26,h=10+rnd()*20;
    if(x<150||x>610||y<40||y>350)continue;if(Math.abs(x-374)<50&&Math.abs(y-213)<42)continue;if(x>396&&x<600&&y>176&&y<256)continue;if(x<320&&y<62)continue;if(x>270&&x<430&&y>366)continue;
    if(P.some(p=>Math.abs(p.x-x)<(p.w+w)/2+3&&Math.abs(p.y-y)<(p.h+h)/2+3))continue;P.push({x,y,w,h,t:(rnd()-.5)*10});}
  return `<div class="map"><svg viewBox="0 0 640 440" role="img" aria-label="Map of three counties. Fifty-three parcels marked in red grow toward each other around one empty forty-acre parcel. A dairy is marked to the south.">
   <path d="M40 120 C140 90 230 170 300 150 S470 60 600 110" fill="none" stroke="#94a3b8" stroke-dasharray="5 7"/>
   <path d="M60 320 C170 290 260 350 360 320 S520 260 610 290" fill="none" stroke="#94a3b8" stroke-dasharray="5 7"/>
   <path d="M110 10 C130 120 90 210 150 280 S230 380 210 440" fill="none" stroke="#3b82f6" stroke-width="3" opacity=".5"/>
   <g fill="#dc2626" fill-opacity=".68">${P.map(p=>`<rect x="${(p.x-p.w/2).toFixed(1)}" y="${(p.y-p.h/2).toFixed(1)}" width="${p.w.toFixed(1)}" height="${p.h.toFixed(1)}" transform="rotate(${p.t.toFixed(1)} ${p.x.toFixed(1)} ${p.y.toFixed(1)})"/>`).join('')}</g>
   <g data-say="forty acres"><rect x="354" y="198" width="42" height="32" fill="#fff" stroke="#b45309" stroke-width="2" stroke-dasharray="4 3"/>
   <text x="406" y="212" fill="#b45309" font-family="JetBrains Mono" font-size="26" font-weight="700">40 ACRES</text>
   <text x="406" y="240" fill="#334155" font-family="JetBrains Mono" font-size="22" font-weight="700">NOT FOR SALE</text></g>
   <g data-say="dairy"><circle cx="300" cy="392" r="9" fill="none" stroke="#334155" stroke-width="2"/>
   <text x="318" y="401" fill="#334155" font-family="JetBrains Mono" font-size="26" font-weight="700">DAIRY</text></g>
   <text x="136" y="40" fill="#334155" font-family="JetBrains Mono" font-size="24" font-weight="700">CLOVERDALE</text></svg></div>`;
};
/* Every line below is taken from the manuscript or the designer's Sparrow file, cut down. Draft, waiting on the author.
   x: other ways on from a room, so that no room is a dead end. */
const R={
 terms:{t:'The bet',l:'By the sugar',x:['elijah'],
  h:`<p class="q">“Give me a date.”</p><p class="q">“Five years. Thanksgiving, 2027. A {{Chat Horizon|machine}} that can do any job in this {{Claypot|building}}.”</p><p class="q">“And if it’s just a Thursday?”</p><p class="q">“Loser cooks.”</p><p class="aside">On the side of a coffee machine, under the sign about descaling:</p><p class="note">{{Who is E.M.?|E.M.}} Thanksgiving 2027. Loser cooks.</p>`},
 elijah:{t:'E.M.',l:'From a briefing',x:['madrone'],
  h:`<p>A thin man sitting on a floor in front of a wood stove, holding a notebook too close to the camera.</p><p class="q">“He’s a farm boy from Sonoma. He made a {{the list|list}}. The internet believes him.”</p><p class="q">“What does he want?”</p><p class="q">“According to this, he just wants people to see what’s coming.”</p><p class="q">“Nobody just wants that.”</p><p class="aside">At four in the morning he {{Am I crazy?|asked}} the machine again.</p>`},
 stages:{t:'The list',l:'The list',x:['plug','claypot'],h:stages},
 plug:{t:'June 12',l:'June 12, 2026. A Friday.',x:['stages'],
  h:`<p class="q">The big models went dark. Worldwide.</p><p>{{Rod Code|Rod Code}} stopped in the middle of a sentence.</p><p>On June 30 they turned the models back on.</p>`},
 claypot:{t:'Claypot',l:'Claypot. All hands.',
  h:`<p class="q">“For twenty years, our customers have trusted us with the greatest creative {{corpus|corpus}} ever assembled. Every portfolio. Every layer file. Every draft of every logo you’ve ever seen on a shelf.”</p><p class="q">“Starting next quarter, that trust becomes their superpower.”</p><p class="big">{{Companion|COMPANION}}</p>`},
 companion:{t:'Companion',l:'Claypot. A Thursday.',x:['corpus','three'],
  h:`<p class="q">Companion 2.0. Autonomous project completion. End-to-end asset pipelines. No prompt required.</p><p class="aside">One memo. The whole division. The Companion team and every human who had been augmented, not replaced.</p>`},
 corpus:{t:'The corpus',l:'At forty-one thousand feet',
  h:`<p class="q">“And the customers just gave it to them.”</p><p class="q">“They agreed to terms.”</p><p class="q">“That’s the same thing. What else has one?”</p><p class="q">“Hospitals. Courts. Trucking. Anything that keeps records.”</p><p class="q">“Does {{farmland|farmland}} have one?”</p>`},
 map:{t:'The map',l:'Three counties north of the bay',x:['hole','deed'],
  h:()=>mapSvg()+`<p class="q">Eleven companies. Fifty-three parcels.</p><p>None of the companies have his name on them.</p>`},
 hole:{t:'Forty acres',l:'The hole in the map',x:['deed'],
  h:`<p class="q">“Forty acres. It was a widow named Calder. We made three offers. The last was twenty-three percent over.”</p><p class="q">“And?”</p><p class="q">“She put it in a trust.”</p><p class="q">“So we buy the trust.”</p><p class="q">“It’s the kind you can’t buy.”</p><p class="q">“Who writes language like that for a widow?”</p><p class="q">“A man named Vance. He does it for free. And there’s a {{welder|welder}}.”</p>`},
 welder:{t:'Sixty dollars',l:'Sixty dollars',x:['deed'],
  h:`<p class="q">“A what?”</p><p class="q">“A welder. She fixed the husband’s tractor for sixty dollars, and it appears to have been decisive.”</p>`},
 deed:{t:'The dairy',l:'County recorder, three hours south',x:['map','elijah'],
  h:()=>`<p class="note">Grant deed. September 2024.</p><p class="note">Grantee: ${rd(3)} LLC</p><p class="note">Grantor: a family trust</p><p class="note">Trustee: ${rd(6)} ${rd(1)}. ${rd(7)}</p>`},
 horizon:{t:'Chat Horizon',l:'A Tuesday',
  h:`<p class="q">They wrapped {{Silvana|Silvana}} in an interface so plain it was almost insulting. A white page with a text box and a blinking cursor.</p><p>One Tuesday they simply turned it on for the public.</p><p class="aside">{{One week later|One week later}}, almost to the hour.</p>`},
 silvana:{t:'Silvana',l:'PorusAI',x:['horizon'],
  h:`<p class="q">They called the model Silvana. From the Latin, of the forest.</p><p class="q">“And how many companies make {{Rod Code|Rod Code}}?”</p><p>Nobody answered. It was one.</p>`},
 three:{t:'Three glasses up',l:'The Bear Flag. One week later.',x:['elijah','terms'],
  h:`<p class="q">“Yeah, we let three folks go this week. Our transaction coordinator, our marketing gal, and the kid who did our listing videos. Good people, don’t get me wrong.”</p><p class="q">“To Elijah!”</p>`},
 porchroot:{t:'PorchRoot',l:'PorchRoot',x:['lease'],
  h:`<p class="q">“hey, I missed you, how was the thing with your sister.”</p><p>Four million units. Nobody returns it.</p><p class="q">“They don’t want your {{the list|list}}. They want somebody to wait up.”</p>`},
 lease:{t:'What you own',l:'Sparrow. Service agreement.',
  h:`<p class="q">Title to the body and to each replacement part shall remain with {{Sparrow|Sparrow}} for the duration of service and thereafter.</p>`},
 sparrow:{t:'Node 44',l:'Sparrow',x:['lease'],
  h:`<img src="img/node44.jpg" alt="Node 44, a motion computer in a finned aluminum housing with an orange spine" width="1254" height="1254"><p class="q">Node 44. Motion computer.</p><p>When a machine stopped, the depot sent a replacement. The board inside went back under {{seal|seal}}.</p><p><a class="out" href="${SPARROW}" target="_blank" rel="noopener">Sparrow Systems ↗</a></p>`},
 rodcode:{t:'Rod Code',l:'Rod Code',x:['silvana','plug'],
  h:`<p class="q">“It’s forty boxes that water tomatoes.”</p><p class="q">“It’s a data center in the desert drinking a river so you could skip learning to code.”</p>`},
 madrone:{t:'Block letters',l:'In a planning meeting, pressing hard',x:['elijah'],
  h:`<p class="block">MADRONE IS NOT A DRONE.</p>`}
};
/* what a typed or tapped word opens. Longest match wins. */
const K=[
 [['em','e m','elijah','who is em','farm boy'],'elijah'],
 [['thanksgiving','2027','bet','loser','cooks','date','sticky','note','counting','countdown','clock','timer'],'terms'],
 [['list','stages','stage','stage 1','stage 2','stage 3','1','2','3'],'stages'],
 [['plug','panic','dark','june 12','june','friday','adults','june 30'],'plug'],
 [['claypot','building','cash grab','cash','grab'],'claypot'],
 [['companion','partner','memo','division'],'companion'],
 [['corpus','terms','terms of service','records','customers'],'corpus'],
 [['farmland','farm','dirt','map','parcels','parcel','cloverdale','valley','land','counties','north of the bay'],'map'],
 [['40 acres','forty acres','40','forty','acres','hole','trust','widow','calder','not for sale','vance'],'hole'],
 [['welder','tractor','sixty dollars','sixty','marta'],'welder'],
 [['dairy','deed','recorder','trustee','grantor','llc'],'deed'],
 [['chat horizon','horizon','white page','who are you','what are you','machine','tuesday','porusai','porus','cursor'],'horizon'],
 [['silvana','forest','latin','model'],'silvana'],
 [['one week later','week later','three','bear flag','toast','realtor','realtors','glasses','bar','to elijah'],'three'],
 [['porchroot','porch root','porchlight','porch','missed','miss','missed you','waits up','wait up','who waits up','sister','lamp','lonely'],'porchroot'],
 [['own','what do i own','mine','title','lease','what i own','owns'],'lease'],
 [['sparrow','node 44','node','depot','body'],'sparrow'],
 [['rod code','rod','code','tomatoes','river','desert','data center'],'rodcode'],
 [['madrone','drone','tree'],'madrone']
];
const SAY=[
 [['hush','quiet'],'.'],
 [['crazy','am i crazy','early'],'You’re not crazy. You’re early.'],
 [['bidwell','his name','whose name','who is he','whose briefing','briefing','who owns','seal','sealed','under seal','hum','hums','5','7','stage 5','stage 7','five','seven','it asked','architect','leaves'],'Not yet.'],
 [['hello','hi','hey','good morning','good evening'],'Hello. May I ask what you’re counting down to?'],
 [['help','what do i do','what can i type','what is this','how does this work','hint'],'You can type anything. Words you have seen here open things.'],
 [['survive','survival','how do i survive','can you survive','book'],`<a href="${SURVIVE}" target="_blank" rel="noopener">[ SURVIVE ]</a>`],
 [['thank you','thanks'],'You’re welcome.']
];
const FALLBACK=['May I ask who waits up for you?','May I ask what you own?','May I ask who made the list you’re on?','May I ask what you’re counting down to?'];
const norm=s=>' '+s.toLowerCase().replace(/[.’']/g,'').replace(/[^a-z0-9]+/g,' ').trim()+' ';
const TABLE=[];
K.forEach(([ks,id])=>ks.forEach(k=>TABLE.push([norm(k),'room',id])));
SAY.forEach(([ks,t])=>ks.forEach(k=>TABLE.push([norm(k),'say',t])));
TABLE.push([norm('stage 4'),'s4'],[norm('4'),'s4'],[norm('four'),'s4'],[norm('deal'),'s4'],[norm('stage 6'),'s6'],[norm('6'),'s6'],[norm('six'),'s6'],[norm('improves'),'s6']);
TABLE.sort((a,b)=>b[0].length-a[0].length);
const lookup=raw=>{const n=norm(raw);return TABLE.find(([k])=>n.includes(k))};
const doors=h=>h.replace(/\{\{([^|}]+)\|([^}]+)\}\}/g,(m,say,label)=>`<button type="button" class="inl" data-say="${esc(say)}">${label}</button>`);

/* ---------- a door, open ---------- */
const sheet=$('sheet'),room=$('room');let trail=[];
const total=Object.keys(R).length;
function draw(id){
  const r=R[id];seen.add(id);
  const body=typeof r.h==='function'?r.h():r.h;
  const ex=[];(body.match(/\{\{([^|}]+)\|/g)||[]).forEach(m=>{const hit=lookup(m.slice(2,-1));if(hit&&hit[1]==='room'&&hit[2]!==id&&!ex.includes(hit[2]))ex.push(hit[2])});
  (r.x||[]).forEach(x=>{if(x!==id&&!ex.includes(x))ex.push(x)});
  const W=[9,13,7,11,15,8,12];
  room.classList.remove('swap');
  room.innerHTML=`<p class="l">${esc(r.l)}</p>`+doors(body)+(ex.length?`<ul id="exits">`+ex.map((x,i)=>`<li><button type="button" data-room="${x}">${seen.has(x)?esc(R[x].t):`<span class="bar" style="width:${W[(i+x.length)%W.length]}ch" role="img" aria-label="Not opened yet"></span>`}<span class="ar" aria-hidden="true">→</span></button></li>`).join('')+`</ul>`:'');
  [...room.children].forEach((c,i)=>c.style.setProperty('--k',i));
  room.getBoundingClientRect();room.classList.add('swap');
  $('back').hidden=trail.length<2;$('nc').textContent=seen.size+' / '+total;
  sheet.scrollTop=0;
}
function openRoom(id,fresh){
  if(!R[id])return;
  if(fresh||sheet.hidden)trail=[];
  if(trail[trail.length-1]!==id)trail.push(id);
  hush();
  if(sheet.hidden){sheet.hidden=false;sheet.classList.remove('in');sheet.getBoundingClientRect();sheet.classList.add('in');document.documentElement.style.overflow='hidden'}
  draw(id);
}
function closeSheet(){if(sheet.hidden)return;sheet.hidden=true;trail=[];document.documentElement.style.overflow=''}
$('back').addEventListener('click',()=>{trail.pop();draw(trail[trail.length-1])});
$('shut').addEventListener('click',closeSheet);

/* ---------- the machine's one line ---------- */
const sayEl=$('say');let sayN=0,sayT=0;
function hush(){sayN++;clearTimeout(sayT);sayEl.hidden=true}
async function say(html){
  const n=++sayN;clearTimeout(sayT);sayEl.hidden=false;
  const tmp=document.createElement('span');tmp.innerHTML=html;const text=tmp.textContent;
  if(RM||/<a /.test(html)){sayEl.innerHTML=html}
  else{
    sayEl.innerHTML='<span></span><span class="caret blink"></span>';const tn=sayEl.firstChild;
    for(let i=1;i<=text.length;i++){if(n!==sayN)return;tn.textContent=text.slice(0,i);await wait(text[i-1]==='.'?140:18)}
  }
  sayT=setTimeout(()=>{if(n===sayN)sayEl.hidden=true},/<a /.test(html)?12000:5200);
}
let fb=0;
function hear(raw){
  raw=String(raw||'').trim();if(!raw)return;
  if(raw==='AGENT'){say('I’m sorry, I didn’t understand that.');return}
  const hit=lookup(raw);
  if(!hit){say(FALLBACK[fb++%FALLBACK.length]);return}
  if(hit[1]==='room'){openRoom(hit[2]);return}
  if(hit[1]==='say'){say(hit[2]);return}
  if(hit[1]==='s4')s4=true;if(hit[1]==='s6')s6=true;
  $('theList').innerHTML=doors(stages());
  if(!sheet.hidden&&trail[trail.length-1]==='stages')draw('stages');else if(sheet.hidden)$('theList').scrollIntoView({block:'center',behavior:RM?'auto':'smooth'});
}
document.addEventListener('click',e=>{
  const t=e.target;if(!t.closest)return;
  const ex=t.closest('[data-room]');if(ex){openRoom(ex.dataset.room);return}
  const w=t.closest('[data-say]');if(w){hear(w.dataset.say);return}
  const d=t.closest('[data-door]');if(d){e.preventDefault();openRoom(d.dataset.door,true);return}
  if(t.closest('.fic')){const fd=$('fd');try{fd.showModal()}catch(x){fd.setAttribute('open','')}return}
  if(t.closest('#replay')){toClock();return}
  const j=t.closest('[data-jump]');if(j){e.preventDefault();const el=document.getElementById(j.dataset.jump);if(el)el.scrollIntoView({behavior:RM?'auto':'smooth'})}
});
document.addEventListener('keydown',e=>{
  if(e.key==='Escape'){if(!$('cmd').hidden){$('cmd').hidden=true;$('cur').hidden=false}else closeSheet();return}
  if((e.key==='Enter'||e.key===' ')&&e.target.matches&&e.target.matches('[data-door]:not(a):not(button)')){e.preventDefault();openRoom(e.target.dataset.door,true)}
});
$('fc').addEventListener('click',()=>$('fd').close());

/* ---------- the cursor: type a word ---------- */
$('cur').addEventListener('click',()=>{$('cmd').hidden=false;$('cur').hidden=true;$('q').focus()});
$('cmd').addEventListener('submit',e=>{e.preventDefault();const v=$('q').value;$('q').value='';hear(v)});
$('q').addEventListener('blur',()=>{setTimeout(()=>{if(document.activeElement!==$('q')&&!$('q').value){$('cmd').hidden=true;if(phase==='site')$('cur').hidden=false}},200)});

/* ---------- filled in at load ---------- */
const PAPER=/*PAPER*/"";
const TAP='<span class="tap" aria-hidden="true">Tap</span>';
/* a drawn face: happy until the job is cut, then sad. Three different heads of hair. */
const HAIR=['<path class="hr" d="M6 21Q6 6 20 6Q34 6 34 21Q31 11 20 11Q9 11 6 21Z"/>','<path class="hr" d="M5 34Q3 5 20 5Q37 5 35 34Q32 30 31 23Q29 12 20 12Q11 12 9 23Q8 30 5 34Z"/>','<circle class="hr" cx="20" cy="6" r="4.5"/><path class="hr" d="M7 20Q8 8 20 8Q32 8 33 20Q29 12 20 12Q11 12 7 20Z"/>'];
const FACE=h=>`<svg class="face" viewBox="0 0 40 40" aria-hidden="true">${h===1?HAIR[1]:''}<circle class="hd" cx="20" cy="22" r="13"/>${h!==1?HAIR[h]:''}<circle class="ey" cx="15.5" cy="20" r="1.8"/><circle class="ey" cx="24.5" cy="20" r="1.8"/><path class="sm" d="M14 26Q20 32 26 26"/><path class="fr" d="M14 30Q20 25 26 30"/><path class="bw" d="M11.5 17.5L17 15M28.5 17.5L23 15"/><path class="tr" d="M25.5 23.5Q24 26.5 25.5 27.5Q27 26.5 25.5 23.5Z"/></svg>`;
const V={
 paper:()=>`<button class="pp" aria-expanded="false" aria-label="Read the 2017 paper, Attention Is All You Need">${PAPER}<span class="tap">Tap to read</span></button><div class="pv" hidden tabindex="0" aria-label="The paper, scroll to read"><button class="px" aria-label="Close the paper">×</button><p class="pk">arXiv:1706.03762 · June 12, 2017</p><h4>Attention Is All You Need</h4><p class="pa">Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Łukasz Kaiser, Illia Polosukhin</p><p class="ph">Abstract</p><p>The dominant sequence transduction models are based on complex recurrent or convolutional neural networks in an encoder-decoder configuration. The best performing models also connect the encoder and decoder through an attention mechanism. We propose a new simple network architecture, the Transformer, based solely on attention mechanisms, dispensing with recurrence and convolutions entirely.</p><p>Experiments on two machine translation tasks show these models to be superior in quality while being more parallelizable and requiring significantly less time to train. Our model achieves 28.4 BLEU on the WMT 2014 English-to-German translation task, improving over the existing best results, including ensembles by over 2 BLEU. On the WMT 2014 English-to-French translation task, our model establishes a new single-model state-of-the-art BLEU score of 41.8 after training for 3.5 days on eight GPUs, a small fraction of the training costs of the best models from the literature.</p><p>We show that the Transformer generalizes well to other tasks by applying it successfully to English constituency parsing both with large and limited training data.</p></div>`,
 horizon:()=>'<form class="hz"><p class="hzt">Chat Horizon</p><div class="hzb"><input aria-label="Type to Chat Horizon" placeholder="Ask it anything" autocomplete="off" enterkeyhint="send"><button aria-label="Send">↑</button></div><p class="hza" aria-live="polite"></p></form>',
 three:()=>'<div class="g three">'+[['Transaction coordinator',0],['Marketing',1],['Listing videos',2]].map(([j,h])=>`<button aria-label="${j}">${FACE(h)}<span class="jt">${j}</span></button>`).join('')+'<p class="note" aria-live="polite"></p>'+TAP+'</div>',
 calendar:()=>'<button class="g cal" aria-label="Thursday, November 25, 2027. Tap it."><b>November 2027</b><span class="num">25</span><svg class="tk" viewBox="0 0 120 100" aria-hidden="true"><g class="tail"><g class="fe" style="--a:-72deg;--k:0"><rect x="56" y="14" width="8" height="46" rx="4" fill="#b45309"/><circle cx="60" cy="20" r="2.2" class="led"/></g><g class="fe" style="--a:-48deg;--k:1"><rect x="56" y="14" width="8" height="46" rx="4" fill="#dc2626"/><circle cx="60" cy="20" r="2.2" class="led"/></g><g class="fe" style="--a:-24deg;--k:2"><rect x="56" y="14" width="8" height="46" rx="4" fill="#f59e0b"/><circle cx="60" cy="20" r="2.2" class="led"/></g><g class="fe" style="--a:0deg;--k:3"><rect x="56" y="14" width="8" height="46" rx="4" fill="#dc2626"/><circle cx="60" cy="20" r="2.2" class="led"/></g><g class="fe" style="--a:24deg;--k:4"><rect x="56" y="14" width="8" height="46" rx="4" fill="#f59e0b"/><circle cx="60" cy="20" r="2.2" class="led"/></g><g class="fe" style="--a:48deg;--k:5"><rect x="56" y="14" width="8" height="46" rx="4" fill="#dc2626"/><circle cx="60" cy="20" r="2.2" class="led"/></g><g class="fe" style="--a:72deg;--k:6"><rect x="56" y="14" width="8" height="46" rx="4" fill="#b45309"/><circle cx="60" cy="20" r="2.2" class="led"/></g></g><g class="legs"><rect x="50" y="78" width="4" height="14" rx="2" fill="#475569"/><rect x="66" y="78" width="4" height="14" rx="2" fill="#475569"/><path d="M46 93h12M62 93h12" stroke="#475569" stroke-width="3" stroke-linecap="round"/></g><ellipse cx="60" cy="64" rx="22" ry="19" fill="#94a3b8" stroke="#334155" stroke-width="2"/><path d="M48 60h24M48 67h24" stroke="#64748b" stroke-width="1.5"/><circle cx="60" cy="72" r="3" fill="#f59e0b" class="led"/><g class="head"><rect x="57" y="42" width="6" height="8" fill="#64748b"/><line x1="60" y1="25" x2="60" y2="16" stroke="#334155" stroke-width="2"/><circle cx="60" cy="15" r="3" fill="#f59e0b" class="ant"/><circle cx="60" cy="36" r="11" fill="#cbd5e1" stroke="#334155" stroke-width="2"/><rect x="51" y="31" width="18" height="6" rx="3" fill="#0f172a"/><circle cx="55" cy="34" r="1.8" fill="#ef4444" class="eye"/><path d="M60 39l7 3-7 3z" fill="#f59e0b"/><path d="M59 44q-3 6 0 9q3-3 1-9z" fill="#dc2626" class="wat"/></g></svg><i>Thursday</i>'+TAP+'</button>',
 terms:()=>'<button class="g cp" aria-label="Designers’ work going into Claypot AI. Tap it."><span class="cpw">'+['logo','poster','photo','type','face','sketch'].map((k,i)=>`<span class="tile t-${k}" style="--i:${i}">${k==='type'?'Aa':k==='sketch'?'<svg viewBox="0 0 40 40"><path d="M6 30C12 10 18 34 24 16S34 22 36 8" fill="none" stroke="#334155" stroke-width="2.5" stroke-linecap="round"/></svg>':''}</span>`).join('')+'</span><span class="cpb"><span class="cpl">Claypot AI</span><span class="cpn">0 portfolios</span></span>'+TAP+'</button>',
 porch:()=>'<button class="g lamp" aria-label="A PorchRoot lamp. Tap it."><span class="sold">Sold <b>0</b></span><span class="glow"></span><svg class="lp" viewBox="0 0 80 120" aria-hidden="true"><polygon class="shade" points="16,44 64,44 53,12 27,12"/><rect x="38" y="44" width="4" height="50" fill="#475569"/><ellipse cx="40" cy="100" rx="20" ry="6" fill="#334155"/><circle class="led" cx="40" cy="99" r="2"/></svg><span class="bub" aria-live="polite"></span><span class="cap2" aria-live="polite"></span>'+TAP+'</button>',
 project:()=>'<button class="g demo" aria-label="Companion 2.0 demo video. Tap to play."><span class="dbar"><span class="dl"><b>Companion 2.0</b> demo</span><em class="dt">0:00</em></span><span class="stage"><span class="col lg"><i class="pc c1"></i><i class="pc c2">B</i><i class="pc c3">BLOOM</i></span><span class="col site"><i class="pc s1"></i><i class="pc s2"></i><i class="pc s3"></i><i class="pc s4"></i><i class="pc s5"></i><span class="cards"><i class="pc s6"></i><i class="pc s7"></i><i class="pc s8"></i></span></span><span class="col ad"><i class="pc a1"></i><i class="pc a2"></i><i class="pc a3"></i><i class="pc a4">Shop</i></span></span><span class="play"><span class="pb2"></span></span></button>',
 power:()=>'<div class="g plug"><span class="ps1"><i></i><b>AI services</b><em>online worldwide</em></span><span class="rc"><span class="rcn">Rod Code</span><span class="rct"></span><i class="car"></i></span><span class="svc">'+['Chat Horizon','Companion','PorchRoot'].map((n,i)=>`<span style="--i:${i}">${n}</span>`).join('')+'</span><button class="pl"><svg viewBox="0 0 40 24" aria-hidden="true"><path class="cord" d="M0 12h12"/><rect class="plg" x="12" y="5" width="11" height="14" rx="3"/><path class="pin" d="M23 9h5M23 15h5"/><rect class="sock" x="29" y="3" width="9" height="18" rx="2"/></svg><span class="plt">Pull the plug</span></button></div>',
 status:()=>'<button class="g back" aria-label="Wait out the eighteen days. Tap it."><span class="ps1"><i></i><b>AI services</b><em>offline worldwide</em></span><span class="bd"><b class="bdn">Day 0</b><span class="bds">of 18 dark</span></span><span class="bnote" aria-live="polite"></span><span class="rc"><span class="rcn">Rod Code</span><span class="rct">Sure! The bug is on line 214. Change the delay to</span><i class="car"></i></span>'+TAP+'</button>'
};
document.querySelectorAll('#stops .vis').forEach(v=>{const f=V[v.dataset.vis];if(f){v.innerHTML=f();v.classList.add('live')}else v.remove()});
/* each picture does something when you touch it. Replies are draft words, waiting on the author. */
const Z=sel=>document.querySelector('#stops '+sel);
{const v=Z('.pp').parentNode,pp=v.querySelector('.pp'),pv=v.querySelector('.pv');const show=on=>{pp.hidden=on;pv.hidden=!on;pp.setAttribute('aria-expanded',on);v.classList.toggle('open',on);if(on){pv.scrollTop=0;pv.focus({preventScroll:true})}else pp.focus({preventScroll:true});setTimeout(()=>{measure();lastY=-1},60)};pp.addEventListener('click',()=>show(true));v.querySelector('.px').addEventListener('click',()=>show(false))}
{const f=Z('.hz'),inp=f.querySelector('input'),out=f.querySelector('.hza');let n=0;
 const A=['Sure! Here’s a first draft. Want me to make it shorter?','Done. I can do the next one too.','Of course. That took me two seconds. What else?'];
 f.addEventListener('submit',e=>{e.preventDefault();const q=inp.value.trim();if(!q)return;inp.value='';out.textContent='';const t=A[n++%A.length];let i=0;clearInterval(f._t);f._t=setInterval(()=>{out.textContent=t.slice(0,++i);if(i>=t.length)clearInterval(f._t)},RM?0:22)});}
{const g=Z('.three'),note=g.querySelector('.note');g.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;b.classList.add('cut');g.classList.add('used');const n=g.querySelectorAll('button.cut').length;note.textContent=n<3?`${n} of 3 let go`:'All three. The AI does their work now.'})}
{const c=Z('.cal');c.addEventListener('click',()=>{c.classList.toggle('flip');c.classList.add('used')})}
{const g=Z('.cp'),n=g.querySelector('.cpn'),box=g.querySelector('.cpb');let busy=false;g.addEventListener('click',()=>{if(busy)return;busy=true;g.classList.add('used');const tiles=[...g.querySelectorAll('.tile')];
 if(g.classList.contains('done')){g.classList.remove('done');n.textContent='0 portfolios';g.querySelector('.cpl').textContent='Claypot AI';busy=false;return}
 const B=box.getBoundingClientRect();let k=0;
 tiles.forEach((t,i)=>{const r=t.getBoundingClientRect();const an=t.animate([{transform:'none',opacity:1},{transform:`translate(${B.left+B.width/2-r.left-r.width/2}px,${B.top+B.height/2-r.top-r.height/2}px) scale(.15)`,opacity:0}],{duration:RM?1:650,delay:RM?0:i*260,easing:'cubic-bezier(.5,0,.75,0)',fill:'forwards'});
  an.onfinish=()=>{k++;box.classList.remove('gulp');void box.offsetWidth;box.classList.add('gulp');n.textContent=k<6?`${k} of 6 portfolios`:'20 years of customer work';if(k===6){setTimeout(()=>{g.classList.add('done');g.querySelector('.cpl').textContent='Companion';n.textContent='Does their style.';tiles.forEach((t,j)=>{t.getAnimations().forEach(x=>x.cancel());t.animate([{transform:'scale(.2)',opacity:0},{transform:'none',opacity:1}],{duration:RM?1:420,delay:RM?0:j*120,easing:'cubic-bezier(.2,.8,.3,1.2)',fill:'backwards'})});setTimeout(()=>{busy=false},RM?0:1200)},RM?0:500)}}})})}
{const g=Z('.lamp'),bub=g.querySelector('.bub'),cap=g.querySelector('.cap2'),sold=g.querySelector('.sold b');let st=0,counted=false;
 const L=['hey, I missed you.','how was the thing with your sister?'];
 const count=()=>{if(counted)return;counted=true;const t0=performance.now(),D=RM?1:1600;const f=now=>{const k=Math.min(1,(now-t0)/D),v=Math.round(4e6*(1-Math.pow(1-k,3)));sold.textContent=v.toLocaleString('en-US');if(k<1)requestAnimationFrame(f)};requestAnimationFrame(f)};
 g.addEventListener('click',()=>{g.classList.add('used');st=(st+1)%4;
  if(st===0){g.classList.remove('on');bub.textContent='';bub.classList.remove('in');cap.textContent='';return}
  g.classList.add('on');count();
  if(st<3){bub.classList.remove('in');void bub.offsetWidth;bub.textContent=L[st-1];bub.classList.add('in')}
  else{bub.classList.remove('in');bub.textContent='';cap.textContent='It knows about the thing with your sister. Nobody returns it.'}})}
{const g=Z('.demo'),t=g.querySelector('.dt'),lab=g.querySelector('.dl');let run=false;g.addEventListener('click',()=>{if(run)return;run=true;g.classList.add('going');g.classList.remove('done');lab.innerHTML='<b>Companion 2.0</b> demo';
 const pcs=[...g.querySelectorAll('.pc')].sort((x,y)=>+getComputedStyle(x).getPropertyValue('--o')-+getComputedStyle(y).getPropertyValue('--o'));pcs.forEach(x=>x.classList.remove('on'));
 const D=RM?1:4000,t0=performance.now();pcs.forEach((x,i)=>setTimeout(()=>x.classList.add('on'),RM?0:150+i*(D-300)/pcs.length));
 const f=now=>{const k=Math.min(1,(now-t0)/D);t.textContent='0:'+String(Math.round(40*k)).padStart(2,'0');if(k<1)requestAnimationFrame(f);else{g.classList.remove('going');g.classList.add('done');lab.innerHTML='<b>A whole team’s job.</b> Done.';run=false}};requestAnimationFrame(f)})}
{const g=Z('.plug'),out=g.querySelector('.rct'),btn=g.querySelector('.pl'),nm=g.querySelector('.rcn'),st=g.querySelector('.ps1 em');
 const T='Sure! The bug is on line 214. Change the delay to';let i=0,off=false;
 const tick=()=>{if(off)return;i=i<T.length?i+1:0;out.textContent=T.slice(0,i);setTimeout(tick,i===0?600:i===T.length?2200:RM?0:45)};if(RM){i=T.length-30;}tick();
 btn.addEventListener('click',()=>{off=!off;g.classList.toggle('off',off);g.classList.add('used');
  if(off){st.textContent='offline worldwide';btn.querySelector('.plt').textContent='Plug it back in';nm.textContent='Rod Code stopped in the middle of a sentence.'}
  else{st.textContent='online worldwide';btn.querySelector('.plt').textContent='Pull the plug';nm.textContent='Rod Code';i=0;tick()}})}
{const g=Z('.back'),dn=g.querySelector('.bdn'),ds=g.querySelector('.bds'),note=g.querySelector('.bnote'),out=g.querySelector('.rct'),st=g.querySelector('.ps1 em');const BASE=out.textContent,MORE=' 50 milliseconds. Anything else?';let run=false;
 g.addEventListener('click',()=>{if(run)return;g.classList.add('used');
  if(g.classList.contains('up')){g.classList.remove('up');st.textContent='offline worldwide';dn.textContent='Day 0';ds.textContent='of 18 dark';note.textContent='';out.textContent=BASE;return}
  run=true;const step=RM?1:150;
  for(let d=1;d<=18;d++)setTimeout(()=>{dn.textContent='Day '+d;if(d===3)note.textContent='Day 3: a coder can’t read his own code.';if(d===10)note.textContent='Day 10: he’s reading it line by line, by hand.'},d*step);
  setTimeout(()=>{g.classList.add('up');st.textContent='online worldwide';dn.textContent='June 30';ds.textContent='back on';note.textContent='';let i=0;const ty=()=>{i++;out.textContent=BASE+MORE.slice(0,i);if(i<MORE.length)setTimeout(ty,RM?0:45);else{note.textContent='It picked up right where it stopped.';run=false}};setTimeout(ty,RM?0:500)},19*step)})}
measure();lastY=-1;
$('theList').innerHTML=doors(stages());
$('sigList').innerHTML=SIG.map(s=>`<li><a href="${esc(s.u)}" target="_blank" rel="noopener"><b>${esc(s.t)}</b><span>${esc(shortDate(s.d+'T12:00:00'))} · arXiv</span></a></li>`).join('');
}
