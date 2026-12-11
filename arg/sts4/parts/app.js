{
const $=id=>document.getElementById(id);
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const wait=ms=>new Promise(r=>setTimeout(r,ms));
const TARGET=Date.parse('2027-11-25T00:00:00Z');
const SPARROW='https://claude.ai/artifact/6AGhgQ2ywjNk3rX9Aij2s8';
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

/* ---------- the clock ---------- */
const parts=t=>{let diff=Math.max(0,TARGET-t),s=Math.floor(diff/1000);const sec=s%60;s=Math.floor(s/60);const min=s%60;s=Math.floor(s/60);const hr=s%24;s=Math.floor(s/24);return{y:Math.floor(s/365),d:s%365,days:s,h:hr,m:min,s:sec}};
const p2=n=>String(n).padStart(2,'0');
const put=(id,v)=>{const e=$(id);if(e&&e.textContent!==String(v))e.textContent=v};
const clock=$('clock'),site=$('site');
let phase='open',lastSec=-1;
const frame=()=>{
  const now=Date.now(),sec=Math.floor(now/1000);
  if(sec!==lastSec){lastSec=sec;const n=parts(now);
    if(phase!=='site'){put('y',n.y);put('d',n.d);put('h',p2(n.h));put('m',p2(n.m));put('s',p2(n.s))}
    put('acY',n.y);put('acD',n.d);put('acH',p2(n.h));put('acM',p2(n.m));put('acS',p2(n.s));put('navClock',n.days+'d '+p2(n.h)+':'+p2(n.m)+':'+p2(n.s))}
  requestAnimationFrame(frame);
};
requestAnimationFrame(frame);

/* ---------- the button opens into the full site ---------- */
let revealed=false;
const reveal=()=>{
  if(revealed)return;revealed=true;
  const els=[...site.querySelectorAll('.ev')];
  if(!('IntersectionObserver' in window)){els.forEach(el=>el.classList.add('in'));return}
  const ro=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');ro.unobserve(e.target)}}),{threshold:.35});
  els.forEach(el=>ro.observe(el));
};
function show(){clock.hidden=true;site.hidden=false;phase='site';scrollTo(0,0);reveal()}
async function enter(from){
  if(phase!=='open')return;phase='entering';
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
function toClock(){closeSheet();site.hidden=true;clock.hidden=false;phase='open';scrollTo(0,0)}
$('go').addEventListener('click',()=>enter($('go')));

/* ---------- what is behind the doors ---------- */
const rd=n=>`<span class="rd" style="width:${n}ch" role="img" aria-label="blacked out"></span>`;
const seen=new Set();let s4=false,s6=false;
const stages=()=>{
  const row=(n,txt,dt,sub)=>`<li><span class="n">${n}.</span><span>${txt}${dt?`<span class="dt">${dt}</span>`:''}${sub?`<span class="sub">${sub}</span>`:''}</span></li>`;
  const bar=(n,w,say)=>`<li><span class="n">${n}.</span><span>${say?`<button type="button" class="barb" style="width:${w}ch" data-say="${say}" aria-label="Covered"></button>`:`<span class="barb" style="width:${w}ch" role="img" aria-label="Covered"></span>`}</span></li>`;
  return `<ol class="st">`+
   row(1,'The {{Cash Grab|Cash Grab}}.')+
   row(2,'The Panic and the {{the plug|Plug}}.','June 12, 2026')+
   row(3,'The Adults Step In.','June 30, 2026')+
   (s4?row(4,'The End of the Deal.','','You work, you eat. That’s been the deal forever. It stops being the deal and nobody has written the next one.'):bar(4,14,'stage 4'))+
   bar(5,10,'')+
   (s6?row(6,'It improves itself.'):bar(6,13,'stage 6'))+
   bar(7,8,'')+`</ol>`;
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
const norm=s=>' '+s.toLowerCase().replace(/[.’']/g,'').replace(/[^a-z0-9]+/g,' ').trim()+' ';
const TABLE=[];
K.forEach(([ks,id])=>ks.forEach(k=>TABLE.push([norm(k),'room',id])));
TABLE.push([norm('stage 4'),'s4'],[norm('4'),'s4'],[norm('four'),'s4'],[norm('deal'),'s4'],[norm('stage 6'),'s6'],[norm('6'),'s6'],[norm('six'),'s6'],[norm('improves'),'s6']);
TABLE.sort((a,b)=>b[0].length-a[0].length);
const lookup=raw=>{const n=norm(raw);return TABLE.find(([k])=>n.includes(k))};
/* a word that opens something is a button; any other marked word is plain text */
const doors=h=>h.replace(/\{\{([^|}]+)\|([^}]+)\}\}/g,(m,say,label)=>lookup(say)?`<button type="button" class="inl" data-say="${esc(say)}">${label}</button>`:label);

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
  if(sheet.hidden){sheet.hidden=false;sheet.classList.remove('in');sheet.getBoundingClientRect();sheet.classList.add('in');document.documentElement.style.overflow='hidden'}
  draw(id);
}
function closeSheet(){if(sheet.hidden)return;sheet.hidden=true;trail=[];document.documentElement.style.overflow=''}
$('back').addEventListener('click',()=>{trail.pop();draw(trail[trail.length-1])});
$('shut').addEventListener('click',closeSheet);

function hear(raw){
  const hit=lookup(String(raw||'').trim());if(!hit)return;
  if(hit[1]==='room'){openRoom(hit[2]);return}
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
  if(e.key==='Escape'){closeSheet();return}
  if((e.key==='Enter'||e.key===' ')&&e.target.matches&&e.target.matches('[data-room]:not(a):not(button)')){e.preventDefault();openRoom(e.target.dataset.room,true)}
});
$('fc').addEventListener('click',()=>$('fd').close());
$('theList').innerHTML=doors(stages());
}
