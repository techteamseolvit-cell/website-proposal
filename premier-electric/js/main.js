(function(){
  var d=document,root=d.documentElement;
  /* header state */
  var hd=d.querySelector('.site-header');
  function sc(){hd&&hd.classList.toggle('scrolled',window.scrollY>12)}
  sc();window.addEventListener('scroll',sc,{passive:true});

  /* mobile menu */
  var bg=d.querySelector('.burger'),mn=d.querySelector('.menu');
  if(bg&&mn){
    var set=function(o){mn.classList.toggle('open',o);bg.setAttribute('aria-expanded',o);bg.setAttribute('aria-label',o?'Close menu':'Open menu');d.body.style.overflow=o?'hidden':''};
    bg.addEventListener('click',function(){set(!mn.classList.contains('open'))});
    mn.addEventListener('click',function(e){if(e.target.closest('a')&&!e.target.closest('.sub-toggle'))set(false)});
    d.addEventListener('keydown',function(e){if(e.key==='Escape')set(false)});
    window.matchMedia('(min-width:1021px)').addEventListener('change',function(){set(false)});
  }

  /* services dropdown (touch / keyboard) */
  var st=d.querySelector('.sub-toggle');
  if(st){var hs=st.parentNode;st.addEventListener('click',function(e){e.preventDefault();var o=!hs.classList.contains('open');hs.classList.toggle('open',o);st.setAttribute('aria-expanded',o)});
    d.addEventListener('click',function(e){if(!hs.contains(e.target)){hs.classList.remove('open');st.setAttribute('aria-expanded',false)}})}

  /* reveal on scroll */
  var rv=[].slice.call(d.querySelectorAll('.rv'));
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12,rootMargin:'0px 0px -6% 0px'});
    rv.forEach(function(el){io.observe(el)});
  }else rv.forEach(function(el){el.classList.add('in')});

  /* project filters */
  var chips=[].slice.call(d.querySelectorAll('.chip')),tiles=[].slice.call(d.querySelectorAll('.masonry .tile'));
  chips.forEach(function(c){c.addEventListener('click',function(){
    chips.forEach(function(x){x.setAttribute('aria-pressed',x===c)});
    var f=c.dataset.filter;
    tiles.forEach(function(t){var on=f==='all'||t.dataset.cat===f;t.hidden=!on;t.classList.remove('show');if(on){void t.offsetWidth;t.classList.add('show')}});
  })});

  /* lightbox */
  var items=[].slice.call(d.querySelectorAll('[data-lb]')),lb=d.querySelector('.lb');
  if(lb&&items.length){
    var im=lb.querySelector('img'),cp=lb.querySelector('figcaption'),i=0,vis=function(){return items.filter(function(t){return !t.hidden&&t.offsetParent!==null})};
    var show=function(n){var v=vis();i=(n+v.length)%v.length;var t=v[i];im.src=t.dataset.lb;im.alt=t.querySelector('img').alt;cp.textContent=t.dataset.cap||im.alt};
    var open=function(t){lb.classList.add('on');d.body.style.overflow='hidden';var v=vis();show(v.indexOf(t));lb.querySelector('.x').focus()};
    var close=function(){lb.classList.remove('on');d.body.style.overflow=''};
    items.forEach(function(t){t.addEventListener('click',function(){open(t)})});
    lb.querySelector('.x').addEventListener('click',close);
    lb.querySelector('.pv').addEventListener('click',function(){show(i-1)});
    lb.querySelector('.nx').addEventListener('click',function(){show(i+1)});
    lb.addEventListener('click',function(e){if(e.target===lb)close()});
    d.addEventListener('keydown',function(e){if(!lb.classList.contains('on'))return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(i-1);if(e.key==='ArrowRight')show(i+1)});
  }

  /* estimate form (demo: wire to Jobber work-request form on launch) */
  var f=d.querySelector('form.form');
  if(f)f.addEventListener('submit',function(e){e.preventDefault();f.classList.add('sent');f.querySelector('.ok').scrollIntoView({block:'center',behavior:'smooth'})});


  /* gallery: photos light up one by one as you scroll down */
  var L=d.querySelector('[data-lights]');
  if(L){
    var tiles=[].slice.call(L.querySelectorAll('.tile'));
    tiles.forEach(function(el,n){el.style.setProperty('--c',n%4)});
    var lit=function(el){if(!el.classList.contains('lit')){el.classList.add('lit');L.classList.add('on')}};
    if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches){tiles.forEach(lit)}
    else{var lo=new IntersectionObserver(function(en){en.forEach(function(e){if(e.isIntersecting){lit(e.target);lo.unobserve(e.target)}})},{threshold:.4,rootMargin:'0px 0px -12% 0px'});tiles.forEach(function(el){lo.observe(el)})}
  }

  var y=d.querySelector('[data-year]');if(y)y.textContent=new Date().getFullYear();
})();
