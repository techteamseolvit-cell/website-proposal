(function(){
  var d=document,w=window,reduce=w.matchMedia('(prefers-reduced-motion:reduce)').matches;
  var clamp=function(v,a,b){return Math.max(a,Math.min(b,v))};

  /* header + progress */
  var hd=d.querySelector('.site-header'),pg=d.getElementById('progress');
  function onScroll(){
    var y=w.scrollY,h=d.documentElement.scrollHeight-w.innerHeight;
    hd.classList.toggle('scrolled',y>12);
    pg.style.transform='scaleX('+(h>0?y/h:0)+')';
  }
  onScroll();w.addEventListener('scroll',onScroll,{passive:true});

  /* mobile menu */
  var bg=d.getElementById('burger'),mn=d.getElementById('menu');
  var setMenu=function(o){mn.classList.toggle('open',o);bg.setAttribute('aria-expanded',o);bg.setAttribute('aria-label',o?'Close menu':'Open menu');d.body.style.overflow=o?'hidden':''};
  bg.addEventListener('click',function(){setMenu(!mn.classList.contains('open'))});
  mn.addEventListener('click',function(e){if(e.target.closest('a'))setMenu(false)});
  d.addEventListener('keydown',function(e){if(e.key==='Escape')setMenu(false)});
  w.matchMedia('(min-width:1101px)').addEventListener('change',function(){setMenu(false)});

  /* active nav link */
  var links=[].slice.call(d.querySelectorAll('.menu a'));
  var secs=links.map(function(a){return d.querySelector(a.getAttribute('href'))});
  if('IntersectionObserver' in w){
    var so=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var i=secs.indexOf(e.target);if(i>-1)links.forEach(function(l,k){l.classList.toggle('act',k===i)})}})},{rootMargin:'-45% 0px -50% 0px'});
    secs.forEach(function(s){s&&so.observe(s)});
  }

  /* reveal */
  var rv=[].slice.call(d.querySelectorAll('.rv'));
  if('IntersectionObserver' in w){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12,rootMargin:'0px 0px -6% 0px'});
    rv.forEach(function(el){io.observe(el)});
  }else rv.forEach(function(el){el.classList.add('in')});

  /* statement: words light up with scroll */
  var st=d.getElementById('stmt');
  if(st){
    var hl=(st.dataset.hl||'').split(',');
    st.innerHTML=st.textContent.trim().split(/\s+/).map(function(t){
      var k=t.toLowerCase().replace(/[^a-z]/g,'');
      return '<span class="w'+(hl.indexOf(k)>-1?' hl':'')+'">'+t+'</span>';
    }).join(' ');
    var ws=[].slice.call(st.querySelectorAll('.w'));
    var upd=function(){
      var r=st.getBoundingClientRect(),vh=w.innerHeight;
      var p=clamp((vh*.85-r.top)/(r.height+vh*.35),0,1);
      var n=Math.round(p*ws.length);
      ws.forEach(function(s,i){s.classList.toggle('on',i<n)});
    };
    upd();w.addEventListener('scroll',upd,{passive:true});w.addEventListener('resize',upd);
  }

  /* services selector */
  var items=[].slice.call(d.querySelectorAll('#svcList li')),imgs=[].slice.call(d.querySelectorAll('#svcView .im'));
  var nm=d.getElementById('svcName'),nu=d.getElementById('svcNum'),cur=0,timer;
  var pick=function(i,user){
    cur=i;
    items.forEach(function(li,k){li.classList.toggle('on',k===i);li.querySelector('button').setAttribute('aria-expanded',k===i)});
    imgs.forEach(function(im,k){im.classList.toggle('on',k===i)});
    nm.textContent=items[i].querySelector('.t').textContent;nu.textContent=('0'+(i+1)).slice(-2);
    if(user)clearInterval(timer);
  };
  items.forEach(function(li,i){
    var b=li.querySelector('button');
    b.addEventListener('click',function(){pick(i,true)});
    b.addEventListener('mouseenter',function(){if(w.matchMedia('(hover:hover)').matches)pick(i,true)});
  });
  var sv=d.getElementById('services');
  if('IntersectionObserver' in w&&!reduce){
    new IntersectionObserver(function(es){es.forEach(function(e){
      clearInterval(timer);
      if(e.isIntersecting)timer=setInterval(function(){pick((cur+1)%items.length,false)},4200);
    })},{threshold:.35}).observe(sv);
  }

  /* marquee */
  var mq=d.getElementById('marq');
  if(mq){
    var tx=['Landscaping','Hardscaping','Interior Remodeling','Exterior Remodeling','Tree Services','Seasonal Services','Paver Patios','Retaining Walls'];
    var row=tx.map(function(t){return '<span>'+t+'</span>'}).join('');
    mq.innerHTML=row+row+row+row;
  }

  /* counters */
  var cnt=[].slice.call(d.querySelectorAll('[data-count]'));
  var run=function(el){
    var to=+el.dataset.count,plain=el.dataset.plain,t0=null,dur=1600;
    if(reduce){el.textContent=plain?to:to.toLocaleString('en-US');return}
    var f=function(t){if(!t0)t0=t;var p=clamp((t-t0)/dur,0,1),e=1-Math.pow(1-p,4);var v=Math.round(to*e);el.textContent=plain?v:v.toLocaleString('en-US');if(p<1)requestAnimationFrame(f)};
    requestAnimationFrame(f);
  };
  if('IntersectionObserver' in w){
    var co=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){run(e.target);co.unobserve(e.target)}})},{threshold:.5});
    cnt.forEach(function(c){co.observe(c)});
  }else cnt.forEach(run);

  /* timeline fill */
  var tl=d.getElementById('tl');
  if(tl){
    var sts=[].slice.call(tl.querySelectorAll('.st'));
    var tu=function(){
      var r=tl.getBoundingClientRect(),vh=w.innerHeight;
      var p=clamp((vh*.8-r.top)/(Math.min(r.height,vh*.6)+vh*.1),0,1);
      tl.style.setProperty('--p',p.toFixed(3));
      sts.forEach(function(s,i){s.classList.toggle('on',p>=i/(sts.length-1)-.02)});
    };
    tu();w.addEventListener('scroll',tu,{passive:true});w.addEventListener('resize',tu);
  }

  /* lightbox */
  var tiles=[].slice.call(d.querySelectorAll('[data-lb]')),lb=d.getElementById('lbx'),i=0;
  var im=lb.querySelector('img');
  var show=function(n){i=(n+tiles.length)%tiles.length;im.src=tiles[i].dataset.lb;im.alt=tiles[i].dataset.cap||''};
  var close=function(){lb.classList.remove('on');d.body.style.overflow=''};
  tiles.forEach(function(t,k){t.addEventListener('click',function(){show(k);lb.classList.add('on');d.body.style.overflow='hidden';lb.querySelector('.x').focus()})});
  lb.querySelector('.x').addEventListener('click',close);
  lb.querySelector('.pv').addEventListener('click',function(){show(i-1)});
  lb.querySelector('.nx').addEventListener('click',function(){show(i+1)});
  lb.addEventListener('click',function(e){if(e.target===lb)close()});
  d.addEventListener('keydown',function(e){if(!lb.classList.contains('on'))return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(i-1);if(e.key==='ArrowRight')show(i+1)});

  /* demo form */
  var f=d.getElementById('estimate');
  if(f)f.addEventListener('submit',function(e){e.preventDefault();f.classList.add('sent')});

  /* custom cursor */
  var c=d.getElementById('cursor'),cl=d.getElementById('cursorLabel');
  if(c&&w.matchMedia('(hover:hover) and (pointer:fine)').matches&&!reduce){
    var x=0,y=0,tx=0,ty=0;
    d.addEventListener('mousemove',function(e){tx=e.clientX;ty=e.clientY;c.classList.add('on')});
    d.addEventListener('mouseleave',function(){c.classList.remove('on')});
    var tick=function(){x+=(tx-x)*.22;y+=(ty-y)*.22;c.style.transform='translate('+x+'px,'+y+'px)';requestAnimationFrame(tick)};
    tick();
    d.addEventListener('mouseover',function(e){
      var t=e.target.closest('[data-cur]');
      if(t&&t.dataset.cur==='View'){cl.textContent='View';c.classList.add('big')}
      else{c.classList.remove('big');cl.textContent=''}
    });
  }

  /* hero parallax on the photo reel */
  var reel=d.querySelector('.reel');
  if(reel&&!reduce){
    w.addEventListener('scroll',function(){var y=w.scrollY;if(y<w.innerHeight*1.2)reel.style.translate='0 '+(y*.08)+'px'},{passive:true});
  }
})();
