(function(){
  var d=document,w=window,reduce=w.matchMedia('(prefers-reduced-motion:reduce)').matches;
  var clamp=function(v,a,b){return Math.max(a,Math.min(b,v))};
  var $=function(s,r){return (r||d).querySelector(s)},$$=function(s,r){return [].slice.call((r||d).querySelectorAll(s))};
  var raf=false,subs=[];
  var onScroll=function(f){subs.push(f);f()};
  var tick=function(){raf=false;subs.forEach(function(f){f()})};
  var req=function(){if(!raf){raf=true;requestAnimationFrame(tick)}};
  w.addEventListener('scroll',req,{passive:true});w.addEventListener('resize',function(){layout();req()});

  var prog=function(el){var r=el.getBoundingClientRect();return clamp(-r.top/(r.height-w.innerHeight),0,1)};
  /* nav + progress */
  var nav=$('#nav'),bar=$('#bar');
  onScroll(function(){
    var y=w.scrollY,h=d.documentElement.scrollHeight-w.innerHeight;
    nav.classList.toggle('solid',y>60);
    bar.style.transform='scaleX('+(h>0?y/h:0)+')';
  });
  var mb=$('.mbar');
  onScroll(function(){var p=prog($('#film')),y=w.scrollY;mb.classList.toggle('hide',y<w.innerHeight*2&&p<1||(p>0&&p<1))});
  var bg=$('#burger'),lk=$('#links');
  var setMenu=function(o){lk.classList.toggle('open',o);bg.setAttribute('aria-expanded',o);bg.setAttribute('aria-label',o?'Close menu':'Open menu');d.body.style.overflow=o?'hidden':''};
  bg.addEventListener('click',function(){setMenu(!lk.classList.contains('open'))});
  lk.addEventListener('click',function(e){if(e.target.closest('a'))setMenu(false)});
  d.addEventListener('keydown',function(e){if(e.key==='Escape')setMenu(false)});
  var links=$$('#links a'),secs=links.map(function(a){return $(a.getAttribute('href'))});
  if('IntersectionObserver' in w){
    var so=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var i=secs.indexOf(e.target);if(i>-1)links.forEach(function(l,k){l.classList.toggle('act',k===i)})}})},{rootMargin:'-45% 0px -50% 0px'});
    secs.forEach(function(s){s&&so.observe(s)});
  }


  /* FILM: scrubbed wipe between scenes */
  var film=$('#film'),layers=$$('.layer',film),chs=$$('.ch',film),tabs=$$('.tab',film),N=layers.length,cur=-1;
  var imgsF=layers.map(function(l){return $('img',l)});
  onScroll(function(){
    var p=prog(film),t=p*N*.9999; /* 0..N */
    var idx=Math.min(N-1,Math.floor(t)),loc=t-idx;
    layers.forEach(function(l,i){
      if(i===0){imgsF[0].style.setProperty('--s',(1.14-.06*clamp(t,0,1)).toFixed(3));return}
      var r=clamp((t-i+.3)/.3,0,1);
      r=r*r*(3-2*r);
      l.style.clipPath='inset('+((1-r)*100).toFixed(2)+'% 0 0 0)';
      imgsF[i].style.setProperty('--s',(1.12-.07*clamp(t-i+.3,0,1.3)).toFixed(3));
    });
    var act=Math.min(N-1,Math.floor(t+.12));
    if(act!==cur){cur=act;chs.forEach(function(c,i){c.classList.toggle('on',i===act)});tabs.forEach(function(b,i){b.classList.toggle('on',i===act)})}
    tabs.forEach(function(b,i){b.style.setProperty('--f',clamp(t-i,0,1).toFixed(3))});
  });
  tabs.forEach(function(b){b.addEventListener('click',function(){
    var i=+b.dataset.go,range=film.offsetHeight-w.innerHeight;
    w.scrollTo({top:film.offsetTop+(i+.5)/N*range*1,behavior:reduce?'auto':'smooth'});
  })});

  /* manifesto words */
  var mf=$('#mf');
  if(mf){
    var hl=(mf.dataset.hl||'').split(',');
    mf.innerHTML=mf.textContent.trim().split(/\s+/).map(function(t){var k=t.toLowerCase().replace(/[^a-z]/g,'');return '<span class="w'+(hl.indexOf(k)>-1?' hl':'')+'">'+t+'</span>'}).join(' ');
    var ws=$$('.w',mf);
    onScroll(function(){
      var r=mf.getBoundingClientRect(),vh=w.innerHeight;
      var p=clamp((vh*.82-r.top)/(r.height+vh*.3),0,1),n=Math.round(p*ws.length);
      if(reduce)n=ws.length;
      ws.forEach(function(s,i){s.classList.toggle('on',i<n)});
    });
  }

  /* horizontal services */
  var hs=$('#services'),track=$('#track'),native=false;
  function layout(){
    native=w.innerWidth<900;
    hs.classList.toggle('native',native);
    if(native){hs.style.height='auto';track.style.transform='';return}
    var dist=Math.max(0,track.scrollWidth-w.innerWidth+60);
    hs.style.height=(w.innerHeight+dist)+'px';hs.dataset.dist=dist;
  }
  layout();
  onScroll(function(){
    if(native)return;
    var r=hs.getBoundingClientRect(),dist=+hs.dataset.dist||1;
    var p=clamp(-r.top/dist,0,1);
    track.style.transform='translate3d('+(-p*dist).toFixed(1)+'px,0,0)';
  });
  w.addEventListener('load',function(){layout();req()});

  /* planner */
  var chips=$$('.chip'),pimgs=$$('#pimg img'),plist=$('#plist'),pcount=$('#pcount'),plan=$('#plan');
  var sel=[];
  var show=function(k){pimgs.forEach(function(im){im.classList.toggle('on',im.dataset.k===k)})};
  chips.forEach(function(c){c.addEventListener('click',function(){
    var on=c.getAttribute('aria-pressed')!=='true';
    c.setAttribute('aria-pressed',on);
    var n=c.dataset.n;
    if(on){sel.push(n);show(c.dataset.img)}else{sel=sel.filter(function(x){return x!==n})}
    plist.innerHTML=sel.length?sel.map(function(s){return '<li>'+s+'</li>'}).join(''):'<li class="empty" style="animation:none">Pick a few ideas to start.</li>';
    pcount.textContent=sel.length+' selected';
    plan.value=sel.length?'Project plan: '+sel.join(', ')+'.':'';
  })});

  /* story: pinned years */
  var story=$('#story'),yrs=$$('#yr span'),its=$$('#scard .it'),pr=$$('#sprog i'),sc=-1;
  onScroll(function(){
    var p=prog(story),t=p*4*.9999,idx=Math.min(3,Math.floor(t));
    if(idx!==sc){sc=idx;yrs.forEach(function(y,i){y.classList.toggle('on',i===idx);y.classList.toggle('past',i<idx)});its.forEach(function(it,i){it.classList.toggle('on',i===idx)})}
    pr.forEach(function(b,i){b.style.setProperty('--f',clamp(t-i,0,1).toFixed(3))});
  });

  /* work marquee + lightbox */
  var shots=[['firepit-real','Fire pit patio'],['kitchen','Kitchen remodel'],['tree-climb','Tree removal'],['patio-steps','Lighted paver patio'],['bath-shower','Bathroom remodel'],['logs-forest','Land clearing'],['basement','Finished basement'],['exterior-deck','Deck and exterior'],['patio-fireplace','Outdoor living'],['patio-white-fence','Paver patio'],
    ['walkway-porch','Paver walkway'],['brush-lawn','Yard cleanup'],['bath-vanity','Bathroom'],['firepit-night','Fire pit at night'],['logs-yard','Tree work'],['tree-trunk','Tree removal'],['lawn-bobcat','Seasonal service']];
  var mk=function(arr){return arr.concat(arr).map(function(s){return '<button data-lb="img/'+s[0]+'.webp" data-cap="'+s[1]+'"><img src="img/'+s[0]+'.webp" alt="'+s[1]+'" loading="lazy"><span class="mono">'+s[1]+'</span></button>'}).join('')};
  $('#row1').innerHTML=mk(shots.slice(0,9));$('#row2').innerHTML=mk(shots.slice(8).concat(shots.slice(0,2)));
  var tiles=$$('[data-lb]'),lb=$('#lbx'),li=$('img',lb),i=0;
  var urls=[];tiles.forEach(function(t){if(urls.indexOf(t.dataset.lb)<0)urls.push(t.dataset.lb)});
  var showL=function(n){i=(n+urls.length)%urls.length;li.src=urls[i];li.alt=''};
  var closeL=function(){lb.classList.remove('on');d.body.style.overflow=''};
  tiles.forEach(function(t){t.addEventListener('click',function(){showL(urls.indexOf(t.dataset.lb));lb.classList.add('on');d.body.style.overflow='hidden';$('.x',lb).focus()})});
  $('.x',lb).addEventListener('click',closeL);$('.pv',lb).addEventListener('click',function(){showL(i-1)});$('.nx',lb).addEventListener('click',function(){showL(i+1)});
  lb.addEventListener('click',function(e){if(e.target===lb)closeL()});
  d.addEventListener('keydown',function(e){if(!lb.classList.contains('on'))return;if(e.key==='Escape')closeL();if(e.key==='ArrowLeft')showL(i-1);if(e.key==='ArrowRight')showL(i+1)});

  /* counter */
  var bn=$('#bign');
  if(bn&&'IntersectionObserver' in w){
    new IntersectionObserver(function(es,o){es.forEach(function(e){if(!e.isIntersecting)return;o.unobserve(e.target);var to=1000,t0=null;var f=function(t){if(!t0)t0=t;var p=clamp((t-t0)/1800,0,1),v=Math.round(to*(1-Math.pow(1-p,4)));bn.textContent=v.toLocaleString('en-US');if(p<1)requestAnimationFrame(f)};reduce?bn.textContent='1,000':requestAnimationFrame(f)})},{threshold:.4}).observe(bn);
  }else bn.textContent='1,000';

  /* demo form */
  var f=$('#estimate');f.addEventListener('submit',function(e){e.preventDefault();f.classList.add('sent')});
})();
