(function(){
  var d=document,w=window,reduce=w.matchMedia('(prefers-reduced-motion:reduce)').matches;
  var clamp=function(v,a,b){return Math.max(a,Math.min(b,v))};
  var $=function(s,r){return (r||d).querySelector(s)},$$=function(s,r){return [].slice.call((r||d).querySelectorAll(s))};

  /* header + progress bar */
  var hd=$('#hd'),bar=$('#bar'),mb=$('.mbar');
  var onS=function(){
    var y=w.scrollY,h=d.documentElement.scrollHeight-w.innerHeight;
    hd.classList.toggle('solid',y>20);
    bar.style.transform='scaleX('+(h>0?y/h:0)+')';
    vineUpdate();
  };

  /* mobile menu */
  var bg=$('#burger'),mn=$('#menu');
  var setMenu=function(o){mn.classList.toggle('open',o);bg.setAttribute('aria-expanded',o);bg.setAttribute('aria-label',o?'Close menu':'Open menu');d.body.style.overflow=o?'hidden':''};
  bg.addEventListener('click',function(){setMenu(!mn.classList.contains('open'))});
  mn.addEventListener('click',function(e){if(e.target.closest('a'))setMenu(false)});
  d.addEventListener('keydown',function(e){if(e.key==='Escape')setMenu(false)});
  var links=$$('#menu a'),secs=links.map(function(a){return $(a.getAttribute('href'))});
  if('IntersectionObserver' in w){
    var so=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var i=secs.indexOf(e.target);if(i>-1)links.forEach(function(l,k){l.classList.toggle('act',k===i)})}})},{rootMargin:'-45% 0px -50% 0px'});
    secs.forEach(function(s){s&&so.observe(s)});
  }

  /* reveal */
  var rv=$$('.rv');
  if('IntersectionObserver' in w){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12,rootMargin:'0px 0px -6% 0px'});
    rv.forEach(function(el){io.observe(el)});
  }else rv.forEach(function(el){el.classList.add('in')});

  /* ticker */
  var tk=$('#tick');
  var tx=['Landscaping','Hardscaping','Interior Remodeling','Exterior Remodeling','Tree Services','Seasonal Services','Paver Patios','Retaining Walls'];
  var row=tx.map(function(t){return '<span>'+t+'</span>'}).join('');tk.innerHTML=row+row+row+row;

  /* services accordion */
  var pns=$$('#acc .pn'),cur=0,timer,hov=false;
  var pick=function(i){cur=i;pns.forEach(function(p,k){p.classList.toggle('on',k===i)})};
  pns.forEach(function(p,i){
    p.addEventListener('click',function(){pick(i);clearInterval(timer)});
    p.addEventListener('mouseenter',function(){if(w.matchMedia('(hover:hover) and (min-width:1101px)').matches){hov=true;pick(i)}});
    p.addEventListener('focus',function(){pick(i)});
  });
  $('#acc').addEventListener('mouseleave',function(){hov=false});
  if('IntersectionObserver' in w&&!reduce){
    new IntersectionObserver(function(es){es.forEach(function(e){clearInterval(timer);if(e.isIntersecting)timer=setInterval(function(){if(!hov)pick((cur+1)%pns.length)},4500)})},{threshold:.4}).observe($('#acc'));
  }

  /* counters */
  var run=function(el){
    var to=+el.dataset.count,t0=null;
    if(reduce){el.textContent=to.toLocaleString('en-US');return}
    var f=function(t){if(!t0)t0=t;var p=clamp((t-t0)/1600,0,1),v=Math.round(to*(1-Math.pow(1-p,4)));el.textContent=v.toLocaleString('en-US');if(p<1)requestAnimationFrame(f)};
    requestAnimationFrame(f);
  };
  var bn=$('#bign');if(bn)bn.dataset.count=1000;
  var cnt=$$('[data-count]');
  if('IntersectionObserver' in w){
    var co=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){run(e.target);co.unobserve(e.target)}})},{threshold:.5});
    cnt.forEach(function(c){co.observe(c)});
  }else cnt.forEach(run);

  /* growing vine */
  var vine=$('#vine'),stps=$$('.stp',vine),fill=$('.line i',vine);
  function vineUpdate(){
    var r=vine.getBoundingClientRect(),vh=w.innerHeight;
    var p=clamp((vh*.6-r.top)/r.height,0,1);
    vine.style.setProperty('--p',p.toFixed(3));
    stps.forEach(function(s){var sr=s.getBoundingClientRect();s.classList.toggle('on',sr.top+sr.height/2<vh*.62)});
  }

  /* hero collage: mouse parallax + magnetic buttons */
  var col=$('#collage');
  if(!reduce&&w.matchMedia('(hover:hover) and (pointer:fine)').matches){
    var parts=$$('[data-px]',col||d);
    d.addEventListener('mousemove',function(e){
      var x=(e.clientX/w.innerWidth-.5),y=(e.clientY/w.innerHeight-.5);
      parts.forEach(function(p){var k=+p.dataset.px;p.style.translate=(x*k).toFixed(1)+'px '+(y*k).toFixed(1)+'px'});
    });
    $$('[data-mag]').forEach(function(b){
      b.addEventListener('mousemove',function(e){var r=b.getBoundingClientRect();b.style.transform='translate('+((e.clientX-r.left-r.width/2)*.18).toFixed(1)+'px,'+((e.clientY-r.top-r.height/2)*.25).toFixed(1)+'px)'});
      b.addEventListener('mouseleave',function(){b.style.transform=''});
    });
  }

  /* lightbox */
  var tiles=$$('[data-lb]'),lb=$('#lbx'),li=$('img',lb),i=0;
  var showL=function(n){i=(n+tiles.length)%tiles.length;li.src=tiles[i].dataset.lb;li.alt=tiles[i].dataset.cap||''};
  var closeL=function(){lb.classList.remove('on');d.body.style.overflow=''};
  tiles.forEach(function(t,k){t.addEventListener('click',function(){showL(k);lb.classList.add('on');d.body.style.overflow='hidden';$('.x',lb).focus()})});
  $('.x',lb).addEventListener('click',closeL);$('.pv',lb).addEventListener('click',function(){showL(i-1)});$('.nx',lb).addEventListener('click',function(){showL(i+1)});
  lb.addEventListener('click',function(e){if(e.target===lb)closeL()});
  d.addEventListener('keydown',function(e){if(!lb.classList.contains('on'))return;if(e.key==='Escape')closeL();if(e.key==='ArrowLeft')showL(i-1);if(e.key==='ArrowRight')showL(i+1)});

  /* demo form */
  var f=$('#estimate');f.addEventListener('submit',function(e){e.preventDefault();f.classList.add('sent')});

  var raf=false;w.addEventListener('scroll',function(){if(!raf){raf=true;requestAnimationFrame(function(){raf=false;onS()})}},{passive:true});
  w.addEventListener('resize',onS);onS();
})();

