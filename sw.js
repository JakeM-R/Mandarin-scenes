// Built by tools/build.py. Edit tools/sw.template.js, not sw.js.
const NAME = 'scenes-96c7cf689c', FILES = ["a/beep.mp3", "a/bg.jpg", "a/bg2.jpg", "a/bg3.jpg", "a/body.png", "a/c-au.mp3", "a/c-br.mp3", "a/c-ca.mp3", "a/c-ch.mp3", "a/c-cl.mp3", "a/c-co.mp3", "a/c-cz.mp3", "a/c-de.mp3", "a/c-dk.mp3", "a/c-eg.mp3", "a/c-es.mp3", "a/c-fi.mp3", "a/c-fr.mp3", "a/c-gb.mp3", "a/c-gr.mp3", "a/c-hu.mp3", "a/c-id.mp3", "a/c-ie.mp3", "a/c-in.mp3", "a/c-it.mp3", "a/c-jp.mp3", "a/c-ke.mp3", "a/c-kr.mp3", "a/c-mx.mp3", "a/c-my.mp3", "a/c-ng.mp3", "a/c-nl.mp3", "a/c-no.mp3", "a/c-nz.mp3", "a/c-ph.mp3", "a/c-pk.mp3", "a/c-pl.mp3", "a/c-pt.mp3", "a/c-ro.mp3", "a/c-ru.mp3", "a/c-se.mp3", "a/c-sg.mp3", "a/c-th.mp3", "a/c-tr.mp3", "a/c-ua.mp3", "a/c-us.mp3", "a/c-vn.mp3", "a/c-za.mp3", "a/called-s.mp3", "a/called.mp3", "a/cn-s.mp3", "a/cn.mp3", "a/cnne-s.mp3", "a/cnne.mp3", "a/cnq-s.mp3", "a/cnq.mp3", "a/d-again-s.mp3", "a/d-again.mp3", "a/d-cando.mp3", "a/d-cn.mp3", "a/d-cnne-f.mp3", "a/d-cnne-s.mp3", "a/d-cnne.mp3", "a/d-glad.mp3", "a/d-hi2.mp3", "a/d-hizh.mp3", "a/d-n-anna.mp3", "a/d-n-emma.mp3", "a/d-n-jake.mp3", "a/d-n-lisa.mp3", "a/d-n-mark.mp3", "a/d-n-tom.mp3", "a/d-name-f.mp3", "a/d-name-s.mp3", "a/d-name.mp3", "a/d-ok.mp3", "a/d-okcnne-s.mp3", "a/d-okname-s.mp3", "a/d-okwhere-s.mp3", "a/d-slow-s.mp3", "a/d-slow.mp3", "a/d-thx.mp3", "a/d-what.mp3", "a/d-where-f.mp3", "a/d-where-s.mp3", "a/d-where.mp3", "a/d-zh-s.mp3", "a/d-zh.mp3", "a/desk3.png", "a/dw-body.png", "a/dw-eyes1.png", "a/dw-eyes4.png", "a/dw-eyes5.png", "a/dw-mouth2.png", "a/dw-mouth3.png", "a/dw-mouth4.png", "a/dw-mouth5.png", "a/end.mp3", "a/endwang.mp3", "a/eyes1.png", "a/eyes4.png", "a/eyes5.png", "a/frames.png", "a/glad-s.mp3", "a/glad.mp3", "a/glass2.png", "a/glass3.png", "a/happyq-s.mp3", "a/happyq.mp3", "a/hi1-s.mp3", "a/hi1.mp3", "a/hi2-s.mp3", "a/hi2.mp3", "a/hiwang.mp3", "a/iam-s.mp3", "a/iam.mp3", "a/iamlm-s.mp3", "a/iamlm.mp3", "a/iamne-s.mp3", "a/iamne.mp3", "a/k-au.mp3", "a/k-br.mp3", "a/k-ca.mp3", "a/k-ch.mp3", "a/k-cl.mp3", "a/k-co.mp3", "a/k-cz.mp3", "a/k-de.mp3", "a/k-dk.mp3", "a/k-eg.mp3", "a/k-es.mp3", "a/k-fi.mp3", "a/k-fr.mp3", "a/k-gb.mp3", "a/k-gr.mp3", "a/k-hu.mp3", "a/k-id.mp3", "a/k-ie.mp3", "a/k-in.mp3", "a/k-it.mp3", "a/k-jp.mp3", "a/k-ke.mp3", "a/k-kr.mp3", "a/k-mx.mp3", "a/k-my.mp3", "a/k-ng.mp3", "a/k-nl.mp3", "a/k-no.mp3", "a/k-nz.mp3", "a/k-ph.mp3", "a/k-pk.mp3", "a/k-pl.mp3", "a/k-pt.mp3", "a/k-ro.mp3", "a/k-ru.mp3", "a/k-se.mp3", "a/k-sg.mp3", "a/k-th.mp3", "a/k-tr.mp3", "a/k-ua.mp3", "a/k-us.mp3", "a/k-vn.mp3", "a/k-za.mp3", "a/lmq-s.mp3", "a/me.mp3", "a/metoo-s.mp3", "a/metoo.mp3", "a/mouth2.png", "a/mouth3.png", "a/mouth4.png", "a/mouth5.png", "a/n-anna.mp3", "a/n-emma.mp3", "a/n-jake.mp3", "a/n-lisa.mp3", "a/n-mark.mp3", "a/n-tom.mp3", "a/name-s.mp3", "a/name.mp3", "a/no.mp3", "a/noise.mp3", "a/notme.mp3", "a/ok.mp3", "a/q-anna.mp3", "a/q-emma.mp3", "a/q-jake.mp3", "a/q-lisa.mp3", "a/q-mark.mp3", "a/q-tom.mp3", "a/tease1-s.mp3", "a/tease1.mp3", "a/tease2.mp3", "a/w-case.png", "a/w-coat.png", "a/w-pack.png", "a/wang-s.mp3", "a/wang.mp3", "a/wangq-s.mp3", "a/wangq.mp3", "a/what-s.mp3", "a/what.mp3", "a/whatname-s.mp3", "a/whatname.mp3", "a/where-s.mp3", "a/where.mp3", "a/yes1-s.mp3", "a/yes1.mp3", "a/yes2.mp3", "a/yes3.mp3", "a/yescn.mp3", "a/younot.mp3", "countries.js", "course.js", "fonts/libre-baskerville-latin-400-italic.woff2", "fonts/libre-baskerville-latin-400-normal.woff2", "fonts/lxgw-wenkai.woff2", "fonts/noto-serif-sc.woff2", "fonts/outfit-latin-400-normal.woff2", "fonts/outfit-latin-500-normal.woff2", "fonts/outfit-latin-ext-400-normal.woff2", "fonts/outfit-latin-ext-500-normal.woff2", "icons/icon-180.png", "icons/icon-192.png", "icons/icon-512.png", "index.html", "lesson.html", "lesson01.js", "lesson02.js", "lesson03.js", "lessons.html", "lib/three.min.js", "manifest.webmanifest", "notebook.js", "progress.js", "room/detail.jpg", "room/light.jpg", "room/mesh.bin", "room/room.json", "room/s-dawn.jpg", "room/s-dusk.jpg", "room/s-night.jpg", "room/s-rain.jpg", "room/v-city.png", "room/v-farmland.png", "room/v-lanes.png", "room/v-suburbia.png"];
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
