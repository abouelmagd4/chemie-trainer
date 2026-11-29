// Gebetszeiten der Omar-ibn-al-Khattab-Moschee Witten (Mawaqit), 6 h im Cloudflare-Cache
const SRC='https://mawaqit.net/de/omar-witten';
export async function onRequestGet(ctx){
  const cache=caches.default, key=new Request('https://cache.local/gebet-omar-witten');
  let hit=await cache.match(key); if(hit) return hit;
  let out={ok:false};
  try{
    const r=await fetch(SRC,{headers:{'User-Agent':'Mozilla/5.0 (Medizin-Trainer)','Accept-Language':'de'},cf:{cacheTtl:3600}});
    const html=await r.text();
    const m=html.match(/confData\s*=\s*(\{[\s\S]*?\});\s*(?:\n|var|let|const|<\/script>)/);
    let c=null; if(m){ try{c=JSON.parse(m[1])}catch(e){} }
    if(c){ out={ok:true,name:c.name||'مسجد عمر بن الخطاب – Witten',times:c.times||null,shuruq:c.shuruq||null,calendar:c.calendar||null,tz:c.timezone||'Europe/Berlin',at:new Date().toISOString()}; }
    else{
      const t=html.match(/"times"\s*:\s*(\[[^\]]*\])/), s=html.match(/"shuruq"\s*:\s*"([0-9:]+)"/), cal=html.match(/"calendar"\s*:\s*(\[\{[\s\S]*?\}\])\s*,\s*"/);
      if(t){ out={ok:true,times:JSON.parse(t[1]),shuruq:s?s[1]:null,calendar:cal?JSON.parse(cal[1]):null,at:new Date().toISOString()}; }
    }
  }catch(e){ out={ok:false,err:String(e)}; }
  const res=new Response(JSON.stringify(out),{headers:{'Content-Type':'application/json','Cache-Control':out.ok?'public, max-age=21600':'no-store'}});
  if(out.ok) ctx.waitUntil(cache.put(key,res.clone()));
  return res;
}
