/* Chemie neu: امتحان لكل فصل من الـ Altfragen اللي في الكتاب.
   Liest die Fragen beim Laden aus dem Buch (div.q + details.loesung), damit neue Kapitel automatisch dazukommen.
   Ergebnisse: localStorage 'chnQ' (Liste von Läufen) + Cloud (user_data.data.chn), wie der Medizin-Trainer. */
(function(){
const SB_URL='https://mmkvomucayfplpdldaza.supabase.co', SB_KEY='sb_publishable__uuqgosaiZxJvBaGf5YgqA_AY9OD4dt';
const clean=s=>s.replace(/[⁦-⁩]/g,'');
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));

/* ---- Fragen aus dem Buch sammeln ---- */
const CH=[]; let cur=null;
document.querySelectorAll('main h1, main div.q').forEach(el=>{
  if(el.tagName==='H1'){ const t=clean(el.textContent); const m=t.match(/الفصل\s*(\d+)/); cur=m?{n:+m[1],id:el.id,el,title:t.replace(/^.*?·\s*/,''),qs:[]}:null; if(cur) CH.push(cur); return; }
  if(!cur) return;
  const sol=el.nextElementSibling&&el.nextElementSibling.matches('details.loesung')?el.nextElementSibling:null;
  if(!sol) return;
  const txt=clean(el.textContent), multi=/\(a\)[\s\S]*\(b\)/.test(txt);
  const solHTML=sol.innerHTML.replace(/<summary>[\s\S]*?<\/summary>/,'');
  const st=clean(sol.textContent);
  let ans=null; const m=st.match(/الإجابة\s*:?\s*\(?([A-E])\b/) || st.replace(/^اظهر الحل\s*/,'').match(/^\s*\(?([A-E])[\s).:]/);
  if(m&&!multi) ans=m[1];
  // Optionen: Zeilen "(A) …" bis "(E) …"
  const html=el.innerHTML;
  const parts=html.split(/<br\s*\/?>/i); const stem=[], opts=[];
  parts.forEach(x=>{ const t=clean(x.replace(/<[^>]+>/g,'')).trim(); const o=t.match(/^\(([A-E])\)\s*/);
    if(o&&!multi) opts.push({l:o[1],h:x.replace(/^\s*(<\/?p>)?\s*/,'').replace(/<\/p>\s*$/,'').replace(/[⁦-⁩]?\(([A-E])\)[⁦-⁩]?\s*/,'')}); else stem.push(x); });
  const auto=ans&&opts.length>=2&&opts.some(o=>o.l===ans);
  const fm=txt.match(/\bF(\d+)\b/); el.dataset.k=cur.n+'|F'+(fm?fm[1]:'?');
  cur.qs.push({k:el.dataset.k, i:cur.qs.length, stem:auto?stem.join('<br>'):html, opts:auto?opts:[], ans:auto?ans:null, sol:solHTML});
});
if(!CH.length) return;

/* ---- Speicher ---- */
const getRuns=()=>{ try{return JSON.parse(localStorage.getItem('chnQ')||'[]')}catch(e){return []} };
const setRuns=a=>{ try{localStorage.setItem('chnQ',JSON.stringify(a.slice(-500)))}catch(e){} };
const merge=(a,b)=>{ const ids=new Set(a.map(x=>x.id)); (b||[]).forEach(x=>{if(!ids.has(x.id))a.push(x)}); return a.sort((x,y)=>x.d<y.d?-1:1).slice(-500); };
async function sync(){
  let s=null; try{s=JSON.parse(localStorage.getItem('sb_sess')||'null')}catch(e){}
  if(!s||!s.at||!s.uid||!s.exp||s.exp-Date.now()<60000) return false;   // sonst synchronisiert der Trainer beim nächsten Öffnen
  const H={'apikey':SB_KEY,'Authorization':'Bearer '+s.at,'Content-Type':'application/json'};
  try{
    const r=await fetch(SB_URL+'/rest/v1/user_data?select=data&user_id=eq.'+s.uid,{headers:H}); if(!r.ok) return false;
    const rows=await r.json(); const data=(rows&&rows[0]&&rows[0].data)||{};
    const all=merge(getRuns(),data.chn); setRuns(all);
    if(JSON.stringify(data.chn||[])===JSON.stringify(all)) return true;
    data.chn=all;
    const w=await fetch(SB_URL+'/rest/v1/user_data',{method:'POST',headers:Object.assign({'Prefer':'resolution=merge-duplicates,return=minimal'},H),body:JSON.stringify({user_id:s.uid,data,updated_at:new Date().toISOString()})});
    return w.ok;
  }catch(e){ return false; }
}

/* ---- Fortschritt ---- */
const runsOf=n=>getRuns().filter(r=>r.c===n&&!r.w);
const pct=r=>Math.round(100*r.r/r.n);
const P=x=>`<bdi dir="ltr">${x} %</bdi>`;
function statLine(c){
  const R=runsOf(c.n); if(!R.length) return 'لسه ما امتحنتش الفصل ده';
  const last=R[R.length-1], best=Math.max(...R.map(pct));
  return `آخر مرة: <b>${P(pct(last))}</b> · أحسن درجة: <b>${P(best)}</b> · ${R.length} مرة`;
}
function spark(c){
  const R=runsOf(c.n).slice(-10); if(R.length<2) return '';
  return `<div class="cq-sp" aria-label="آخر الدرجات">${R.map(r=>`<i style="height:${Math.max(6,pct(r))}%" class="${pct(r)>=60?'ok':'low'}" title="${pct(r)} %"></i>`).join('')}</div>`;
}

/* ---- Original aus der Altklausur (Bilder: alt/*.webp, Zuordnung: alt/map.json) ---- */
let ALT={};
const altBtn=k=>{ const a=ALT[k]; return a&&a.length?`<button class="cq-alt" data-k="${esc(k)}">📄 السؤال الأصلي من الامتحان${a.length>1?` (${a.length})`:''}</button>`:''; };
function bindAlt(root){ root.querySelectorAll('.cq-alt').forEach(b=>b.onclick=e=>{ e.preventDefault(); e.stopPropagation(); altShow(b.dataset.k); }); }
function altShow(k){
  let w=document.getElementById('cqa');
  if(!w){ w=document.createElement('div'); w.id='cqa'; w.setAttribute('role','dialog'); w.setAttribute('aria-modal','true'); document.body.appendChild(w); }
  w.innerHTML=`<div class="cq-top"><button class="cq-x" aria-label="اقفل">✕</button><b>📄 السؤال زي ما جه في الامتحان</b><span></span></div><div class="cq-body">${ALT[k].map(([l,f])=>`<figure><figcaption>${esc(l)}</figcaption><img src="alt/${encodeURIComponent(f)}" alt="${esc(l)}" loading="lazy"></figure>`).join('')}<p class="cq-hint">الصورة مقصوصة من ملف الامتحان الأصلي. ترتيب الاختيارات ممكن يكون مختلف عن الكتاب، فقارن بالكلام مش بالحرف.</p></div>`;
  w.hidden=false; document.documentElement.classList.add('cq-on');
  const x=()=>{ w.hidden=true; if(!ov||ov.hidden) document.documentElement.classList.remove('cq-on'); };
  w.querySelector('.cq-x').onclick=x; w.onkeydown=e=>{ if(e.key==='Escape'){ e.stopPropagation(); x(); } }; w.querySelector('.cq-x').focus();
}
function altBook(){ document.querySelectorAll('main div.q[data-k]').forEach(q=>{ const h=altBtn(q.dataset.k); if(!h||q.querySelector('.cq-alt')) return; q.insertAdjacentHTML('beforeend',`<div class="cq-altw">${h}</div>`); bindAlt(q); }); }
fetch('alt/map.json').then(r=>r.ok?r.json():{}).then(m=>{ ALT=m||{}; altBook(); }).catch(()=>{});

/* ---- Knopf unter jeder Kapitelüberschrift ---- */
function boxes(){
  CH.forEach(c=>{ if(!c.qs.length) return;
    let b=document.getElementById('cqb'+c.n);
    if(!b){ b=document.createElement('div'); b.id='cqb'+c.n; b.className='cq-box'; c.el.insertAdjacentElement('afterend',b); }
    b.innerHTML=`<button class="cq-go" data-c="${c.n}">📝 امتحن نفسك في الفصل ده <small>(${c.qs.length} سؤال من الامتحانات القديمة)</small></button><div class="cq-st">${statLine(c)}</div>${spark(c)}`;
    b.querySelector('button').onclick=()=>start(c);
  });
  const nav=document.getElementById('nav');
  if(nav&&!document.getElementById('cqnav')){ const a=document.createElement('a'); a.id='cqnav'; a.href='#'; a.className='t1'; a.textContent='📊 تقدمي في الامتحانات'; a.onclick=e=>{e.preventDefault(); overview();}; nav.insertBefore(a,nav.firstChild); }
}

/* ---- Prüfungsmodus ---- */
let ov=null, S=null;
function shell(){
  if(!ov){ ov=document.createElement('div'); ov.id='cq'; ov.setAttribute('role','dialog'); ov.setAttribute('aria-modal','true'); document.body.appendChild(ov); }
  ov.hidden=false; document.documentElement.classList.add('cq-on');
}
function close(){ if(ov) ov.hidden=true; document.documentElement.classList.remove('cq-on'); S=null; boxes(); }
function shuffle(a){ a=a.slice(); for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];} return a; }
function start(c,only){
  const qs=only?only:shuffle(c.qs);
  S={c,qs,k:0,res:[],retry:!!only}; shell(); show();
}
function head(){ return `<div class="cq-top"><button class="cq-x" aria-label="اقفل">✕</button><b>${esc(S.c.title)}</b><span>${S.k+1} / ${S.qs.length}</span></div><div class="cq-bar"><i style="width:${100*S.k/S.qs.length}%"></i></div>`; }
function show(){
  const q=S.qs[S.k];
  ov.innerHTML=`${head()}<div class="cq-body"><div class="cq-q">${q.stem}</div>${q.ans?`<div class="cq-opts">${q.opts.map(o=>`<button class="cq-o" data-l="${o.l}"><span class="cq-l">${o.l}</span><span class="cq-t">${o.h}</span></button>`).join('')}</div>`:`<p class="cq-hint">السؤال ده فيه أكتر من جزء. فكر في إجابتك، وبعدين افتح الحل وقول لنفسك جبتها ولا لأ.</p><button class="cq-show">اظهر الحل</button>`}<div class="cq-sol" hidden></div></div>`;
  ov.querySelector('.cq-x').onclick=()=>{ if(!S.res.length||confirmEnd()) close(); };
  ov.scrollTop=0;
  if(q.ans) ov.querySelectorAll('.cq-o').forEach(b=>b.onclick=()=>pick(b.dataset.l));
  else ov.querySelector('.cq-show').onclick=()=>{ reveal(); const s=ov.querySelector('.cq-sol'); s.insertAdjacentHTML('beforeend',`<div class="cq-self"><button data-v="1">✓ جبتها صح</button><button data-v="0">✗ غلطت</button></div>`); s.querySelectorAll('.cq-self button').forEach(b=>b.onclick=()=>{ record(b.dataset.v==='1'); next(); }); ov.querySelector('.cq-show').remove(); };
}
let endAsk=false;
function confirmEnd(){ // kein window.confirm (blockiert in manchen Web-Apps): zweites Tippen auf ✕ beendet
  if(endAsk) return true; endAsk=true; const x=ov.querySelector('.cq-x'); x.textContent='اقفل من غير حفظ؟'; x.classList.add('warn'); setTimeout(()=>{endAsk=false},4000); return false;
}
function reveal(){ const s=ov.querySelector('.cq-sol'); s.hidden=false; s.innerHTML=S.qs[S.k].sol+altBtn(S.qs[S.k].k); bindAlt(s); }
function record(ok){ S.res.push({q:S.qs[S.k],ok}); }
function pick(l){
  const q=S.qs[S.k], ok=l===q.ans; record(ok);
  ov.querySelectorAll('.cq-o').forEach(b=>{ b.disabled=true; if(b.dataset.l===q.ans) b.classList.add('right'); else if(b.dataset.l===l) b.classList.add('wrong'); });
  reveal(); ov.querySelector('.cq-sol').insertAdjacentHTML('afterbegin',`<p class="cq-v ${ok?'ok':'no'}">${ok?'✓ صح':'✗ غلط، الإجابة الصح '+q.ans}</p>`);
  ov.querySelector('.cq-sol').insertAdjacentHTML('beforeend',`<button class="cq-next">${S.k+1<S.qs.length?'السؤال اللي بعده ←':'شوف درجتك'}</button>`);
  ov.querySelector('.cq-next').onclick=next; ov.querySelector('.cq-next').focus({preventScroll:true});
}
function next(){ S.k++; if(S.k<S.qs.length) show(); else finish(); }
async function finish(){
  const r=S.res.filter(x=>x.ok).length, n=S.res.length, p=Math.round(100*r/n);
  const run={id:Date.now().toString(36)+Math.random().toString(36).slice(2,6),c:S.c.n,t:S.c.title,d:new Date().toISOString(),r,n};
  if(S.retry) run.w=1;
  setRuns(merge(getRuns(),[run]));
  const wrong=S.res.filter(x=>!x.ok).map(x=>x.q);
  const R=runsOf(S.c.n), prev=R.length>1?pct(R[R.length-2]):null;
  ov.innerHTML=`${head().replace(/<span>.*?<\/span>/,'<span></span>')}<div class="cq-body cq-end">
    <div class="cq-score ${p>=60?'ok':'low'}"><b>${p} %</b><span>${r} من ${n} صح</span></div>
    <p>${p>=60?'ناجح بالمقياس بتاع الامتحان (<bdi dir="ltr">60 %</bdi>) 👏':'لسه تحت الـ <bdi dir="ltr">60 %</bdi> بتوع النجاح. راجع الحلول اللي غلطت فيها وجرب تاني.'}${!S.retry&&prev!==null?` المرة اللي فاتت كانت ${P(prev)}.`:''}${S.retry?' (دي إعادة للأسئلة الغلط بس، ومش بتتحسب في التقدم.)':''}</p>
    <p class="cq-sync">💾 الدرجة اتحفظت.</p>
    ${!S.retry?spark(S.c):''}
    <div class="cq-acts">${wrong.length?`<button class="cq-rw">🔁 أعيد الـ ${wrong.length} اللي غلطت فيهم</button>`:''}<button class="cq-again">امتحان جديد للفصل ده</button><button class="cq-ov">📊 تقدمي في كل الفصول</button><button class="cq-close">ارجع للكتاب</button></div></div>`;
  ov.querySelector('.cq-x').onclick=close; ov.querySelector('.cq-close').onclick=close;
  ov.querySelector('.cq-again').onclick=()=>start(S.c); ov.querySelector('.cq-ov').onclick=()=>overview();
  const rw=ov.querySelector('.cq-rw'); if(rw) rw.onclick=()=>start(S.c,shuffle(wrong));
  const ok=await sync(); const el=ov.querySelector('.cq-sync'); if(el) el.textContent=ok?'💾 الدرجة اتحفظت في حسابك (هتلاقيها على أي جهاز).':'💾 الدرجة اتحفظت على الجهاز ده، وهتتزامن مع حسابك أول ما تفتح الـ Trainer.';
}
function overview(fresh){
  S=null; shell();
  const rows=CH.filter(c=>c.qs.length).map(c=>{ const R=runsOf(c.n), last=R.length?pct(R[R.length-1]):null, best=R.length?Math.max(...R.map(pct)):null;
    return `<tr><td><a href="#${c.id}" data-go="${c.id}">${esc(c.title)}</a></td><td>${c.qs.length}</td><td class="${last===null?'':last>=60?'ok':'low'}">${last===null?'–':P(last)}</td><td>${best===null?'–':P(best)}</td><td>${R.length||'–'}</td></tr>`; }).join('');
  const all=getRuns().filter(r=>!r.w).slice(-15).reverse().map(r=>`<li><span>${new Date(r.d).toLocaleDateString('ar-EG',{day:'numeric',month:'short'})}</span> ${esc(r.t)}: <b class="${pct(r)>=60?'ok':'low'}">${P(pct(r))}</b> (${r.r}/${r.n})</li>`).join('');
  ov.innerHTML=`<div class="cq-top"><button class="cq-x" aria-label="اقفل">✕</button><b>📊 تقدمي في الامتحانات</b><span></span></div><div class="cq-body">
    <div class="scroll"><table class="cq-tab"><thead><tr><th>الفصل</th><th>أسئلة</th><th>آخر مرة</th><th>أحسن</th><th>مرات</th></tr></thead><tbody>${rows}</tbody></table></div>
    <h3>آخر الامتحانات</h3>${all?`<ul class="cq-hist">${all}</ul>`:'<p>لسه ما امتحنتش أي فصل. دوس على "📝 امتحن نفسك" تحت عنوان أي فصل.</p>'}</div>`;
  ov.querySelector('.cq-x').onclick=close;
  ov.querySelectorAll('[data-go]').forEach(a=>a.onclick=()=>{ close(); });
  if(!fresh) sync().then(ok=>{ if(ok&&ov&&!ov.hidden&&!S) overview(true); });   // frische Daten von anderen Geräten
}
document.addEventListener('keydown',e=>{ if(!S||!ov||ov.hidden) return; const A=document.getElementById('cqa'); if(A&&!A.hidden) return; if(e.key==='Escape'){ close(); return; }
  const b=ov.querySelector(`.cq-o[data-l="${e.key.toUpperCase()}"]:not([disabled])`); if(b) b.click(); else if(e.key==='Enter'){ const n=ov.querySelector('.cq-next'); if(n) n.click(); } });
boxes(); sync().then(ok=>{ if(ok) boxes(); });
})();
