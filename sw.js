// Built by tools/build.py. Edit tools/sw.template.js, not sw.js.
const NAME = 'scenes-574f986a06', FILES = ["a/beep.mp3", "a/bg.jpg", "a/body.png", "a/called-s.mp3", "a/called.mp3", "a/end.mp3", "a/endwang.mp3", "a/eyes1.png", "a/eyes4.png", "a/eyes5.png", "a/frames.png", "a/hi1-s.mp3", "a/hi1.mp3", "a/hi2-s.mp3", "a/hi2.mp3", "a/hiwang.mp3", "a/iam-s.mp3", "a/iam.mp3", "a/iamlm-s.mp3", "a/iamlm.mp3", "a/lmq-s.mp3", "a/mouth2.png", "a/mouth3.png", "a/mouth4.png", "a/mouth5.png", "a/n-anna.mp3", "a/n-emma.mp3", "a/n-jake.mp3", "a/n-lisa.mp3", "a/n-mark.mp3", "a/n-tom.mp3", "a/name-s.mp3", "a/name.mp3", "a/no.mp3", "a/noise.mp3", "a/notme.mp3", "a/ok.mp3", "a/q-anna.mp3", "a/q-emma.mp3", "a/q-jake.mp3", "a/q-lisa.mp3", "a/q-mark.mp3", "a/q-tom.mp3", "a/tease1-s.mp3", "a/tease1.mp3", "a/tease2.mp3", "a/w-case.png", "a/w-coat.png", "a/w-pack.png", "a/wang-s.mp3", "a/wang.mp3", "a/wangq-s.mp3", "a/wangq.mp3", "a/what-s.mp3", "a/what.mp3", "a/whatname-s.mp3", "a/whatname.mp3", "a/yes1-s.mp3", "a/yes1.mp3", "a/yes2.mp3", "a/yes3.mp3", "a/younot.mp3", "fonts/libre-baskerville-latin-400-italic.woff2", "fonts/libre-baskerville-latin-400-normal.woff2", "fonts/noto-serif-sc.woff2", "fonts/outfit-latin-400-normal.woff2", "fonts/outfit-latin-500-normal.woff2", "fonts/outfit-latin-ext-400-normal.woff2", "fonts/outfit-latin-ext-500-normal.woff2", "icons/icon-180.png", "icons/icon-192.png", "icons/icon-512.png", "index.html", "lesson01.js", "manifest.webmanifest"];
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
    const hit = await c.match(r.mode === 'navigate' ? './' : u.href, { ignoreSearch: true });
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
