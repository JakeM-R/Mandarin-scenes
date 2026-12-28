// Built by tools/build.py. Edit tools/sw.template.js, not sw.js.
const NAME = 'scenes-__VERSION__', FILES = __FILES__;
// All or nothing: a new version only takes over once every file is saved.
self.addEventListener('install', e => e.waitUntil((async () => {
  const c = await caches.open(NAME);
  await c.addAll(['./', ...FILES].map(f => new Request(f, { cache: 'no-cache' })));
  await self.skipWaiting();
})()));
self.addEventListener('activate', e => e.waitUntil((async () => {
  for (const k of await caches.keys()) if (k.startsWith('scenes-') && k !== NAME) await caches.delete(k);
  await self.clients.claim();
})()));
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin) return;
  e.respondWith((async () => {
    const c = await caches.open(NAME);
    const hit = await c.match(u.href, { ignoreSearch: true }) || (r.mode === 'navigate' && await c.match('./'));
    if (!hit) return fetch(r);
    // iPhones ask for sound in pieces and refuse a whole file in reply.
    const m = /^bytes=(\d+)-(\d*)$/.exec(r.headers.get('range') || '');
    if (!m) return hit;
    const b = await hit.arrayBuffer(), from = +m[1], to = m[2] ? Math.min(+m[2], b.byteLength - 1) : b.byteLength - 1;
    return new Response(b.slice(from, to + 1), { status: 206, headers: {
      'Content-Type': hit.headers.get('Content-Type') || 'audio/mpeg', 'Accept-Ranges': 'bytes',
      'Content-Range': `bytes ${from}-${to}/${b.byteLength}`, 'Content-Length': String(to - from + 1) } });
  })());
});
