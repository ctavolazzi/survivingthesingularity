{
const $=id=>document.getElementById(id);
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const TARGET=Date.parse('2027-11-25T00:00:00Z');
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
const show=id=>{for(const s of ['clock','bet','world'])$(s).hidden=s!==id;scrollTo(0,0)};
$('go').addEventListener('click',()=>show('bet'));
$('survive').addEventListener('click',()=>{show('world');document.documentElement.classList.add('snap')});

/* each screen does one thing once, when it comes into view:
   numbers roll up (quiet), then E.M.'s note breaks through the company's page (the one expressive moment, about 700 ms) */
const BF=window.baffle;
document.querySelectorAll('.em .sc').forEach(e=>e.setAttribute('aria-label',e.textContent));
const play=st=>{
  st.classList.add('in');
  st.querySelectorAll('number-flow[data-to]').forEach((n,i)=>setTimeout(()=>setN(n,+n.dataset.to),RM?0:250+i*160));
  const state=st.querySelector('.state');
  if(state)setTimeout(()=>{state.dataset.state='on';state.textContent='Back on'},RM?0:1600);
  const em=st.querySelector('.em');
  if(em)setTimeout(()=>{em.classList.add('in');const sc=em.querySelector('.sc');
    if(BF&&!RM){try{BF(sc,{characters:'█▓▒░/\\|<>'}).start().reveal(700,80)}catch(x){}}},RM?0:900);
};
document.querySelectorAll('.stop number-flow[data-to]').forEach(n=>{n.format={useGrouping:true};setN(n,0)});
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){io.unobserve(e.target);play(e.target)}}),{threshold:.45});
document.querySelectorAll('.stop').forEach(s=>io.observe(s));
}
