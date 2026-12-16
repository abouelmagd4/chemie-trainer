// Offline-Kopie des Terminologie-Buchs. Seite: erst Netz (damit Updates ankommen), sonst Cache.
const C="termi-klausur-v1";
const CORE=["./","index.html","icon-180.png","icon-192.png","icon-512.png","manifest.webmanifest"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(CORE)));self.skipWaiting()});
self.addEventListener("activate",e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith("termi-klausur-")&&k!==C).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener("fetch",e=>{const r=e.request;if(r.method!=="GET")return;
 const put=res=>{if(res&&(res.ok||res.type==="opaque")){const cp=res.clone();caches.open(C).then(c=>c.put(r,cp))}return res};
 if(r.mode==="navigate"){e.respondWith(fetch(r).then(put).catch(()=>caches.match(r).then(x=>x||caches.match("index.html"))));return}
 e.respondWith(caches.match(r).then(x=>x||fetch(r).then(put)))});
