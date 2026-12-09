const C='qarib-v11', SHELL=['./','index.html','hisn.js','i18n-de.js','hisn-de.js','hadith-de.js','i18n-ar.js','hadith-ar.js','manifest.json','icon-192.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(SHELL)));self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))));self.clients.claim()});
self.addEventListener('fetch',e=>{ const r=e.request; if(r.method!=='GET') return;
  const u=new URL(r.url); const cacheable=(u.origin===location.origin&&(!u.pathname.startsWith('/api/')||u.pathname==='/api/quran'))||/alquran\.cloud\/v1\/(surah|page|ayah)|jsdelivr\.net\/gh\/fawazahmed0|fonts\.(googleapis|gstatic)/.test(r.url);
  if(!cacheable||u.searchParams.has('u')) return;
  e.respondWith(fetch(r).then(res=>{ if(res.ok){const cp=res.clone(); caches.open(C).then(c=>c.put(r,cp));} return res; }).catch(()=>caches.match(r)));
});
