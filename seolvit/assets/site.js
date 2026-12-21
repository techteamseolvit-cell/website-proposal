(function(){
  var d=document,root=d.documentElement;
  // mobile menu
  var nav=d.querySelector('.nav'),bg=d.querySelector('.burger');
  if(bg){bg.addEventListener('click',function(){var o=nav.classList.toggle('open');bg.setAttribute('aria-expanded',o)})}
  // reveal on scroll (12px + 4px blur, staggered)
  var items=[].slice.call(d.querySelectorAll('.rv'));
  if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches){items.forEach(function(e){e.classList.add('in')})}
  else{
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.05});
    items.forEach(function(e,i){io.observe(e)});
  }
  // stagger siblings
  d.querySelectorAll('.grid,.kpi,.stats,.chips').forEach(function(g){[].slice.call(g.children).forEach(function(c,i){if(c.classList.contains('rv'))c.style.setProperty('--d',Math.min(i,8)*100+'ms')})});
  // missed-lead calculator
  var calc=d.getElementById('calc');
  if(calc){
    var m=d.getElementById('r1'),j=d.getElementById('r2'),c=d.getElementById('r3');
    var fmt=function(n){return n.toLocaleString('en-US')};
    var up=function(){
      var mv=+m.value,jv=+j.value,cv=+c.value;
      d.getElementById('v1').textContent=mv;d.getElementById('v2').textContent='$'+fmt(jv);d.getElementById('v3').textContent=cv+'%';
      d.getElementById('lost').textContent='$'+fmt(Math.round(mv*4.3*(cv/100)*jv));
    };
    [m,j,c].forEach(function(e){e.addEventListener('input',up)});up();
  }
  // chatbot demo
  var box=d.getElementById('msgs');
  if(box){
    var T={
      en:[['me','Hi, do you do bathroom remodels in Malden?'],['bot','Yes! We serve Malden and all of Greater Boston. Is it a full remodel or just a shower?'],['me','Full remodel. Small bathroom.'],['bot','Got it. I can book a free estimate. Thursday 9:15 AM or Friday 4:00 PM?'],['me','Thursday works'],['bot','Done \u2713 You\u2019re booked for Thursday 9:15 AM. I just sent you a confirmation text.']],
      es:[['me','Hola, \u00BFhacen remodelaciones de ba\u00F1o en Malden?'],['bot','\u00A1S\u00ED! Trabajamos en Malden y todo Greater Boston. \u00BFEs una remodelaci\u00F3n completa o solo la ducha?'],['me','Completa. Es un ba\u00F1o peque\u00F1o.'],['bot','Perfecto. Te agendo un estimado gratis. \u00BFJueves 9:15 AM o viernes 4:00 PM?'],['me','El jueves'],['bot','Listo \u2713 Quedaste agendado el jueves a las 9:15 AM. Te acabo de enviar la confirmaci\u00F3n por texto.']]
    };
    var btns=d.querySelectorAll('.tg button');
    var show=function(l){
      box.innerHTML='';
      T[l].forEach(function(x,i){var e=d.createElement('div');e.className='msg '+x[0];e.textContent=x[1];e.style.animationDelay=(i*180)+'ms';box.appendChild(e)});
      btns.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.l===l)});
    };
    btns.forEach(function(b){b.addEventListener('click',function(){show(b.dataset.l)})});show('en');
  }
  // forms (concept preview: nothing is sent yet)
  d.querySelectorAll('form[data-preview]').forEach(function(f){
    f.addEventListener('submit',function(e){e.preventDefault();var ok=f.querySelector('.ok');if(ok){ok.style.display='block';ok.focus()}});
  });
})();
