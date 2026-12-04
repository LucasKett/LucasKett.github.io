(function(){try{
var bk=document.querySelector('.book');if(!bk)return;
var N=document.querySelectorAll('.pg').length,W=function(){return window.innerWidth};
function cur(){var m=/^#p(\d+)$/.exec(location.hash);return m?Math.min(N,+m[1]):1}
function pg(i){return document.getElementById('pg'+i)}
var d=null,noclick=0;
/* ---------- swipe to turn, the page follows the finger ---------- */
bk.style.touchAction='pan-y';
bk.addEventListener('pointerdown',function(e){
  if(e.pointerType==='mouse'&&e.button!==0)return;
  if(window.__mz>1.02&&e.target.closest('.mapvp'))return;
  if(d&&d.mode&&e.pointerId!==d.id){cancel();return}
  if(d&&Date.now()-d.t<3000)return;
  d={x:e.clientX,y:e.clientY,id:e.pointerId,t:Date.now(),mode:0,c:cur()};
});
bk.addEventListener('pointermove',function(e){
  if(!d||e.pointerId!==d.id)return;
  var dx=e.clientX-d.x,dy=e.clientY-d.y;
  if(!d.mode){
    if(Math.abs(dx)<10&&Math.abs(dy)<10)return;
    if(Math.abs(dy)>Math.abs(dx)*1.25){d=null;return}
    d.dir=dx<0?1:-1;var t=d.c+d.dir;if(t<1||t>N){d=null;return}
    d.el=d.dir>0?pg(d.c):pg(t);d.el.style.transition='none';
    if(d.dir<0){d.el.style.visibility='visible'}else{pg(t).style.visibility='visible'}
    try{bk.setPointerCapture(e.pointerId)}catch(x){}
    d.mode=1;document.body.classList.add('drag');
  }
  var p=Math.max(0,Math.min(1,Math.abs(dx)/(W()*.85)));d.p=p;
  var a=d.dir>0?-92*p:-92*(1-p);
  d.el.style.transform='perspective(1800px) rotateY('+a+'deg)';
  d.el.style.setProperty('--sh',String(d.dir>0?p:1-p));
  var u=pg(d.c+(d.dir>0?1:0));if(d.dir>0){u.style.setProperty('--cs',String(1-p))}else{pg(d.c).style.setProperty('--cs',String(p))}
});
function cancel(){if(!d)return;if(d.mode){var el=d.el;el.style.transition='';el.style.transform='';el.style.visibility='';el.style.removeProperty('--sh');var o=pg(d.c+1),q=pg(d.c);if(o){o.style.removeProperty('--cs');o.style.visibility=''}if(q)q.style.removeProperty('--cs');document.body.classList.remove('drag')}d=null}
function end(e){
  if(!d||e.pointerId!==d.id)return;
  if(d.mode){
    var v=Math.abs(e.clientX-d.x)/Math.max(1,Date.now()-d.t),go=d.p>.3||v>.55,el=d.el,dir=d.dir,c=d.c;
    el.style.transition='';el.style.transform='';el.style.opacity='';el.style.visibility='';el.style.removeProperty('--sh');var o=pg(c+1),q=pg(c);if(o){o.style.removeProperty('--cs');o.style.visibility=''}if(q)q.style.removeProperty('--cs');
    if(go)location.hash='#p'+(c+dir);
    noclick=Date.now();document.body.classList.remove('drag');
  }
  d=null;
}
bk.addEventListener('pointerup',end);bk.addEventListener('pointercancel',end);
document.addEventListener('click',function(e){if(Date.now()-noclick<350){e.preventDefault();e.stopPropagation()}},true);

/* ---------- map: two-finger zoom, one-finger pan, double-tap ---------- */
var vp=document.querySelector('.mapvp'),mi=vp&&vp.querySelector('.mapin');
if(vp&&mi){
  var s=1,tx=0,ty=0,P={},moved=0,lastTap=0,auto=0,sights=document.getElementById('ly-s');
  vp.style.touchAction='none';mi.style.transformOrigin='0 0';
  function clamp(){
    var vw=vp.clientWidth,vh=vp.clientHeight,ow=mi.offsetLeft,sw=mi.offsetWidth*s,sh=mi.offsetHeight*s;
    var l=ow+tx,t=ty;
    l=sw<=vw?ow:Math.max(vw-sw,Math.min(0,l));
    t=sh<=vh?0:Math.max(vh-sh,Math.min(0,t));
    tx=l-ow;ty=t;
  }
  window.__mz=1;
  function apply(){clamp();mi.style.transform='translate('+tx+'px,'+ty+'px) scale('+s+')';window.__mz=s;mi.style.setProperty('--ik',String(1/s));vp.dataset.z=s>1.8?'2':'1'}
  function zoomAt(f,ns){ns=Math.max(1,Math.min(9,ns));var ow=mi.offsetLeft,ux=(f.x-ow-tx)/s,uy=(f.y-ty)/s;s=ns;tx=f.x-ow-s*ux;ty=f.y-s*uy;apply()}
  function pos(e){var r=vp.getBoundingClientRect();return{x:e.clientX-r.left,y:e.clientY-r.top}}
  function two(){var k=Object.keys(P);if(k.length<2)return null;var a=P[k[0]],b=P[k[1]];return{d:Math.hypot(a.x-b.x,a.y-b.y),x:(a.x+b.x)/2,y:(a.y+b.y)/2}}
  vp.addEventListener('pointerdown',function(e){P[e.pointerId]=pos(e);moved=0;vp._two=two()});
  vp.addEventListener('pointermove',function(e){
    if(!P[e.pointerId])return;var q=pos(e),o=P[e.pointerId];P[e.pointerId]=q;
    var n=Object.keys(P).length;
    if(n>=2){var t=two(),p=vp._two;if(p&&t){tx+=t.x-p.x;ty+=t.y-p.y;zoomAt(t,s*t.d/p.d)}vp._two=t;moved=9;try{vp.setPointerCapture(e.pointerId)}catch(x){}}
    else if(s>1.02){var dx=q.x-o.x,dy=q.y-o.y;moved+=Math.abs(dx)+Math.abs(dy);if(moved>8){try{vp.setPointerCapture(e.pointerId)}catch(x){}tx+=dx;ty+=dy;apply()}}
  });
  function up(e){var had=P[e.pointerId];delete P[e.pointerId];vp._two=two();
    if(had&&moved<8&&Object.keys(P).length===0&&!e.target.closest('a,label')){var now=Date.now();if(now-lastTap<320){zoomAt(pos(e),s>1.5?1:3);lastTap=0}else lastTap=now}}
  vp.addEventListener('pointerup',up);vp.addEventListener('pointercancel',up);
  vp.addEventListener('click',function(e){if(moved>=8){e.preventDefault();e.stopPropagation()}},true);
  vp.addEventListener('wheel',function(e){e.preventDefault();zoomAt(pos(e),s*Math.exp(-e.deltaY*.0025))},{passive:false});
  window.addEventListener('resize',apply);
}
}catch(e){}})();
