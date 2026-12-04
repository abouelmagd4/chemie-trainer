/* Allgemeinwissen – „ثقافة كل يوم“: 5 Karten + Quiz, Wiederholung alter Fragen. Braucht WI_DAYS, WI_CATS, optional MT + DE. */
(function(){
const DAYS = window.WI_DAYS||[], CATS = window.WI_CATS||{};
const IV=[1,3,7,16,35,80];
const esc = s => String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const today = () => { const d=new Date(); return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'); };
const dayStart = () => { const d=new Date(); d.setHours(0,0,0,0); return d.getTime(); };
const shuffle = a => { a=a.slice(); for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]} return a; };
const app = () => (window.MT&&MT.app) || document.getElementById('app');
const KEY='wi_v1';
const blank=()=>({done:{}, qs:{}, days:[], ok:0, n:0});
let S=blank(); try{ S=Object.assign(blank(), JSON.parse(localStorage.getItem(KEY)||'{}')); }catch(e){}
function save(){ try{ localStorage.setItem(KEY,JSON.stringify(S)); }catch(e){} if(window.MT&&MT.save) MT.save(); }
function merge(r){ if(!r) return;
  Object.entries(r.done||{}).forEach(([k,v])=>{ if(!S.done[k]) S.done[k]=v; });
  Object.entries(r.qs||{}).forEach(([k,v])=>{ if(!S.qs[k]||(v.t||0)>(S.qs[k].t||0)) S.qs[k]=v; });
  (r.days||[]).forEach(d=>{ if(!S.days.includes(d)) S.days.push(d); }); S.days.sort();
  S.ok=Math.max(S.ok,r.ok||0); S.n=Math.max(S.n,r.n||0);
  try{ localStorage.setItem(KEY,JSON.stringify(S)); }catch(e){} }
const nDone = () => Object.keys(S.done).length;
const nextIdx = () => { for(let i=0;i<DAYS.length;i++) if(!S.done[i]) return i; return -1; };
const doneToday = () => Object.values(S.done).includes(today());
const left = () => DAYS.length - nDone();
function streak(){ let n=0; const d=new Date(); d.setHours(12); if(!S.days.includes(today())) d.setDate(d.getDate()-1);
  for(;;){ const k=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'); if(S.days.includes(k)){n++; d.setDate(d.getDate()-1);} else break; } return n; }
const qid = (di,ci) => di+'_'+ci;
const card = id => { const [di,ci]=id.split('_').map(Number); return DAYS[di]&&DAYS[di][ci]; };
const dueQs = () => Object.entries(S.qs).filter(([k,v])=>v.d<=Date.now()&&card(k)).map(([k])=>k);

const CSS=`.wi-cat{display:inline-flex;align-items:center;gap:6px;font:700 13px Inter;padding:5px 12px;border-radius:999px;color:#fff}
.wi-card{background:var(--card);border:1px solid var(--line);border-radius:22px;padding:22px;display:grid;gap:14px}
.wi-card h2{margin:0;font:700 clamp(22px,5.4vw,28px)/1.35 Amiri,serif;direction:rtl;text-align:right}
.wi-txt{font:19px/1.85 Amiri,serif;direction:rtl;text-align:right}
.wi-src{font:600 13px Inter;color:var(--mute);direction:rtl;text-align:right}
.wi-de{display:flex;align-items:center;gap:10px;background:var(--bg);border:1px solid var(--line);border-radius:14px;padding:10px 12px}
.wi-de .t{flex:1}.wi-de .t b{font-size:18px}.wi-de .t small{display:block;color:var(--mute);font-family:Amiri,serif;font-size:16px}
.wi-dots{display:flex;gap:6px;justify-content:center;margin:12px 0}.wi-dots i{width:9px;height:9px;border-radius:50%;background:var(--line)}.wi-dots i.on{background:var(--blue)}
.wi-q{font:700 21px/1.6 Amiri,serif;direction:rtl;text-align:right}
.wi-o{display:block;width:100%;direction:rtl;text-align:right;border:2px solid var(--line);background:var(--bg);border-radius:14px;padding:12px 16px;font:18px Amiri,serif;min-height:54px;margin-top:8px;color:var(--ink)}
.wi-o.ok{border-color:var(--ok);background:var(--okbg)}.wi-o.bad{border-color:var(--bad);background:var(--badbg)}
.wi-cats{display:flex;gap:6px;flex-wrap:wrap;direction:rtl}
.tile.wi-tile{grid-column:1/-1;min-height:0;background:radial-gradient(90% 120% at 0% 0%,rgba(242,181,68,.2),transparent 60%),linear-gradient(135deg,#0f5e63,#0e3d55)!important;border-color:rgba(242,181,68,.35)!important;color:#fff;padding:16px 18px}
.tile.wi-tile .no{color:#cfe8ea}.tile.wi-tile .nm{font:700 22px/1.2 Amiri,serif;color:#fff}.tile.wi-tile .sb,.tile.wi-tile .meta{direction:rtl;text-align:right}.tile.wi-tile .sb{color:#e1f1f2;font-family:Amiri,serif;font-size:16px}.tile.wi-tile .meta{color:#f2b544;font-weight:600}`;
function css(){ if(window.DE&&DE.css) DE.css(); if(document.getElementById('wiCss')) return; const s=document.createElement('style'); s.id='wiCss'; s.textContent=CSS; document.head.appendChild(s); }
const catChip = k => { const c=CATS[k]||{n:k,s:'',c:'#555'}; return `<span class="wi-cat" style="background:${c.c}">${c.s} ${esc(c.n)}</span>`; };
const say = t => { if(window.DE&&DE.say) DE.say(t); };
const toast = m => { if(window.DE&&DE.toast) DE.toast(m); };
function header(title,sub,back){ return `<header class="band top"><div class="wrap"><button class="ghost" id="wiBack" style="background:transparent;color:#fff;border-color:rgba(255,255,255,.4)">← ${esc(back)}</button><h1 style="margin-top:14px;font-family:Amiri,serif">${title}</h1>${sub||''}</div></header>`; }

let view='home', ss=null, arc=null;
function go(v){ view=v; window.scrollTo(0,0); draw(); }
function draw(){ css(); ({home, card:cardView, quiz:quizView, end:endView, arch:archView})[view](); }

function home(){
  const ni=nextIdx(), dt=doneToday(), st=streak(), due=dueQs().length;
  app().innerHTML = header('ثقافة كل يوم', `<p style="color:#dfe5fb;margin:0;font-family:Amiri,serif;font-size:19px">15 دقيقة: 5 معلومات جديدة + كويز – طب، دول، إسلام، رياضة، وعلوم</p>
     <div class="de-hero"><span>🔥 <b>${st}</b> يوم ورا بعض</span><span>·</span><span>📚 <b>${nDone()}</b> يوم خلصته</span><span>·</span><span>✓ <b>${S.n?Math.round(S.ok/S.n*100):0}%</b> صح</span></div>`, 'Alle Fächer')
  + `<section class="band" style="padding-top:20px"><div class="de-wrap">
    ${ni<0?`<div class="de-panel"><b>خلصت كل الأيام المتاحة 🎉</b><div class="de-ar">أيام جديدة بتتضاف كل أسبوع – ارجع بكرة أو بعده.</div></div>`
     :`<div class="de-panel de-cta" style="direction:rtl"><div style="text-align:right"><b style="font-family:Amiri,serif;font-size:22px">${dt?'خلصت جرعة النهارده ✓':'جرعة النهارده جاهزة'}</b>
        <div class="wi-cats" style="margin-top:8px">${DAYS[ni].map(c=>catChip(c[0])).join('')}</div>
        <div style="color:var(--mute);font-family:Amiri,serif;font-size:16px;margin-top:6px">${dt?'تقدر تاخد يوم زيادة لو عايز – أو ترجعلنا بكرة.':'5 كروت (حوالي 8 دقايق) + كويز'+(due?' + '+Math.min(due,3)+' أسئلة مراجعة':'')}</div></div>
        <button class="de-btn ${dt?'sec':'gold'}" id="wiGo">${dt?'يوم زيادة':'ابدأ'}</button></div>`}
    ${left()<=5&&left()>0?`<p class="de-ar" style="font-size:15px">فاضل ${left()} أيام جاهزة – أيام جديدة بتتضاف كل أسبوع.</p>`:''}
    ${nDone()?`<div class="de-sec" style="direction:rtl;text-align:right"><h2 style="font-family:Amiri,serif">اللي اتعلمته</h2><p style="font-family:Amiri,serif">ارجع لأي يوم واقراه تاني</p></div>
      <div class="de-panel">${Object.keys(S.done).map(Number).sort((a,b)=>b-a).map(i=>`<button class="de-gl" data-arc="${i}" style="direction:rtl;text-align:right;justify-content:flex-start"><span style="flex:1;font-family:Amiri,serif;font-size:17px">اليوم ${i+1}: ${esc(DAYS[i][0][1])} …</span><span class="de-tag">${esc(S.done[i])}</span></button>`).join('')}</div>`:''}
  </div></section>`;
  const a=app(); a.querySelector('#wiBack').onclick=close;
  const g=a.querySelector('#wiGo'); if(g) g.onclick=()=>{ ss={di:ni, i:0, review:shuffle(dueQs()).slice(0,3)}; go('card'); };
  a.querySelectorAll('[data-arc]').forEach(b=>b.onclick=()=>{ arc=+b.dataset.arc; go('arch'); });
}
function cardHTML(c){
  const de=c[4], src=c[5];
  return `<div class="wi-card"><div style="display:flex;justify-content:flex-end">${catChip(c[0])}</div>
    <h2>${esc(c[1])}</h2><div class="wi-txt">${esc(c[2])}</div>${src?`<div class="wi-src">📖 ${esc(src)}</div>`:''}
    <div class="wi-de"><button class="de-spk" data-say="${esc((de[0]?de[0]+' ':'')+de[1])}" aria-label="Anhören"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M11 5 6 9H2v6h4l5 4z"/><path d="M15.5 8.5a5 5 0 0 1 0 7M19 5a10 10 0 0 1 0 14"/></svg></button>
      <span class="t"><b>${de[0]?`<span class="de-art-${de[0]}">${de[0]}</span> `:''}${esc(de[1])}</b><small>${esc(de[2])}</small></span>
      ${window.DE&&DE.addWord?`<button class="de-btn sec" style="min-height:44px;padding:8px 14px" data-addw="1">＋ Trainer</button>`:''}</div></div>`;
}
function bindCard(c){ const a=app();
  a.querySelectorAll('[data-say]').forEach(b=>b.onclick=()=>say(b.dataset.say));
  const ad=a.querySelector('[data-addw]'); if(ad) ad.onclick=()=>{ const ok=DE.addWord(c[4][0],c[4][1],c[4][2]); toast(ok?'„'+c[4][1]+'“ ist jetzt in „Meine Wörter“ ⭐':'Schon im Trainer'); };
}
function cardView(){
  const day=DAYS[ss.di], c=day[ss.i];
  app().innerHTML = `<div class="de-top"><div class="row"><button class="de-x" id="wx" aria-label="Beenden">✕</button><div class="de-prog"><i style="width:${ss.i/(day.length+1)*100}%"></i></div><b>${ss.i+1} / ${day.length}</b></div></div>
   <section class="band" style="padding-top:18px"><div class="de-wrap">${cardHTML(c)}
    <div class="wi-dots">${day.map((x,k)=>`<i class="${k<=ss.i?'on':''}"></i>`).join('')}</div>
    <div style="display:flex;gap:10px;justify-content:space-between">${ss.i?'<button class="de-btn sec" id="wp">→ اللي قبلها</button>':'<span></span>'}<button class="de-btn" id="wn">${ss.i+1<day.length?'التالية ←':'يلا الكويز ←'}</button></div>
   </div></section>`;
  bindCard(c);
  const a=app(); a.querySelector('#wx').onclick=()=>{ ss=null; go('home'); };
  const p=a.querySelector('#wp'); if(p) p.onclick=()=>{ ss.i--; draw(); };
  a.querySelector('#wn').onclick=()=>{ if(ss.i+1<day.length){ ss.i++; draw(); } else { startQuiz(); } };
}
function startQuiz(){
  const ids = DAYS[ss.di].map((c,k)=>qid(ss.di,k)).concat(ss.review.filter(id=>!id.startsWith(ss.di+'_')));
  ss.q = ids.map(id=>{ const c=card(id); return {id, c, rev:!id.startsWith(ss.di+'_'), o:shuffle(c[3].slice(1).map((t,k)=>({t,ok:k===0})))}; });
  ss.qi=0; ss.pick=null; ss.right=0; go('quiz');
}
function quizView(){
  const q=ss.q[ss.qi], p=ss.pick;
  app().innerHTML = `<div class="de-top"><div class="row"><button class="de-x" id="wx" aria-label="Beenden">✕</button><div class="de-prog"><i style="width:${ss.qi/ss.q.length*100}%;background:#f2b544"></i></div><b>${ss.qi+1} / ${ss.q.length}</b></div></div>
   <section class="band" style="padding-top:18px"><div class="de-wrap">
    <div style="display:flex;justify-content:flex-end;gap:6px">${q.rev?'<span class="de-tag">🔁 مراجعة</span>':''}${catChip(q.c[0])}</div>
    <p class="wi-q">${esc(q.c[3][0])}</p>
    ${q.o.map((o,k)=>`<button class="wi-o ${p!==null?(o.ok?'ok':(k===p?'bad':'')):''}" data-o="${k}" ${p!==null?'disabled':''}>${esc(o.t)}</button>`).join('')}
    ${p!==null?`<div class="de-panel" style="margin-top:14px;direction:rtl;text-align:right"><b style="font-family:Amiri,serif;font-size:19px">${q.o[p].ok?'✓ صح!':'✗ الإجابة: '+esc(q.o.find(o=>o.ok).t)}</b><div class="wi-txt" style="font-size:16px;color:var(--mute)">${esc(q.c[1])}</div></div>
      <div style="display:flex;justify-content:flex-start;margin-top:14px"><button class="de-btn" id="wn">${ss.qi+1<ss.q.length?'التالي ←':'النتيجة'}</button></div>`:''}
   </div></section>`;
  const a=app(); a.querySelector('#wx').onclick=()=>{ ss=null; go('home'); };
  a.querySelectorAll('[data-o]').forEach(b=>b.onclick=()=>{ ss.pick=+b.dataset.o; const ok=q.o[ss.pick].ok; if(ok) ss.right++;
    const prev=S.qs[q.id], lv=ok?Math.min(((prev||{}).b||0)+1,IV.length-1):0;
    S.qs[q.id]={b:lv, d:dayStart()+IV[ok?lv:0]*864e5, t:Date.now()}; S.n++; if(ok) S.ok++; draw(); });
  const n=a.querySelector('#wn'); if(n) n.onclick=()=>{ if(ss.qi+1<ss.q.length){ ss.qi++; ss.pick=null; draw(); } else finish(); };
}
function finish(){ S.done[ss.di]=today(); if(!S.days.includes(today())){ S.days.push(today()); S.days.sort(); } save(); go('end'); }
function endView(){
  const st=streak();
  app().innerHTML = `<section class="band"><div class="de-wrap" style="text-align:center">
    <div style="font-size:54px">🌟</div><h2 style="font-family:Amiri,serif;font-size:30px;margin:6px 0">${ss.right} من ${ss.q.length} صح</h2>
    <p class="de-ar" style="text-align:center">🔥 ${st} يوم ورا بعض. المعلومات اللي غلطت فيها هترجعلك في كويز بكرة.</p>
    <div style="display:flex;gap:10px;justify-content:center;margin-top:16px"><button class="de-btn sec" id="b1">رجوع</button>${nextIdx()>=0?'<button class="de-btn" id="b2">يوم زيادة</button>':''}</div>
  </div></section>`;
  ss=null; const a=app();
  a.querySelector('#b1').onclick=()=>go('home');
  const b2=a.querySelector('#b2'); if(b2) b2.onclick=()=>{ ss={di:nextIdx(), i:0, review:[]}; go('card'); };
}
function archView(){
  const day=DAYS[arc];
  app().innerHTML = header('اليوم '+(arc+1), `<p style="color:#dfe5fb;margin:0">${esc(S.done[arc]||'')}</p>`, 'ثقافة كل يوم')
   + `<section class="band" style="padding-top:20px"><div class="de-wrap" style="display:grid;gap:14px">${day.map(cardHTML).join('')}</div></section>`;
  const a=app(); a.querySelector('#wiBack').onclick=()=>go('home');
  a.querySelectorAll('[data-say]').forEach(b=>b.onclick=()=>say(b.dataset.say));
  a.querySelectorAll('[data-addw]').forEach((b,k)=>b.onclick=()=>{ const c=day[k]; const ok=DE.addWord(c[4][0],c[4][1],c[4][2]); toast(ok?'„'+c[4][1]+'“ ⭐':'Schon im Trainer'); });
}

function open(){ WI.on=true; go('home'); }
function close(){ WI.on=false; ss=null; if(window.MT&&MT.back) MT.back(); }
function render(){ if(['card','quiz','end'].includes(view)) return; draw(); }
function tile(){ css(); const ni=nextIdx(), st=streak();
  return `<button class="tile wi-tile" data-wi="1"><span class="no">Neu · Allgemeinwissen · 15 Min</span><span class="nm">🌍 ثقافة كل يوم</span><span class="sb">5 معلومات مثيرة كل يوم: طب، دول، إسلام، رياضة، علوم + كويز</span><span class="meta">${doneToday()?'✓ النهارده خلص':'⏰ جرعة النهارده مستنياك'}${st?' · 🔥 '+st:''}${ni<0?' · أيام جديدة جاية':''}</span></button>`; }
window.WI={on:false, open, close, render, tile, get:()=>S, merge};
})();
