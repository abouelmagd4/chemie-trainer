// Mushaf-Daten (Quran.com, Layout von Madinah, 604 Seiten) + Seitenschriften (QCF V2), über eigene Domain (CORS), lange gecacht
const FONT_SRC=n=>[
  `https://verses.quran.foundation/fonts/quran/hafs/v2/woff2/p${n}.woff2`,
  `https://static.qurancdn.com/fonts/quran/hafs/v2/woff2/p${n}.woff2`,
  `https://static-cdn.tarteel.ai/qul/fonts/quran_fonts/v2/woff2/p${n}.woff2`,
  `https://static-cdn.tarteel.ai/qul/fonts/quran_fonts/v2/ttf/p${n}.ttf`];
const J=(o,ok=true)=>new Response(JSON.stringify(o),{headers:{'Content-Type':'application/json','Cache-Control':ok?'public, max-age=2592000':'no-store'}});
export async function onRequestGet(ctx){
  const u=new URL(ctx.request.url), t=u.searchParams.get('t'), n=parseInt(u.searchParams.get('n')||'0',10);
  const cache=caches.default, key=new Request('https://cache.local/q/'+t+'/'+n);
  const hit=await cache.match(key); if(hit) return hit;
  let res;
  try{
    if(t==='page'&&n>=1&&n<=604){
      const r=await fetch(`https://api.quran.com/api/v4/verses/by_page/${n}?words=true&word_fields=code_v2,line_number,char_type_name&per_page=60`,{headers:{'Accept':'application/json'}});
      const j=await r.json(); const words=[];
      for(const v of j.verses||[]){ const [s,a]=v.verse_key.split(':').map(Number);
        for(const w of v.words||[]) words.push({l:w.line_number,c:w.code_v2,e:w.char_type_name==='end'?1:0,s,a}); }
      const juz=j.verses&&j.verses[0]?j.verses[0].juz_number:null;
      res=J({ok:true,n,juz,w:words});
    }else if(t==='font'&&n>=1&&n<=604){
      for(const src of FONT_SRC(n)){ try{ const r=await fetch(src,{cf:{cacheTtl:2592000}}); if(r.ok){ const b=await r.arrayBuffer(); if(b.byteLength>1000){ res=new Response(b,{headers:{'Content-Type':src.endsWith('.ttf')?'font/ttf':'font/woff2','Cache-Control':'public, max-age=31536000, immutable'}}); break; } } }catch(e){} }
      if(!res) return new Response('font not found',{status:502});
    }else if(t==='sname'){
      for(const src of ['https://static-cdn.tarteel.ai/qul/fonts/surah-names/v4/surah-name-v4.woff2','https://static-cdn.tarteel.ai/qul/fonts/surah-names/v4/surah-name-v4.ttf','https://static-cdn.tarteel.ai/qul/fonts/surah-names/v4/surah-name-v4.woff']){ try{ const r=await fetch(src,{cf:{cacheTtl:2592000}}); if(r.ok){ const b=await r.arrayBuffer(); if(b.byteLength>1000){ res=new Response(b,{headers:{'Content-Type':src.endsWith('.ttf')?'font/ttf':src.endsWith('.woff')?'font/woff':'font/woff2','Cache-Control':'public, max-age=31536000, immutable'}}); break; } } }catch(e){} }
      if(!res) return new Response('font not found',{status:502});
    }else if(t==='chapters'){
      const j=await (await fetch('https://api.quran.com/api/v4/chapters?language=ar')).json();
      res=J({ok:true,c:j.chapters.map(c=>({n:c.id,name:c.name_arabic,p:c.pages,c:c.verses_count,t:c.revelation_place==='makkah'?'مكية':'مدنية'}))});
    }else return J({ok:false},false);
  }catch(e){ return J({ok:false,err:String(e)},false); }
  ctx.waitUntil(cache.put(key,res.clone()));
  return res;
}
