// GET /api/manifest?s=<token>
// Liefert das normale Manifest, aber mit start_url "/?restore=<token>".
// Grund: Auf dem iPhone hat die installierte App einen eigenen Speicher (getrennt von Safari).
// So nimmt die App beim ersten Start die Gruppen/Moscheen mit, die man in Safari hatte.
const BASE = {"name":"قريب – أذكار ومصحف ومواقيت","short_name":"قريب","scope":"/","display":"standalone","background_color":"#0f184a","theme_color":"#1b2a6b","dir":"rtl","lang":"ar","icons":[{"src":"/icon-192.png","sizes":"192x192","type":"image/png","purpose":"any"},{"src":"/icon-512.png","sizes":"512x512","type":"image/png","purpose":"any"},{"src":"/icon-maskable-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]};
export async function onRequestGet(ctx) {
  const s = new URL(ctx.request.url).searchParams.get('s') || '';
  const ok = /^[A-Za-z0-9_-]{1,6000}$/.test(s);
  const m = { ...BASE, id: '/', start_url: ok ? '/?restore=' + s : '/' };
  return new Response(JSON.stringify(m), { headers: { 'Content-Type': 'application/manifest+json; charset=utf-8', 'Cache-Control': 'no-store' } });
}
