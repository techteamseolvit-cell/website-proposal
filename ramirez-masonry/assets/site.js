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
$$('.filters button').forEach(b=>b.addEventListener('click',()=>{$$('.filters button').forEach(x=>x.classList.remove('on'));b.classList.add('on');const c=b.dataset.f;$$('.gal figure').forEach(f=>f.classList.toggle('hide',c!=='all'&&f.dataset.c!==c))}));
$$('form[data-preview]').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();f.innerHTML='<h3>Thank you!</h3><p>This is a design preview — the form is not connected yet.</p>'}));
})();
