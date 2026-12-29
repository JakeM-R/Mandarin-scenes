// The notebook on the desk: progress, what to practise, every word so far, and a copy of it all to keep.
(() => {
const P = PROGRESS, read = () => { try { return JSON.parse(localStorage.getItem('scene')) || {}; } catch (e) { return {}; } };
const write = o => { try { localStorage.setItem('scene', JSON.stringify({ ...read(), ...o })); } catch (e) {} };
const esc = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
const css = `
@font-face{font-family:WenKai;font-display:swap;src:url(fonts/lxgw-wenkai.woff2) format('woff2')}
#nb{position:fixed;inset:0;z-index:20;display:grid;place-items:center;padding:calc(12px + env(safe-area-inset-top,0px)) 12px calc(12px + env(safe-area-inset-bottom,0px));background:rgba(20,14,16,0);opacity:0;transition:opacity .35s,background .35s;font:18px/32px WenKai,'Libre Baskerville',serif;color:#2f3347;perspective:1800px}
#nb.on{opacity:1;background:rgba(24,15,14,.42)}#nb *{box-sizing:border-box}
#nb .cover{position:relative;width:100%;max-width:470px;height:100%;max-height:800px;background:#37485c;border-radius:6px 14px 14px 6px;padding:40px 12px 12px 5px;box-shadow:0 26px 50px rgba(10,5,8,.55),inset 0 0 0 1.5px #1d2530;transform:translateY(26px) scale(.94);transition:transform .4s cubic-bezier(.2,.7,.2,1)}
#nb.on .cover{transform:none}
/* pages underneath, so it has some thickness */
#nb .stack{position:absolute;inset:40px 8px 8px 5px;border-radius:2px 9px 9px 2px;background:repeating-linear-gradient(90deg,#d9ccb6 0 1px,#efe5d3 1px 3px);box-shadow:0 0 0 1px #6b5c50}
#nb .page{position:absolute;inset:40px 13px 13px 5px;border-radius:2px 8px 8px 2px;overflow:hidden;background:#f1e8d8;box-shadow:0 0 0 1px #57493f;transform-origin:0 50%;backface-visibility:hidden}
#nb .page.out{animation:nbout .5s cubic-bezier(.4,0,.7,1) forwards;z-index:3}#nb .page.in{animation:nbin .5s cubic-bezier(.2,.4,.3,1) both;z-index:3}
@keyframes nbout{to{transform:rotateY(-105deg);filter:brightness(.72)}}@keyframes nbin{from{transform:rotateY(-105deg);filter:brightness(.72)}}
/* ruled paper: the lines move with the words */
#nb .in{height:100%;overflow:auto;-webkit-overflow-scrolling:touch;padding:16px 20px 48px 46px;background:linear-gradient(90deg,transparent 35px,rgba(190,88,78,.42) 35px 36.2px,transparent 36.2px) local,repeating-linear-gradient(transparent 0 31px,#d3c5ae 31px 32px) local 0 11px,radial-gradient(130% 90% at 12% 6%,rgba(255,226,170,.55),rgba(255,226,170,0) 60%),#f1e8d8}
#nb .page::after{content:'';position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,rgba(70,45,40,.34),rgba(70,45,40,.08) 14px,transparent 30px)}
#nb h2{font:italic 27px/64px 'Libre Baskerville',Georgia,serif;margin:0;color:#2a3350}#nb h3{font:inherit;color:#96443c;margin:32px 0 0}
#nb p{margin:0}#nb h3.off{color:#8a7d78;margin-top:0}#nb .les{color:#96443c}#nb h3+.les{margin:0}#nb .w+.les{margin-top:32px}#nb .dim{color:#6a6068}
/* tabs cut into the edge of the pages */
#nb .tabs{position:absolute;left:14px;right:58px;top:4px;height:44px;display:flex;gap:3px}
#nb .tabs button{flex:1 1 auto;min-width:0;min-height:44px;border:1px solid #57493f;border-bottom:0;border-radius:8px 8px 0 0;font:min(16px,4.05vw)/1 WenKai,serif;white-space:nowrap;color:#33303c;padding:0 3px 4px;cursor:pointer;margin-top:4px;touch-action:manipulation}
#nb .tabs button:nth-child(1){background:#d9b98c}#nb .tabs button:nth-child(2){background:#c98f7c}#nb .tabs button:nth-child(3){background:#9fb09a}#nb .tabs button:nth-child(4){background:#a3adc2}
#nb .tabs button[aria-selected=true]{background:#f1e8d8;margin-top:0;z-index:4;position:relative}
#nb .shut{position:absolute;right:6px;top:0;width:44px;height:44px;border:0;background:none;color:#efe5d3;cursor:pointer;display:grid;place-items:center}
#nb :focus-visible{outline:2.5px solid #96443c;outline-offset:2px}
#nb .row{display:flex;gap:10px;align-items:baseline;min-height:32px}#nb .row>:last-child{margin-left:auto;text-align:right}
#nb .w{display:grid;grid-template-columns:minmax(58px,auto) 1fr auto;column-gap:12px;align-items:center;min-height:64px}
#nb .w b{font:400 29px/64px WenKai,serif;white-space:nowrap}#nb .w span{line-height:32px;min-width:0}#nb .w i{font-style:normal;display:block;color:#5a6488}
#nb .w i.one{display:inline;margin-right:6px}
#nb .z{display:block;width:34px;height:34px}#nb .z path{fill:none;stroke:#cbbca4;stroke-width:3;stroke-linecap:round}#nb .z .y{stroke:#2a3350;stroke-width:3.6}
#nb .cal{display:grid;grid-template-columns:repeat(7,32px);justify-content:start;text-align:center;color:#6a6068}#nb .cal svg{display:block;width:32px;height:32px}
#nb .big{display:block;width:100%;min-height:52px;margin:12px 0 0;border:0;border-radius:4px;background:#2a3350;color:#f6eedf;font:19px/1.2 WenKai,serif;cursor:pointer;touch-action:manipulation}
#nb .opt{display:flex;flex-wrap:wrap;gap:0 22px}#nb .opt button,#nb .link{border:0;background:none;font:inherit;color:#2f3347;padding:0;min-height:44px;cursor:pointer;touch-action:manipulation}
#nb .opt button[aria-pressed=true]{background:radial-gradient(closest-side,transparent 88%,transparent) ,url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 40' preserveAspectRatio='none' fill='none' stroke='%2396443c' stroke-width='1.8'%3E%3Cpath vector-effect='non-scaling-stroke' d='M12 9C34 1 78 0 92 12 104 25 84 38 48 38 14 38-4 30 4 17 9 9 30 4 60 4'/%3E%3C/svg%3E") center/100% 34px no-repeat;padding:0 14px;margin:0 -14px}
#nb .link{text-decoration:underline;text-underline-offset:5px;text-decoration-color:#96443c;display:block}
@media(prefers-reduced-motion:reduce){#nb,#nb *{animation-duration:.01s!important;transition:none!important}}`;
// one 正 is five strokes, the way people keep count in China
const Z = ['M7 8.5C15 7.6 25 7.4 33.5 7', 'M20.5 8C20.8 16 20.6 25 20.4 33', 'M21 19.5C25 19 28 18.8 31 18.8', 'M11.5 18C11.8 23 11.6 28 11.3 33', 'M4.5 33.8C14 32.8 27 32.6 36 33'];
const zheng = n => `<svg class="z" viewBox="0 0 40 40" role="img" aria-label="${n} of 5 strokes">${Z.map((d, i) => `<path class="${i < n ? 'y' : ''}" d="${d}"/>`).join('')}</svg>`;
let LS = null, K = {}, root = null, now = 0, close = null;
const need = src => new Promise((ok, no) => { const s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = no; document.head.append(s); });
const lessons = async () => { if (LS) return; for (let i = 1; i <= 24; i++) { const f = `lesson${String(i).padStart(2, '0')}.js`; if (window.LESSONS && LESSONS[String(i).padStart(2, '0')]) continue; try { const r = await fetch(f, { method: 'GET' }); if (!r.ok) break; await need(f); } catch (e) { break; } } LS = window.LESSONS || {}; K = P.known(LS); };
const fin = S => (S.finished || []).filter(i => LS[i]);
const WORDS = S => S.words || 'Both';
// the practice list keeps pinyin and meaning on one line, to fit more in
const row = (k, S, right) => `<div class="w"><b lang="zh">${WORDS(S) == 'Pinyin' ? '' : k.z}${WORDS(S) == 'Pinyin' ? `<span style="font-size:23px">${k.p}</span>` : ''}</b><span>${WORDS(S) == 'Both' ? `<i${right ? ' class="one"' : ''}>${k.p}</i>${right ? ' ' : ''}` : ''}${esc(k.e)}${right || ''}</span>`;
const secs = r => { const t = (r.turns || []).map(x => x.ms).filter(Boolean); return t.length ? t.reduce((a, b) => a + b, 0) / t.length / 1000 : 0; };
const PAGES = [
  ['Progress', S => { const W = S.w || {}, F = fin(S), all = Object.values(K).filter(k => F.includes(k.id)), say = all.filter(k => k.say), firm = say.filter(k => (W[k.z] || {}).n >= 5).length, some = say.filter(k => { const n = (W[k.z] || {}).n; return n > 0 && n < 5; }).length;
    const days = new Set([...(S.days || []), ...(S.runs || []).filter(r => r.at).map(r => P.today(new Date(r.at)))]), t = new Date(), mon = (t.getDay() + 6) % 7; let cal = 'MTWTFSS'.split('').map(d => `<span>${d}</span>`).join(''), used = 0;
    for (let i = 0; i < 28; i++) { const d = new Date(t.getFullYear(), t.getMonth(), t.getDate() - mon - 21 + i), k = P.today(d), on = days.has(k), later = i > 21 + mon, is = i == 21 + mon; if (on && i >= 21) used++; cal += `<svg viewBox="0 0 32 32" aria-hidden="true">${on ? '<path d="M16 7.5c5.4-.6 8.8 3.2 8.5 8.4-.3 5.300-3.700 8.700-8.800 8.500-5.200-.2-8.300-3.600-8.100-8.500.2-4.900 3.500-7.900 8.400-8.400z" fill="#2a3350"/>' : later ? '' : '<circle cx="16" cy="16" r="2" fill="#b7a68d"/>'}${is ? '<path d="M17 4c7.400.2 11.400 5.300 11 12-.4 7-5.300 11.300-12 11-7-.3-11.300-4.800-11-11.500C5.300 8.600 9.900 4 18.500 4.600" fill="none" stroke="#96443c" stroke-width="1.6"/>' : ''}</svg>`; }
    const L = COURSE.chapters.map((c, n) => { const ids = c.titles.map((t, i) => COURSE.id(n * 6 + i)), on = n == 0 || F.includes(COURSE.id(n * 6 - 1)); if (!on) return `<h3 class="off">Chapter ${n + 1}: ${esc(c.name)}</h3>`; return `<h3>Chapter ${n + 1}: ${esc(c.name)}</h3>` + ids.map(id => { const r = (S.runs || []).filter(x => x.v == 3 && x.kind != 'practice' && (x.l || '01') == id); if (!F.includes(id)) return `<div class="row dim"><span>${+id}. ${esc(COURSE.titles[id - 1])}</span><span></span></div>`;
      const a = r[0], z = r[r.length - 1], s0 = a && secs(a), s1 = z && secs(z); return `<div class="row"><span>${+id}. ${esc(LS[id].title)}</span><span>✓</span></div>${z ? `<p class="dim">${z.first} of ${z.of} right first time.${s1 ? r.length > 1 && s0 ? ` ${s0.toFixed(1)} seconds to answer at first, ${s1.toFixed(1)} now.` : ` ${s1.toFixed(1)} seconds to answer.` : ''}</p>` : ''}`; }).join(''); }).join('');
    return `<h2>${S.name ? esc(S.name) + '’s progress' : 'Progress'}</h2><p>${say.length ? `${all.length} words met. ${firm ? `${firm} known well, ` : ''}${some} on the way.` : 'Nothing here yet. Finish Lesson 1 and it starts filling up.'}</p><h3>Days you practised</h3><div class="cal" role="img" aria-label="${used} days this week">${cal}</div><h2 style="margin-top:32px">${COURSE.name}</h2>${L}`; }],
  ['Practise', S => { const w = P.weak(S, K).slice(0, 8); if (!fin(S).length) return '<h2>Practise</h2><p>Finish Lesson 1 first. Words you’re unsure of will be listed here.</p>';
    return `<h2>Worth another go</h2>${w.length ? `<p>The words you’re least sure of, in short sentences. About three minutes.</p><button class="big" data-go="lesson.html?practise=1">Practise these</button><div style="height:20px"></div>${w.map(k => row(k, S, `<br><span class="dim">${k.why}</span>`) + zheng(k.n) + '</div>').join('')}` : '<p>Nothing needs work today. Come back tomorrow, or practise anyway.</p><button class="big" data-go="lesson.html?practise=1">Practise anyway</button>'}`; }],
  ['Words', S => { const F = fin(S), W = S.w || {}; if (!F.length) return '<h2>Words</h2><p>Finish Lesson 1 and its words go here.</p>';
    return `<h2>Words so far</h2><p>Each word grows a <span lang="zh">正</span>, the way people keep count in China. Get it right from memory and it gains a stroke, one a day at most. Miss it and it loses one. Five strokes: you know it.</p>${[...F].reverse().map((id, i, a0) => { const cn = Math.floor((id - 1) / 6), top = i == 0 || Math.floor((a0[i - 1] - 1) / 6) != cn ? `<h3>Chapter ${cn + 1}: ${esc(COURSE.chapters[cn].name)}</h3>` : ''; const a = Object.values(K).filter(k => k.id == id), s = a.filter(k => k.say), u = a.filter(k => !k.say); return `${top}<p class="les">${+id}. ${esc(LS[id].title)}</p>${s.map(k => row(k, S) + zheng((W[k.z] || {}).n || 0) + '</div>').join('')}${u.length ? `<p class="dim">Just to understand</p>${u.map(k => row(k, S) + '<span></span></div>').join('')}` : ''}`; }).join('')}`; }],
  ['Set up', S => `<h2>Set up</h2><p>Write words as</p><div class="opt">${['Characters', 'Pinyin', 'Both'].map(o => `<button data-words="${o}" aria-pressed="${WORDS(S) == o}">${o}</button>`).join('')}</div><h3>Keep a copy</h3><p>This notebook lives only on this phone. If you delete the app, it’s gone, so save a copy now and then.</p><button class="big" data-do="copy">Save a copy</button><button class="link" data-do="load">Put a saved copy back</button><p id="nbsay" role="status"></p><input type="file" accept=".json,application/json" tabindex="-1" aria-hidden="true" style="position:absolute;width:1px;height:1px;opacity:0;pointer-events:none">`]
];
const draw = (i, dir) => { const S = read(), old = root.querySelector('.page:not(.out)'), pg = document.createElement('div'); pg.className = 'page'; pg.setAttribute('role', 'tabpanel'); pg.innerHTML = `<div class="in" tabindex="-1">${PAGES[i][1](S)}</div>`;
  const cover = root.querySelector('.cover'); if (old && dir > 0) { cover.insertBefore(pg, old); old.classList.add('out'); setTimeout(() => old.remove(), 480); } else { cover.append(pg); if (old && dir < 0) { pg.classList.add('in'); setTimeout(() => { old.remove(); pg.classList.remove('in'); }, 500); } else if (old) old.remove(); }
  now = i; root.querySelectorAll('.tabs button').forEach((b, n) => b.setAttribute('aria-selected', n == i)); return pg; };
const turn = i => { if (i == now || i < 0 || i >= PAGES.length || root.querySelector('.out,.in.page')) return; draw(i, i > now ? 1 : -1); };
const tell = t => { const e = root.querySelector('#nbsay'); if (e) e.textContent = t; };
const copy = async () => { const f = new File([JSON.stringify({ app: 'mandarin-scenes', v: 1, saved: new Date().toISOString(), data: read() }, null, 1)], `Mandarin Scenes ${P.today()}.json`, { type: 'application/json' });
  try { if (navigator.canShare && navigator.canShare({ files: [f] })) { await navigator.share({ files: [f] }); tell('Saved.'); return; } } catch (e) { if (e.name == 'AbortError') return; }
  const a = document.createElement('a'); a.href = URL.createObjectURL(f); a.download = f.name; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 4000); tell('Saved to your downloads.'); };
const bring = async f => { let d; try { d = JSON.parse(await f.text()); } catch (e) {} if (!d || d.app != 'mandarin-scenes' || !d.data || typeof d.data != 'object') return tell('That isn’t a copy of this notebook.');
  const e = root.querySelector('#nbsay'); e.innerHTML = `Replace what’s on this phone with the copy from ${esc(new Date(d.saved).toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' }))}? <button class="link">Yes, replace it</button>`; e.querySelector('button').onclick = () => { localStorage.setItem('scene', JSON.stringify(d.data)); location.reload(); }; };
window.NOTEBOOK = { get isOpen() { return !!root; },
  async open(page = 0, onclose) { if (root) return; close = onclose; await lessons(); if (!document.getElementById('nbcss')) document.head.append(Object.assign(document.createElement('style'), { id: 'nbcss', textContent: css }));
    try { await Promise.race([document.fonts.load('18px WenKai', '你好Aǐ'), new Promise(r => setTimeout(r, 900))]); } catch (e) {}
    root = document.createElement('div'); root.id = 'nb'; root.setAttribute('role', 'dialog'); root.setAttribute('aria-label', 'Notebook'); root.innerHTML = `<div class="cover"><div class="tabs" role="tablist">${PAGES.map(p => `<button role="tab">${p[0]}</button>`).join('')}</div><button class="shut" aria-label="Close the notebook"><svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 4l12 12M16 4L4 16"/></svg></button><div class="stack"></div></div>`; document.body.append(root); draw(page, 0);
    root.querySelectorAll('.tabs button').forEach((b, i) => b.onclick = () => turn(i)); root.querySelector('.shut').onclick = () => this.shut();
    let x0 = 0, y0 = 0; root.addEventListener('pointerdown', e => { x0 = e.clientX; y0 = e.clientY; }); root.addEventListener('touchend', e => { const t = e.changedTouches[0], dx = t.clientX - x0, dy = t.clientY - y0; if (Math.abs(dx) > 60 && Math.abs(dx) > Math.abs(dy) * 1.8) turn(now + (dx < 0 ? 1 : -1)); });
    root.addEventListener('click', e => { if (e.target == root) return this.shut(); const b = e.target.closest('button'); if (!b) return; if (b.dataset.go) location.href = b.dataset.go; if (b.dataset.words) { write({ words: b.dataset.words }); draw(now, 0); window.dispatchEvent(new Event('words')); } if (b.dataset.do == 'copy') copy(); if (b.dataset.do == 'load') { const f = root.querySelector('input'); f.onchange = () => f.files[0] && bring(f.files[0]); f.click(); } });
    root.offsetWidth; root.classList.add('on'); root.querySelector('.shut').focus({ preventScroll: true }); },
  shut() { if (!root) return; const r = root; root = null; r.classList.remove('on'); setTimeout(() => r.remove(), 380); close && close(); } };
addEventListener('keydown', e => { if (!root) return; if (e.key == 'Escape') { e.stopImmediatePropagation(); NOTEBOOK.shut(); } if (e.key == 'ArrowRight') turn(now + 1); if (e.key == 'ArrowLeft') turn(now - 1); }, true);
})();
