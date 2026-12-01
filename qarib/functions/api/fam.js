// Familien-Gruppe (versteckt): nur wer den Einladungslink hat, kann beitreten;
// nur wer den Admin-Link hat, sieht den Fortschritt. Speicher: Cloudflare KV (Binding "FAM").
// Im Repo liegt kein Geheimnis: Gruppen-ID und Admin-Schlüssel entstehen zufällig beim Anlegen.

const J = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });
const rnd = n => { const a = 'abcdefghjkmnpqrstuvwxyz23456789'; const b = crypto.getRandomValues(new Uint8Array(n)); return [...b].map(x => a[x % a.length]).join(''); };
const sha = async s => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)))].map(x => x.toString(16).padStart(2, '0')).join('');
const clean = (s, n) => String(s || '').replace(/[<>]/g, '').trim().slice(0, n);
const pubOf = G => G.pub != null ? !!G.pub : /في الله|كلاوستال|clausthal/i.test(G.t || '');
const isFull = G => !/عيل/.test(G.t || 'العيلة');
const list = G => Object.entries(G.m).map(([id, x]) => ({ id, n: x.n, t: x.t, d: x.d, bad: !x.ok && !!nameErr(x.n, isFull(G)), msg: x.msg ? 1 : undefined }));
const BADN=/^(عمك|عمكم|عمكو|عمكوا|ابوك|أبوك|ابوكم|أبوكم|خالك|جدك|الزعيم|الباشا|باشا|البرنس|برنس|الملك|الكبير|كبيركم|المعلم|معلمك|حبيبك|حبيبكم|اسطورة|أسطورة|الاسطورة|الأسطورة|مجهول|مش مهم|مش هقول|اي حاجة|أي حاجة|اي حاجه|أي حاجه|اي اسم|أي اسم|انا|أنا|انت|أنت|هو|حد|ولا حد|محدش|لا احد|لا أحد|تست|تجربة|تجربه|اسم|الاسم|ههه+|هههه+|لول|test|testing|admin|user|name|anonymous|anon|unknown|nobody|asdf|qwerty|lol|xxx|abc)$/i;
function nameErr(n,full){ const x=String(n||'').trim().replace(/\s+/g,' ');
  if(x.length<2) return 'اكتب اسمك الحقيقي.';
  if(!/^[ء-ي٠-٩ً-ْٰa-zA-ZÀ-ſ' -]+$/.test(x)||/[0-9٠-٩]/.test(x)) return 'الاسم لازم يبقى حروف بس، من غير أرقام أو رموز.';
  if(/(.)\1\1/.test(x.replace(/ /g,''))) return 'اكتب اسمك الحقيقي.';
  if(BADN.test(x)||x.split(' ').some(w=>BADN.test(w)&&x.split(' ').length<3)) return 'اكتب اسمك الحقيقي، مش لقب أو هزار 🙂';
  if(full&&(x.split(' ').length<2||x.split(' ').some(w=>w.length<2))) return 'اكتب اسمك الأول واسم العيلة، زي «أحمد أبو المجد».';
  return ''; }

// Grobe Zählung der KV-Schreibvorgänge pro UTC-Tag über die (kostenlose) Cache-API,
// damit wir ab ~70 % des Gratis-Limits (1000/Tag) selbst sparen und den Admin warnen.
const LIMIT = 1000;
const cKey = () => 'https://qarib-cnt.local/kvw/' + new Date().toISOString().slice(0, 10);
async function used() { try { const r = await caches.default.match(cKey()); return r ? +(await r.text()) || 0 : 0; } catch (e) { return 0; } }
async function bump(n) { try { await caches.default.put(cKey(), new Response(String(n), { headers: { 'Cache-Control': 'max-age=172800' } })); } catch (e) {} }
const num = (x, max) => Math.max(0, Math.min(max, Math.floor(+x || 0)));

// Anzahl Konten: Zähler in stat:acct (beim ersten Mal einmalig per list() ermittelt)
async function acctCount(KV0) { const v = await KV0.get('stat:acct'); if (v != null) return +v || 0; let n = 0, cur; do { const r = await KV0.list({ prefix: 'acct:', cursor: cur }); n += r.keys.length; cur = r.list_complete ? null : r.cursor; } while (cur); return n; }
export async function onRequestPost(ctx) {
  const KV0 = ctx.env.FAM;
  if (!KV0) return J({ ok: false, err: 'nokv' }, 503);
  let U = await used();
  const KV = { get: (...a) => KV0.get(...a), put: async (...a) => { await KV0.put(...a); U++; ctx.waitUntil ? ctx.waitUntil(bump(U)) : await bump(U); } };
  const pct = () => Math.round(100 * U / LIMIT);
  let b; try { b = await ctx.request.json(); } catch (e) { return J({ ok: false }, 400); }
  const op = b.op, g = String(b.g || '');

  if (op === 'create') {
    const id = rnd(10), a = rnd(24), t = clean(b.t, 30) || 'العيلة';
    await KV.put('grp:' + id, JSON.stringify({ a: await sha(a), c: Date.now(), t, m: {} }));
    return J({ ok: true, g: id, a, t });
  }

  // Persönliche Synchronisierung (z. B. قريب-App ↔ قريب im Medizin-Trainer): sy:<id> = { k: sha(key), d, t }
  if (op === 'snew') { const d = String(b.d || ''); if (d.length > 200000) return J({ ok: false }, 400); const id = rnd(10), k = rnd(20); await KV.put('sy:' + id, JSON.stringify({ k: await sha(k), d, t: Date.now() })); return J({ ok: true, id, k }); }
  if (op === 'sget' || op === 'sput' || op === 'spair') {
    const id = String(b.id || ''); if (!/^[a-z0-9]{10}$/.test(id)) return J({ ok: false }, 400);
    const raw = await KV.get('sy:' + id); if (!raw) return J({ ok: false, err: 'gone' }, 404); const S = JSON.parse(raw);
    if (S.k !== await sha(String(b.k || ''))) return J({ ok: false, err: 'auth' }, 403);
    if (op === 'sget') return J({ ok: true, d: S.d, t: S.t });
    if (op === 'sput') { const d = String(b.d || ''); if (!d || d.length > 200000) return J({ ok: false }, 400); if (d !== S.d) { S.d = d; S.t = Date.now(); await KV.put('sy:' + id, JSON.stringify(S)); } return J({ ok: true, t: S.t }); }
    const code = String(100000 + (crypto.getRandomValues(new Uint32Array(1))[0] % 900000)); await KV.put('pc:' + code, JSON.stringify({ id, k: String(b.k) }), { expirationTtl: 900 }); return J({ ok: true, code });
  }
  // Optionales Konto: Benutzername + Passwort zeigt auf dieselbe Sync-Ablage (acct:<u> = { s, h, id, k })
  if (op === 'areg' || op === 'alog' || op === 'apw') {
    const u = String(b.u || '').trim().toLowerCase().replace(/\s+/g, ' ').replace(/[ً-ْٰـ]/g, '').replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه');
    if (!/^[a-z0-9_.ء-ي ]{3,30}$/.test(u)) return J({ ok: false, err: 'user' }, 400);
    const pw = String(b.p || ''); const key = 'acct:' + u;
    const hash = async (p, s) => { const km = await crypto.subtle.importKey('raw', new TextEncoder().encode(p), 'PBKDF2', false, ['deriveBits']); const bits = await crypto.subtle.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt: new TextEncoder().encode(s), iterations: 10000 }, km, 256); return [...new Uint8Array(bits)].map(x => x.toString(16).padStart(2, '0')).join(''); };
    const fKey = 'https://qarib-cnt.local/fail/' + encodeURIComponent(u);
    const fails = async () => { try { const r = await caches.default.match(fKey); return r ? +(await r.text()) || 0 : 0; } catch (e) { return 0; } };
    const fail = async n => { try { await caches.default.put(fKey, new Response(String(n), { headers: { 'Cache-Control': 'max-age=3600' } })); } catch (e) {} };
    if (op === 'areg') {
      if (pw.length < 6) return J({ ok: false, err: 'pw' }, 400);
      if (await KV.get(key)) return J({ ok: false, err: 'taken' }, 409);
      let id = String(b.id || ''), k = String(b.k || '');
      if (id) { const raw = await KV.get('sy:' + id); if (!raw || JSON.parse(raw).k !== await sha(k)) return J({ ok: false, err: 'auth' }, 403); }
      else { const d = String(b.d || ''); if (d.length > 200000) return J({ ok: false }, 400); id = rnd(10); k = rnd(20); await KV.put('sy:' + id, JSON.stringify({ k: await sha(k), d, t: Date.now() })); }
      let n0 = null; try { n0 = await acctCount(KV0); } catch (e) {} const s = rnd(16); await KV.put(key, JSON.stringify({ s, h: await hash(pw, s), id, k, c: Date.now() }));
      if (n0 != null) await KV.put('stat:acct', String(n0 + 1));
      return J({ ok: true, id, k, u });
    }
    const raw = await KV.get(key);
    if (op === 'alog') {
      const n = await fails(); if (n >= 10) return J({ ok: false, err: 'locked' }, 429);
      if (!raw) { await fail(n + 1); return J({ ok: false, err: 'login' }, 403); }
      const A = JSON.parse(raw); if (A.h !== await hash(pw, A.s)) { await fail(n + 1); return J({ ok: false, err: 'login' }, 403); }
      return J({ ok: true, id: A.id, k: A.k, u });
    }
    // apw: neues Passwort setzen – nur von einem Gerät, das schon verbunden ist (id + k)
    if (!raw) return J({ ok: false, err: 'login' }, 403); const A = JSON.parse(raw);
    if (A.id !== String(b.id || '') || A.k !== String(b.k || '')) return J({ ok: false, err: 'auth' }, 403);
    const np = String(b.np || ''); if (np.length < 6) return J({ ok: false, err: 'pw' }, 400);
    A.s = rnd(16); A.h = await hash(np, A.s); await KV.put(key, JSON.stringify(A)); return J({ ok: true });
  }
  if (op === 'sjoin') { const c = String(b.code || '').replace(/\D/g, ''); if (!/^\d{6}$/.test(c)) return J({ ok: false }, 400); const r = await KV.get('pc:' + c); return r ? J(Object.assign({ ok: true }, JSON.parse(r))) : J({ ok: false, err: 'code' }, 404); }

  if (op === 'xput') { const d = String(b.d || ''); if (!d || d.length > 200000) return J({ ok: false }, 400); const code = rnd(10); await KV.put('xf:' + code, d, { expirationTtl: 3 * 86400 }); return J({ ok: true, code }); }
  if (op === 'xget') { const c = String(b.code || ''); if (!/^[a-z0-9]{10}$/.test(c)) return J({ ok: false }, 400); const d = await KV.get('xf:' + c); return d ? J({ ok: true, d }) : J({ ok: false, err: 'gone' }, 404); }
  if (!/^[a-z0-9]{10}$/.test(g)) return J({ ok: false }, 400);
  const raw = await KV.get('grp:' + g); if (!raw) return J({ ok: false, err: 'nogroup' }, 404);
  const G = JSON.parse(raw), save = () => KV.put('grp:' + g, JSON.stringify(G));

  if (op === 'info') return J({ ok: true, t: G.t || 'العيلة', p: pubOf(G) });

  if (op === 'join') {
    if (Object.keys(G.m).length >= 40) return J({ ok: false, err: 'full' }, 400);
    const name = clean(b.name, 30).replace(/\s+/g, ' '); const ne = nameErr(name, !/عيل/.test(G.t || 'العيلة')); if (ne) return J({ ok: false, err: 'name', msg: ne }, 400);
    const m = rnd(8), k = rnd(20);
    G.m[m] = { n: name, k: await sha(k), j: Date.now(), t: 0, d: null };
    await save(); return J({ ok: true, m, k, p: pubOf(G) });
  }

  const mem = G.m[String(b.m || '')];
  if (op === 'push' || op === 'leave' || op === 'mview' || op === 'rename' || op === 'msgok') {
    if (!mem || mem.k !== await sha(String(b.k || ''))) return J({ ok: false, err: 'auth' }, 403);
    if (op === 'leave') { delete G.m[b.m]; await save(); return J({ ok: true }); }
    if (op === 'msgok') { if (mem.msg) { delete mem.msg; await save(); } return J({ ok: true }); }
    if (op === 'rename') { const name = clean(b.name, 30).replace(/\s+/g, ' '); const ne = nameErr(name, isFull(G)); if (ne) return J({ ok: false, err: 'name', msg: ne }, 400); mem.n = name; await save(); return J({ ok: true, n: name }); }
    if (op === 'mview') { if (!pubOf(G)) return J({ ok: false, err: 'private' }, 403); return J({ ok: true, t: G.t || 'العيلة', p: true, me: b.m, members: list(G) }); }
    const d = b.d || {};
    const nd = { day: clean(d.day, 12), am: !!d.am, ae: !!d.ae, pm: num(d.pm, 99), pe: num(d.pe, 99), lm: num(d.lm, 99), le: num(d.le, 99), st: num(d.st, 9999), tb: num(d.tb, 1e6) };
    // KV-Schreiblimit schonen: unveränderte Daten nicht neu speichern
    const od = mem.d || {}, big = od.day !== nd.day || od.am !== nd.am || od.ae !== nd.ae, age = Date.now() - (mem.t || 0);
    const changed = JSON.stringify(nd) !== JSON.stringify(mem.d);
    // Sparmodus: ab 70 % nur noch wichtige Änderungen bzw. höchstens alle 60 Min; ab 95 % nur Tagesabschlüsse
    const p = pct(), keep = p >= 95 ? big : p >= 70 ? (big || (changed && age > 3600000)) : (changed || age > 6 * 3600000);
    if (keep) { mem.d = nd; mem.t = Date.now(); await save(); } const ne = !mem.ok && nameErr(mem.n, isFull(G)); return J(Object.assign(ne ? { ok: true, rename: ne, t: G.t || 'العيلة', full: isFull(G), n: mem.n } : { ok: true }, pct() >= 70 ? { u: pct() } : {}, mem.msg ? { msg: mem.msg } : {}));
  }

  if (op === 'astat') { if (G.a !== await sha(String(b.a || ''))) return J({ ok: false, err: 'auth' }, 403); let na = null; try { na = await acctCount(KV0); } catch (e) {} return J({ ok: true, na }); }
  if (op === 'view') {
    if (G.a !== await sha(String(b.a || ''))) return J({ ok: false, err: 'auth' }, 403);
    if (b.del && G.m[b.del]) { delete G.m[b.del]; await save(); }
    if (b.t) { G.t = clean(b.t, 30) || G.t; await save(); }
    if (typeof b.pub === 'boolean') { G.pub = b.pub; await save(); }
    if (b.okm && G.m[b.okm]) { G.m[b.okm].ok = true; await save(); }
    // Persönliche Nachricht vom Admin an ein Mitglied (wird beim nächsten Öffnen einmal gezeigt)
    if (b.msgm && G.m[b.msgm]) { const t = clean(b.msg, 200); if (t) G.m[b.msgm].msg = { t, inst: !!b.inst }; else delete G.m[b.msgm].msg; await save(); }
    let na = null; try { na = await acctCount(KV0); } catch (e) {}
    return J({ ok: true, t: G.t || 'العيلة', p: pubOf(G), members: list(G), u: pct(), na });
  }
  return J({ ok: false }, 400);
}
