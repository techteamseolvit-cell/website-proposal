(function(){
  var d=document,reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  // cursor glow in the home hero
  var hero=d.querySelector('.hero.epic,.hero.page');
  if(hero&&!reduce){hero.addEventListener('pointermove',function(e){var r=hero.getBoundingClientRect();hero.style.setProperty('--gx',(e.clientX-r.left)+'px');hero.style.setProperty('--gy',(e.clientY-r.top)+'px')})}
  // count-up numbers (final value is already in the markup)
  var cs=[].slice.call(d.querySelectorAll('[data-count]'));
  if(cs.length&&'IntersectionObserver' in window&&!reduce){
    var run=function(el){var to=+el.dataset.count,pre=el.dataset.pre||'',suf=el.dataset.suf||'',t0=performance.now();
      var step=function(now){var t=Math.min(1,(now-t0)/1800),e=1-Math.pow(1-t,3);el.textContent=pre+Math.round(to*e)+suf;if(t<1)requestAnimationFrame(step)};requestAnimationFrame(step)};
    var io2=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){run(e.target);io2.unobserve(e.target)}})},{threshold:.4});
    cs.forEach(function(el){io2.observe(el)});
  }
  // before / after slider
  var cmp=d.getElementById('bacmp'),inp=d.getElementById('ba');
  if(cmp&&inp){var set=function(){cmp.style.setProperty('--ba',inp.value+'%')};inp.min=25;inp.max=75;inp.addEventListener('input',set);set()}
})();
