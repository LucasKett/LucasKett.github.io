(function(){try{
var R=function(i){var x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)},n=0;
[].forEach.call(document.querySelectorAll('.ch2 .about,.ch2 .kv dd,.ch2 .lore p,.ch2 .join p,.ch2 .join h3,.ch2 .ch-sub,.ch2 .plan'),function(root){
 var tw=document.createTreeWalker(root,NodeFilter.SHOW_TEXT),nodes=[];while(tw.nextNode())nodes.push(tw.currentNode);
 nodes.forEach(function(t){if(!t.nodeValue.trim())return;var f=document.createDocumentFragment();
  t.nodeValue.split(/(\s+)/).forEach(function(p){if(!p)return;if(/^\s+$/.test(p)){f.appendChild(document.createTextNode(p));return}
   var s=document.createElement('span');n++;var r=R(n),q=R(n+999),o=R(n+555);s.className='hw';
   s.style.transform='translateY('+((r-.5)*1.4).toFixed(2)+'px) rotate('+((q-.5)*2.2).toFixed(2)+'deg)';s.style.opacity=(.86+o*.14).toFixed(2);s.textContent=p;f.appendChild(s)});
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
    [].forEach.call(vp.querySelectorAll('.mzoom,.mbtn,.mapicon,.mapkey,.chips,.mscrub'),function(e){var r=e.getBoundingClientRect();if(r.width&&getComputedStyle(e).display!=='none')pl.push(r)});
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
    if(trvOn&&trvP)placeT(trvP.px,trvP.py);
    gs.style.opacity=t.k>1.25?0:1;if(mtn)mtn.style.opacity=Math.max(0,Math.min(1,(3.4-t.k)/1.4));vp.dataset.z=t.k>2.8?'3':t.k>1.8?'2':'1';vp.style.setProperty('--cn',String(Math.max(0,Math.min(1,(3.6-t.k)/1.2))));if(!dq)dq=requestAnimationFrame(declutter);
  }
  var zt=0,lk=null;
  function fast(){gz.setAttribute('transform','translate('+t.x+' '+t.y+') scale('+t.k+')');arr();
    for(var i=0;i<mks.length;i++)mv(mks[i]);
    if(trvOn&&trvP)placeT(trvP.px,trvP.py);
    clearTimeout(zt);zt=setTimeout(render,160)}
  function layout(){
    var op=mo.checked,W=op?pgEl.clientWidth:cb.w,H=op?pgEl.clientHeight:cb.h,ox=op?cb.x+bx:bx,oy=op?cb.y+by:by;
    if(!W||!H)return;
    sv.setAttribute('viewBox','0 0 '+W+' '+H);
    var tr='translate('+ox+' '+oy+') scale('+s0+')';gb.setAttribute('transform',tr);gs.setAttribute('transform',tr);
    for(var i=0;i<mks.length;i++){mks[i].px=ox+mks[i].x*s0;mks[i].py=oy+mks[i].y*s0}
    if(cmp)cmp.setAttribute('transform',op?'translate('+(W-46)+' 118)':'translate(46 '+(H-64)+')');if(scl)scl.setAttribute('transform',op?'translate('+(W-112)+' 178)':'translate(14 '+(H-16)+')');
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

  /* ---------- stop strip (tap a stop: the camera glides, a strip rises; tap the strip to turn to its page) and route playback ---------- */
  var strip=document.createElement('a'),byName={};
  strip.className='mstrip';strip.innerHTML='<span class="x">&times;</span><b></b><i></i><em></em>';vp.appendChild(strip);
  var sX=strip.querySelector('.x'),sB=strip.querySelector('b'),sI=strip.querySelector('i'),sE=strip.querySelector('em'),selM=null;
  mks.forEach(function(m){var n=m.e.getAttribute('data-n');if(n)byName[n]=m});
  /* weather for a stop's dates: the forecast when they are close, otherwise the average of the same dates over the last three years (Open-Meteo) */
  var wxd={};try{wxd=JSON.parse(document.getElementById('ga').getAttribute('data-wx')||'{}')}catch(x){}
  var wxE=document.createElement('span');wxE.className='wx';strip.appendChild(wxE);
  var MN=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
  function wiso(d){return d.toISOString().slice(0,10)}
  function wpd(s){var q=s.split('-');return new Date(Date.UTC(+q[0],+q[1]-1,+q[2]))}
  function wadd(d,n){return new Date(d.getTime()+n*864e5)}
  function wrng(a,b){var x=wpd(a),y=wpd(b),f=function(d){return d.getUTCDate()+' '+MN[d.getUTCMonth()]};return a===b?f(x):(x.getUTCMonth()===y.getUTCMonth()?x.getUTCDate()+'–'+f(y):f(x)+'–'+f(y))}
  function wsum(list){var mx=[],mn=[],wet=0,n=0;list.forEach(function(d){if(!d||!d.time||!d.temperature_2m_max)return;for(var i=0;i<d.time.length;i++){var a=d.temperature_2m_max[i],b=d.temperature_2m_min[i],p=d.precipitation_sum?d.precipitation_sum[i]:null;if(a==null||b==null)continue;mx.push(a);mn.push(b);n++;if(p!=null&&p>=1)wet++}});if(!n)return null;var av=function(z){return z.reduce(function(s,v){return s+v},0)/z.length};return{hi:Math.round(av(mx)),lo:Math.round(av(mn)),wet:wet,n:n}}
  function wgetC(k,ttl){try{var o=JSON.parse(localStorage.getItem('seaWx')||'{}')[k];if(o&&(Date.now()-o.t<ttl))return o.v}catch(x){}return null}
  function wputC(k,v){try{var o=JSON.parse(localStorage.getItem('seaWx')||'{}');o[k]={t:Date.now(),v:v};localStorage.setItem('seaWx',JSON.stringify(o))}catch(x){}}
  function wjson(u,cb){try{fetch(u).then(function(r){return r.ok?r.json():null}).then(cb,function(){cb(null)})}catch(x){cb(null)}}
  var WQ='&daily=temperature_2m_max,temperature_2m_min,precipitation_sum&timezone=auto';
  function wxGet(name,cb){var w=wxd[name];if(!w){cb('');return}
    var t=new Date(),td=wpd(t.getFullYear()+'-'+('0'+(t.getMonth()+1)).slice(-2)+'-'+('0'+t.getDate()).slice(-2)),s=wpd(w[2]),e=wpd(w[3]),lim=wadd(td,15);
    if(e<td){cb('');return}
    var ll='latitude='+w[0]+'&longitude='+w[1];
    if(s<=lim){var a=s<td?td:s,b=e>lim?lim:e,k='f|'+name+'|'+wiso(a)+'|'+wiso(b),c=wgetC(k,108e5);if(c!=null){cb(c);return}
      wjson('https://api.open-meteo.com/v1/forecast?'+ll+'&start_date='+wiso(a)+'&end_date='+wiso(b)+WQ,function(j){var r=j&&wsum([j.daily]);
        if(!r){cb(wgetC(k,1e15)||'');return}
        var v='Forecast '+wrng(wiso(a),wiso(b))+': '+r.lo+'–'+r.hi+'°, '+(r.wet?'rain on '+r.wet+' of '+r.n+' days':'dry')+' · Open-Meteo';wputC(k,v);cb(v)});return}
    var k2='h|'+name+'|'+w[2]+'|'+w[3],c2=wgetC(k2,2592e6);if(c2!=null){cb(c2);return}
    var span=Math.round((e-s)/864e5),got=[],left=3;
    [1,2,3].forEach(function(y){var st=new Date(Date.UTC(s.getUTCFullYear()-y,s.getUTCMonth(),s.getUTCDate()));
      wjson('https://archive-api.open-meteo.com/v1/archive?'+ll+'&start_date='+wiso(st)+'&end_date='+wiso(wadd(st,span))+WQ,function(j){got.push(j&&j.daily);if(--left)return;
        var r=wsum(got);if(!r){cb(wgetC(k2,1e15)||'');return}
        var wn=Math.round(10*r.wet/r.n),v='Usual for these dates: '+r.lo+'–'+r.hi+'°, '+(wn?'rain on about '+wn+' days in 10':'mostly dry')+' · Open-Meteo';wputC(k2,v);cb(v)})})}

  function wxFmt(tx){var m=/(-?\d+)\u2013(-?\d+)\u00b0/.exec(tx||'');if(!m)return '';var f=0,a=/about (\d+) days in 10/.exec(tx),b=/rain on (\d+) of (\d+)/.exec(tx);if(a)f=a[1]/10;else if(b)f=b[1]/b[2];
    var S='<svg class="wi" viewBox="0 0 16 16" aria-hidden="true">',C='<path d="M4.5 12.5h7a2.6 2.6 0 0 0 .3-5.2 3.7 3.7 0 0 0-7.1.9 2.2 2.2 0 0 0-.2 4.3z"/>',
    ic=f>=.5?S+'<path d="M4.5 9.5h7a2.4 2.4 0 0 0 .3-4.8 3.5 3.5 0 0 0-6.7.8 2.1 2.1 0 0 0-.6 4z"/><path d="M5.5 11.5l-.7 2M8.5 11.5l-.7 2M11.5 11.5l-.7 2"/></svg>':
       f>=.2?S+'<circle cx="5.5" cy="5.5" r="2"/><path d="M5.5 1.2v1M1.2 5.5h1M2.5 2.5l.7.7M8.5 2.5l-.7.7"/><path d="M6.5 13h6a2.2 2.2 0 0 0 .2-4.4 3.2 3.2 0 0 0-6.1.7 2 2 0 0 0-.1 3.7z"/></svg>':
       S+'<circle cx="8" cy="8" r="3"/><path d="M8 1.5v2M8 12.5v2M1.5 8h2M12.5 8h2M3.4 3.4l1.4 1.4M11.2 11.2l1.4 1.4M12.6 3.4l-1.4 1.4M4.8 11.2l-1.4 1.4"/></svg>';
    return ic+m[1]+'\u2013'+m[2]+'\u00b0'}
  window.seaWxFmt=wxFmt;
  window.seaWxGet=wxGet;

  function ox0(){return mks[0].px-mks[0].x*s0}function oy0(){return mks[0].py-mks[0].y*s0}
  function placeStrip(){var sc=vp.querySelector('.mscrub'),B=10;if(sc&&sc.offsetHeight)B=Math.max(10,window.innerHeight-sc.getBoundingClientRect().top+8);strip.style.setProperty('--sb',B+'px');vp.style.setProperty('--pb',(B+strip.offsetHeight+8-84)+'px')}
  function hideStrip(){vp.style.removeProperty('--pb');strip.classList.remove('on','bump');if(selM)selM.e.classList.remove('sel');selM=null}
  function showStrip(m){if(selM)selM.e.classList.remove('sel');selM=m;m.e.classList.add('sel');var a=m.e;
    strip.setAttribute('href',a.getAttribute('href'));sB.textContent=a.getAttribute('data-n');sI.textContent=(a.getAttribute('data-d')||'').replace(/(January|February|March|April|May|June|July|August|September|October|November|December)/g,function(w){return w.slice(0,3)}).replace(' – ','–');
    sE.textContent=(a.getAttribute('data-t')||'').split('|').join(' · ');
    wxE.textContent='';wxGet(a.getAttribute('data-n'),function(tx){if(selM===m&&tx){wxE.innerHTML=wxFmt(tx);placeStrip()}});
    strip.classList.remove('bump');void strip.offsetWidth;strip.classList.add('on','bump');placeStrip()}
  function clampT(k,tx,ty){var W=pgEl.clientWidth,H=pgEl.clientHeight;return d3.zoomIdentity.translate(Math.max(W-k*W,Math.min(0,tx)),Math.max(H-k*H,Math.min(0,ty))).scale(k)}
  function glide(m,k,dur){var W=pgEl.clientWidth,H=pgEl.clientHeight;k=Math.max(t.k,k);
    d3.select(sv).transition().duration(dur||800).call(zm.transform,clampT(k,W/2-k*m.px,H*.3-k*m.py))}
  var scrubSync=null,trvOn=false,trvP=null,play=null,rt1=sv.querySelector('#rt1'),rt2=sv.querySelector('#rt2'),gaS=sv.querySelector('#ga'),pb=document.getElementById('mplay'),trv=null,tr1=null,tr2=null,PD=null;
  function setupPlay(){
    if(PD)return PD;
    var L1=rt1.getTotalLength(),L2=rt2?rt2.getTotalLength():0,list=JSON.parse(gaS.getAttribute('data-stops')),N1=1400,pts=[],prev=0;
    for(var i=0;i<=N1;i++){var p=rt1.getPointAtLength(L1*i/N1);pts.push([p.x,p.y,L1*i/N1])}
    var last=list.length-1,stops=list.map(function(q,k){var len;
      if(k===0)len=0;else if(k===last)len=L1+L2;else if(k===last-1)len=L1;
      else{var best=1e18,bl=prev;for(var j=0;j<pts.length;j++){if(pts[j][2]<prev)continue;var dx=pts[j][0]-q[1],dy=pts[j][1]-q[2],d=dx*dx+dy*dy;if(d<best){best=d;bl=pts[j][2]}}len=bl}
      prev=len;return{n:q[0],len:len,m:byName[q[0]]||null}});
    var ns='http://www.w3.org/2000/svg';
    tr1=rt1.cloneNode(false);tr2=rt2?rt2.cloneNode(false):null;
    [tr1,tr2].forEach(function(e,k){if(!e)return;e.removeAttribute('id');e.setAttribute('stroke','#8a2d1a');e.setAttribute('stroke-width',k?3.4:4);e.setAttribute('stroke-linecap','round');e.setAttribute('opacity','.55');e.setAttribute('stroke-dasharray','0 99999');(k?rt2:rt1).parentNode.insertBefore(e,k?rt2:rt1)});
    trv=document.createElementNS(ns,'g');trv.id='trv';trv.setAttribute('visibility','hidden');
    trv.innerHTML='<circle class="rg" cx="0" cy="0" r="8"/><circle cx="0" cy="0" r="4" fill="#8a2d1a" stroke="#ecc58f" stroke-width="1.6"/>';gm.appendChild(trv);
    PD={L1:L1,L2:L2,stops:stops};return PD}
  function pathAt(s){var d=PD,q=s<=d.L1?rt1.getPointAtLength(Math.max(0,s)):rt2.getPointAtLength(Math.max(0,s-d.L1));return{px:ox0()+q.x*s0,py:oy0()+q.y*s0}}
  function placeT(px,py){trvP={px:px,py:py};trv.setAttribute('transform','translate('+(t.x+t.k*px).toFixed(1)+' '+(t.y+t.k*py).toFixed(1)+') scale('+s0+')')}
  function trail(s){var d=PD;tr1.setAttribute('stroke-dasharray',Math.min(s,d.L1).toFixed(1)+' 99999');if(tr2)tr2.setAttribute('stroke-dasharray',Math.max(0,s-d.L1).toFixed(1)+' 99999')}
  function stopPlay(keepTrail){
    if(!play)return;cancelAnimationFrame(play.raf);clearTimeout(play.tm);play=null;pb.classList.remove('on');
    trvOn=false;if(trv)trv.setAttribute('visibility','hidden');
    if(tr1&&!keepTrail){trail(0)}
    hideStrip();sv.__zoom=t;render()}
  function ease(x){return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2}
  function startPlay(){
    var d=setupPlay(),W=pgEl.clientWidth,H=pgEl.clientHeight;hideStrip();
    var K=2.6,seq=d.stops.slice(),
        P={i:0,s:0,from:0,to:0,t0:0,dur:0,mode:'dwell',until:0,last:0,raf:0,tm:0,ds:0,dd:1};
    play=P;trvOn=true;pb.classList.add('on');trv.setAttribute('visibility','visible');trail(0);
    var cam={k:t.k,x:t.x,y:t.y};
    function target(px,py,fy){var k=K;return{k:k,x:W/2-k*px,y:H*fy-k*py}}
    function begin(i,now){var a=seq[i-1].len,b=seq[i].len;P.i=i;P.from=a;P.to=b;P.t0=now;P.dur=Math.max(1500,Math.min(4600,900+Math.abs(b-a)*14));P.mode='move'}
    var p0=pathAt(0);placeT(p0.px,p0.py);P.mode='dwell';P.until=performance.now()+900;P.ds=performance.now();P.dd=900;P.i=0;P.last=performance.now();
    function frame(now){
      if(play!==P)return;var dt=Math.min(.05,(now-P.last)/1000);P.last=now;var px,py,fy=.5;
      if(P.mode==='move'){var u=Math.min(1,(now-P.t0)/P.dur);P.s=P.from+(P.to-P.from)*ease(u);var q=pathAt(P.s);px=q.px;py=q.py;trail(P.s);
        if(u>=1){P.mode='dwell';var st=seq[P.i];if(st.m){showStrip(st.m);P.until=now+4100}else P.until=now+200;P.ds=now;P.dd=P.until-now}else if(scrubSync)scrubSync('m',P.i-1,u)}
      else{var q2=pathAt(P.s);px=q2.px;py=q2.py;fy=selM?.3:.5;if(scrubSync)scrubSync('d',P.i,Math.min(1,(now-P.ds)/P.dd));
        if(now>=P.until){if(P.i>=seq.length-1){stopPlay(true);setTimeout(function(){if(!play&&tr1)trail(0)},2200);return}hideStrip();begin(P.i+1,now)}}
      var T=target(px,py,fy),a=1-Math.exp(-dt*(P.mode==='move'?5:3.2));
      cam.k+=(T.k-cam.k)*a;cam.x+=(T.x-cam.x)*a;cam.y+=(T.y-cam.y)*a;
      var c=clampT(cam.k,cam.x,cam.y);t=c;sv.__zoom=c;fast();placeT(px,py);
      P.raf=requestAnimationFrame(frame)}
    P.raf=requestAnimationFrame(frame);P.last=performance.now()}
  if(pb)pb.addEventListener('click',function(e){e.preventDefault();e.stopPropagation();play?stopPlay():startPlay()});
  sv.addEventListener('pointerdown',function(){if(play)stopPlay(false)},true);

  /* ---------- date scrubber: dgg along the dates and the traveller follows the route (the play button drives the same thumb) ---------- */
  var scr=vp.querySelector('.mscrub');
  if(scr&&ga&&rt1&&ga.getAttribute('data-sched')){
    var sch=JSON.parse(ga.getAttribute('data-sched')),SP=+ga.getAttribute('data-span'),ep=ga.getAttribute('data-ep').split('-'),EP0=Date.UTC(+ep[0],+ep[1]-1,+ep[2]),
        tr=scr.querySelector('.mtr'),th=scr.querySelector('.mth'),fl=scr.querySelector('.mfl'),tks=scr.querySelector('.mtks'),mmo=scr.querySelector('.mmo'),
        nmE=scr.querySelector('.msl b'),rgE=scr.querySelector('.msl i'),tkE=[],scd=0,dgg=false;
    vp.closest('.mapbox').classList.add('sc');
    function mvw(j){return j>=sch.length-1?0:Math.min(1.2,.35*(sch[j][1]-sch[j][0]))}
    function mid(j){return sch[j][0]+(sch[j][1]-mvw(j)-sch[j][0])/2}
    sch.forEach(function(q,j){var i=document.createElement('i');i.style.left=(mid(j)/SP*100)+'%';tks.appendChild(i);tkE.push(i)});
    [['Dec',0],['Jan',1],['Feb',2],['Mar',3]].forEach(function(q){var d=q[1]?(Date.UTC(+ep[0]+1,q[1]-1,1)-EP0)/864e5:0,e=document.createElement('span');e.textContent=q[0];e.style.left=(d/SP*100)+'%';mmo.appendChild(e)});
    function at(d){d=Math.max(0,Math.min(SP,d));var n=sch.length,j=0;while(j<n-1&&d>=sch[j][1])j++;var m=mvw(j),de=sch[j][1]-m;
      if(!m||d<=de)return{j:j,dw:true,s:PD.stops[j].len};
      var f=(d-de)/m;return{j:j,dw:false,s:PD.stops[j].len+(PD.stops[j+1].len-PD.stops[j].len)*f}}
    function ui(d,a){var p=d/SP*100;th.style.left=p+'%';fl.style.width=p+'%';
      for(var k=0;k<tkE.length;k++)tkE[k].classList.toggle('p',mid(k)<=d+.001);
      if(a.dw){nmE.textContent=PD.stops[a.j].n;rgE.textContent=sch[a.j][2]}else{nmE.textContent=PD.stops[a.j].n+' → '+PD.stops[a.j+1].n;rgE.textContent='on the road'}
      tr.setAttribute('aria-valuetext',nmE.textContent+', '+rgE.textContent);scd=d}
    function place(a,follow){var q=pathAt(a.s);trvOn=true;trv.setAttribute('visibility','visible');trail(a.s);placeT(q.px,q.py);
      if(follow&&t.k>1.3){var W=pgEl.clientWidth,H=pgEl.clientHeight,c=clampT(t.k,W/2-t.k*q.px,H*.38-t.k*q.py);t=c;sv.__zoom=c;fast()}}
    function setD(d,follow){var a=at(d);ui(d,a);place(a,follow)}
    function dayAt(e){var r=tr.getBoundingClientRect();return Math.max(0,Math.min(1,(e.clientX-r.left)/r.width))*SP}
    tr.addEventListener('pointerdown',function(e){e.preventDefault();setupPlay();if(play)stopPlay(true);hideStrip();dgg=true;try{tr.setPointerCapture(e.pointerId)}catch(x){}setD(dayAt(e),true)});
    tr.addEventListener('pointermove',function(e){if(dgg)setD(dayAt(e),true)});
    function endD(e){if(!dgg)return;dgg=false;var d=dayAt(e),best=-1,bd=1e9,w=tr.getBoundingClientRect().width;
      sch.forEach(function(q,j){var px=Math.abs(mid(j)-d)/SP*w;if(px<bd){bd=px;best=j}});
      if(bd<11)d=mid(best);
      var a=at(d);ui(d,a);place(a,false);
      if(a.dw){var m=PD.stops[a.j].m;if(m){showStrip(m);if(t.k>1.05)glide(m,Math.max(t.k,2.2),700)}}}
    tr.addEventListener('pointerup',endD);tr.addEventListener('pointercancel',endD);
    tr.addEventListener('keydown',function(e){var d=scd;if(e.key==='ArrowRight')d+=1;else if(e.key==='ArrowLeft')d-=1;else if(e.key==='Home')d=0;else if(e.key==='End')d=SP;else return;e.preventDefault();setupPlay();setD(Math.max(0,Math.min(SP,d)),true)});
    scrubSync=function(k,j,u){var d=k==='m'?sch[j][1]-mvw(j)+mvw(j)*u:sch[j][0]+(sch[j][1]-mvw(j)-sch[j][0])*u;ui(d,at(d))};
    function initThumb(){setupPlay();var d=Math.max(0,Math.min(SP,Math.round((Date.now()-EP0)/864e5)));ui(d,at(d))}
    mo.addEventListener('change',function(){if(mo.checked)initThumb();else{trvOn=false;if(trv)trv.setAttribute('visibility','hidden');if(tr1)trail(0)}});
  }
  document.addEventListener('click',function(e){
    var tg=e.target;if(!mo.checked||!tg.closest)return;
    if(tg.closest('.x')&&tg.closest('.mstrip')){e.preventDefault();e.stopImmediatePropagation();hideStrip();return}
    var a=tg.closest('a.pn');
    if(a){e.preventDefault();e.stopImmediatePropagation();if(play)stopPlay(false);var m=byName[a.getAttribute('data-n')];if(m){showStrip(m);glide(m,2.6,850)}return}
    if(tg.closest('.mstrip'))return;
    if(selM&&!tg.closest('.mzoom,.mbtn,.mlay,.chips'))hideStrip()
  },true);
  mo.addEventListener('change',function(){hideStrip();stopPlay(false)});
  window.addEventListener('hashchange',function(){hideStrip();stopPlay(false)});
  window.__sm=measure;measure();if(document.fonts){if(document.fonts.ready)document.fonts.ready.then(measure);if(document.fonts.addEventListener)document.fonts.addEventListener('loadingdone',measure)}
}


/* ---------- plates draw themselves in ink when their page turns in; a ribbon bookmark returns to the last chapter page ---------- */
var pgsAll=[].slice.call(document.querySelectorAll('.pg')),rb=null;
[].forEach.call(document.querySelectorAll('.plates svg'),function(sv2){[].forEach.call(sv2.querySelectorAll('path,ellipse,circle,line,polyline'),function(e,j){e.setAttribute('pathLength','1');e.style.setProperty('--d',Math.min(900,j*26)+'ms')})});
window.__pg=function(i){
  try{if(i>=4)localStorage.setItem('seaPg',String(i+1))}catch(x){}
  if(rb)rb.style.display=i>0?'none':'';
  var p=pgsAll[i];if(!p)return;
  pgsAll.forEach(function(q){if(q!==p){var f=q.querySelector('.frame[data-tab]');if(f&&f.getAttribute('data-tab')!=='plan')f.setAttribute('data-tab','plan')}});
  pgsAll.forEach(function(q){if(q!==p)[].forEach.call(q.querySelectorAll('.plates svg'),function(s3){clearTimeout(s3.__t);s3.classList.remove('inkin','inkdone')})});
  [].forEach.call(p.querySelectorAll('.plates svg'),function(s2){s2.classList.remove('inkin','inkdone');void s2.getBoundingClientRect();s2.classList.add('inkin');clearTimeout(s2.__t);s2.__t=setTimeout(function(){s2.classList.remove('inkin');s2.classList.add('inkdone')},3200)})};
(function(){var sv3=0;try{sv3=+localStorage.getItem('seaPg')||0}catch(x){}
  if(sv3>4&&(!location.hash||location.hash==='#p1')&&pgsAll[sv3-1]){var h=pgsAll[sv3-1].querySelector('.ch-title');rb=document.createElement('a');rb.className='rib';rb.href='#p'+sv3;rb.textContent=h?h.textContent:'Resume';rb.addEventListener('click',function(){rb.style.display='none'});document.body.appendChild(rb)}})();
if(!FM){window.addEventListener('hashchange',function(){window.__pg(cur()-1)});window.__pg(cur()-1)}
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
  function state(i){de.classList.toggle('dk',i>0);window.__pg&&window.__pg(i);if(tabs)tabs.forEach(function(a,k){a.classList.toggle('on',(i===1&&k===0)||(i===2&&k===1)||(i===3&&k===2))});try{history.replaceState(null,'','#p'+(i+1))}catch(x){}}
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


/* ---------- Plan / About tabs on each chapter page; every chapter opens on Plan, and a page you have left goes back to Plan ---------- */
(function(){
  document.documentElement.classList.add('tb');
  document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.ct');if(!b)return;e.preventDefault();var v=b.getAttribute('data-t'),f=b.closest('.frame[data-tab]');if(!f||f.getAttribute('data-tab')===v)return;
    f.setAttribute('data-tab',v);var lf=b.closest('.leaf');if(lf)lf.scrollTop=0},false);
})();

/* the Today button follows the date on the device: Today during the trip, Start before it, End after it */
(function(){var n=new Date(),iso=n.getFullYear()+'-'+('0'+(n.getMonth()+1)).slice(-2)+'-'+('0'+n.getDate()).slice(-2),pg=[].slice.call(document.querySelectorAll('.pg[data-from]'));if(!pg.length)return;
  var hit=null;pg.forEach(function(p){if(p.getAttribute('data-from')<=iso&&iso<p.getAttribute('data-to'))hit=p});
  var lab='Today',t=hit;if(!hit){if(iso<pg[0].getAttribute('data-from')){lab='Start';t=pg[0]}else{lab='End';t=pg[pg.length-1]}}
  [].forEach.call(document.querySelectorAll('a.tdy'),function(a){a.setAttribute('href','#'+t.id.replace(/^pg/,'p'));a.textContent=lab})})();


/* each chapter page's weather note gets the figures for its dates (forecast when close, otherwise the usual for those dates) */
(function(){var f=window.seaWxGet,g=document.getElementById('ga');if(!f||!g)return;var d={};try{d=JSON.parse(g.getAttribute('data-wx')||'{}')}catch(x){return}
  [].forEach.call(document.querySelectorAll('.pg[data-from]'),function(p){var dd=p.querySelector('dl.kv dd');if(!dd)return;var a=p.getAttribute('data-from'),z=p.getAttribute('data-to'),nm=null;
    Object.keys(d).forEach(function(k){if(!nm&&d[k][2]>=a&&d[k][2]<=z)nm=k});if(!nm)return;
    f(nm,function(tx){if(!tx)return;var s=document.createElement('span');s.className='wxl';s.innerHTML=' '+window.seaWxFmt(tx);dd.appendChild(s)})})})();

/* the Today page follows the date on the device; before or after the trip it shows the first or last day */
(function(){try{
var T=window.TD,b=document.getElementById('td-b');if(!T||!b)return;
function pd(s){var q=s.split('-');return new Date(Date.UTC(+q[0],+q[1]-1,+q[2]))}
function fd(s,o){o.timeZone='UTC';return pd(s).toLocaleDateString('en-GB',o)}
function G(o,k){return o[k]||[]}
var n=new Date(),real=n.getFullYear()+'-'+('0'+(n.getMonth()+1)).slice(-2)+'-'+('0'+n.getDate()).slice(-2);
var day=real<T.first?T.first:real>T.last?T.last:real,live=real===day;
var si=0;T.stops.forEach(function(s,i){if(s[0]<=day)si=i});
var S=T.stops[si],P=si?T.stops[si-1]:null,lab=S[1],trav=!!P&&S[0]===day,dn=Math.round((pd(day)-pd(S[0]))/864e5);
var items=G(T.it,lab),plan=G(T.pl,lab),eats=G(T.ea,lab);
var moves=T.lg.filter(function(x){return x[0]===day}).map(function(x){return x[1]});
var h='';
if(trav)h+='<h3 class="sh2">On the move</h3>'+(moves.length?moves.join(''):'<p class="about">'+P[1]+' \u2192 '+lab+'</p>');
h+='<h3 class="sh2">'+(trav?'Arriving':'You are here')+'</h3><p class="about">'+T.you[lab]+'</p><p class="wxl2" id="td-wx">'+T.wx[lab]+'</p>';
var tn=T.ev.filter(function(e){return e[0]===day&&e[1]===lab}).map(function(e){return e[2]}).concat(G(T.nl,lab));
if(tn.length)h+='<h3 class="sh2">Tonight</h3>'+tn.join('');
if(items.length)h+='<h3 class="sh2">'+(trav?'On arrival':'Something cool')+'</h3>'+items[dn%items.length];
var nx=T.lg.filter(function(x){return x[0]>day})[0];
if(nx){var dd=Math.round((pd(nx[0])-pd(day))/864e5);h+='<h3 class="sh2">Going next</h3>'+nx[1]+'<p class="nx">'+(dd===1?'Tomorrow':'In '+dd+' days')+', '+fd(nx[0],{weekday:'long',day:'numeric',month:'long'})+'</p>'}
var pp=[],ee=[],j;for(j=1;j<=2&&plan.length>2;j++)pp.push(plan[(dn+j)%plan.length]);
for(j=0;j<2&&eats.length;j++)ee.push(eats[(dn+j)%eats.length]);
var lim=pd(day).getTime()+6*864e5,up=T.ev.filter(function(e){var t=pd(e[0]).getTime();return e[1]===lab&&t>pd(day).getTime()&&t<=lim});
var x='';
if(pp.length)x+='<h3 class="sh2">Also</h3><div class="fort">'+pp.join('')+'</div>';
if(up.length)x+='<h3 class="sh2">Coming up</h3>'+up.map(function(e){return '<p class="nx">'+fd(e[0],{weekday:'long',day:'numeric',month:'long'})+'</p>'+e[2]}).join('');
if(ee.length)x+='<h3 class="sh2">Where to eat</h3><div class="eats">'+ee.join('')+'</div>';
if(x)h+='<details class="after"><summary>Plan for the day</summary><div class="plan">'+x+'</div></details>';
b.innerHTML=h;
document.getElementById('td-t').textContent=fd(day,{weekday:'long',day:'numeric',month:'long'});
document.getElementById('td-s').textContent=trav?(moves.length&&T.tl[day]?T.tl[day]:P[1]+' \u2192 '+lab)+' \u00b7 travel day':lab+' \u00b7 day '+(dn+1);
if(live){fetch('https://api.open-meteo.com/v1/forecast?latitude='+S[2]+'&longitude='+S[3]+'&daily=weathercode,temperature_2m_max,temperature_2m_min,precipitation_probability_max&timezone=auto&forecast_days=1')
.then(function(r){return r.ok?r.json():null}).then(function(q){var d=q&&q.daily;if(!d)return;var c=d.weathercode[0],w=c===0?'clear':c<=2?'partly cloudy':c===3?'overcast':c<=48?'fog':c<=57?'drizzle':c<=67?'rain':c<=77?'snow':c<=82?'showers':'thunderstorms',p=d.precipitation_probability_max[0],t=document.getElementById('td-wx');
if(t)t.textContent=lab+' '+Math.round(d.temperature_2m_min[0])+'\u2013'+Math.round(d.temperature_2m_max[0])+'\u00b0, '+w+(p>=30?', '+p+'% chance of rain':'')+'.'}).catch(function(){})}
}catch(e){}})();
