(function(){
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const menu=$('#menu'),burger=$('#burger');
burger.addEventListener('click',()=>{const o=menu.classList.toggle('open');burger.setAttribute('aria-expanded',o)});
$$('.has-dd>a').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();a.parentElement.classList.toggle('open');a.setAttribute('aria-expanded',a.parentElement.classList.contains('open'))}));
document.addEventListener('click',e=>{if(!e.target.closest('.has-dd'))$$('.has-dd.open').forEach(x=>x.classList.remove('open'))});
addEventListener('keydown',e=>{if(e.key==='Escape'){$$('.has-dd.open').forEach(x=>x.classList.remove('open'));$('#lb')?.classList.remove('on')}});
const reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
const bg=$('.hero .bg');
if(bg&&!reduce)addEventListener('scroll',()=>{if(scrollY<1400)bg.style.transform=`translateY(${scrollY*.16}px)`},{passive:true});
const count=n=>{const t=+n.dataset.n,s=n.dataset.s||'',plain=n.dataset.plain;if(reduce||plain){n.textContent=t+s;return}n.textContent='0'+s;let i=0;const st=()=>{i+=Math.max(1,t/40);n.textContent=Math.min(t,Math.round(i))+s;if(i<t)requestAnimationFrame(st)};st()};
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);$$('[data-n]',e.target).forEach(count);if(e.target.dataset.n)count(e.target)}}),{threshold:.12});
$$('.rv').forEach(el=>io.observe(el));
const lb=$('#lb');
if(lb){$$('.gal img').forEach(i=>i.addEventListener('click',()=>{$('img',lb).src=i.src;$('img',lb).alt=i.alt;lb.classList.add('on')}));lb.addEventListener('click',()=>lb.classList.remove('on'))}
(()=>{const g=$('.gal[data-more]'),btn=$('#galMore'),step=g?+g.dataset.more:0;let cat='all',lim=step;
const apply=()=>{let n=0,left=0;$$('.gal figure').forEach(f=>{const m=cat==='all'||f.dataset.c===cat;f.classList.toggle('hide',!m);f.classList.remove('more');if(m&&step){if(++n>lim){f.classList.add('more');left++}}});if(btn){btn.parentElement.hidden=!left;btn.textContent='Show more projects ('+left+' more)'}};
$$('.filters button').forEach(b=>b.addEventListener('click',()=>{$$('.filters button').forEach(x=>x.classList.remove('on'));b.classList.add('on');cat=b.dataset.f;lim=step;apply()}));
if(btn)btn.addEventListener('click',()=>{lim+=step;apply()});if(g)apply()})();
$$('form[data-preview]').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();f.innerHTML='<h3>Thank you!</h3><p>This is a design preview — the form is not connected yet.</p>'}));
const AR='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="%s"/></svg>';
$$('.g-slider,.g-strip').forEach(tr=>{
const kids=[...tr.children];if(kids.length<2)return;
const ui=document.createElement('div');ui.className='car-ui';
const mk=(c,l,h)=>{const b=document.createElement('button');b.type='button';b.className=c;b.setAttribute('aria-label',l);b.innerHTML=h||'';return b};
const prev=mk('car-btn','Previous',AR.replace('%s','M15 5l-7 7 7 7')),next=mk('car-btn','Next',AR.replace('%s','M9 5l7 7-7 7'));
const dots=document.createElement('div');dots.className='car-dots';
const ds=kids.map((k,i)=>{const d=mk('car-dot','Go to item '+(i+1));d.addEventListener('click',()=>tr.scrollTo({left:k.offsetLeft-kids[0].offsetLeft,behavior:reduce?'auto':'smooth'}));dots.append(d);return d});
ui.append(prev,dots,next);tr.after(ui);
const step=()=>(kids[1].offsetLeft-kids[0].offsetLeft)||tr.clientWidth*.8;
prev.addEventListener('click',()=>tr.scrollBy({left:-step(),behavior:reduce?'auto':'smooth'}));
next.addEventListener('click',()=>tr.scrollBy({left:step(),behavior:reduce?'auto':'smooth'}));
const upd=()=>{const x=tr.scrollLeft,max=tr.scrollWidth-tr.clientWidth;let cur=0,best=1e9;kids.forEach((k,i)=>{const d=Math.abs(k.offsetLeft-kids[0].offsetLeft-x);if(d<best){best=d;cur=i}});if(x>=max-2)cur=kids.length-1;ds.forEach((d,i)=>d.setAttribute('aria-current',i===cur));prev.disabled=x<=2;next.disabled=x>=max-2;ui.hidden=max<=2};
tr.addEventListener('scroll',()=>requestAnimationFrame(upd),{passive:true});addEventListener('resize',upd);upd();
});
})();
