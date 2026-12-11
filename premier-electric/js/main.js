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


  /* light switch */
  var L=d.querySelector('[data-lights]');
  if(L){
    var sw=L.querySelector('.sw');
    L.querySelectorAll('.tile').forEach(function(el,n){el.style.setProperty('--i',n)});
    sw.addEventListener('click',function(){var on=!L.classList.contains('on');L.classList.toggle('on',on);sw.setAttribute('aria-checked',on)});
  }

  /* cinematic hero: pinned, scroll-scrubbed photo sequence */
  var hero=d.querySelector('.hero--cine');
  if(hero){
    var imgs=[].slice.call(hero.querySelectorAll('img.hs')),pin=hero.querySelector('.hero__pin'),content=hero.querySelector('.hero__content'),
        hn=d.getElementById('hudN'),ht=d.getElementById('hudT'),hb=d.getElementById('hudBar'),
        names=['Curb appeal','New construction','Shop lighting','Interior fixtures'],
        mq=matchMedia('(min-width:1021px) and (prefers-reduced-motion:no-preference)'),tick=false;
    var sm=function(x){return x*x*(3-2*x)},cl=function(v,a,b){return Math.max(a,Math.min(b,v))};
    var upd=function(){tick=false;
      if(!hero.classList.contains('scrub'))return;
      var r=hero.getBoundingClientRect(),p=cl(-r.top/(hero.offsetHeight-pin.offsetHeight-80+80),0,1),seg=p*imgs.length;
      imgs.forEach(function(im,i){
        var o=i===0?1:sm(cl((seg-i+.5)/.5,0,1));
        im.style.opacity=o;im.style.transform='scale('+(1.02+.12*cl((seg-i+.5)/1.7,0,1))+')';
      });
      var st=Math.min(imgs.length-1,Math.floor(seg+.5));
      hn.textContent='0'+(st+1);if(ht.textContent!==names[st])ht.textContent=names[st];
      hb.style.width=(p*100)+'%';
      var f=cl(p/.14,0,1);content.style.opacity=1-f;content.style.transform='translateY('+(-f*50)+'px)';content.style.pointerEvents=f>.8?'none':'';
    };
    var req=function(){if(!tick){tick=true;requestAnimationFrame(upd)}};
    var sync=function(){
      var on=mq.matches;hero.classList.toggle('scrub',on);
      if(!on){imgs.forEach(function(im){im.style.opacity='';im.style.transform=''});content.style.opacity='';content.style.transform='';content.style.pointerEvents=''}
      else upd();
    };
    addEventListener('scroll',req,{passive:true});addEventListener('resize',sync);sync();
  }

  /* services index: hover/focus swaps the preview (desktop) */
  var sx=d.querySelector('.svx');
  if(sx){
    var rows=[].slice.call(sx.querySelectorAll('.svx-row')),sim=[].slice.call(sx.querySelectorAll('.svx-img')),sn=d.getElementById('svxN'),stt=d.getElementById('svxT'),dm=matchMedia('(min-width:1021px)');
    var act=function(i){rows.forEach(function(r,k){r.classList.toggle('on',k===i)});sim.forEach(function(m,k){m.classList.toggle('on',k===i)});sn.textContent='0'+(i+1);stt.textContent=rows[i].querySelector('h3').textContent};
    rows.forEach(function(r,i){var a=r.querySelector('a');a.addEventListener('mouseenter',function(){if(dm.matches)act(i)});a.addEventListener('focus',function(){if(dm.matches)act(i)})});
  }

  var y=d.querySelector('[data-year]');if(y)y.textContent=new Date().getFullYear();
})();
