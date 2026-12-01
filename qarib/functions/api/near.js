// GET /api/near?lat=..&lng=..&r=15000
// Sucht Moscheen über OpenStreetMap (Overpass). Probiert mehrere Server nacheinander,
// weil einzelne Overpass-Server oft überlastet sind (429/504). Ergebnis wird 1 Tag gecacht.
const MIRRORS = [
  'https://overpass-api.de/api/interpreter',
  'https://overpass.kumi.systems/api/interpreter',
  'https://overpass.private.coffee/api/interpreter',
  'https://maps.mail.ru/osm/tools/overpass/api/interpreter',
];
const J = (o, s = 200, extra = {}) => new Response(JSON.stringify(o), { status: s, headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*', ...extra } });

export async function onRequestGet(ctx) {
  const u = new URL(ctx.request.url);
  const lat = +u.searchParams.get('lat'), lng = +u.searchParams.get('lng');
  const r = Math.min(50000, Math.max(1000, +u.searchParams.get('r') || 15000));
  if (!isFinite(lat) || !isFinite(lng) || Math.abs(lat) > 90 || Math.abs(lng) > 180) return J({ ok: false }, 400);
  const la = lat.toFixed(2), lo = lng.toFixed(2);
  const key = new Request(`https://cache.qarib/near/${la}/${lo}/${r}`);
  const cache = caches.default;
  const hit = await cache.match(key); if (hit) return hit;

  const sel = `["amenity"="place_of_worship"]["religion"="muslim"](around:${r},${la},${lo})`;
  const q = `[out:json][timeout:25];(node${sel};way${sel};relation${sel};);out center 60;`;
  let last = '';
  for (const m of MIRRORS) {
    try {
      const ac = new AbortController(); const t = setTimeout(() => ac.abort(), 12000);
      const res = await fetch(m, { method: 'POST', body: 'data=' + encodeURIComponent(q), headers: { 'Content-Type': 'application/x-www-form-urlencoded', 'User-Agent': 'qarib.pages.dev (mosque finder)' }, signal: ac.signal });
      clearTimeout(t);
      if (!res.ok) { last = m + ' ' + res.status; continue; }
      const j = await res.json();
      if (!j || !Array.isArray(j.elements)) { last = m + ' bad'; continue; }
      const out = j.elements.map(e => {
        const a = e.lat ?? e.center?.lat, b = e.lon ?? e.center?.lon, g = e.tags || {};
        return { name: g['name:ar'] || g.name || g['name:de'] || g['name:en'] || '', city: g['addr:city'] || '', lat: a, lng: b };
      }).filter(x => x.lat != null);
      const resp = J({ ok: true, r, mosques: out }, 200, { 'Cache-Control': 'public, max-age=86400' });
      ctx.waitUntil(cache.put(key, resp.clone()));
      return resp;
    } catch (e) { last = m + ' ' + (e.name || 'err'); }
  }
  return J({ ok: false, err: last }, 502);
}