;(function(){
  var d=document,sl=[].slice.call(d.querySelectorAll('.hs')),bars=[].slice.call(d.querySelectorAll('#hbars i')),t=d.getElementById('hct')||{style:{},dataset:{}};
  if(sl.length<2)return;var k=0;
  function mark(n){bars.forEach(function(b,i){b.className=i<n?'done':(i===n?'on':'')})}
  mark(0);
  setInterval(function(){
    var cur=sl[k];k=(k+1)%sl.length;var nx=sl[k];
    sl.forEach(function(s){if(s!==cur)s.classList.remove('prev')});
    cur.classList.remove('on');cur.classList.add('prev');
    nx.classList.remove('prev');
    var im=nx.querySelector('img');im.style.animation='none';void im.offsetWidth;im.style.animation='';
    void nx.offsetWidth;nx.classList.add('on');
    mark(k);t.style.opacity=0;setTimeout(function(){t.textContent=nx.dataset.t;t.style.opacity=1},500);
    setTimeout(function(){cur.classList.remove('prev')},1900);
  },6500);
})();

;(function(){var b=document.getElementById('more'),m=document.querySelector('.mas');if(!b)return;b.addEventListener('click',function(){var o=m.classList.toggle('open');b.textContent=o?'Show fewer':'See more projects'})})();

;(function(){var cols=document.querySelector('.hcols');if(!cols||!window.matchMedia('(hover:hover) and (pointer:fine)').matches)return;
document.addEventListener('mousemove',function(e){var x=(e.clientX/innerWidth-.5)*-40;cols.style.translate=x.toFixed(1)+'px 0'})})();

