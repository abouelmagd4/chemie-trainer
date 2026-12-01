// GET /api/mfind?lat=..&lng=..&name=..
// Sucht zu einer Moschee (aus OpenStreetMap) die passende Mawaqit-Seite.
// Nutzt die öffentliche Suche von mawaqit.net (nach Koordinaten und nach Name) und nimmt
// den nächsten Treffer innerhalb von 1 km. Ergebnis 1 Tag gecacht.
const J = (o, s = 200, extra = {}) => new Response(JSON.stringify(o), { status: s, headers: { 'Content-Type': 'application/json', ...extra } });
const RAD = Math.PI / 180;
const km = (a, b, c, d) => { const x = Math.sin((c - a) * RAD / 2) ** 2 + Math.cos(a * RAD) * Math.cos(c * RAD) * Math.sin((d - b) * RAD / 2) ** 2; return 12742 * Math.asin(Math.sqrt(x)); };
const norm = s => String(s || '').toLowerCase().normalize('NFKD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9؀-ۿ]+/g, ' ').trim();

async function search(q) {
  try {
    const ac = new AbortController(); const t = setTimeout(() => ac.abort(), 7000);
    const r = await fetch('https://mawaqit.net/api/2.0/mosque/search?' + q, { headers: { 'User-Agent': 'Mozilla/5.0 (qarib.pages.dev)', 'Accept': 'application/json' }, signal: ac.signal });
    clearTimeout(t); if (!r.ok) return [];
    const j = await r.json(); const a = Array.isArray(j) ? j : (j.data || j.mosques || j.results || []);
    return a.map(m => ({ slug: m.slug || '', name: m.name || m.label || '', lat: +(m.latitude ?? m.lat), lng: +(m.longitude ?? m.lng ?? m.lon) })).filter(m => m.slug && isFinite(m.lat) && isFinite(m.lng));
  } catch (e) { return []; }
}

export async function onRequestGet(ctx) {
  const u = new URL(ctx.request.url);
  const lat = +u.searchParams.get('lat'), lng = +u.searchParams.get('lng'), name = (u.searchParams.get('name') || '').slice(0, 80);
  if (!isFinite(lat) || !isFinite(lng)) return J({ ok: false }, 400);
  const key = new Request(`https://cache.qarib/mfind/${lat.toFixed(4)}/${lng.toFixed(4)}`);
  const hit = await caches.default.match(key); if (hit) return hit;
  const lists = await Promise.all([search(`lat=${lat}&lon=${lng}`), name ? search('word=' + encodeURIComponent(name)) : []]);
  const all = lists.flat().map(m => ({ ...m, d: km(lat, lng, m.lat, m.lng) }));
  const n = norm(name);
  all.sort((a, b) => (a.d - b.d) - ((n && norm(a.name).includes(n.split(' ')[0]) ? 0.3 : 0) - (n && norm(b.name).includes(n.split(' ')[0]) ? 0.3 : 0)));
  const best = all.find(m => m.d <= 1);
  const res = J(best ? { ok: true, slug: best.slug, name: best.name, d: Math.round(best.d * 1000) } : { ok: false, err: all.length ? 'far' : 'none' }, 200, { 'Cache-Control': 'public, max-age=86400' });
  if (best || all.length) ctx.waitUntil(caches.default.put(key, res.clone()));
  return res;
}
