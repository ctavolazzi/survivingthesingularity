{
const $=id=>document.getElementById(id);
const TARGET=Date.parse('2027-11-25T00:00:00Z');
const parts=t=>{let s=Math.floor(Math.max(0,TARGET-t)/1000);const sec=s%60;s=Math.floor(s/60);const min=s%60;s=Math.floor(s/60);const hr=s%24;s=Math.floor(s/24);return{y:Math.floor(s/365),d:s%365,h:hr,m:min,s:sec}};
const set=(id,v)=>{const e=$(id);if(typeof e.update==='function')e.update(v);else e.textContent=id==='y'||id==='d'?v:String(v).padStart(2,'0')};
['h','m','s'].forEach(k=>{$(k).format={minimumIntegerDigits:2}});
let last=-1;
const tick=()=>{const now=Date.now(),sec=Math.floor(now/1000);if(sec!==last){last=sec;const p=parts(now);for(const k of 'ydhms')set(k,p[k])}requestAnimationFrame(tick)};
tick();
$('go').addEventListener('click',()=>{$('clock').hidden=true;$('site').hidden=false;scrollTo(0,0)});
}