;(function(){
  var R=[
   {n:'Google reviewer',d:'4 months ago',r:5,t:"Raphael was absolutely wonderful to work with! He was incredibly accommodating and patient with all of our concerns, needs, and wants throughout the project. We actually used AI to help brainstorm our ideas and simply shared those AI-generated images with him, he took those concepts and completely brought them to life. His team was highly professional from start to finish. We loved that the quoting process was fully electronic, which made everything transparent and fast. The entire experience was completely seamless. Highly recommend!"},
   {n:'Allison Filomeno',d:'a year ago',r:5,t:"We are so happy with this job! We had no landscaping in the front of our home but they created large stone planter beds, stucco'd our foundation, added white stones to our entry/side, extended our steps to be wider, landscaped with plants, and added white/black railing. We had a vision of what we wanted and they were able to capture it and worked with us to make us happy. The pricing is very fair and the workers go above and beyond to make your home pristine cleaning every night when they go home. When it comes to details our gutter needed to be moved slightly and they bought the extension to do that for us. They care about making your home look it's best and advise you along the way. Our home has never looked better!"},
   {n:'Kyra Cherry',d:'11 months ago',r:5,t:"I would 1 million percent recommend hiring them for any housing project you have. If you can dream it, they can make it happen. I've hired them 3 maybe 4 times for really big projects. Not only have the beat every competitors price but the work is top notch, incredibly professional workers and amazing results. Can't wait to hire them again!"},
   {n:'mark wheeler',d:'10 months ago',r:5,t:"Did a quick and good job of plowing my driveway with a recent winter storm. Not the cheapest but in my experience you get what you pay for. In addition to the truck with plow they also use a bobcat with a bucket and hand shoveling. Really appreciate the fast, efficient work."},
   {n:'Ilya Khilkevich',d:'1 month ago',r:5,t:"These guys were very accurate and precise. Price was second lowest from 7 contractors. I'm very satisfied that I hired Rojas. Thank you"}
  ];
  var tr=document.getElementById('twt');if(!tr)return;
  var G=document.querySelector('.tw-sum .gl svg').outerHTML;
  tr.innerHTML=R.filter(function(x){return x.r>=4}).map(function(x){
    var st='';for(var i=0;i<x.r;i++)st+='\u2605';var nm=x.n.charAt(0).toUpperCase()+x.n.slice(1);
    return '<article class="rc"><div class="hd2"><span class="av">'+nm.charAt(0)+'</span><div><span class="nm">'+nm+'</span><span class="dt">'+x.d+'</span></div><span class="g">'+G+'</span></div><div class="s">'+st+'<i>&#10003;</i></div><p>'+x.t+'</p>'+(x.t.length>230?'<button class="more" type="button">Read more</button>':'')+'</article>';
  }).join('');
  tr.addEventListener('click',function(e){var b=e.target.closest('.more');if(!b)return;var c=b.closest('.rc'),o=c.classList.toggle('open');b.textContent=o?'Read less':'Read more'});
  var step=function(){var c=tr.querySelector('.rc');if(!c)return 300;var x=c.nextElementSibling;return x?x.offsetLeft-c.offsetLeft:c.offsetWidth};
  var go=function(dir){var max=tr.scrollWidth-tr.clientWidth;if(dir>0&&tr.scrollLeft>=max-4)tr.scrollTo({left:0});else if(dir<0&&tr.scrollLeft<=4)tr.scrollTo({left:max});else tr.scrollBy({left:dir*step()})};
  document.querySelector('.tw-a.nx').addEventListener('click',function(){go(1)});
  document.querySelector('.tw-a.pv').addEventListener('click',function(){go(-1)});
  var t=null,run=function(){stop();t=setInterval(function(){go(1)},5000)},stop=function(){if(t)clearInterval(t)};
  tr.addEventListener('mouseenter',stop);tr.addEventListener('mouseleave',run);tr.addEventListener('touchstart',stop,{passive:true});
  if(!matchMedia('(prefers-reduced-motion:reduce)').matches)run();
})();

;(function(){
  var tr=document.getElementById('twt');if(!tr)return;
  var cards=[].slice.call(tr.querySelectorAll('.rc'));if(!cards.length)return;
  var box=document.createElement('div');box.className='tw-dots';
  cards.forEach(function(c,i){var b=document.createElement('button');b.type='button';b.setAttribute('aria-label','Review '+(i+1));b.addEventListener('click',function(){tr.scrollTo({left:c.offsetLeft-tr.offsetLeft})});box.appendChild(b)});
  tr.parentNode.parentNode.appendChild(box);
  var dots=[].slice.call(box.children);
  var upd=function(){var best=0,bd=1e9;cards.forEach(function(c,i){var d=Math.abs(c.offsetLeft-tr.offsetLeft-tr.scrollLeft);if(d<bd){bd=d;best=i}});dots.forEach(function(d,i){d.classList.toggle('on',i===best)})};
  tr.addEventListener('scroll',upd,{passive:true});upd();
})();
