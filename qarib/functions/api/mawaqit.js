// Gebetszeiten der Omar-ibn-al-Khattab-Moschee Witten (Mawaqit), 6 h im Cloudflare-Cache

export async function onRequestGet(ctx){
  const slug=(new URL(ctx.request.url).searchParams.get('slug')||'omar-witten').toLowerCase();
  if(!/^[a-z0-9-]{2,120}$/.test(slug)&&!/^id\/\d{1,8}$/.test(slug)) return new Response('{"ok":false}',{status:400,headers:{'Content-Type':'application/json'}});
  const SRC='https://mawaqit.net/de/'+slug;
  const cache=caches.default, key=new Request('https://cache.local/mawaqit-'+slug.replace('/','-'));
  let hit=await cache.match(key); if(hit) return hit;
  let out={ok:false};
  try{
    const r=await fetch(SRC,{headers:{'User-Agent':'Mozilla/5.0 (Medizin-Trainer)','Accept-Language':'de'},cf:{cacheTtl:3600}});
    const html=await r.text();
    const m=html.match(/confData\s*=\s*(\{[\s\S]*?\});\s*(?:\n|var|let|const|<\/script>)/);
    let c=null; if(m){ try{c=JSON.parse(m[1])}catch(e){} }
    if(c){ out={ok:true,name:c.name||slug,times:c.times||null,shuruq:c.shuruq||null,calendar:c.calendar||null,tz:c.timezone||'Europe/Berlin',at:new Date().toISOString()}; }
    else{
      const t=html.match(/"times"\s*:\s*(\[[^\]]*\])/), s=html.match(/"shuruq"\s*:\s*"([0-9:]+)"/), cal=html.match(/"calendar"\s*:\s*(\[\{[\s\S]*?\}\])\s*,\s*"/);
      if(t){ out={ok:true,times:JSON.parse(t[1]),shuruq:s?s[1]:null,calendar:cal?JSON.parse(cal[1]):null,at:new Date().toISOString()}; }
    }
  }catch(e){ out={ok:false,err:String(e)}; }
  const res=new Response(JSON.stringify(out),{headers:{'Content-Type':'application/json','Cache-Control':out.ok?'public, max-age=21600':'no-store'}});
  if(out.ok) ctx.waitUntil(cache.put(key,res.clone()));
  return res;
}
