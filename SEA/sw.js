const V='sea-5b288f92f4';
const LOCAL=["/SEA/assets/1e443bb48d.woff", "/SEA/assets/40c39ae77c.webp", "/SEA/assets/4573294cda.woff", "/SEA/assets/4ffd525273.woff", "/SEA/assets/5141792169.js", "/SEA/assets/5961ef8bb3.webp", "/SEA/assets/d01a3efc7c.webp", "/SEA/assets/d2237de315.woff", "/SEA/assets/d4652c9232.woff", "/SEA/assets/da2bf45d37.webp", "/SEA/assets/ee90b86438.webp", "/SEA/assets/f9e0a22b6e.webp", "/SEA/icon.png", "/SEA/manifest.webmanifest"];
const CDN=['https://cdn.jsdelivr.net/npm/page-flip@2.0.7/dist/js/page-flip.browser.js'];
self.addEventListener('install',e=>{e.waitUntil((async()=>{const c=await caches.open(V);
  await Promise.allSettled(['/SEA/'].concat(LOCAL).map(u=>c.add(new Request(u,{cache:'reload'}))));
  await Promise.allSettled(CDN.map(u=>fetch(new Request(u,{mode:'no-cors'})).then(r=>c.put(u,r))));
  self.skipWaiting()})())});
self.addEventListener('activate',e=>{e.waitUntil((async()=>{for(const k of await caches.keys())if(k!==V&&k.indexOf('sea-')===0)await caches.delete(k);await self.clients.claim()})())});
function key(u){const x=new URL(u);return x.origin+x.pathname}
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);
  const ok=u.origin===location.origin?u.pathname.indexOf('/SEA/')===0:u.href.indexOf('cdn.jsdelivr.net')>-1;if(!ok)return;
  if(r.mode==='navigate'){e.respondWith((async()=>{const c=await caches.open(V);
    try{const net=await Promise.race([fetch(r),new Promise((_,j)=>setTimeout(j,4000))]);if(net&&net.ok)c.put(key(r.url),net.clone());return net}
    catch(_){return (await c.match(key(r.url)))||(await c.match('/SEA/'))||Response.error()}})());return}
  e.respondWith((async()=>{const c=await caches.open(V);const hit=await c.match(r,{ignoreSearch:true});if(hit)return hit;
    try{const net=await fetch(r);if(net&&(net.ok||net.type==='opaque'))c.put(r,net.clone());return net}catch(_){return Response.error()}})())});
