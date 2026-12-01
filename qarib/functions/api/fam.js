// Familien-Gruppe (versteckt): nur wer den Einladungslink hat, kann beitreten;
// nur wer den Admin-Link hat, sieht den Fortschritt. Speicher: Cloudflare KV (Binding "FAM").
// Im Repo liegt kein Geheimnis: Gruppen-ID und Admin-Schlüssel entstehen zufällig beim Anlegen.

const J = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });
const rnd = n => { const a = 'abcdefghjkmnpqrstuvwxyz23456789'; const b = crypto.getRandomValues(new Uint8Array(n)); return [...b].map(x => a[x % a.length]).join(''); };
const sha = async s => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)))].map(x => x.toString(16).padStart(2, '0')).join('');
const clean = (s, n) => String(s || '').replace(/[<>]/g, '').trim().slice(0, n);
const pubOf = G => G.pub != null ? !!G.pub : /في الله|كلاوستال|clausthal/i.test(G.t || '');
const isFull = G => !/عيل/.test(G.t || 'العيلة');
const list = G => Object.entries(G.m).map(([id, x]) => ({ id, n: x.n, t: x.t, d: x.d, bad: !x.ok && !!nameErr(x.n, isFull(G)) }));
const BADN=/^(عمك|عمكم|عمكو|عمكوا|ابوك|أبوك|ابوكم|أبوكم|خالك|جدك|الزعيم|الباشا|باشا|البرنس|برنس|الملك|الكبير|كبيركم|المعلم|معلمك|حبيبك|حبيبكم|اسطورة|أسطورة|الاسطورة|الأسطورة|مجهول|مش مهم|مش هقول|اي حاجة|أي حاجة|اي حاجه|أي حاجه|اي اسم|أي اسم|انا|أنا|انت|أنت|هو|حد|ولا حد|محدش|لا احد|لا أحد|تست|تجربة|تجربه|اسم|الاسم|ههه+|هههه+|لول|test|testing|admin|user|name|anonymous|anon|unknown|nobody|asdf|qwerty|lol|xxx|abc)$/i;
function nameErr(n,full){ const x=String(n||'').trim().replace(/\s+/g,' ');
  if(x.length<2) return 'اكتب اسمك الحقيقي.';
  if(!/^[ء-ي٠-٩ً-ْٰa-zA-ZÀ-ſ' -]+$/.test(x)||/[0-9٠-٩]/.test(x)) return 'الاسم لازم يبقى حروف بس، من غير أرقام أو رموز.';
  if(/(.)\1\1/.test(x.replace(/ /g,''))) return 'اكتب اسمك الحقيقي.';
  if(BADN.test(x)||x.split(' ').some(w=>BADN.test(w)&&x.split(' ').length<3)) return 'اكتب اسمك الحقيقي، مش لقب أو هزار 🙂';
  if(full&&(x.split(' ').length<2||x.split(' ').some(w=>w.length<2))) return 'اكتب اسمك الأول واسم العيلة، زي «أحمد أبو المجد».';
  return ''; }
const num = (x, max) => Math.max(0, Math.min(max, Math.floor(+x || 0)));

export async function onRequestPost(ctx) {
  const KV = ctx.env.FAM;
  if (!KV) return J({ ok: false, err: 'nokv' }, 503);
  let b; try { b = await ctx.request.json(); } catch (e) { return J({ ok: false }, 400); }
  const op = b.op, g = String(b.g || '');

  if (op === 'create') {
    const id = rnd(10), a = rnd(24), t = clean(b.t, 30) || 'العيلة';
    await KV.put('grp:' + id, JSON.stringify({ a: await sha(a), c: Date.now(), t, m: {} }));
    return J({ ok: true, g: id, a, t });
  }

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
  if (op === 'push' || op === 'leave' || op === 'mview' || op === 'rename') {
    if (!mem || mem.k !== await sha(String(b.k || ''))) return J({ ok: false, err: 'auth' }, 403);
    if (op === 'leave') { delete G.m[b.m]; await save(); return J({ ok: true }); }
    if (op === 'rename') { const name = clean(b.name, 30).replace(/\s+/g, ' '); const ne = nameErr(name, isFull(G)); if (ne) return J({ ok: false, err: 'name', msg: ne }, 400); mem.n = name; await save(); return J({ ok: true, n: name }); }
    if (op === 'mview') { if (!pubOf(G)) return J({ ok: false, err: 'private' }, 403); return J({ ok: true, t: G.t || 'العيلة', p: true, me: b.m, members: list(G) }); }
    const d = b.d || {};
    const nd = { day: clean(d.day, 12), am: !!d.am, ae: !!d.ae, pm: num(d.pm, 99), pe: num(d.pe, 99), lm: num(d.lm, 99), le: num(d.le, 99), st: num(d.st, 9999), tb: num(d.tb, 1e6) };
    // KV-Schreiblimit schonen: unveränderte Daten nicht neu speichern
    if (JSON.stringify(nd) !== JSON.stringify(mem.d) || Date.now() - (mem.t || 0) > 6 * 3600000) { mem.d = nd; mem.t = Date.now(); await save(); } const ne = !mem.ok && nameErr(mem.n, isFull(G)); return J(ne ? { ok: true, rename: ne, t: G.t || 'العيلة', full: isFull(G), n: mem.n } : { ok: true });
  }

  if (op === 'view') {
    if (G.a !== await sha(String(b.a || ''))) return J({ ok: false, err: 'auth' }, 403);
    if (b.del && G.m[b.del]) { delete G.m[b.del]; await save(); }
    if (b.t) { G.t = clean(b.t, 30) || G.t; await save(); }
    if (typeof b.pub === 'boolean') { G.pub = b.pub; await save(); }
    if (b.okm && G.m[b.okm]) { G.m[b.okm].ok = true; await save(); }
    return J({ ok: true, t: G.t || 'العيلة', p: pubOf(G), members: list(G) });
  }
  return J({ ok: false }, 400);
}
