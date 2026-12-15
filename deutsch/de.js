/* Deutsch-Trainer – eigenständiges Modul. Braucht nur window.DE_DATA und optional window.MT
   (Brücke zur Hauptseite: app-Element, Speichern in der Cloud, Zurück). Später als eigene Seite nutzbar. */
(function(){
const D = window.DE_DATA;
const LV = ['A1','A2','B1','B2','C1'];
const IV = [0,1,3,7,16,35,80];           // Tage bis zur nächsten Wiederholung je Stufe
const NEW_PER_DAY = 15;
const esc = s => String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const hsh = t => { let h=5381; for(const ch of String(t)) h=((h*33)^ch.charCodeAt(0))>>>0; return h.toString(36); };
const today = () => { const d=new Date(); return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'); };
const dayStart = () => { const d=new Date(); d.setHours(0,0,0,0); return d.getTime(); };
const shuffle = a => { a=a.slice(); for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]} return a; };
const app = () => (window.MT&&MT.app) || document.getElementById('app');

/* ---------- Karten vorbereiten ---------- */
const CARDS = []; const BYDECK = {};
const MYDECK = {id:'my', name:'Meine Wörter', ar:'كلماتي', sym:'⭐'};
const getDeck = id => id==='my' ? MYDECK : D.decks.find(d=>d.id===id);
function buildCards(){ CARDS.length=0; Object.keys(BYDECK).forEach(k=>delete BYDECK[k]);
  D.decks.forEach(dk => { BYDECK[dk.id] = dk.w.map(w => { const c={id:'de_'+hsh(dk.id+'|'+w[1]),deck:dk.id,art:w[0],w:w[1],pl:w[2],ar:w[3],ex:w[4]||'',exAr:w[5]||'',lat:w[6]||''}; CARDS.push(c); return c; }); });
  BYDECK.my = (S.my||[]).filter(m=>!m.del).map(m => { const c={id:m.id,deck:'my',art:m.art||'',w:m.w,pl:m.pl||'',ar:m.ar||'',ex:m.ex||'',exAr:'',lat:'',src:m.src||''}; CARDS.push(c); return c; });
}
const full = c => (c.art&&c.art!=='s'&&c.art!=='pl'?c.art+' ':'')+c.w;

/* ---------- Speicher ---------- */
const KEY = 'de_v1';
const blank = () => ({lvl:null, test:null, box:{}, days:[], chk:{}, gram:{}, nd:{d:'',n:0}, dir:'de', my:[], best:0, wr:[], draft:{}, an:{}, sp:{n:0,d:'',today:0}});
let S = blank();
try { S = Object.assign(blank(), JSON.parse(localStorage.getItem(KEY)||'{}')); } catch(e) {}
buildCards();
function save(){ try{ localStorage.setItem(KEY, JSON.stringify(S)); }catch(e){} if(window.MT&&MT.save) MT.save(); }
function merge(r){
  if(!r) return;
  Object.entries(r.box||{}).forEach(([k,v])=>{ if(!S.box[k]||(v.t||0)>(S.box[k].t||0)) S.box[k]=v; });
  (r.days||[]).forEach(d=>{ if(!S.days.includes(d)) S.days.push(d); }); S.days.sort();
  Object.entries(r.chk||{}).forEach(([d,o])=>{ S.chk[d]=Object.assign({},o,S.chk[d]||{}); });
  Object.entries(r.gram||{}).forEach(([k,v])=>{ if(v) S.gram[k]=v; });
  if(r.test&&(!S.test||r.test.d>S.test.d)){ S.test=r.test; S.lvl=r.lvl; }
  if(r.nd&&r.nd.d===S.nd.d) S.nd.n=Math.max(S.nd.n,r.nd.n); else if(r.nd&&r.nd.d>S.nd.d) S.nd=r.nd;
  (r.my||[]).forEach(m=>{ const i=S.my.findIndex(x=>x.id===m.id); if(i<0) S.my.push(m); else if((m.t||0)>(S.my[i].t||0)) S.my[i]=m; });
  S.best=Math.max(S.best||0,r.best||0);
  (r.wr||[]).forEach(w=>{ if(!S.wr.some(x=>x.id===w.id)) S.wr.push(w); }); S.wr.sort((a,b)=>a.d-b.d);
  Object.entries(r.an||{}).forEach(([k,v])=>{ if(!S.an[k]||v.best>S.an[k].best) S.an[k]=v; });
  if(r.sp){ S.sp.n=Math.max(S.sp.n||0,r.sp.n||0); if(r.sp.d===S.sp.d) S.sp.today=Math.max(S.sp.today||0,r.sp.today||0); else if((r.sp.d||'')>(S.sp.d||'')){ S.sp.d=r.sp.d; S.sp.today=r.sp.today; } }
  buildCards();
  try{ localStorage.setItem(KEY, JSON.stringify(S)); }catch(e){}
}
function markDay(){ const t=today(); if(!S.days.includes(t)){ S.days.push(t); S.days.sort(); } }
function streak(){ let n=0; const d=new Date(); d.setHours(12); if(!S.days.includes(today())) d.setDate(d.getDate()-1);
  for(;;){ const k=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'); if(S.days.includes(k)){n++; d.setDate(d.getDate()-1);} else break; } return n; }

/* ---------- Wiederholung (Spaced Repetition) ---------- */
const isNew = c => !S.box[c.id];
const isDue = c => S.box[c.id] && S.box[c.id].d <= Date.now();
const known = c => S.box[c.id] && S.box[c.id].b >= 3;
const newLeft = () => S.nd.d===today() ? Math.max(0, NEW_PER_DAY-S.nd.n) : NEW_PER_DAY;
const dueAll = () => CARDS.filter(isDue).length;

/* ---------- Aussprache ---------- */
let voice=null;
function pickVoice(){ try{ const vs=speechSynthesis.getVoices(); voice = vs.find(v=>/^de(-|_)DE/i.test(v.lang)) || vs.find(v=>/^de/i.test(v.lang)) || null; }catch(e){} }
try{ pickVoice(); speechSynthesis.onvoiceschanged = pickVoice; }catch(e){}
function say(t,o){ try{ speechSynthesis.cancel(); const u=new SpeechSynthesisUtterance(t); u.lang='de-DE'; if(voice) u.voice=voice; u.rate=(o&&o.rate)||.88; if(o&&o.pitch) u.pitch=o.pitch; if(o&&o.end) u.onend=o.end; speechSynthesis.speak(u); }catch(e){} }
const spk = (t,lbl) => `<button class="de-spk" data-say="${esc(t)}" aria-label="${esc(lbl||'Anhören')}"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M11 5 6 9H2v6h4l5 4z"/><path d="M15.5 8.5a5 5 0 0 1 0 7M19 5a10 10 0 0 1 0 14"/></svg></button>`;
const bindSay = () => app().querySelectorAll('[data-say]').forEach(b=>b.onclick=e=>{e.stopPropagation(); say(b.dataset.say);});

/* ---------- Stil ---------- */
const CSS = `
.de-art-der{color:light-dark(#1d4ed8,#7ea6ff)}.de-art-die{color:light-dark(#c0262d,#ff8a8a)}.de-art-das{color:light-dark(#127a3c,#5fd394)}
.de-lv{display:flex;gap:6px;flex-wrap:wrap;margin:10px 0 4px}
.de-lv span{font:700 13px Inter;padding:5px 11px;border-radius:999px;background:rgba(255,255,255,.1);color:#cdd6f5}
.de-lv span.done{color:#f2b544}.de-lv span.cur{background:#f2b544;color:#1b2a6b}
.de-hero{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-top:8px;color:#dfe5fb;font-size:15px}
.de-hero b{color:#f2b544}
.de-sec{margin:24px 0 10px}.de-sec h2{margin:0 0 2px;font-size:22px}.de-sec p{margin:0;color:var(--mute)}
.de-today{display:grid;gap:8px}
.de-chk{display:flex;align-items:center;gap:12px;padding:12px 14px;border:1.5px solid var(--line);border-radius:14px;background:var(--card);cursor:pointer;min-height:56px;text-align:left;width:100%}
.de-chk .bx{width:26px;height:26px;border-radius:8px;border:2px solid var(--line);flex:none;display:grid;place-items:center;font-weight:800;color:#fff}
.de-chk.on .bx{background:var(--ok);border-color:var(--ok)}
.de-chk.on .tt{text-decoration:line-through;opacity:.65}
.de-chk .tt{flex:1;font-weight:600}.de-chk .tt small{display:block;font-weight:400;color:var(--mute)}
.de-chk .go{font-size:13px;font-weight:700;color:var(--blue);white-space:nowrap}
.de-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}
.de-t{border:2px solid var(--line);background:var(--bg);border-radius:14px;padding:12px;min-height:118px;display:flex;flex-direction:column;gap:2px;text-align:left}
.de-t:hover{border-color:var(--blue)}
.de-t .s{font-size:28px;line-height:1.1}.de-t .n{font-weight:700;font-size:16px}.de-t .a{font-family:Amiri,serif;font-size:16px;color:var(--mute);direction:rtl;text-align:right}
.de-t .m{margin-top:auto;font-size:13px;color:var(--mute)}
.de-panel{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:16px 18px}
.de-panel+.de-panel{margin-top:12px}
.de-ar{font-family:Amiri,serif;direction:rtl;text-align:right;font-size:18px;color:var(--mute);line-height:1.5}
.de-cta{display:flex;align-items:center;gap:14px;flex-wrap:wrap;justify-content:space-between}
.de-btn{border:0;background:var(--blue);color:#fff;border-radius:999px;padding:12px 20px;font-weight:700;min-height:46px}
.de-btn.gold{background:#f2b544;color:#2a1d02}
.de-btn.sec{background:var(--card);color:var(--ink);border:1.5px solid var(--line)}
.de-btn:disabled{opacity:.45}
.de-spk{border:0;background:var(--blue);color:#fff;width:44px;height:44px;border-radius:50%;display:inline-grid;place-items:center;flex:none}
.de-wrap{max-width:760px;margin:0 auto}
.de-card{background:var(--card);border:1px solid var(--line);border-radius:22px;padding:22px;min-height:320px;display:flex;flex-direction:column;gap:12px;cursor:pointer}
.de-card .w{font:700 clamp(28px,7vw,40px)/1.15 'Playfair Display',Georgia,serif}
.de-card .pl{color:var(--mute);font-size:15px}
.de-card .big-ar{font-family:Amiri,serif;font-size:30px;direction:rtl;text-align:right;color:var(--blue)}
.de-ex{background:light-dark(#fff6db,#2a2412);border-radius:14px;padding:12px 14px;display:flex;gap:10px;align-items:flex-start}
.de-ex .tx{flex:1}.de-ex .tx div{font-size:16px;line-height:1.45}
.de-tag{display:inline-block;font:600 12px Inter;padding:3px 9px;border-radius:999px;background:var(--bg);border:1px solid var(--line);color:var(--mute)}
.de-rate{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin-top:12px}
.de-rate button{border:0;border-radius:14px;min-height:60px;font-weight:700;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px}
.de-rate button small{font-weight:500;font-size:12px;opacity:.85}
.de-r1{background:var(--badbg);color:var(--bad)}.de-r2{background:light-dark(#fff1d6,#33280f);color:light-dark(#8a5a00,#f6c77a)}.de-r3{background:var(--okbg);color:var(--ok)}.de-r4{background:#f2b544;color:#2a1d02}
.de-prog{height:8px;border-radius:99px;background:var(--line);overflow:hidden;flex:1}.de-prog i{display:block;height:100%;background:var(--blue)}
.de-top{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--line);padding:10px max(5vw,16px)}
.de-top .row{display:flex;align-items:center;gap:12px;max-width:760px;margin:0 auto}
.de-x{border:1.5px solid var(--line);background:var(--card);border-radius:12px;min-width:44px;min-height:44px;font-weight:700}
.de-opt{display:block;width:100%;text-align:left;border:2px solid var(--line);background:var(--bg);border-radius:14px;padding:14px 16px;font-size:17px;min-height:54px;margin-top:8px}
.de-opt.ok{border-color:var(--ok);background:var(--okbg)}.de-opt.bad{border-color:var(--bad);background:var(--badbg)}
.de-q{font:600 clamp(20px,4.6vw,26px)/1.35 Inter}
.de-res{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin:14px 0}
.de-res div{background:var(--bg);border:1px solid var(--line);border-radius:12px;padding:10px;text-align:center}
.de-res b{display:block;font-size:20px}
.de-step{display:flex;gap:10px;padding:10px 0;border-top:1px solid var(--line)}
.de-step:first-of-type{border-top:0}
.de-step .n{flex:none;width:26px;height:26px;border-radius:50%;background:var(--blue);color:#fff;display:grid;place-items:center;font:700 13px Inter}
.de-link{display:flex;gap:12px;align-items:center;padding:12px 14px;border:1.5px solid var(--line);border-radius:14px;background:var(--bg);text-decoration:none;color:var(--ink);margin-top:8px}
.de-link:hover{border-color:var(--blue)}
.de-link .t{flex:1}.de-link .t b{display:block}.de-link .t small{color:var(--mute)}
.de-gl{display:flex;align-items:center;gap:10px;width:100%;text-align:left;border:0;border-top:1px solid var(--line);background:none;padding:10px 2px;min-height:46px;font-size:15px}
.de-gl:first-child{border-top:0}
.de-gl .bx{width:22px;height:22px;border-radius:6px;border:2px solid var(--line);flex:none;display:grid;place-items:center;color:#fff;font-size:13px;font-weight:800}
.de-gl.on .bx{background:var(--ok);border-color:var(--ok)}
.de-wl{display:flex;align-items:center;gap:10px;padding:10px 0;border-top:1px solid var(--line)}
.de-wl:first-child{border-top:0}
.de-wl .t{flex:1}.de-wl .t b{font-size:16px}.de-wl .t small{display:block;color:var(--mute)}
.de-dot{width:10px;height:10px;border-radius:50%;flex:none;background:var(--line)}.de-dot.k{background:var(--ok)}.de-dot.l{background:#f2b544}
.de-seg{display:inline-flex;border:1.5px solid var(--line);border-radius:999px;overflow:hidden}
.de-seg button{border:0;background:none;padding:8px 14px;min-height:40px;font-weight:600;color:var(--mute)}
.de-seg button.on{background:var(--blue);color:#fff}
.tile.de-tile{grid-column:1/-1;min-height:0;background:radial-gradient(90% 120% at 100% 0%,rgba(242,181,68,.18),transparent 60%),linear-gradient(135deg,#22348a,#141f55)!important;border-color:rgba(242,181,68,.35)!important;color:#fff;padding:16px 18px}
.tile.de-tile .no{color:#cdd6f5}.tile.de-tile .nm{font:700 22px/1.2 'Playfair Display',Georgia,serif;color:#fff}.tile.de-tile .sb{color:#dfe5fb}
.tile.de-tile .meta{color:#f2b544;font-weight:600}
`;
function css(){ if(document.getElementById('deCss')) return; const s=document.createElement('style'); s.id='deCss'; s.textContent=CSS+CSS2; document.head.appendChild(s); }

/* ---------- Kopf ---------- */
function lvBar(){ const i=S.lvl?LV.indexOf(S.lvl):-1;
  return `<div class="de-lv">${LV.map((l,k)=>`<span class="${k<i?'done':k===i?'cur':''}">${k<i?'✓ ':''}${l}</span>`).join('')}<span class="${''}">🩺 Medizin</span></div>`; }
function header(title, sub, back){
  return `<header class="band top"><div class="wrap">
   <button class="ghost" id="deBack" style="background:transparent;color:#fff;border-color:rgba(255,255,255,.4)">← ${esc(back||'Deutsch')}</button>
   <h1 style="margin-top:14px">${title}</h1>${sub||''}</div></header>`; }

let view='home', arg=null;
let timer=null, rec=null;
function stopAll(){ clearInterval(timer); timer=null; try{ rec&&rec.abort(); }catch(e){} rec=null; }
function go(v,a){ stopAll(); view=v; arg=a; window.scrollTo(0,0); draw(); }
function draw(){ css(); try{ speechSynthesis.cancel(); }catch(e){}
  ({home, test:testView, decks, deck:deckView, fc:fcView, skill:skillView, plan:planView, speak:speakView, game:gameView, anam:anamView, write:writeView})[view]();
  bindSay(); }

/* ---------- Startseite ---------- */
const PLAN_ITEMS = [
  {k:'vok', t:'Vokabeln', s:'fällige Karten + bis zu 15 neue · ca. 10 Min', go:'decks'},
  {k:'spr', t:'5 Minuten laut sprechen', s:'Sprechtraining mit Mikrofon · 5 Sätze', go:'speak'},
  {k:'hoe', t:'Hören: 1 Folge „Nicos Weg“', s:'erst mit, dann ohne Untertitel · ca. 10 Min', go:'skill:hoeren'},
  {k:'gra', t:'Grammatik: 1 Thema', s:'nächstes Thema aus dem Fahrplan · ca. 10 Min', go:'skill:grammatik'},
];
function home(){
  const chk=S.chk[today()]||{}, due=dueAll(), nl=newLeft(), st=streak();
  const nextG = (()=>{ for(const g of D.gram) for(const t of g.t) if(!S.gram[g.lv+'|'+t]) return g.lv+': '+t; return null; })();
  app().innerHTML = header('Deutsch', `<p style="color:#dfe5fb;margin:0">Von A1 bis C1 – und Deutsch für den Arztberuf · <span style="font-family:Amiri,serif">من A1 لحد C1 ولغة الدكتور</span></p>
    ${lvBar()}<div class="de-hero"><span>🔥 <b>${st}</b> ${st===1?'Tag':'Tage'} am Stück</span><span>·</span><span>🃏 <b>${due}</b> fällig</span><span>·</span><span>Niveau: <b>${S.lvl||'noch offen'}</b></span></div>`, 'Alle Fächer')
  + `<section class="band" style="padding-top:20px"><div class="de-wrap">
    ${S.test?'':`<div class="de-panel de-cta"><div><b style="font-size:18px">Starte mit dem Einstufungstest</b><div style="color:var(--mute)">30 Fragen · ca. 15 Min · zeigt, bei welchem Grammatik-Niveau du anfängst</div><div class="de-ar">اختبار قصير يحدد مستواك عشان نبدأ من المكان الصح</div></div><button class="de-btn gold" id="deTest">Test starten</button></div>`}
    <div class="de-sec"><h2>Heute</h2><p>Ca. 35 Minuten – bis zu den Klausuren reicht das völlig. <span class="de-ar" style="font-size:16px">لحد امتحانات فبراير كفاية كده</span></p></div>
    <div class="de-today">${PLAN_ITEMS.map(p=>`<div class="de-chk ${chk[p.k]?'on':''}" data-chk="${p.k}" role="checkbox" aria-checked="${!!chk[p.k]}" tabindex="0"><span class="bx">${chk[p.k]?'✓':''}</span><span class="tt">${esc(p.t)}<small>${p.k==='vok'?`${due} fällig · ${nl} neue frei`:p.k==='gra'&&nextG?'Nächstes: '+esc(nextG):esc(p.s)}</small></span><button class="go" data-go="${p.go}" style="border:0;background:none;min-height:44px">Öffnen ›</button></div>`).join('')}</div>
    <div class="de-sec"><h2>Trainieren</h2><p>Jede Fertigkeit mit genauem Plan und den besten kostenlosen Quellen.</p></div>
    <div class="de-grid">
      <button class="de-t" data-go="decks"><span class="s">🃏</span><span class="n">Vokabeltrainer</span><span class="a">الكلمات</span><span class="m">${CARDS.filter(known).length} / ${CARDS.length} sicher</span></button>
      ${D.skills.map(s=>`<button class="de-t" data-go="skill:${s.id}"><span class="s">${s.sym}</span><span class="n">${esc(s.name)}</span><span class="a">${esc(s.ar)}</span><span class="m">${s.gram?Object.values(S.gram).filter(Boolean).length+' / '+D.gram.reduce((a,g)=>a+g.t.length,0)+' Themen':s.steps.length+(s.steps.length===1?' Stufe · ':' Stufen · ')+s.links.length+(s.links.length===1?' Quelle':' Quellen')}</span></button>`).join('')}
      <button class="de-t" data-go="speak"><span class="s">🎤</span><span class="n">Sprechtraining</span><span class="a">اتكلم والموقع يسمعك</span><span class="m">${S.sp.n||0} Sätze gesprochen</span></button>
      <button class="de-t" data-go="game"><span class="s">⚡</span><span class="n">der · die · das</span><span class="a">لعبة الأدوات</span><span class="m">Rekord: ${S.best||0}</span></button>
      <button class="de-t" data-go="anam"><span class="s">🧑‍⚕️</span><span class="n">Anamnese-Simulator</span><span class="a">كشف على مريض</span><span class="m">${D.cases.length} Fälle</span></button>
      <button class="de-t" data-go="write"><span class="s">📝</span><span class="n">Schreibwerkstatt</span><span class="a">اكتب وصحّح</span><span class="m">${S.wr.length} Texte</span></button>
      <button class="de-t" data-go="plan"><span class="s">🗺️</span><span class="n">Dein Weg bis C1</span><span class="a">الخطة كاملة</span><span class="m">Phasen & Ziele</span></button>
      <button class="de-t" data-go="test"><span class="s">🎯</span><span class="n">Einstufungstest</span><span class="a">تحديد المستوى</span><span class="m">${S.test?'Letztes Ergebnis: '+(S.lvl||'unter A1'):'noch nicht gemacht'}</span></button>
    </div>
    <div class="de-panel" style="margin-top:20px"><b>⭐ Wörter aus deinen Fach-Fragen</b><div style="color:var(--mute)">Markiere in einer Chemie-, Anatomie- oder Bio-Frage ein Wort (lange drücken) und tippe unten auf „＋ Zum Deutsch-Trainer“. Für ganze Vorlesungen: schick sie Claude.</div><div class="de-ar">علّم على أي كلمة في أسئلة المواد ودوس «＋» – تتضاف لكلماتك.</div></div>
  </div></section>`;
  const a=app();
  a.querySelector('#deBack').onclick=close;
  const t=a.querySelector('#deTest'); if(t) t.onclick=()=>go('test');
  a.querySelectorAll('[data-chk]').forEach(el=>{ const tog=()=>{ const d=today(); S.chk[d]=S.chk[d]||{}; S.chk[d][el.dataset.chk]=!S.chk[d][el.dataset.chk]; if(Object.values(S.chk[d]).some(Boolean)) markDay(); save(); home(); bindSay(); }; el.onclick=tog; el.onkeydown=e=>{ if(e.key===' '||e.key==='Enter'){e.preventDefault();tog();} }; });
  a.querySelectorAll('[data-go]').forEach(b=>b.onclick=e=>{ e.stopPropagation(); const [v,x]=b.dataset.go.split(':'); go(v,x); });
}

/* ---------- Einstufungstest ---------- */
let ts=null;
function testView(){
  if(!ts){ ts={i:0, ans:[], qs:D.test.map(q=>({lv:q[0],q:q[1],o:shuffle(q[2].map((t,k)=>({t,ok:k===q[3]}))),x:q[4]})), pick:null}; }
  if(ts.i>=ts.qs.length) return testResult();
  const q=ts.qs[ts.i], p=ts.pick;
  app().innerHTML = `<div class="de-top"><div class="row"><button class="de-x" id="tx" aria-label="Test abbrechen">✕</button><div class="de-prog"><i style="width:${ts.i/ts.qs.length*100}%"></i></div><b>${ts.i+1} / ${ts.qs.length}</b></div></div>
  <section class="band" style="padding-top:20px"><div class="de-wrap">
    <span class="de-tag">Einstufungstest · Grammatik</span>
    <p class="de-q" style="margin:14px 0 6px">${esc(q.q)}</p>
    ${q.o.map((o,k)=>`<button class="de-opt ${p!==null?(o.ok?'ok':(k===p?'bad':'')):''}" data-o="${k}" ${p!==null?'disabled':''}>${esc(o.t)}</button>`).join('')}
    ${p!==null?`<div class="de-panel" style="margin-top:14px"><b>${q.o[p].ok?'✓ Richtig':'✗ Richtig ist: '+esc(q.o.find(o=>o.ok).t)}</b><div class="de-ar">${esc(q.x)}</div></div>
      <div style="margin-top:14px;display:flex;justify-content:flex-end"><button class="de-btn" id="tn">${ts.i+1<ts.qs.length?'Weiter':'Ergebnis'}</button></div>`
     :`<p style="color:var(--mute);margin-top:14px">Weißt du es nicht? Lieber raten als nachschauen – sonst stimmt das Ergebnis nicht. <span class="de-ar" style="font-size:15px">خمّن لو مش عارف</span></p>`}
  </div></section>`;
  const a=app();
  a.querySelector('#tx').onclick=()=>{ ts=null; go('home'); };
  a.querySelectorAll('[data-o]').forEach(b=>b.onclick=()=>{ ts.pick=+b.dataset.o; ts.ans[ts.i]=q.o[ts.pick].ok; testView(); });
  const n=a.querySelector('#tn'); if(n){ n.onclick=()=>{ ts.i++; ts.pick=null; window.scrollTo(0,0); testView(); }; n.focus(); }
}
function testResult(){
  const per={}; LV.slice(0,4).forEach(l=>per[l]={r:0,n:0});
  ts.qs.forEach((q,i)=>{ per[q.lv].n++; if(ts.ans[i]) per[q.lv].r++; });
  const need={A1:6,A2:6,B1:6,B2:5}; let lvl=null;
  for(const l of ['A1','A2','B1','B2']){ if(per[l].r>=need[l]) lvl=l; else break; }
  const start = lvl ? (LV[LV.indexOf(lvl)+1]||'C1') : 'A1';
  S.lvl=lvl; S.test={d:Date.now(), per}; markDay();
  // Grammatik-Themen der bestandenen Stufen als „kann ich“ markieren
  if(lvl) D.gram.forEach(g=>{ if(LV.indexOf(g.lv)<=LV.indexOf(lvl)) g.t.forEach(t=>{ if(S.gram[g.lv+'|'+t]===undefined) S.gram[g.lv+'|'+t]=true; }); });
  save();
  const total=ts.ans.filter(Boolean).length;
  app().innerHTML = header('Dein Ergebnis', `<p style="color:#dfe5fb;margin:0">${total} von ${ts.qs.length} richtig</p>`, 'Deutsch')
  + `<section class="band" style="padding-top:20px"><div class="de-wrap"><div class="de-panel">
     <div class="de-res">${Object.entries(per).map(([l,v])=>`<div><span class="de-tag">${l}</span><b style="color:${v.r>=need[l]?'var(--ok)':'var(--bad)'}">${v.r}/${v.n}</b></div>`).join('')}</div>
     <p style="font-size:18px;margin:6px 0"><b>Grammatik-Niveau: ${lvl?lvl+' sicher':'A1 noch nicht sicher'}</b></p>
     <p style="margin:0">Du startest den Grammatik-Fahrplan bei <b>${start}</b>. Themen von bestandenen Stufen sind schon abgehakt – du kannst sie jederzeit wieder öffnen.</p>
     <div class="de-ar" style="margin-top:8px">هنبدأ القواعد من ${start}. الكلام عندك أضعف من القواعد، فركّز كل يوم على الـ 5 دقايق كلام.</div>
     <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:16px"><button class="de-btn" id="rG">Zum Grammatik-Fahrplan</button><button class="de-btn sec" id="rH">Zur Übersicht</button></div>
   </div></div></section>`;
  ts=null;
  const a=app(); a.querySelector('#deBack').onclick=()=>go('home');
  a.querySelector('#rG').onclick=()=>go('skill','grammatik'); a.querySelector('#rH').onclick=()=>go('home');
}

/* ---------- Vokabeltrainer: Stapel ---------- */
function decks(){
  const nl=newLeft();
  app().innerHTML = header('Vokabeltrainer', `<p style="color:#dfe5fb;margin:0">${dueAll()} fällig · ${nl} neue Karten heute frei · ${CARDS.filter(known).length} / ${CARDS.length} sicher</p>`, 'Deutsch')
  + `<section class="band" style="padding-top:20px"><div class="de-wrap">
    <div class="de-panel de-cta"><div><b>Richtung</b><div style="color:var(--mute);font-size:14px">Arabisch → Deutsch trainiert das aktive Sprechen (mit Artikel!).</div></div>
      <div class="de-seg" role="group" aria-label="Lernrichtung"><button data-dir="de" class="${S.dir==='de'?'on':''}">DE → AR</button><button data-dir="ar" class="${S.dir==='ar'?'on':''}">AR → DE</button></div></div>
    <div style="display:flex;gap:10px;flex-wrap:wrap;margin:14px 0"><button class="de-btn gold" id="all" ${dueAll()||nl?'':'disabled'}>Alles Fällige lernen</button></div>
    <p style="color:var(--mute);font-size:14px;margin:0 0 6px"><span class="de-art-der"><b>der</b></span> = blau · <span class="de-art-die"><b>die</b></span> = rot · <span class="de-art-das"><b>das</b></span> = grün</p>
    <div class="de-panel" style="border-color:#14b8a6"><div class="de-cta"><div><b style="font-size:17px">💪 Deutsch stärken – Wortschatz aus den Vorlesungen</b> <span class="de-ar" style="display:inline;font-size:16px">تقوية اللغة</span><div style="color:var(--mute);font-size:14px">112 Alltagswörter aus Anatomie (Vorlesung 1–14) mit Beispielsatz · als Karten unten oder als PDF</div></div><a class="de-btn sec" href="pdf/Deutsch_staerken_Wortschatz_aus_den_Vorlesungen.pdf" target="_blank" rel="noopener" style="text-decoration:none">📄 PDF</a></div></div>
    ${D.decks.map(dk=>{ const cs=BYDECK[dk.id], du=cs.filter(isDue).length, nw=cs.filter(isNew).length, kn=cs.filter(known).length;
      return `<div class="de-panel"><div class="de-cta"><div><b style="font-size:17px">${dk.sym} ${esc(dk.name)}</b> <span class="de-ar" style="display:inline;font-size:16px">${esc(dk.ar)}</span>
        <div style="color:var(--mute);font-size:14px">${cs.length} Karten · ${du} fällig · ${nw} neu · ${kn} sicher</div></div>
        <div style="display:flex;gap:8px"><button class="de-btn sec" data-list="${dk.id}">Liste</button><button class="de-btn" data-learn="${dk.id}" ${du||(nw&&nl)?'':'disabled'}>Lernen</button></div></div></div>`; }).join('')}
    ${BYDECK.my.length?(()=>{ const cs=BYDECK.my, du=cs.filter(isDue).length, nw=cs.filter(isNew).length; return `<div class="de-panel" style="border-color:#f2b544"><div class="de-cta"><div><b style="font-size:17px">⭐ Meine Wörter</b> <span class="de-ar" style="display:inline;font-size:16px">كلماتي</span><div style="color:var(--mute);font-size:14px">${cs.length} Karten · ${du} fällig · ${nw} neu · aus deinen Fach-Fragen</div></div><div style="display:flex;gap:8px"><button class="de-btn sec" data-list="my">Liste</button><button class="de-btn" data-learn="my" ${du||(nw&&nl)?'':'disabled'}>Lernen</button></div></div></div>`; })()
     :`<div class="de-panel" style="border-style:dashed"><b>⭐ Meine Wörter</b><div style="color:var(--mute);font-size:14px">Noch leer – markiere in einer Fach-Frage ein Wort und tippe auf „＋ Zum Deutsch-Trainer“.</div></div>`}
  </div></section>`;
  const a=app();
  a.querySelector('#deBack').onclick=()=>go('home');
  a.querySelectorAll('[data-dir]').forEach(b=>b.onclick=()=>{ S.dir=b.dataset.dir; save(); decks(); });
  a.querySelector('#all').onclick=()=>startFc(null);
  a.querySelectorAll('[data-learn]').forEach(b=>b.onclick=()=>startFc(b.dataset.learn));
  a.querySelectorAll('[data-list]').forEach(b=>b.onclick=()=>go('deck',b.dataset.list));
}
function deckView(){
  const dk=getDeck(arg), cs=BYDECK[arg];
  app().innerHTML = header(`${dk.sym} ${esc(dk.name)}`, `<p style="color:#dfe5fb;margin:0;font-family:Amiri,serif;font-size:19px">${esc(dk.ar)}</p>`, 'Vokabeltrainer')
  + `<section class="band" style="padding-top:20px"><div class="de-wrap"><div class="de-panel">
    ${cs.map(c=>`<div class="de-wl"><span class="de-dot ${known(c)?'k':S.box[c.id]?'l':''}" title="${known(c)?'sicher':S.box[c.id]?'in Arbeit':'neu'}"></span>
      <span class="t">${artHTML(c)}${c.pl&&c.art!=='s'?` <small style="display:inline">· ${esc(c.pl)}</small>`:''}<small>${c.ar?esc(c.ar):'<i>Bedeutung fehlt</i>'}${c.lat?' · '+esc(c.lat):''}</small></span>${arg==='my'?`<button class="de-btn sec" style="min-height:44px;padding:8px 14px" data-edit="${c.id}">Bearbeiten</button>`:''}${spk(full(c))}</div>`).join('')||'<p style="color:var(--mute)">Noch keine Wörter.</p>'}
  </div><p style="color:var(--mute);font-size:14px">🟢 sicher · 🟡 in Arbeit · ⚪ neu</p></div></section>`;
  app().querySelector('#deBack').onclick=()=>go('decks');
  app().querySelectorAll('[data-edit]').forEach(b=>b.onclick=()=>{ const m=S.my.find(x=>x.id===b.dataset.edit); if(m) sheet(m); });
}
const artHTML = c => c.art==='s' ? `<b>${esc(c.w)}</b>` : (c.art&&c.art!=='pl' ? `<b class="de-art-${c.art}">${c.art}</b> <b>${esc(c.w)}</b>` : `<b>${esc(c.w)}</b>`);

/* ---------- Vokabeltrainer: Lernen ---------- */
let fc=null;
function startFc(deck){
  const pool = deck?BYDECK[deck]:CARDS;
  const due = shuffle(pool.filter(isDue));
  const nw = pool.filter(isNew).slice(0, newLeft());
  const q = due.concat(nw); if(!q.length) return;
  fc={deck, q, total:q.length, flip:false, done:0, again:0}; go('fc');
}
function ivLabel(c,r){ const b=(S.box[c.id]||{}).b||0; const nb=r===1?0:r===2?Math.max(1,b):r===3?Math.min(b+1,6):Math.min(b+2,6);
  if(r===1) return 'gleich'; const d=r===2&&b<=1?1:IV[nb]; return d===1?'1 Tag':d+' Tage'; }
function fcView(){
  if(!fc||!fc.q.length) return fcEnd();
  const c=fc.q[0], fl=fc.flip, deAr=S.dir==='de';
  const front = deAr
    ? `<div style="display:flex;align-items:center;gap:10px"><div class="w" style="flex:1">${artHTML(c)}</div>${spk(full(c))}</div>${c.art!=='s'&&c.pl?`<div class="pl">${c.art===''||c.pl[0]==='('?'':'Plural: '}${esc(c.pl)}</div>`:''}`
    : `<div class="big-ar">${esc(c.ar||'(ohne Bedeutung – '+c.w.slice(0,2)+'…)')}</div><div class="pl">${c.art==='s'?'Wie sagst du das auf Deutsch?':c.art?'Wort mit Artikel?':'Verb / Adjektiv?'}</div>`;
  const back = deAr
    ? (c.ar?`<div class="big-ar">${esc(c.ar)}</div>`:`<div><a class="de-btn sec" style="display:inline-block;text-decoration:none" href="${trUrl(c.w)}" target="_blank" rel="noopener">Bedeutung nachschlagen ↗</a></div>`)
    : `<div style="display:flex;align-items:center;gap:10px"><div class="w" style="flex:1">${artHTML(c)}</div>${spk(full(c))}</div>${c.art!=='s'&&c.pl?`<div class="pl">${esc(c.pl)}</div>`:''}`;
  app().innerHTML = `<div class="de-top"><div class="row"><button class="de-x" id="fx" aria-label="Beenden">✕</button><div class="de-prog"><i style="width:${fc.done/fc.total*100}%"></i></div><b>${Math.min(fc.done+1,fc.total)} / ${fc.total}</b></div></div>
  <section class="band" style="padding-top:18px"><div class="de-wrap">
    <div class="de-card" id="deCard" role="button" tabindex="0" aria-label="Karte umdrehen">
      <div style="display:flex;gap:6px;flex-wrap:wrap"><span class="de-tag">${esc(getDeck(c.deck).name)}</span>${isNew(c)?'<span class="de-tag" style="color:#8a5a00">neu</span>':''}${c.lat&&fl?`<span class="de-tag">Fachbegriff: ${esc(c.lat)}</span>`:''}</div>
      ${front}
      ${fl?`<div style="height:1px;background:var(--line)"></div>${back}${c.ex?`<div class="de-ex"><div class="tx"><div>${esc(c.ex)}</div><div class="de-ar" style="font-size:16px">${esc(c.exAr)}</div></div>${spk(c.ex,'Beispielsatz anhören')}</div>`:''}`
          :`<div style="margin-top:auto;color:var(--mute);font-size:14px;text-align:center">Tippen oder Leertaste = Antwort zeigen</div>`}
    </div>
    ${fl?`<div class="de-rate">${[['de-r1','Nochmal'],['de-r2','Schwer'],['de-r3','Gut'],['de-r4','Leicht']].map(([k,l],i)=>`<button class="${k}" data-r="${i+1}">${l}<small>${ivLabel(c,i+1)}</small></button>`).join('')}</div>
        <p style="color:var(--mute);font-size:13px;text-align:center">Tasten 1–4 · Sprich das Wort laut nach, bevor du bewertest.</p>`
       :`<div style="margin-top:12px"><button class="de-btn" id="sh" style="width:100%">Antwort zeigen</button></div>`}
  </div></section>`;
  const a=app();
  a.querySelector('#deCard').onclick=()=>{ fc.flip=!fc.flip; draw(); };
  const sh=a.querySelector('#sh'); if(sh) sh.onclick=()=>{ fc.flip=true; draw(); };
  a.querySelectorAll('[data-r]').forEach(b=>b.onclick=()=>rate(+b.dataset.r));
  a.querySelector('#fx').onclick=()=>{ fc=null; go('decks'); };
  if(fl && deAr===false) say(full(c));
}
function rate(r){
  const c=fc.q.shift(), now=Date.now(), was=S.box[c.id];
  if(!was){ if(S.nd.d!==today()) S.nd={d:today(),n:0}; S.nd.n++; }
  const b=(was||{}).b||0;
  if(r===1){ S.box[c.id]={b:0,d:now,t:now}; fc.q.splice(Math.min(3,fc.q.length),0,c); fc.again++; }
  else { const nb=r===2?Math.max(1,b):r===3?Math.min(b+1,6):Math.min(b+2,6); const days=r===2&&b<=1?1:IV[nb];
    S.box[c.id]={b:nb,d:dayStart()+days*864e5,t:now}; fc.done++; }
  markDay(); const d=today(); S.chk[d]=S.chk[d]||{}; save(); fc.flip=false; draw();
}
function fcEnd(){
  const d=today(); S.chk[d]=S.chk[d]||{}; S.chk[d].vok=true; markDay(); save();
  app().innerHTML = `<section class="band"><div class="de-wrap" style="text-align:center">
    <div style="font-size:54px">🎉</div><h2>Runde geschafft!</h2>
    <p style="color:var(--mute);font-size:16px">${fc?fc.total:0} Karten · ${fc?fc.again:0}× „Nochmal“ · sicher insgesamt: ${CARDS.filter(known).length} / ${CARDS.length}</p>
    <p class="de-ar" style="text-align:center">الكروت هترجعلك بعد 1، 3، 7، 16 يوم… كل ما تعرفها أكتر، بتبعد أكتر.</p>
    <div style="display:flex;gap:10px;justify-content:center;margin-top:16px"><button class="de-btn sec" id="b1">Zum Trainer</button><button class="de-btn" id="b2">Zur Übersicht</button></div>
  </div></section>`;
  fc=null;
  app().querySelector('#b1').onclick=()=>go('decks'); app().querySelector('#b2').onclick=()=>go('home');
}
document.addEventListener('keydown',e=>{
  if(!DE.on||view!=='fc'||!fc||!document.getElementById('deCard')) return;
  if(e.code==='Space'){ e.preventDefault(); fc.flip=!fc.flip; draw(); }
  else if(fc.flip&&/^[1-4]$/.test(e.key)) rate(+e.key);
});

/* ---------- Fertigkeit ---------- */
function skillView(){
  const s=D.skills.find(x=>x.id===arg);
  const steps = s.steps.map(([lv,items])=>`<div class="de-panel"><b style="font-size:17px">${esc(lv)}</b>${items.map((it,i)=>`<div class="de-step"><span class="n">${i+1}</span><div style="flex:1">${esc(it[0])}<div class="de-ar" style="font-size:16px">${esc(it[1])}</div></div></div>`).join('')}</div>`).join('');
  const gram = s.gram ? `<div class="de-sec"><h2>Fahrplan A1 → C1</h2><p>Hake ab, was du sicher kannst. In Phase 2 kommt zu jedem Thema eine eigene Lektion mit Übungen. <span class="de-ar" style="font-size:15px">علّم على اللي انت متأكد منه</span></p></div>`
     + D.gram.map(g=>{ const n=g.t.filter(t=>S.gram[g.lv+'|'+t]).length; return `<div class="de-panel"><div class="de-cta"><b style="font-size:17px">${g.lv}</b><span class="de-tag">${n} / ${g.t.length}</span></div>${g.t.map(t=>{ const on=!!S.gram[g.lv+'|'+t]; return `<button class="de-gl ${on?'on':''}" data-g="${esc(g.lv+'|'+t)}" aria-pressed="${on}"><span class="bx">${on?'✓':''}</span><span>${esc(t)}</span></button>`; }).join('')}</div>`; }).join('') : '';
  const links = `<div class="de-sec"><h2>Quellen</h2><p>Alle kostenlos.</p></div>` + s.links.map(([n,u,lv,dsc])=>`<a class="de-link" href="${esc(u)}" target="_blank" rel="noopener"><span class="t"><b>${esc(n)}</b><small>${esc(dsc)}</small></span><span class="de-tag">${esc(lv)}</span><span aria-hidden="true">↗</span></a>`).join('');
  app().innerHTML = header(`${s.sym} ${esc(s.name)}`, `<p style="color:#dfe5fb;margin:0;font-family:Amiri,serif;font-size:19px">${esc(s.ar)}</p>`, 'Deutsch')
   + `<section class="band" style="padding-top:20px"><div class="de-wrap"><div class="de-sec" style="margin-top:0"><h2>Was du genau machst</h2><p>Dein Niveau: ${S.lvl||'noch nicht getestet'} – nimm die passende Stufe.</p></div>${steps}${gram}${links}</div></section>`;
  const a=app(); a.querySelector('#deBack').onclick=()=>go('home');
  a.querySelectorAll('[data-g]').forEach(b=>b.onclick=()=>{ const k=b.dataset.g; S.gram[k]=!S.gram[k]; save(); const y=window.scrollY; skillView(); window.scrollTo(0,y); });
}

/* ---------- Gesamtplan ---------- */
const PHASES = [
 ['Jetzt bis zu den Klausuren (Dez – Feb)','ca. 35 Min / Tag',['Vokabeln + 5 Min Sprechen jeden Tag','Grammatik A1–A2: 1 Thema pro Tag','Wörter aus deinen Vorlesungen – Medizin und Deutsch zusammen'],'الأولوية لامتحاناتك. الألماني 35 دقيقة بس.'],
 ['Semesterferien (Feb – Apr)','1–2 Std / Tag',['Grammatik bis B1 komplett','„Nicos Weg“ B1 durchschauen','Jede Woche Tandem oder Sprachcafé','Am Ende: Goethe-B1-Modelltest'],'الإجازة هي أحسن وقت تعمل فيه قفزة.'],
 ['Sommersemester 2027','ca. 45 Min / Tag',['Studienbegleitender Deutschkurs B2 am ZFA','2× pro Woche Top-Thema, 1 Text pro Woche schreiben','Fachwörter jeder Vorlesung im Trainer'],'كورس الجامعة + كتابة كل أسبوع.'],
 ['Ab Winter 2027/28','ca. 45 Min / Tag',['B2 → C1: Nachrichten, Fachtexte, Präsentationen','Medizin-Deutsch: Anamnese, Aufklärung, Arztbrief','Goethe-C1-Modelltest als Ziel'],'من B2 لـ C1 ولغة الدكتور.'],
];
function planView(){
  app().innerHTML = header('Dein Weg bis C1', `<p style="color:#dfe5fb;margin:0">Grob geplant – wir passen ihn an, sobald du schneller oder langsamer bist.</p>`, 'Deutsch')
  + `<section class="band" style="padding-top:20px"><div class="de-wrap">
   ${PHASES.map(([t,z,its,ar],i)=>`<div class="de-panel"><div class="de-cta"><b style="font-size:17px">${i+1}. ${esc(t)}</b><span class="de-tag">${esc(z)}</span></div>${its.map(x=>`<div class="de-step"><span class="n">✓</span><div>${esc(x)}</div></div>`).join('')}<div class="de-ar" style="font-size:16px">${esc(ar)}</div></div>`).join('')}
   <div class="de-panel"><b>So weißt du, dass es klappt</b><div class="de-step"><span class="n">1</span><div>Einstufungstest alle 2 Monate wiederholen.</div></div><div class="de-step"><span class="n">2</span><div>Am Ende jeder Phase einen Goethe-Modelltest mit Uhr machen.</div></div><div class="de-step"><span class="n">3</span><div>Sprechen: 1 Minute zu einem Thema aufnehmen und alle 4 Wochen vergleichen.</div></div></div>
  </div></section>`;
  app().querySelector('#deBack').onclick=()=>go('home');
}

/* ---------- Hilfen für neue Bereiche ---------- */
const trUrl = w => 'https://translate.google.com/?sl=de&tl=ar&op=translate&text='+encodeURIComponent(w);
const norm = t => String(t).toLowerCase().replace(/ß/g,'ss').replace(/[.,!?;:„“"'’()–\-…]/g,' ').split(/\s+/).filter(Boolean);
function align(target, heard){ // längste gemeinsame Teilfolge → welche Zielwörter wurden gehört
  const a=norm(target), b=norm(heard), n=a.length, m=b.length, L=Array.from({length:n+1},()=>new Array(m+1).fill(0));
  for(let i=n-1;i>=0;i--) for(let j=m-1;j>=0;j--) L[i][j]= a[i]===b[j] ? L[i+1][j+1]+1 : Math.max(L[i+1][j],L[i][j+1]);
  const ok=new Array(n).fill(false); let i=0,j=0; while(i<n&&j<m){ if(a[i]===b[j]){ok[i]=true;i++;j++;} else if(L[i+1][j]>=L[i][j+1]) i++; else j++; }
  return {ok, score: n?Math.round(ok.filter(Boolean).length/n*100):0};
}
const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
const CSS2 = `
.de-mic{width:84px;height:84px;border-radius:50%;border:0;background:#c0262d;color:#fff;display:grid;place-items:center;box-shadow:0 8px 24px rgba(192,38,45,.35)}
.de-mic.on{animation:dePulse 1s infinite}
@keyframes dePulse{0%{box-shadow:0 0 0 0 rgba(192,38,45,.55)}100%{box-shadow:0 0 0 22px rgba(192,38,45,0)}}
.de-words{font:600 clamp(22px,5.4vw,30px)/1.45 Inter}
.de-words span{padding:0 2px;border-radius:6px}
.de-words .ok{color:var(--ok)}.de-words .no{color:var(--bad);text-decoration:underline wavy}
.de-game{font:700 clamp(36px,10vw,56px)/1.1 'Playfair Display',Georgia,serif;text-align:center;padding:30px 10px}
.de-abtn{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.de-abtn button{min-height:76px;border-radius:18px;border:3px solid transparent;font:800 26px Inter;color:#fff}
.de-abtn .der{background:#1d4ed8}.de-abtn .die{background:#c0262d}.de-abtn .das{background:#127a3c}
.de-abtn button.hit{border-color:#f2b544;transform:scale(1.04)}.de-abtn button.miss{opacity:.35}
.de-chat{display:flex;flex-direction:column;gap:10px}
.de-b{max-width:88%;padding:10px 14px;border-radius:16px;line-height:1.45}
.de-b.me{align-self:flex-end;background:var(--blue);color:#fff;border-bottom-right-radius:4px}
.de-b.pt{align-self:flex-start;background:var(--card);border:1px solid var(--line);border-bottom-left-radius:4px}
.de-b .de-ar{font-size:15px;color:inherit;opacity:.8}
.de-ta{width:100%;min-height:220px;border:2px solid var(--line);border-radius:14px;padding:12px;font:16px/1.5 Inter;background:var(--bg);color:var(--ink);resize:vertical}
.de-chips{display:flex;gap:8px;overflow-x:auto;padding-bottom:4px}
.de-chips button{flex:none;border:1.5px solid var(--line);background:var(--card);border-radius:999px;padding:8px 14px;min-height:42px;font-weight:600}
.de-chips button.on{background:var(--blue);color:#fff;border-color:var(--blue)}
#deAdd{position:fixed;left:50%;bottom:calc(18px + env(safe-area-inset-bottom));transform:translateX(-50%);z-index:9998;border:0;border-radius:999px;background:#f2b544;color:#2a1d02;font:700 15px Inter;padding:12px 18px;min-height:48px;box-shadow:0 8px 24px rgba(0,0,0,.25);max-width:92vw;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#deSheet{position:fixed;inset:0;z-index:9999;background:rgba(10,14,30,.55);display:flex;align-items:flex-end;justify-content:center}
#deSheet .in{background:var(--bg);color:var(--ink);width:100%;max-width:520px;border-radius:22px 22px 0 0;padding:18px 18px calc(18px + env(safe-area-inset-bottom));display:grid;gap:12px}
#deSheet input{width:100%;border:2px solid var(--line);border-radius:12px;padding:12px;font:16px Inter;background:var(--bg);color:var(--ink);min-height:48px}
#deSheet label{font-weight:600;font-size:14px;color:var(--mute)}
.de-toast{position:fixed;left:50%;top:18px;transform:translateX(-50%);z-index:10000;background:#127a3c;color:#fff;padding:10px 16px;border-radius:999px;font-weight:600;box-shadow:0 6px 20px rgba(0,0,0,.2)}
`;

/* ---------- Sprechtraining ---------- */
let sp=null;
function speakPool(){
  const fromSent = BYDECK.saetze||[];
  const seenEx = CARDS.filter(c=>c.ex&&c.art!=='s'&&S.box[c.id]);
  const ex = seenEx.length>=8 ? seenEx : CARDS.filter(c=>c.ex&&c.art!=='s'&&c.deck!=='my');
  return shuffle(fromSent.map(c=>({t:c.w,ar:c.ar})).concat(shuffle(ex).slice(0,20).map(c=>({t:c.ex,ar:c.exAr}))));
}
function speakView(){
  if(!sp) sp={q:speakPool(), i:0, res:null, heard:'', live:'', n:0, sum:0};
  const it=sp.q[sp.i%sp.q.length], r=sp.res;
  const words = it.t.split(/\s+/);
  const wordsHTML = r ? (()=>{ let k=0; return words.map(w=>{ const nw=norm(w).length; let ok=true; for(let x=0;x<nw;x++){ if(!r.ok[k+x]) ok=false; } k+=nw; return `<span class="${nw?(ok?'ok':'no'):''}">${esc(w)}</span>`; }).join(' '); })() : esc(it.t);
  app().innerHTML = header('🎤 Sprechtraining', `<p style="color:#dfe5fb;margin:0">Hör zu, sprich nach – der Browser hört mit. Heute: <b style="color:#f2b544">${S.sp.d===today()?S.sp.today:0}</b> / 5 Sätze</p>`, 'Deutsch')
  + `<section class="band" style="padding-top:20px"><div class="de-wrap">
    <div class="de-panel" style="display:grid;gap:12px">
      <div class="de-words">${wordsHTML}</div>
      <div class="de-ar">${esc(it.ar)}</div>
      <div style="display:flex;gap:10px;flex-wrap:wrap"><button class="de-btn sec" id="l1">🔊 Anhören</button><button class="de-btn sec" id="l2">🐢 Langsam</button></div>
    </div>
    ${SR?`<div style="display:grid;place-items:center;gap:10px;margin:22px 0">
      <button class="de-mic ${rec?'on':''}" id="mic" aria-label="${rec?'Aufnahme stoppen':'Sprechen'}"><svg viewBox="0 0 24 24" width="36" height="36" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 10a7 7 0 0 0 14 0M12 17v4"/></svg></button>
      <span style="color:var(--mute)">${rec?'Ich höre zu … sprich jetzt':'Tippen und den Satz laut sagen'}</span>
      ${sp.live?`<span style="color:var(--mute);font-style:italic">${esc(sp.live)}</span>`:''}
    </div>`:`<div class="de-panel" style="margin:16px 0"><b>Spracherkennung wird hier nicht unterstützt.</b><div style="color:var(--mute)">Öffne die Seite in Safari oder Chrome (nicht als Home-Bildschirm-App). Bis dahin: anhören, laut nachsprechen und selbst bewerten.</div><div class="de-ar">لو مش شغالة: افتح الموقع من سفاري نفسه. لحد كده اسمع وقول وقيّم نفسك.</div>
      <div style="display:flex;gap:10px;margin-top:10px"><button class="de-btn sec" id="self0">Nochmal üben</button><button class="de-btn" id="self1">Klang gut ✓</button></div></div>`}
    ${r?`<div class="de-panel"><div class="de-cta"><b style="font-size:22px;color:${r.score>=80?'var(--ok)':r.score>=50?'#b7791f':'var(--bad)'}">${r.score} %</b><span style="color:var(--mute)">${r.score>=80?'Sehr gut verstanden!':r.score>=50?'Fast – die roten Wörter nochmal.':'Nochmal langsam und deutlich.'}</span></div>
       <div style="color:var(--mute);margin-top:6px">Gehört: „${esc(sp.heard||'–')}“</div>
       <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:12px"><button class="de-btn sec" id="again">Nochmal</button><button class="de-btn" id="next">Nächster Satz</button></div></div>`
      :`<div style="display:flex;justify-content:flex-end"><button class="de-btn sec" id="skip">Überspringen</button></div>`}
    <p style="color:var(--mute);font-size:13px">Tipp: Wenn ein Wort immer rot bleibt, hör es dir mit 🐢 an und sprich es 3× nach. Die Erkennung ist nicht perfekt – deutlich sprechen hilft mehr als schnell.</p>
  </div></section>`;
  const a=app();
  a.querySelector('#deBack').onclick=()=>{ sp=null; go('home'); };
  a.querySelector('#l1').onclick=()=>say(it.t); a.querySelector('#l2').onclick=()=>say(it.t,{rate:.6});
  const mic=a.querySelector('#mic'); if(mic) mic.onclick=()=>rec?stopRec():startRec(it);
  const nx=()=>{ sp.i++; sp.res=null; sp.heard=''; sp.live=''; draw(); };
  const n=a.querySelector('#next'); if(n) n.onclick=nx;
  const sk=a.querySelector('#skip'); if(sk) sk.onclick=nx;
  const ag=a.querySelector('#again'); if(ag) ag.onclick=()=>{ sp.res=null; sp.heard=''; sp.live=''; draw(); };
  const s0=a.querySelector('#self0'); if(s0) s0.onclick=()=>say(it.t,{rate:.6});
  const s1=a.querySelector('#self1'); if(s1) s1.onclick=()=>{ countSpoken(); nx(); };
}
function countSpoken(){ const t=today(); if(S.sp.d!==t){ S.sp.d=t; S.sp.today=0; } S.sp.today++; S.sp.n=(S.sp.n||0)+1; markDay(); if(S.sp.today>=5){ S.chk[t]=S.chk[t]||{}; S.chk[t].spr=true; } save(); }
function startRec(it){
  try{ speechSynthesis.cancel(); }catch(e){}
  const r=new SR(); r.lang='de-DE'; r.interimResults=true; r.maxAlternatives=3; r.continuous=false;
  let finals=[]; sp.live='';
  r.onresult=e=>{ let live=''; finals=[]; for(let i=0;i<e.results.length;i++){ const res=e.results[i]; if(res.isFinal){ for(let k=0;k<res.length;k++) finals.push(res[k].transcript); } else live+=res[0].transcript; } sp.live=live||(finals[0]||''); const el=app().querySelector('.de-mic+span+span'); if(el) el.textContent=sp.live; };
  r.onerror=e=>{ rec=null; sp.live=e.error==='not-allowed'?'Mikrofon blockiert – bitte in den Einstellungen erlauben.':e.error==='no-speech'?'Nichts gehört – nochmal versuchen.':'Fehler: '+e.error; draw(); };
  r.onend=()=>{ if(rec!==r) return; rec=null; const alts=finals.length?finals:(sp.live?[sp.live]:[]);
    if(alts.length){ let best=null,bh=''; alts.forEach(h=>{ const x=align(it.t,h); if(!best||x.score>best.score){best=x;bh=h;} }); sp.res=best; sp.heard=bh; sp.live=''; countSpoken(); }
    draw(); };
  rec=r; try{ r.start(); }catch(e){ rec=null; } draw();
}
function stopRec(){ try{ rec&&rec.stop(); }catch(e){} }

/* ---------- Artikel-Spiel ---------- */
let gm=null;
function gameView(){
  const nouns=CARDS.filter(c=>['der','die','das'].includes(c.art));
  if(!gm||gm.over===undefined) gm={st:'ready'};
  if(gm.st==='ready'){
    app().innerHTML = header('⚡ der · die · das', `<p style="color:#dfe5fb;margin:0">60 Sekunden – so viele Artikel wie möglich. Rekord: <b style="color:#f2b544">${S.best||0}</b></p>`, 'Deutsch')
    + `<section class="band" style="padding-top:20px"><div class="de-wrap" style="text-align:center"><p class="de-ar" style="text-align:center">اختار الأداة الصح بأسرع ما يمكن – ${nouns.length} كلمة</p><button class="de-btn gold" id="go" style="font-size:20px;padding:16px 34px">Start</button></div></section>`;
    app().querySelector('#deBack').onclick=()=>{ gm=null; go('home'); };
    app().querySelector('#go').onclick=()=>{ gm={st:'run', end:Date.now()+60000, score:0, n:0, wrong:[], q:shuffle(nouns), i:0, lock:false, over:false}; draw(); timer=setInterval(()=>{ const b=app().querySelector('#gbar'); const left=gm.end-Date.now(); if(left<=0){ clearInterval(timer); timer=null; gm.st='end'; finishGame(); draw(); } else if(b){ b.style.width=(left/600)+'%'; const t=app().querySelector('#gt'); if(t) t.textContent=Math.ceil(left/1000)+' s'; } },200); };
    return;
  }
  if(gm.st==='end'){
    const w=[...new Map(gm.wrong.map(c=>[c.id,c])).values()];
    app().innerHTML = header('⚡ Ergebnis', `<p style="color:#dfe5fb;margin:0">${gm.score} richtig von ${gm.n}${gm.rec?' · <b style="color:#f2b544">Neuer Rekord!</b>':''}</p>`, 'Deutsch')
    + `<section class="band" style="padding-top:20px"><div class="de-wrap">
      ${w.length?`<div class="de-panel"><b>Diese Artikel nochmal ansehen</b>${w.map(c=>`<div class="de-wl"><span class="t">${artHTML(c)}<small>${esc(c.ar)}</small></span>${spk(full(c))}</div>`).join('')}
        <button class="de-btn" id="rev" style="margin-top:10px">Heute im Vokabeltrainer wiederholen</button></div>`:'<div class="de-panel"><b>Alles richtig! 🎉</b></div>'}
      <div style="display:flex;gap:10px;margin-top:14px"><button class="de-btn gold" id="again">Nochmal spielen</button><button class="de-btn sec" id="home">Übersicht</button></div></div></section>`;
    const a=app(); a.querySelector('#deBack').onclick=()=>{ gm=null; go('home'); };
    a.querySelector('#again').onclick=()=>{ gm={st:'ready'}; draw(); }; a.querySelector('#home').onclick=()=>{ gm=null; go('home'); };
    const rv=a.querySelector('#rev'); if(rv) rv.onclick=()=>{ w.forEach(c=>{ const b=S.box[c.id]; S.box[c.id]={b:b?Math.max(1,b.b-1):1,d:Date.now(),t:Date.now()}; }); save(); toast(w.length+' Wörter sind jetzt fällig'); };
    return;
  }
  const c=gm.q[gm.i%gm.q.length], left=Math.max(0,gm.end-Date.now());
  app().innerHTML = `<div class="de-top"><div class="row"><button class="de-x" id="gx" aria-label="Beenden">✕</button><div class="de-prog"><i id="gbar" style="width:${left/600}%;background:#f2b544"></i></div><b id="gt">${Math.ceil(left/1000)} s</b><b style="margin-left:8px">✓ ${gm.score}</b></div></div>
   <section class="band" style="padding-top:10px"><div class="de-wrap">
    <div class="de-game">${esc(c.w)}</div><div class="de-ar" style="text-align:center;margin-top:-18px;margin-bottom:22px">${esc(c.ar)}</div>
    <div class="de-abtn">${['der','die','das'].map(x=>`<button class="${x} ${gm.fb?(x===c.art?'hit':x===gm.fb?'miss':''):''}" data-a="${x}">${x}</button>`).join('')}</div>
   </div></section>`;
  const a=app();
  a.querySelector('#gx').onclick=()=>{ clearInterval(timer); timer=null; gm=null; go('home'); };
  a.querySelectorAll('[data-a]').forEach(b=>b.onclick=()=>{ if(gm.lock) return; gm.lock=true; gm.n++; const ok=b.dataset.a===c.art; if(ok) gm.score++; else gm.wrong.push(c); gm.fb=b.dataset.a; draw();
    setTimeout(()=>{ if(!gm||gm.st!=='run') return; gm.fb=null; gm.i++; gm.lock=false; draw(); }, ok?260:900); });
}
function finishGame(){ markDay(); if(gm.score>(S.best||0)){ S.best=gm.score; gm.rec=true; } save(); }
document.addEventListener('keydown',e=>{ if(!DE.on||view!=='game'||!gm||gm.st!=='run') return; const m={'1':'der','2':'die','3':'das','ArrowLeft':'der','ArrowDown':'die','ArrowRight':'das'}[e.key]; if(m){ const b=app().querySelector('[data-a="'+m+'"]'); if(b) b.click(); } });

/* ---------- Anamnese-Simulator ---------- */
let an=null;
function anamView(){
  if(!an){
    app().innerHTML = header('🧑‍⚕️ Anamnese-Simulator', `<p style="color:#dfe5fb;margin:0">Du bist der Arzt. Stell die richtigen Fragen in der richtigen Reihenfolge.</p>`, 'Deutsch')
    + `<section class="band" style="padding-top:20px"><div class="de-wrap">
      <div class="de-panel"><b>So geht’s</b><div class="de-step"><span class="n">1</span><div>Wähl die passende nächste Frage und sag sie laut.</div></div><div class="de-step"><span class="n">2</span><div>Der Patient antwortet (mit Ton).</div></div><div class="de-step"><span class="n">3</span><div>Am Ende liest du die Fallvorstellung laut vor – wie bei der Visite.</div></div><div class="de-ar">ده تدريب على ترتيب أسئلة التاريخ المرضي – هيفيدك جدًا بعد B1.</div></div>
      ${D.cases.map(c=>`<button class="de-link" style="width:100%;text-align:left;cursor:pointer" data-case="${c.id}"><span class="t"><b>${esc(c.name)}</b><small>${esc(c.who)} · ${c.steps.length} Schritte${S.an[c.id]?' · Bestes: '+S.an[c.id].best+' %':''}</small></span><span class="de-ar" style="font-size:16px">${esc(c.ar)}</span><span aria-hidden="true">›</span></button>`).join('')}
    </div></section>`;
    app().querySelector('#deBack').onclick=()=>go('home');
    app().querySelectorAll('[data-case]').forEach(b=>b.onclick=()=>{ const c=D.cases.find(x=>x.id===b.dataset.case); an={c, i:0, err:0, log:[], fb:null, ord:c.steps.map(s=>shuffle(s[1].map((o,k)=>k)))}; draw(); });
    return;
  }
  const c=an.c;
  if(an.i>=c.steps.length) return anamEnd();
  const st=c.steps[an.i];
  const opts=an.ord[an.i].map(k=>st[1][k]);
  app().innerHTML = `<div class="de-top"><div class="row"><button class="de-x" id="ax" aria-label="Beenden">✕</button><div class="de-prog"><i style="width:${an.i/c.steps.length*100}%"></i></div><b>${an.i+1} / ${c.steps.length}</b></div></div>
   <section class="band" style="padding-top:16px"><div class="de-wrap">
    <span class="de-tag">${esc(c.name)} · ${esc(c.who)}</span>
    <div class="de-chat" style="margin:14px 0">${an.log.map(l=>`<div class="de-b me">${esc(l[0])}</div><div class="de-b pt">${esc(l[1])}<div class="de-ar">${esc(l[2])}</div></div>`).join('')}</div>
    <div class="de-panel"><b>Schritt: ${esc(st[0])}</b><div style="color:var(--mute);font-size:14px">Welche Frage stellst du jetzt?</div>
      ${opts.map((o,k)=>`<button class="de-opt ${an.fb!==null&&an.fb===k?(o[1]?'ok':'bad'):''}" data-ao="${k}">${esc(o[0])}</button>`).join('')}
      ${an.fb!==null&&!opts[an.fb][1]?`<div class="de-ar" style="margin-top:10px">✗ ${esc(opts[an.fb][2])}</div>`:''}
    </div>
   </div></section>`;
  const a=app();
  a.querySelector('#ax').onclick=()=>{ an=null; draw(); };
  a.querySelectorAll('[data-ao]').forEach(b=>b.onclick=()=>{ const k=+b.dataset.ao, o=opts[k];
    if(!o[1]){ an.err++; an.fb=k; draw(); return; }
    an.log.push([o[0],st[2],st[3]]); an.fb=null; an.i++; draw();
    say(o[0],{rate:.95, end:()=>setTimeout(()=>say(st[2],{rate:.9,pitch:c.sex==='f'?1.25:.8}),250)});
    setTimeout(()=>{ const ch=app().querySelector('.de-chat'); if(ch&&ch.lastElementChild) ch.lastElementChild.scrollIntoView({block:'center',behavior:'smooth'}); },50);
  });
}
function anamEnd(){
  const c=an.c, sc=Math.max(0,Math.round((c.steps.length-an.err)/c.steps.length*100));
  if(!S.an[c.id]||sc>S.an[c.id].best) S.an[c.id]={best:sc,d:Date.now()}; markDay(); save();
  app().innerHTML = header('Fall abgeschlossen', `<p style="color:#dfe5fb;margin:0">${sc} % · ${an.err} ${an.err===1?'Fehler':'Fehler'} bei der Reihenfolge</p>`, 'Simulator')
  + `<section class="band" style="padding-top:20px"><div class="de-wrap">
    <div class="de-panel"><div class="de-cta"><b style="font-size:18px">Fallvorstellung – laut vorlesen</b>${spk(c.report[0],'Fallvorstellung anhören')}</div>
      <p style="line-height:1.6;font-size:16px">${esc(c.report[0])}</p><div class="de-ar">${esc(c.report[1])}</div></div>
    <div class="de-panel"><b>Deine Fragen der Reihe nach</b>${c.steps.map((s,i)=>`<div class="de-step"><span class="n">${i+1}</span><div><b>${esc(s[0])}</b><div style="color:var(--mute)">${esc(s[1].find(o=>o[1])[0])}</div></div></div>`).join('')}</div>
    <div style="display:flex;gap:10px;margin-top:14px"><button class="de-btn" id="re">Nochmal</button><button class="de-btn sec" id="ot">Anderer Fall</button></div>
  </div></section>`;
  const a=app(); a.querySelector('#deBack').onclick=()=>{ an=null; draw(); };
  a.querySelector('#re').onclick=()=>{ an={c, i:0, err:0, log:[], fb:null, ord:c.steps.map(s=>shuffle(s[1].map((o,k)=>k)))}; draw(); };
  a.querySelector('#ot').onclick=()=>{ an=null; draw(); };
}

/* ---------- Schreibwerkstatt ---------- */
let wt=0;
function writeView(){
  const T=D.tasks, t=T[wt], key='t'+wt, txt=S.draft[key]||'';
  const words=(txt.trim().match(/\S+/g)||[]).length;
  app().innerHTML = header('📝 Schreibwerkstatt', `<p style="color:#dfe5fb;margin:0">Schreiben → an Claude schicken → Korrektur mit Erklärung auf Arabisch</p>`, 'Deutsch')
  + `<section class="band" style="padding-top:20px"><div class="de-wrap">
    <div class="de-chips">${T.map((x,i)=>`<button class="${i===wt?'on':''}" data-t="${i}">${esc(x[0])} · ${esc(x[1])}</button>`).join('')}</div>
    <div class="de-panel" style="margin-top:12px"><b>${esc(t[1])}</b> <span class="de-tag">${esc(t[0])}</span><div style="margin-top:4px">${esc(t[2])}</div></div>
    <label for="deTa" style="display:block;margin:14px 0 6px;font-weight:600">Dein Text</label>
    <textarea class="de-ta" id="deTa" lang="de" spellcheck="true" placeholder="Hier auf Deutsch schreiben …">${esc(txt)}</textarea>
    <div style="display:flex;justify-content:space-between;color:var(--mute);font-size:14px;margin-top:4px"><span id="wc">${words} Wörter</span><span>wird automatisch gespeichert</span></div>
    <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:14px">
      <button class="de-btn gold" id="cp">📋 Für Claude kopieren</button>
      <a class="de-btn sec" href="https://claude.ai/new" target="_blank" rel="noopener" style="text-decoration:none;display:inline-flex;align-items:center">Claude öffnen ↗</a>
      <button class="de-btn sec" id="dn">✓ Als fertig speichern</button>
    </div>
    <div class="de-ar" style="margin-top:8px">انسخ، افتح Claude، والصق – هيصحح كل غلطة ويشرحها بالعربي.</div>
    ${S.wr.length?`<div class="de-sec"><h2>Deine Texte</h2><p>${S.wr.length} geschrieben</p></div><div class="de-panel">${S.wr.slice().reverse().slice(0,15).map(w=>`<div class="de-wl"><span class="t"><b>${esc(w.task)}</b><small>${new Date(w.d).toLocaleDateString('de-DE')} · ${w.n} Wörter</small></span></div>`).join('')}</div>`:''}
  </div></section>`;
  const a=app(), ta=a.querySelector('#deTa');
  a.querySelector('#deBack').onclick=()=>go('home');
  a.querySelectorAll('[data-t]').forEach(b=>b.onclick=()=>{ wt=+b.dataset.t; draw(); });
  let deb=null; ta.oninput=()=>{ S.draft[key]=ta.value; a.querySelector('#wc').textContent=((ta.value.trim().match(/\S+/g)||[]).length)+' Wörter'; clearTimeout(deb); deb=setTimeout(save,800); };
  a.querySelector('#cp').onclick=async()=>{ const v=ta.value.trim(); if(!v){ toast('Erst etwas schreiben'); return; }
    const prompt=`Bitte korrigiere meinen deutschen Text. Mein Niveau: ${S.lvl||'A2–B1'}. Aufgabe: ${t[1]} – ${t[2]}\n\nGib mir bitte:\n1) den korrigierten Text\n2) jeden Fehler als Liste: falsch → richtig, mit einer kurzen Erklärung auf Arabisch\n3) zwei Tipps, wie der Text natürlicher klingt\n\nMein Text:\n${v}`;
    try{ await navigator.clipboard.writeText(prompt); toast('Kopiert – jetzt in Claude einfügen'); }catch(e){ ta.value=prompt; ta.select(); toast('Bitte markierten Text kopieren'); } };
  a.querySelector('#dn').onclick=()=>{ const v=ta.value.trim(); if(!v){ toast('Erst etwas schreiben'); return; }
    S.wr.push({id:'w'+Date.now(), d:Date.now(), task:t[1], n:(v.match(/\S+/g)||[]).length}); S.draft[key]=''; markDay(); save(); toast('Gespeichert ✓'); draw(); };
}

/* ---------- Wörter aus Fach-Fragen hinzufügen ---------- */
function toast(m){ const t=document.createElement('div'); t.className='de-toast'; t.textContent=m; t.setAttribute('role','status'); document.body.appendChild(t); setTimeout(()=>t.remove(),2200); }
function sheet(m){
  css(); closeSheet(); hideAdd();
  const isEdit=!!(m&&m.id&&S.my.some(x=>x.id===m.id));
  let w=(m&&m.w)||'', art=(m&&m.art)||'';
  const mm=/^(der|die|das)\s+(.+)$/i.exec(w); if(mm&&!isEdit){ art=mm[1].toLowerCase(); w=mm[2]; }
  const el=document.createElement('div'); el.id='deSheet';
  el.innerHTML=`<div class="in" role="dialog" aria-modal="true" aria-label="Wort speichern">
    <b style="font-size:18px">${isEdit?'Wort bearbeiten':m&&m.only?'📚 Wort zur '+esc(m.lec.label.split(' – ')[0].split(' · ').pop()):'⭐ Zum Deutsch-Trainer'}</b>
    <div><label for="dsW">Wort</label><input id="dsW" value="${esc(w)}" autocomplete="off"></div>
    <div><label>Artikel</label><div class="de-seg" role="group" style="display:flex;width:max-content">${['der','die','das',''].map(x=>`<button data-sa="${x}" class="${x===art?'on':''}">${x||'– kein'}</button>`).join('')}</div></div>
    <div><label for="dsA">Bedeutung auf Arabisch (optional)</label><input id="dsA" dir="rtl" value="${esc((m&&m.ar)||'')}" autocomplete="off"></div>
    ${m&&m.lec&&!isEdit?`<label style="display:flex;gap:10px;align-items:center;font-size:15px;font-weight:600;cursor:pointer"><input type="checkbox" id="dsL" checked style="width:22px;height:22px;flex:none">📚 In „${esc(m.lec.label)}“ speichern</label>`:''}
    <a id="dsT" href="${trUrl(w)}" target="_blank" rel="noopener" style="font-weight:600">Bedeutung nachschlagen ↗</a>
    <div style="display:flex;gap:10px;flex-wrap:wrap">${isEdit?'<button class="de-btn sec" id="dsD" style="color:var(--bad)">Löschen</button>':''}<button class="de-btn sec" id="dsC">Abbrechen</button><button class="de-btn gold" id="dsS" style="flex:1">Speichern</button></div>
  </div>`;
  document.body.appendChild(el);
  const W=el.querySelector('#dsW'), A=el.querySelector('#dsA');
  el.onclick=e=>{ if(e.target===el) closeSheet(); };
  W.oninput=()=>{ el.querySelector('#dsT').href=trUrl(W.value); };
  el.querySelectorAll('[data-sa]').forEach(b=>b.onclick=()=>{ art=b.dataset.sa; el.querySelectorAll('[data-sa]').forEach(x=>x.classList.toggle('on',x===b)); });
  el.querySelector('#dsC').onclick=closeSheet;
  const del=el.querySelector('#dsD'); if(del) del.onclick=()=>{ const x=S.my.find(y=>y.id===m.id); if(x){ x.del=true; x.t=Date.now(); } buildCards(); save(); closeSheet(); toast('Gelöscht'); if(DE.on) draw(); };
  el.querySelector('#dsS').onclick=()=>{ let ww=W.value.trim().replace(/\s+/g,' '); if(!ww){ W.focus(); return; } const pm=/^(der|die|das)\s+(.+)$/i.exec(ww); if(pm){ art=pm[1].toLowerCase(); ww=pm[2]; }
    if(isEdit){ Object.assign(S.my.find(y=>y.id===m.id),{w:ww,art,ar:A.value.trim(),t:Date.now()}); }
    else { const id='my_'+hsh(ww.toLowerCase()); const ex=S.my.find(y=>y.id===id);
      if(ex){ Object.assign(ex,{w:ww,art,ar:A.value.trim()||ex.ar,del:false,t:Date.now()}); } else S.my.push({id,w:ww,art,ar:A.value.trim(),src:(m&&m.src)||'',t:Date.now()}); }
    const L=el.querySelector('#dsL'), toLec=!!(L&&L.checked&&window.lwAdd);
    if(toLec){ if(m.ed&&m.w&&m.w.toLowerCase()!==ww.toLowerCase()){ const LW=JSON.parse(localStorage.getItem('lw')||'{}'), o=(LW[m.lec.key]||[]).find(y=>y.w===m.w); if(o){ o.del=true; o.t=Date.now(); localStorage.setItem('lw',JSON.stringify(LW)); } } lwAdd(m.lec.key,{w:ww,art,ar:A.value.trim()}); }
    buildCards(); save(); closeSheet(); toast(isEdit?'Gespeichert ✓':toLec?'„'+ww+'“ gespeichert 📚':'„'+ww+'“ ist im Trainer ⭐'); if(DE.on) draw(); };
  setTimeout(()=>{ (A.value||!w?W:A).focus(); },50);
}
function closeSheet(){ const s=document.getElementById('deSheet'); if(s) s.remove(); }
let addBtn=null, selT=null;
function hideAdd(){ if(addBtn){ addBtn.remove(); addBtn=null; } }
function selText(){ const s=window.getSelection&&window.getSelection(); if(!s||s.isCollapsed||!s.rangeCount) return '';
  const n=s.anchorNode, el=n&&(n.nodeType===1?n:n.parentElement); if(!el||el.closest('input,textarea,#deSheet,#deAdd')) return '';
  if(!el.closest('#app')) return '';
  const t=String(s).replace(/\s+/g,' ').trim().replace(/^[^\p{L}]+|[^\p{L}]+$/gu,'');
  return t.length>=2&&t.length<=50&&t.split(' ').length<=4 ? t : ''; }
document.addEventListener('selectionchange',()=>{ clearTimeout(selT); selT=setTimeout(()=>{ const t=selText();
  if(!t){ hideAdd(); return; } css();
  if(!addBtn){ addBtn=document.createElement('button'); addBtn.id='deAdd'; document.body.appendChild(addBtn);
    addBtn.addEventListener('mousedown',e=>e.preventDefault()); addBtn.addEventListener('touchstart',e=>{},{passive:true}); }
  addBtn.textContent='＋ „'+t+'“ '+(window.curLec&&curLec()?'zu meinen Wörtern':'zum Deutsch-Trainer'); addBtn.onclick=()=>{ const tt=selText()||t; try{ window.getSelection().removeAllRanges(); }catch(e){} sheet({w:tt,src:'Fach-Frage',lec:window.curLec?curLec():null}); };
 },250); });

/* ---------- Öffnen / Schließen ---------- */
function open(){ DE.on=true; view='home'; go('home'); }
function close(){ stopAll(); DE.on=false; fc=null; ts=null; sp=null; gm=null; an=null; try{ speechSynthesis.cancel(); }catch(e){} if(window.MT&&MT.back) MT.back(); }
function render(){ if(['fc','test','speak','game','anam','write'].includes(view)) return; draw(); }
function tile(){ css(); const due=dueAll(), st=streak();
  return `<button class="tile de-tile" data-de="1"><span class="no">Neu · Deutsch A1 → C1 · <span style="font-family:Amiri,serif">الألماني</span></span><span class="nm">🇩🇪 Deutsch-Trainer</span><span class="sb">Vokabeln mit Aussprache, Grammatik-Fahrplan, Pläne & Quellen für jede Fertigkeit</span><span class="meta">${S.lvl?'Niveau '+S.lvl+' · ':''}🃏 ${due} fällig${st?' · 🔥 '+st+' Tage':''}${S.test?'':' · Einstufungstest wartet'}${S.days.includes(today())?' · ✓ heute gelernt':' · ⏰ heute noch offen'}</span></button>`; }
function addWord(art,w,ar){ const id='my_'+hsh(w.toLowerCase()); const ex=S.my.find(y=>y.id===id); if(ex&&!ex.del) return false;
  if(ex) Object.assign(ex,{art,w,ar,del:false,t:Date.now()}); else S.my.push({id,art,w,ar,src:'Wissen',t:Date.now()}); buildCards(); save(); return true; }
window.DE = {on:false, open, close, render, tile, get:()=>S, merge, add:sheet, addWord, css, say, toast};
})();
