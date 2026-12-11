{
const $=id=>document.getElementById(id);
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const TARGET=Date.parse('2027-11-25T00:00:00-08:00'); /* midnight Pacific, Thanksgiving 2027 */
const parts=t=>{let s=Math.floor(Math.max(0,TARGET-t)/1000);const sec=s%60;s=Math.floor(s/60);const min=s%60;s=Math.floor(s/60);const hr=s%24;s=Math.floor(s/24);return{d:s,h:hr,m:min,s:sec}};
const p2=n=>String(n).padStart(2,'0');
const setN=(e,v)=>{if(!e)return;if(typeof e.update==='function')e.update(v);else e.textContent=e.closest('.u')?p2(v):v.toLocaleString('en-US')};
['h','m','s'].forEach(k=>{$(k).format={minimumIntegerDigits:2}});
let last=-1;
const tick=()=>{const now=Date.now(),sec=Math.floor(now/1000);if(sec!==last){last=sec;const p=parts(now);
  if(!$('clock').hidden)for(const k of 'dhms')setN($(k),p[k]);
  $('mini').textContent=p.d+'d '+p2(p.h)+':'+p2(p.m)+':'+p2(p.s)}
  requestAnimationFrame(tick)};
tick();

/* three screens: the clock, the bet, the world */
const F=window.FIELD;
const swap=id=>{for(const s of ['clock','bet','world'])$(s).hidden=s!==id;scrollTo(0,0)};
const show=id=>{if(F&&id==='world')F.off();
  if(document.startViewTransition&&!RM){const v=document.startViewTransition(()=>swap(id));v.ready.catch(()=>{});v.finished.catch(()=>{})}else swap(id)};
/* Enter: the dots ripple out from the button and vanish with the wave, then the next screen */
let going=false;
$('go').addEventListener('click',()=>{if(going)return;going=true;
  const b=$('go').getBoundingClientRect(),ms=F?F.ripple(b.left+b.width/2,b.top+b.height/2):0;
  setTimeout(()=>show('bet'),ms)});
$('survive').addEventListener('click',()=>show('world'));

/* the list. Each stage has a date (data-on, Pacific); a stage is done once its date has passed, so the page
   changes between visits (RESEARCH.md 11). First visit: one question, then Elijah's answer (the expressive moment).
   Return visits: the answer is already there, and a stage done since the last visit is stamped New.
   ?at=2027-03-02 previews the list on another day. */
const A=window.anime;
const NUM=['Zero','One','Two','Three','Four','Five','Six','Seven'];
const atQ=new URLSearchParams(location.search).get('at');
const NOW=atQ&&!isNaN(Date.parse(atQ+'T12:00:00-08:00'))?Date.parse(atQ+'T12:00:00-08:00'):Date.now();
const ask=$('ask'),rows=[...document.querySelectorAll('#stages li')];
const fmt=d=>new Date(d+'T12:00:00-08:00').toLocaleDateString('en-US',{month:'short',day:'numeric',year:'numeric',timeZone:'America/Los_Angeles'});
const isDone=li=>li.dataset.on&&Date.parse(li.dataset.on+'T00:00:00-08:00')<=NOW;
const cur=rows.filter(isDone).length;
const txt=cur>=7?'Seven.':`${NUM[cur]}. ${NUM[cur+1]} is next.`;
const store=(()=>{try{const k='sts-list';const v=JSON.parse(localStorage.getItem(k)||'{}');return{v,save:o=>{try{localStorage.setItem(k,JSON.stringify(Object.assign(v,o)))}catch(x){}}}}catch(x){return{v:{},save(){}}}})();
const seen=new Set(store.v.seen||[]);
const scramble=()=>{if(A&&!RM){try{A.animate(ask,{innerHTML:A.scrambleText({text:txt,chars:'blocks',cursor:true,revealRate:28,settleDuration:420})});return}catch(x){}}ask.textContent=txt};
let answered=false;
const settle=(animate,fresh)=>{
  rows.forEach((li,i)=>{const st=li.querySelector('.st'),b=li.querySelector('button'),n=+li.dataset.n;
    const go=()=>{
      if(isDone(li)){li.classList.add('ok');if(fresh.includes(n))li.classList.add('new');
        st.textContent=(fresh.includes(n)?'New · ':'')+(li.dataset.label||fmt(li.dataset.on));
        if(li.querySelector('.ev'))b.setAttribute('aria-expanded','false');else b.disabled=true}
      else if(n===cur+1){li.classList.add('next');st.textContent='Next';b.disabled=true}
      else b.disabled=true};
    animate?setTimeout(go,RM?0:700+Math.min(i,cur)*240):go()});
  store.save({seen:rows.filter(isDone).map(li=>+li.dataset.n)});
};
const answer=pick=>{
  if(answered)return;answered=true;
  $('stages').classList.add('done');pick.classList.add('pick');ask.classList.add('a');
  store.save({guess:+pick.dataset.n});
  scramble();
  settle(true,[]);
};
if(store.v.guess){ /* a return visit */
  answered=true;$('stages').classList.add('done');ask.classList.add('a');ask.textContent=txt;
  const fresh=rows.filter(isDone).map(li=>+li.dataset.n).filter(n=>!seen.has(n));
  settle(false,fresh);
  if(fresh.length)$('survive').addEventListener('click',()=>{setTimeout(scramble,RM?0:500)},{once:true});
}
rows.forEach(li=>li.querySelector('button').addEventListener('click',()=>{
  if(!answered)return answer(li);
  const ev=li.querySelector('.ev');if(!ev||!li.classList.contains('ok'))return;
  const open=ev.hidden;ev.hidden=!open;li.querySelector('button').setAttribute('aria-expanded',String(open));
}));

/* the back of the page: signposted only by "(over)" in the fine print. A turn of the sheet, 2 x 350 ms. */
const sheet=$('sheet');let turning=false;
const turn=()=>{if(turning)return;turning=true;
  const from=$('front').hidden?$('back'):$('front'),to=from===$('front')?$('back'):$('front');
  const flip=()=>{from.hidden=true;to.hidden=false;sheet.scrollIntoView({block:'start'});to.querySelector('[data-flip]').focus({preventScroll:true})};
  if(RM||!sheet.animate){flip();turning=false;return}
  sheet.animate([{transform:'perspective(1200px) rotateY(0)'},{transform:'perspective(1200px) rotateY(90deg)'}],{duration:350,easing:'cubic-bezier(.4,0,1,1)'}).onfinish=()=>{
    flip();sheet.animate([{transform:'perspective(1200px) rotateY(-90deg)'},{transform:'perspective(1200px) rotateY(0)'}],{duration:350,easing:'cubic-bezier(0,0,.2,1)'}).onfinish=()=>{turning=false}};
};
document.querySelectorAll('[data-flip]').forEach(b=>b.addEventListener('click',turn));

/* footer pages, each with its own address: #/about #/privacy #/terms #/disclaimer #/accessibility. #/ is the list. */
const PAGES=['about','privacy','terms','disclaimer','accessibility'];
const route=()=>{const m=location.hash.match(/^#\/([a-z]+)$/),id=m&&PAGES.includes(m[1])?m[1]:null;
  if(id&&$('world').hidden){if(F)F.off();swap('world')}
  $('sheet').hidden=!!id;
  PAGES.forEach(p=>{$('p-'+p).hidden=p!==id});
  if(id){scrollTo(0,0);$('h-'+id).focus({preventScroll:true})}
};
addEventListener('hashchange',route);route();
}
