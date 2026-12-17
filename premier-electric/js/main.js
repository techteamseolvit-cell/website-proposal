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
  var items=[].slice.call(d.querySelectorAll('[data-lb]:not([data-dup])')),lb=d.querySelector('.lb');
  if(lb&&items.length){
    var im=lb.querySelector('img'),cp=lb.querySelector('figcaption'),i=0,vis=function(){return items.filter(function(t){return !t.hidden&&t.offsetParent!==null})};
    var show=function(n){var v=vis();i=(n+v.length)%v.length;var t=v[i];im.src=t.dataset.lb;im.alt=t.querySelector('img').alt;cp.textContent=t.dataset.cap||im.alt};
    var open=function(t){lb.classList.add('on');d.body.style.overflow='hidden';var v=vis();show(v.indexOf(t));lb.querySelector('.x').focus()};
    var close=function(){lb.classList.remove('on');d.body.style.overflow=''};
    items.forEach(function(t){t.addEventListener('click',function(){open(t)})});
    [].slice.call(d.querySelectorAll('[data-dup]')).forEach(function(t){t.addEventListener('click',function(){var o=items.filter(function(x){return x.dataset.lb===t.dataset.lb})[0];if(o)open(o)})});
    lb.querySelector('.x').addEventListener('click',close);
    lb.querySelector('.pv').addEventListener('click',function(){show(i-1)});
    lb.querySelector('.nx').addEventListener('click',function(){show(i+1)});
    lb.addEventListener('click',function(e){if(e.target===lb)close()});
    d.addEventListener('keydown',function(e){if(!lb.classList.contains('on'))return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(i-1);if(e.key==='ArrowRight')show(i+1)});
  }

  /* estimate form (demo: wire to Jobber work-request form on launch) */
  var f=d.querySelector('form.form');
  if(f)f.addEventListener('submit',function(e){e.preventDefault();f.classList.add('sent');f.querySelector('.ok').scrollIntoView({block:'center',behavior:'smooth'})});


  /* ---- motion: progress bar, statement words, circuit services, parallax, cursor ---- */
  var clamp=function(v,a,b){return Math.max(a,Math.min(b,v))};
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  var prog=d.getElementById('progress'),stmt=d.getElementById('stmt'),words=stmt?[].slice.call(stmt.querySelectorAll('.w')):[];
  var circ=d.querySelector('.circ'),slides=circ?[].slice.call(circ.querySelectorAll('.circ__slide')):[],nodes=circ?[].slice.call(circ.querySelectorAll('.circ__node')):[],
      cpin=circ&&circ.querySelector('.circ__pin'),cfill=d.getElementById('circFill'),cbar=d.getElementById('circBar'),cn=d.getElementById('circN'),lastA=-1,
      cmq=matchMedia('(prefers-reduced-motion:no-preference)'),topOff=function(){return innerWidth<=1020?72:80};
  var pars=[].slice.call(d.querySelectorAll('.split-media .frame img'));
  if(!reduce)pars.forEach(function(im){im.style.transform='scale(1.14)';im.style.willChange='transform'});
  if(reduce)words.forEach(function(x){x.classList.add('lit')});
  var tick=false;
  var update=function(){tick=false;
    var vh=innerHeight,sy=scrollY||pageYOffset;
    if(prog)prog.style.transform='scaleX('+clamp(sy/(d.documentElement.scrollHeight-vh),0,1)+')';
    if(words.length&&!reduce){var r=stmt.getBoundingClientRect(),p=clamp((vh*.82-r.top)/(r.height+vh*.3),0,1),n=Math.round(p*words.length*1.15);words.forEach(function(x,i){x.classList.toggle('lit',i<n)})}
    if(circ&&circ.classList.contains('scrub')){
      var cr=circ.getBoundingClientRect(),tot=circ.offsetHeight-cpin.offsetHeight,pp=clamp((topOff()-cr.top)/tot,0,1),ss=pp*slides.length,a=Math.min(slides.length-1,Math.floor(ss));
      if(a!==lastA){lastA=a;slides.forEach(function(sl,i){sl.classList.toggle('in',i<=a);sl.classList.toggle('cur',i===a)});nodes.forEach(function(nd,i){nd.classList.toggle('lit',i<=a);nd.classList.toggle('cur',i===a)});cn.textContent='0'+(a+1)}
      cfill.style.setProperty('--f',Math.min(1,ss/(slides.length-1)));cbar.style.transform='scaleX('+pp+')';
    }
    if(!reduce)pars.forEach(function(im){var r=im.parentNode.getBoundingClientRect();if(r.bottom<-100||r.top>vh+100)return;var c=(r.top+r.height/2-vh/2)/vh;im.style.transform='translate3d(0,'+(c*-34)+'px,0) scale(1.14)'});
  };
  var req=function(){if(!tick){tick=true;requestAnimationFrame(update)}};
  var stage=circ&&circ.querySelector('.circ__stage'),swipeA=-1;
  var swipeSync=function(){if(!circ||!circ.classList.contains('swipe'))return;var s=stage.scrollLeft,w=slides[0].offsetWidth+16,a=Math.max(0,Math.min(slides.length-1,Math.round(s/w)));if(stage.scrollLeft+stage.clientWidth>=stage.scrollWidth-4)a=slides.length-1;
    if(a!==swipeA){swipeA=a;nodes.forEach(function(nd,i){nd.classList.toggle('lit',i<=a);nd.classList.toggle('cur',i===a)})}
    cfill.style.setProperty('--f',a/(slides.length-1))};
  if(stage)stage.addEventListener('scroll',function(){requestAnimationFrame(swipeSync)},{passive:true});
  var syncCirc=function(){if(!circ)return;var sw=innerWidth<=1020,on=cmq.matches&&!sw;circ.classList.toggle('swipe',sw);if(sw){swipeA=-1;swipeSync()}circ.classList.toggle('scrub',on);if(!on){lastA=-1;slides.forEach(function(sl){sl.classList.remove('in','cur')});nodes.forEach(function(nd){nd.classList.remove('lit','cur')})}update()};
  addEventListener('scroll',req,{passive:true});addEventListener('resize',function(){syncCirc();req()});syncCirc();update();
  nodes.forEach(function(nd,i){nd.addEventListener('click',function(){if(circ.classList.contains('swipe')){stage.scrollTo({left:i*(slides[0].offsetWidth+16),behavior:'smooth'});return}var tot=circ.offsetHeight-cpin.offsetHeight,abs=circ.getBoundingClientRect().top+(scrollY||pageYOffset);scrollTo({top:abs+((i+.04)/slides.length)*tot-topOff(),behavior:'smooth'})})});
  var dims=[].slice.call(d.querySelectorAll('.dim')),dgrid=d.querySelector('.dim4');
  if(dims.length){
    var lightUp=function(){dims.forEach(function(x){x.classList.add('on')})};
    /* the four photos switch on together as soon as the section scrolls into view, and stay on */
    if('IntersectionObserver' in window){var dio=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){lightUp();dio.disconnect()}})},{threshold:.35});dio.observe(dgrid)}else lightUp();
  }
  var hx=d.querySelector('.hx');
  if(hx&&!reduce&&matchMedia('(hover:hover) and (pointer:fine)').matches){
    hx.addEventListener('mousemove',function(e){var r=hx.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;hx.style.setProperty('--mx',(x-.5).toFixed(3));hx.style.setProperty('--my',(y-.5).toFixed(3));hx.style.setProperty('--gx',e.clientX+'px');hx.style.setProperty('--gy',(e.clientY-r.top)+'px')});
  }
  var cur=d.getElementById('cursor'),cl=d.getElementById('cursorLabel');
  if(cur&&matchMedia('(hover:hover) and (pointer:fine)').matches){
    var cx=0,cy=0,tx=0,ty=0,on=false;
    addEventListener('mousemove',function(e){tx=e.clientX;ty=e.clientY;if(!on){on=true;cx=tx;cy=ty;cur.classList.add('on')}},{passive:true});
    d.addEventListener('mouseleave',function(){cur.classList.remove('on');on=false});
        (function loop(){cx+=(tx-cx)*.22;cy+=(ty-cy)*.22;cur.style.transform='translate3d('+cx+'px,'+cy+'px,0)';requestAnimationFrame(loop)})();
  }

  var y=d.querySelector('[data-year]');if(y)y.textContent=new Date().getFullYear();
})();
(function(){var d=document;
/* ---- service areas: chips and radar pins stay in sync, no navigation ---- */
  (function(){var r=d.getElementById('radar');if(!r)return;var notes=JSON.parse(r.getAttribute('data-notes')||'{}'),nm=d.getElementById('areaName'),nt=d.getElementById('areaNote');
    var items=[].slice.call(d.querySelectorAll('.city[data-city],.radar .dot[data-city]'));
    function pick(n){items.forEach(function(e){var on=e.getAttribute('data-city')===n;e.classList.toggle('on',on);if(e.classList.contains('city'))e.setAttribute('aria-pressed',on)});r.classList.toggle('on-core',n==='Oklahoma City');nm.textContent=n;nt.textContent=notes[n]||''}
    items.forEach(function(e){e.addEventListener('click',function(){pick(e.getAttribute('data-city'))})});
    r.querySelector('.core').addEventListener('click',function(){pick('Oklahoma City')});pick('Oklahoma City');
  })();
})();
