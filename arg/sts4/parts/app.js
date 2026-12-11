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
const F=window.FIELD,LV={clock:1,bet:.8,world:.22};
const swap=id=>{for(const s of ['clock','bet','world'])$(s).hidden=s!==id;scrollTo(0,0)};
const show=id=>{if(F){F.level(LV[id]);F.pulse()}
  if(document.startViewTransition&&!RM)document.startViewTransition(()=>swap(id));else swap(id)};
$('go').addEventListener('click',()=>show('bet'));
$('survive').addEventListener('click',()=>show('world'));

/* the list: one question, one answer. The visitor picks a stage; Elijah answers (the one expressive moment),
   stages 1 to 3 get their dates one by one, 4 is marked next. Then the dated stages open to their evidence. */
const BF=window.baffle;
const ask=$('ask'),rows=[...document.querySelectorAll('#stages li')];
let answered=false;
const answer=pick=>{
  if(answered)return;answered=true;
  $('stages').classList.add('done');
  pick.classList.add('pick');
  const txt='Three. Four is next.';
  ask.textContent=txt;ask.classList.add('a');if(F)F.pulse();
  if(BF&&!RM){try{BF(ask,{characters:'█▓▒░/\\|<>'}).start().reveal(700,80)}catch(x){}}
  rows.forEach((li,i)=>{const st=li.querySelector('.st'),b=li.querySelector('button');
    setTimeout(()=>{
      if(li.dataset.when){li.classList.add('ok');st.textContent=li.dataset.when;b.setAttribute('aria-expanded','false')}
      else if(li.dataset.n==='4'){li.classList.add('next');st.textContent='Next'}
      else{b.disabled=true}
    },RM?0:700+Math.min(i,3)*240)});
};
rows.forEach(li=>li.querySelector('button').addEventListener('click',()=>{
  if(!answered)return answer(li);
  const ev=li.querySelector('.ev');if(!ev||!li.classList.contains('ok'))return;
  const open=ev.hidden;ev.hidden=!open;li.querySelector('button').setAttribute('aria-expanded',String(open));
}));
}
