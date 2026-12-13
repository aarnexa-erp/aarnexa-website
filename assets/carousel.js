(function(){
  document.querySelectorAll('.ax-car').forEach(function(car){
    var imgs=car.querySelectorAll('.ax-frame img'), cap=car.querySelector('.ax-cap'), dots=car.querySelector('.ax-dots'), i=0, t=null, n=imgs.length;
    var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var btns=[];
    imgs.forEach(function(im,k){ var b=document.createElement('button'); b.type='button'; b.setAttribute('aria-label','Show screen '+(k+1)+': '+im.alt); b.addEventListener('click',function(){show(k);restart();}); dots.appendChild(b); btns.push(b); });
    function show(k){ i=(k+n)%n; imgs.forEach(function(im,j){ im.classList.toggle('on',j===i); }); btns.forEach(function(b,j){ b.setAttribute('aria-current',j===i?'true':'false'); }); if(cap) cap.textContent=imgs[i].alt; }
    function next(){ show(i+1); }
    function start(){ if(!reduce&&n>1) t=setInterval(next,3500); }
    function stop(){ clearInterval(t); t=null; }
    function restart(){ stop(); start(); }
    var p=car.querySelector('.ax-prev'), x=car.querySelector('.ax-next');
    if(p) p.addEventListener('click',function(){show(i-1);restart();});
    if(x) x.addEventListener('click',function(){show(i+1);restart();});
    car.addEventListener('mouseenter',stop); car.addEventListener('mouseleave',start);
    car.addEventListener('focusin',stop); car.addEventListener('focusout',start);
    show(0); start();
  });
})();
