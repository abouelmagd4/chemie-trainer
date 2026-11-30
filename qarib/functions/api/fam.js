// Familien-Gruppe (versteckt): nur wer den Einladungslink hat, kann beitreten;
// nur wer den Admin-Link hat, sieht den Fortschritt. Speicher: Cloudflare KV (Binding "FAM").
// Im Repo liegt kein Geheimnis: Gruppen-ID und Admin-Schlüssel entstehen zufällig beim Anlegen.

const J = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });
const rnd = n => { const a = 'abcdefghjkmnpqrstuvwxyz23456789'; const b = crypto.getRandomValues(new Uint8Array(n)); return [...b].map(x => a[x % a.length]).join(''); };
const sha = async s => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)))].map(x => x.toString(16).padStart(2, '0')).join('');
const clean = (s, n) => String(s || '').replace(/[<>]/g, '').trim().slice(0, n);
const pubOf = G => G.pub != null ? !!G.pub : /في الله|كلاوستال|clausthal/i.test(G.t || '');
const list = G => Object.entries(G.m).map(([id, x]) => ({ id, n: x.n, t: x.t, d: x.d }));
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

  if (!/^[a-z0-9]{10}$/.test(g)) return J({ ok: false }, 400);
  const raw = await KV.get('grp:' + g); if (!raw) return J({ ok: false, err: 'nogroup' }, 404);
  const G = JSON.parse(raw), save = () => KV.put('grp:' + g, JSON.stringify(G));

  if (op === 'info') return J({ ok: true, t: G.t || 'العيلة', p: pubOf(G) });

  if (op === 'join') {
    if (Object.keys(G.m).length >= 40) return J({ ok: false, err: 'full' }, 400);
    const name = clean(b.name, 30); if (!name) return J({ ok: false }, 400);
    const m = rnd(8), k = rnd(20);
    G.m[m] = { n: name, k: await sha(k), j: Date.now(), t: 0, d: null };
    await save(); return J({ ok: true, m, k, p: pubOf(G) });
  }

  const mem = G.m[String(b.m || '')];
  if (op === 'push' || op === 'leave' || op === 'mview') {
    if (!mem || mem.k !== await sha(String(b.k || ''))) return J({ ok: false, err: 'auth' }, 403);
    if (op === 'leave') { delete G.m[b.m]; await save(); return J({ ok: true }); }
    if (op === 'mview') { if (!pubOf(G)) return J({ ok: false, err: 'private' }, 403); return J({ ok: true, t: G.t || 'العيلة', p: true, me: b.m, members: list(G) }); }
    const d = b.d || {};
    mem.d = { day: clean(d.day, 12), am: !!d.am, ae: !!d.ae, pm: num(d.pm, 99), pe: num(d.pe, 99), lm: num(d.lm, 99), le: num(d.le, 99), st: num(d.st, 9999), tb: num(d.tb, 1e6) };
    mem.t = Date.now(); await save(); return J({ ok: true });
  }

  if (op === 'view') {
    if (G.a !== await sha(String(b.a || ''))) return J({ ok: false, err: 'auth' }, 403);
    if (b.del && G.m[b.del]) { delete G.m[b.del]; await save(); }
    if (b.t) { G.t = clean(b.t, 30) || G.t; await save(); }
    if (typeof b.pub === 'boolean') { G.pub = b.pub; await save(); }
    return J({ ok: true, t: G.t || 'العيلة', p: pubOf(G), members: list(G) });
  }
  return J({ ok: false }, 400);
}
