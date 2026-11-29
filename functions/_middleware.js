// Schützt Skripte (PDF) und Quellen: nur mit gültiger Anmeldung (Supabase) abrufbar.
const SB = 'https://mmkvomucayfplpdldaza.supabase.co';
const KEY = 'sb_publishable__uuqgosaiZxJvBaGf5YgqA_AY9OD4dt';
const PROTECTED = [/^\/pdf\//, /^\/src\//];

function payload(tok) {
  try {
    let b = tok.split('.')[1].replace(/-/g, '+').replace(/_/g, '/');
    while (b.length % 4) b += '=';
    return JSON.parse(atob(b));
  } catch (e) { return null; }
}
async function sha(t) {
  const d = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t));
  return [...new Uint8Array(d)].map(x => x.toString(16).padStart(2, '0')).join('');
}
async function valid(tok) {
  const p = payload(tok);
  if (!p || !p.exp || p.exp * 1000 < Date.now()) return false;
  const cache = caches.default;
  const ck = new Request('https://auth-cache.medizin-trainer/' + await sha(tok));
  try { if (await cache.match(ck)) return true; } catch (e) {}
  const r = await fetch(SB + '/auth/v1/user', { headers: { apikey: KEY, Authorization: 'Bearer ' + tok } });
  if (!r.ok) return false;
  try { await cache.put(ck, new Response('1', { headers: { 'Cache-Control': 'max-age=300' } })); } catch (e) {}
  return true;
}
const DENY = `<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Anmeldung nötig</title></head>
<body style="margin:0;min-height:100vh;display:grid;place-items:center;background:#1b2a6b;font-family:system-ui,sans-serif;color:#fff;text-align:center;padding:24px">
<div><h1 style="font-family:Georgia,serif">Medizin-Trainer</h1><p>Dieses Skript ist nur für angemeldete Mitglieder.</p>
<p><a href="/" style="display:inline-block;background:#f2b544;color:#2a1d02;padding:12px 22px;border-radius:999px;text-decoration:none;font-weight:600">Zur Anmeldung</a></p></div></body></html>`;

export async function onRequest(ctx) {
  const url = new URL(ctx.request.url);
  if (!PROTECTED.some(r => r.test(url.pathname))) return ctx.next();
  const m = (ctx.request.headers.get('Cookie') || '').match(/(?:^|;\s*)sb_at=([^;]+)/);
  const tok = m && decodeURIComponent(m[1]);
  if (tok && await valid(tok)) {
    const res = await ctx.next();
    const out = new Response(res.body, res);
    out.headers.set('Cache-Control', 'private, no-store');
    return out;
  }
  return new Response(DENY, { status: 401, headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store' } });
}
