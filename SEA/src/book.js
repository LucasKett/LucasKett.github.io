(function(){try{
var R=function(i){var x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)},n=0;
[].forEach.call(document.querySelectorAll('.ch2 .about,.ch2 .kv dd,.ch2 .lore p,.ch2 .join p,.ch2 .join h3,.ch2 .ch-sub,.ch2 .plan'),function(root){
 var tw=document.createTreeWalker(root,NodeFilter.SHOW_TEXT),nodes=[];while(tw.nextNode())nodes.push(tw.currentNode);
 nodes.forEach(function(t){if(!t.nodeValue.trim())return;var f=document.createDocumentFragment();
  t.nodeValue.split(/(\s+)/).forEach(function(p){if(!p)return;if(/^\s+$/.test(p)){f.appendChild(document.createTextNode(p));return}
   var s=document.createElement('span');n++;var r=R(n),q=R(n+999),o=R(n+555);s.className='hw';
   var k=R(n+222);s.style.transform='translateY('+((r-.5)*2.6).toFixed(2)+'px) rotate('+((q-.5)*4).toFixed(2)+'deg) skewX('+((k-.5)*7).toFixed(1)+'deg) scale('+(.96+o*.08).toFixed(3)+')';s.style.opacity=(.82+o*.18).toFixed(2);s.textContent=p;f.appendChild(s)});
  t.parentNode.replaceChild(f,t)})})
}catch(e){}})();
(function(){try{
var bk=document.querySelector('.book');if(!bk)return;
var N=document.querySelectorAll('.pg').length,W=function(){return window.innerWidth};
function cur(){var m=/^#p(\d+)$/.exec(location.hash);return m?Math.min(N,+m[1]):1}
function pg(i){return document.getElementById('pg'+i)}
var d=null,noclick=0,FM=!!window.St;
if(!FM){
/* ---------- swipe to turn, the page follows the finger ---------- */
bk.style.touchAction='pan-y';
bk.addEventListener('pointerdown',function(e){
  if(e.pointerType==='mouse'&&e.button!==0)return;
  if(document.body.classList.contains('mo'))return;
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

}
/* ---------- map: geography zooms with d3-zoom; pins and labels keep their size ---------- */
var vp=document.querySelector('.mapvp'),sv=vp&&vp.querySelector('.mapsvg'),mo=document.getElementById('mo');
if(vp&&sv&&mo&&window.d3){
  var pgEl=vp.closest('.pg'),gz=sv.querySelector('#gz'),gb=sv.querySelector('#gb'),gm=sv.querySelector('#gm'),gs=sv.querySelector('#gs');
  var MW=sv.viewBox.baseVal.width,MH=sv.viewBox.baseVal.height;
  var mks=[].map.call(gm.querySelectorAll('.mk'),function(e){return{e:e,x:+e.getAttribute('data-x'),y:+e.getAttribute('data-y'),px:0,py:0}});
  var mtn=gb.querySelector('.L-mtn'),cb={w:0,h:0,x:0,y:0},s0=1,bx=0,by=0,t=d3.zoomIdentity;
  var zm=d3.zoom().scaleExtent([1,6]).filter(function(e){return mo.checked&&!e.button&&e.type!=='dblclick'}).on('zoom',function(e){t=e.transform;fast()});
  d3.select(sv).call(zm).on('dblclick.zoom',null);
  function rel(el){var x=0,y=0;while(el&&el!==pgEl){var p=el.offsetParent;x+=el.offsetLeft;y+=el.offsetTop;if(p&&p!==pgEl){x+=p.clientLeft;y+=p.clientTop}el=p}return{x:x,y:y}}
  var RNG={cl:[13,15],cs:[9.5,11.5],sl:[9,10.5],hd:[8.5,10.5],cn:[13,16],pv:[9,11.5],sn:[8.5,11]};
  mks.forEach(function(m){m.t=[].map.call(m.e.querySelectorAll('text'),function(x){var c=x.getAttribute('class')||'',k='hd';['cl','cs','sl','cn','pv','sn'].forEach(function(n){if((' '+c+' ').indexOf(' '+n+' ')>-1)k=n});var pg=x.parentNode,sc=pg&&pg.tagName==='g'&&pg!==m.e?2.4:1;return{k:k,el:x,fs:parseFloat(x.getAttribute('font-size'))*sc,sc:sc,r:RNG[k]}});m.pr=m.e.classList.contains('pn')?0:m.e.classList.contains('gl')?1:m.e.classList.contains('sg')?2:3});
  function sizes(){mks.forEach(function(m){m.t.forEach(function(q){var px=q.k==='cn'?Math.min(16,9.2+(t.k-1)*3.4):Math.max(q.r[0],Math.min(q.r[1],q.fs*s0));q.el.style.fontSize=(px/s0/q.sc).toFixed(2)+'px'})})}
  var dq=0;
  mks.forEach(function(m){var q=m.t[0];m.alt=null;if(!q||m.pr===1)return;var x=+q.el.getAttribute('x')||0,y=+q.el.getAttribute('y')||0,fs=parseFloat(q.el.getAttribute('font-size'))||9,an=q.el.getAttribute('text-anchor')||'middle',sd=Math.abs(x)>1,g=sd?Math.abs(x):(m.pr===0?6:3),c=sd?y:fs*.35;
    var o=[x,y,an],r=[g,c,'start'],l=[-g,c,'end'],u=[0,-g-1,'middle'],d=[0,g+fs*.8,'middle'];
    var ur=[g,-g-1,'start'],ul=[-g,-g-1,'end'],dr=[g,g+fs*.8,'start'],dl=[-g,g+fs*.8,'end'];m.alt=[o,r,l,u,d,ur,ul,dr,dl].filter(function(a,k){return k===0||!(a[0]===x&&a[1]===y&&a[2]===an)});m.q=q});
  var GO=[[0,0],[0,-14],[0,14],[24,0],[-24,0],[24,-14],[-24,14],[24,14],[-24,-14],[0,-30],[0,30],[44,0],[-44,0],[44,-26],[-44,26],[44,26],[-44,-26],[0,-48],[0,48]];
  function put(m,a){m.q.el.setAttribute('x',a[0]);m.q.el.setAttribute('y',a[1]);m.q.el.setAttribute('text-anchor',a[2])}
  function declutter(){dq=0;var pl=[],ord=mks.slice().sort(function(a,b){return a.pr-b.pr});
    [cmp,scl].forEach(function(e){if(e)pl.push(e.getBoundingClientRect())});
    if(+gs.style.opacity>0.5)[].forEach.call(gs.querySelectorAll('text'),function(e){pl.push(e.getBoundingClientRect())});
    [].forEach.call(vp.querySelectorAll('.mzoom,.mbtn,.mapicon,.mapkey,.chips'),function(e){var r=e.getBoundingClientRect();if(r.width&&getComputedStyle(e).display!=='none')pl.push(r)});
    var vb=mo.checked?{left:0,right:innerWidth,top:0,bottom:innerHeight}:vp.getBoundingClientRect();
    function hits(r,o){return r.left<o.right-1&&r.right>o.left+1&&r.top<o.bottom-1&&r.bottom>o.top+1}
    ord.forEach(function(m){m.e.style.visibility='';m.ox=m.oy=0;if(m.pr===1)mv(m);if(m.alt)put(m,m.alt[0])});
    ord.forEach(function(m){if(!m.e.getBoundingClientRect().width||getComputedStyle(m.e).display==='none')return;
      var tries=m.alt||(m.pr===1?GO:[null]),ok=null,first=null,best=-1,ba=1e9;
      for(var k=0;k<tries.length;k++){if(m.pr===1){m.ox=tries[k][0];m.oy=tries[k][1];mv(m)}else if(tries[k])put(m,tries[k]);var r=m.e.getBoundingClientRect();if(!first)first=r;
        var out=r.left<vb.left+1||r.right>vb.right-1||r.top<vb.top+1||r.bottom>vb.bottom-1;
        if(!out&&!pl.some(function(o){return hits(r,o)})){ok=r;break}
        if(m.pr===0&&!out){var ar=0;pl.forEach(function(o){var w=Math.min(r.right,o.right)-Math.max(r.left,o.left),h2=Math.min(r.bottom,o.bottom)-Math.max(r.top,o.top);if(w>0&&h2>0)ar+=w*h2});if(ar<ba){ba=ar;best=k}}}
      if(ok)pl.push(ok);
      else if(m.pr===1){m.ox=m.oy=0;mv(m);m.e.style.visibility='hidden'}
      else if(m.pr>0)m.e.style.visibility='hidden';
      else{if(m.alt)put(m,m.alt[best>=0?best:0]);pl.push(m.e.getBoundingClientRect())}})}
  var cmp=sv.querySelector('#cmp'),scl=sv.querySelector('#scl'),sclb=sv.querySelector('#sclb'),sclt=sv.querySelector('#sclt');
  function scale(){if(!sclb)return;var p200=42*s0*t.k,KM=[1000,500,200,100,50,20,10,5,2,1],km=KM[KM.length-1];
    for(var i=0;i<KM.length;i++){if(p200*KM[i]/200<=96){km=KM[i];break}}
    var L=p200*km/200;sclb.setAttribute('d','M0 0 h'+L.toFixed(1)+' M0 0 v-4 M'+L.toFixed(1)+' 0 v-4');sclt.setAttribute('x',(L/2).toFixed(1));sclt.textContent=km+' km'}
  function mv(m){m.e.setAttribute('transform','translate('+(t.x+t.k*m.px+(m.ox||0)).toFixed(1)+' '+(t.y+t.k*m.py+(m.oy||0)).toFixed(1)+') scale('+s0+')')}
  var ga=sv.querySelector('#ga'),ars=ga?[].map.call(ga.querySelectorAll('.ar'),function(e){return{e:e,x:+e.getAttribute('data-x'),y:+e.getAttribute('data-y'),a:+e.getAttribute('data-a')}}):[];
  function arr(){var k=(1.15/(t.k*s0)).toFixed(3);for(var i=0;i<ars.length;i++){var r=ars[i];r.e.setAttribute('transform','translate('+r.x+' '+r.y+') rotate('+r.a+') scale('+k+')')}}
  function render(){lk=t.k;arr();scale();sizes();
    gz.setAttribute('transform','translate('+t.x+' '+t.y+') scale('+t.k+')');
    for(var i=0;i<mks.length;i++){var m=mks[i];mv(m)}
    gs.style.opacity=t.k>1.25?0:1;if(mtn)mtn.style.opacity=Math.max(0,Math.min(1,(3.4-t.k)/1.4));vp.dataset.z=t.k>2.8?'3':t.k>1.8?'2':'1';vp.style.setProperty('--cn',String(Math.max(0,Math.min(1,(3.6-t.k)/1.2))));if(!dq)dq=requestAnimationFrame(declutter);
  }
  var zt=0,lk=null;
  function fast(){gz.setAttribute('transform','translate('+t.x+' '+t.y+') scale('+t.k+')');arr();
    for(var i=0;i<mks.length;i++)mv(mks[i]);
    clearTimeout(zt);zt=setTimeout(render,160)}
  function layout(){
    var op=mo.checked,W=op?pgEl.clientWidth:cb.w,H=op?pgEl.clientHeight:cb.h,ox=op?cb.x+bx:bx,oy=op?cb.y+by:by;
    if(!W||!H)return;
    sv.setAttribute('viewBox','0 0 '+W+' '+H);
    var tr='translate('+ox+' '+oy+') scale('+s0+')';gb.setAttribute('transform',tr);gs.setAttribute('transform',tr);
    for(var i=0;i<mks.length;i++){mks[i].px=ox+mks[i].x*s0;mks[i].py=oy+mks[i].y*s0}
    if(cmp)cmp.setAttribute('transform','translate(46 '+(H-64)+')');if(scl)scl.setAttribute('transform','translate(14 '+(H-16)+')');
    zm.extent([[0,0],[W,H]]).translateExtent([[0,0],[W,H]]);
    t=d3.zoomIdentity;d3.select(sv).call(zm.transform,t);render();
  }
  function measure(){
    if(mo.checked)return;
    var w=vp.offsetWidth,h=vp.offsetHeight;if(!w||!h)return;
    var r=rel(vp);cb={w:w,h:h,x:r.x,y:r.y};
    s0=Math.min(w/MW,h/MH);bx=(w-MW*s0)/2;by=(h-MH*s0)/2;sizes();layout();
  }
  mo.addEventListener('change',function(){document.body.classList.toggle('mo',mo.checked);layout()});
  window.addEventListener('hashchange',function(){if(mo.checked){mo.checked=false;document.body.classList.remove('mo')}layout()});
  window.addEventListener('resize',measure);window.addEventListener('load',measure);
  if(window.ResizeObserver)new ResizeObserver(measure).observe(vp);
  var zi=document.getElementById('mzi'),zo=document.getElementById('mzo');
  if(zi)zi.addEventListener('click',function(){d3.select(sv).transition().duration(220).call(zm.scaleBy,1.7)});
  if(zo)zo.addEventListener('click',function(){d3.select(sv).transition().duration(220).call(zm.scaleBy,1/1.7)});
  window.__sm=measure;measure();if(document.fonts){if(document.fonts.ready)document.fonts.ready.then(measure);if(document.fonts.addEventListener)document.fonts.addEventListener('loadingdone',measure)}
}

/* ---------- page turning with StPageFlip (library loaded from jsDelivr; without it the old CSS page turn stays) ---------- */
if(FM){try{
  var de=document.documentElement;de.classList.add('fm');
  var pages=[].slice.call(bk.querySelectorAll('.pg')),dock=bk.querySelector('.dock'),el=document.createElement('div');
  [].forEach.call(bk.querySelectorAll('.tg'),function(x){x.parentNode.removeChild(x)});
  el.id='flip';pages.forEach(function(p,i){p.classList.add('page');p.setAttribute('data-density',i?'soft':'hard');el.appendChild(p)});
  document.body.insertBefore(el,bk);bk.style.display='none';if(dock)document.body.appendChild(dock);
  var hm=/^#p(\d+)$/.exec(location.hash),sp=hm?Math.max(0,Math.min(N-1,+hm[1]-1)):0,cw=el.clientWidth||innerWidth,ch=el.clientHeight||innerHeight;
  var pf=new St.PageFlip(el,{width:cw,height:ch,size:'stretch',minWidth:cw*.8,maxWidth:cw*1.5,minHeight:ch*.8,maxHeight:ch*1.5,showCover:true,usePortrait:true,startPage:sp,
    flippingTime:650,maxShadowOpacity:.55,drawShadow:true,mobileScrollSupport:false,swipeDistance:25,clickEventForward:true,useMouseEvents:false,autoSize:true});
  pf.loadFromHTML(el.querySelectorAll('.page'));
  var tabs=dock&&[].slice.call(dock.querySelectorAll('.tabs2 a'));
  function state(i){de.classList.toggle('dk',i>0);if(tabs)tabs.forEach(function(a,k){a.classList.toggle('on',(i===1&&k===0)||(i===2&&k===1)||(i>=3&&k===2))});try{history.replaceState(null,'','#p'+(i+1))}catch(x){}}
  state(sp);
  pf.on('flip',function(e){state(e.data);setTimeout(function(){window.__sm&&window.__sm()},50)});
  setTimeout(function(){window.__sm&&window.__sm()},300);
  function opened(){return document.body.classList.contains('mo')}
  var SLACK=44;function room(l){return l.scrollHeight-l.clientHeight}
  function fit(){[].forEach.call(el.querySelectorAll('.leaf'),function(l){if(l.querySelector('.map,.mapbox'))return;var ok=room(l)>SLACK;l.style.overflowY=ok?'auto':'hidden';if(!ok)l.scrollTop=0})}
  document.addEventListener('toggle',function(){setTimeout(fit,30)},true);window.addEventListener('resize',function(){setTimeout(fit,60)});window.addEventListener('load',function(){setTimeout(fit,300)});setTimeout(fit,600);setTimeout(fit,1500);
  function curLeaf(){var L=el.querySelectorAll('.leaf'),i=0;try{i=pf.getCurrentPageIndex()}catch(x){}return L[i]}
  /* a horizontal swipe anywhere turns the page; a vertical drag scrolls only when it starts away from the outer 32px strips */
  var STRIP=32,g=null,vel=0,raf=0;
  document.addEventListener('touchstart',function(e){
    cancelAnimationFrame(raf);if(e.touches.length>1||opened()){g=null;return}
    var t=e.touches[0];g={x:t.clientX,y:t.clientY,ty:t.clientY,t:e.timeStamp,l:curLeaf(),strip:t.clientX<STRIP||t.clientX>innerWidth-STRIP,axis:''};vel=0
  },{capture:true,passive:true});
  document.addEventListener('touchmove',function(e){
    if(!g)return;var t=e.touches[0],dx=t.clientX-g.x,dy=t.clientY-g.y;
    if(!g.axis&&(Math.abs(dx)>8||Math.abs(dy)>8))g.axis=Math.abs(dx)>Math.abs(dy)?'x':'y';
    if(g.axis==='y'&&!g.strip&&g.l&&room(g.l)>SLACK){var d=g.ty-t.clientY;g.l.scrollTop+=d;vel=d/Math.max(1,e.timeStamp-g.t);g.ty=t.clientY;g.t=e.timeStamp}
    e.preventDefault()
  },{capture:true,passive:false});
  document.addEventListener('touchend',function(e){
    if(!g)return;var s=g;g=null;var t=e.changedTouches[0],dx=t.clientX-s.x,dy=t.clientY-s.y;
    if(s.axis==='x'&&Math.abs(dx)>40&&Math.abs(dx)>Math.abs(dy)*1.2){dx<0?pf.flipNext('bottom'):pf.flipPrev('bottom');return}
    if(s.axis==='y'&&!s.strip&&s.l&&room(s.l)>SLACK){var l=s.l;(function f(){if(Math.abs(vel)<.02)return;l.scrollTop+=vel*16;vel*=.94;raf=requestAnimationFrame(f)})()}
  },{capture:true,passive:true});
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[href^="#p"]');if(!a)return;
    var m=/^#p(\d+)$/.exec(a.getAttribute('href'));if(!m)return;e.preventDefault();e.stopPropagation();
    if(mo&&mo.checked){mo.checked=false;mo.dispatchEvent(new Event('change',{bubbles:true}))}
    pf.flip(+m[1]-1)
  },true);
}catch(x){document.documentElement.classList.remove('fm')}}
}catch(e){}})();
