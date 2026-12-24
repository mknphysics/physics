/* 解答解説の部分：スマホで式を分ける・図の幅を合わせる・段階ボタン */
{
if(matchMedia("(max-width:560px)").matches)document.querySelectorAll("#kaisetsu .body").forEach(b=>{b.innerHTML=b.innerHTML.replace(/\$\$([\s\S]*?)\$\$/g,(m,t)=>/\\qquad|\\nobreak/.test(t)&&!/\\begin/.test(t)?"$$\\begin{gathered}"+t.replace(/\\qquad(\\therefore)?|\\nobreak/g,(x,th)=>"\\\\"+(th||""))+"\\end{gathered}$$":m)});
function fitFigs(){document.querySelectorAll("#kaisetsu .fg").forEach(g=>{g.style.zoom="";const w=g.offsetWidth,a=g.parentElement.clientWidth;if(a>0&&w>a)g.style.zoom=(a/w).toFixed(3)})}
document.querySelectorAll("#kaisetsu details").forEach(d=>d.addEventListener("toggle",fitFigs));addEventListener("resize",fitFigs);fitFigs();
}
(()=>{const rm=matchMedia("(prefers-reduced-motion: reduce)").matches;
const grow=el=>{if(rm||!el.animate)return;const h=el.scrollHeight;el.animate([{height:"0px",opacity:0,overflow:"hidden"},{height:h+"px",opacity:1,overflow:"hidden"}],{duration:240,easing:"ease-out"})};
const SEC={h:[".s-h"],a:[".s-ans"],z:[".s-ans",".s-h",".s-a",".s-x"]};
document.querySelectorAll("#kaisetsu details").forEach(d=>{const b=d.querySelector(":scope>.body"),bar=b&&b.querySelector(":scope>.stp");if(!bar)return;
 bar.addEventListener("click",e=>{const t=e.target.closest("button[data-s]");if(!t)return;const s=t.dataset.s,on=!d.classList.contains("m-"+s),was=[...b.children].filter(x=>x.offsetParent);
  d.classList.remove("m-h","m-a","m-z");if(on)d.classList.add("m-"+s);
  bar.querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed",String(on&&x===t)));
  dispatchEvent(new Event("resize"));if(on)SEC[s].forEach(q=>{const el=b.querySelector(":scope>"+q);if(el&&!was.includes(el))grow(el)})});
 d.querySelector(":scope>summary").addEventListener("click",()=>{if(d.open)return;requestAnimationFrame(()=>{grow(b);const pv=d.previousElementSibling,tg=pv&&pv.classList.contains("qlead")?pv:d;tg.scrollIntoView({behavior:rm?"auto":"smooth",block:"start"})})});
});})();
