// The notebook's bits of paper from Lesson 7 on. Lessons 1 to 6 are in rewards.js and index.html, and this adds to the same two lists.
// KEEPS: n its name, p the line under it, hear what it plays. p can be a function of the saved data. PAPER: draws it. S is the saved data, d the day it was earned.
// Only lessons that are open and finished show in the notebook, so the ones after COURSE.live stay out of sight.
// Every Chinese word here has been taught by its lesson, and is in fonts/lxgw-wenkai.woff2. Nothing else is: check before adding one.
Object.assign(KEEPS, {
  '07': { n: 'Fruit bag', p: 'You found out both prices, and paid in cash. She gave you one for nothing.', hear: () => ['这个不要钱', 's-gift'] },
  '08': { n: 'Teahouse bill', p: 'He brought exactly what you asked for. You put it right.', hear: () => ['您的茶', 'o-tea'] },
  '09': { n: 'Order slip', p: 'The dumplings had sold out. The noodles were “not spicy”.', hear: () => ['我的菜非常好吃', 'z-proud'] },
  '10': { n: 'Li Ming’s napkin', p: 'He ordered for you, and got it wrong. He’s written it down for next time.', hear: () => ['我们都吃包子', 'l10-all'] },
  '11': { n: 'Price tag', p: 'She named a price, and you talked about it.', hear: () => ['很便宜了', 's-11-low'] },
  '12': { n: 'Restaurant bill', p: 'There was a dish on it you never ordered.', hear: () => ['对不起', 'x-sorry'] }
});
(() => {
  const ZH = 'WenKai,serif', EN = 'Outfit,sans-serif', SERIF = "'Libre Baskerville',serif", INK = '#2a3350', BIRO = '#2f4a7a', GREY = '#8a8276', RED = '#b03a30';
  // cut: not a plain rectangle, so its shadow follows its edge
  const cut = c => { c.style.cssText = 'box-shadow:none;filter:drop-shadow(0 0 .6px rgba(60,40,36,.7)) drop-shadow(1px 2px 3px rgba(60,40,36,.32))'; return c; };
  const C = (w, h, f) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'); x.lineCap = x.lineJoin = 'round'; f(x, w, h); return c; };
  // t: the words, then where, how big and what colour. a: left, center or right. r: turned a little, as handwriting is
  const say = (x, t, X, Y, size, col, font = ZH, a = 'left', r = 0) => { x.save(); x.translate(X, Y); x.rotate(r); x.font = `${size}px ${font}`; x.fillStyle = col; x.textAlign = a; x.fillText(t, 0, 0); x.restore(); };
  const line = (x, pts, col, w = 2, dash) => { x.save(); x.strokeStyle = col; x.lineWidth = w; x.setLineDash(dash || []); x.beginPath(); pts.forEach((p, i) => p.length > 2 ? x.quadraticCurveTo(...p) : i ? x.lineTo(...p) : x.moveTo(...p)); x.stroke(); x.restore(); };
  const shape = (x, pts, col) => { x.fillStyle = col; x.beginPath(); pts.forEach((p, i) => p.length > 2 ? x.quadraticCurveTo(...p) : i ? x.lineTo(...p) : x.moveTo(...p)); x.closePath(); x.fill(); };
  // crossed out by hand, and a tick
  const strike = (x, X, Y, w, col, t = 6) => line(x, [[X, Y + 5], [X + w * .5, Y - 9, X + w, Y - 3]], col, t);
  const tick = (x, X, Y, s, col, t = 7) => line(x, [[X, Y], [X + s * .32, Y + s * .36], [X + s, Y - s * .55]], col, t);
  const fold = (x, a, b, w = 7) => { line(x, [a, b], 'rgba(80,60,40,.13)', w); line(x, [[a[0] + 2, a[1] + 2], [b[0] + 2, b[1] + 2]], 'rgba(255,255,255,.4)', 2); };
  Object.assign(PAPER, {
    // brown paper, cut with a zigzag, two peaches printed on it and her sums in pencil
    '07': () => cut(C(520, 600, (x, w, h) => { const P = '#4a4440', top = []; for (let i = 0; i <= 26; i++) top.push([i * 20, i % 2 ? 0 : 15]); shape(x, [...top, [w, h], [0, h]], '#c69a68'); shape(x, [[0, 15], [46, 15], [46, h], [0, h]], '#b58856'); shape(x, [[w - 46, 15], [w, 15], [w, h], [w - 46, h]], '#b58856'); line(x, [[46, 18], [46, h]], 'rgba(90,58,30,.4)', 2); line(x, [[w - 46, 18], [w - 46, h]], 'rgba(90,58,30,.4)', 2);
      x.globalAlpha = .13; for (let i = 0; i < 90; i++) line(x, [[(i * 197) % w, 24 + (i * 131) % h], [(i * 197) % w + 10 + i % 17, 25 + (i * 131) % h]], i % 2 ? '#fff' : '#5a3a1e', 2); x.globalAlpha = 1; line(x, [[48, h - 92], [w - 48, h - 92]], 'rgba(90,58,30,.28)', 3);
      const peach = (X, Y, s, r) => { x.save(); x.translate(X, Y); x.rotate(r); x.scale(s, s); x.fillStyle = '#bf5f48'; x.beginPath(); x.moveTo(0, -46); x.bezierCurveTo(54, -62, 74, 0, 48, 34); x.bezierCurveTo(32, 56, 12, 58, 0, 66); x.bezierCurveTo(-12, 58, -32, 56, -48, 34); x.bezierCurveTo(-74, 0, -54, -62, 0, -46); x.fill(); x.strokeStyle = '#c69a68'; x.lineWidth = 5; x.beginPath(); x.moveTo(2, -42); x.quadraticCurveTo(-24, 4, 0, 48); x.stroke(); x.fillStyle = '#4f6b4a'; x.beginPath(); x.moveTo(0, -48); x.quadraticCurveTo(20, -92, 70, -78); x.quadraticCurveTo(48, -44, 0, -48); x.fill(); x.restore(); }; peach(206, 190, 1.35, -.12); peach(330, 214, 1.15, .2);
      say(x, '两个', 92, 394, 78, P, ZH, 'left', -.05); say(x, '十八块', 196, 482, 88, P, ZH, 'left', -.05); line(x, [[198, 508], [320, 490, 456, 490]], P, 5); })),
    // pale green, ruled in red from top to bottom, with a ring where the pot stood
    '08': () => C(600, 460, (x, w, h) => { x.fillStyle = '#dfe3cd'; x.fillRect(0, 0, w, h); const G = '#4f6b55'; x.strokeStyle = G; x.lineWidth = 4; x.strokeRect(24, 24, w - 48, h - 48); x.lineWidth = 1.5; x.strokeRect(33, 33, w - 66, h - 66); for (const X of [180, 318, 456]) line(x, [[X, 34], [X, h - 34]], 'rgba(79,107,85,.6)', 2);
      x.save(); x.strokeStyle = 'rgba(134,90,44,.34)'; x.lineWidth = 13; x.beginPath(); x.arc(478, 330, 92, .5, 6.1); x.stroke(); x.lineWidth = 4; x.beginPath(); x.arc(480, 331, 79, 1.2, 5.6); x.stroke(); x.restore();
      const down = (t, X, Y, s, c) => [...t].forEach((z, i) => say(x, z, X, Y + i * s * 1.08, s, c, ZH, 'center')); down('热茶', 387, 112, 74, INK); down('一杯', 387, 308, 62, INK); down('冷水', 249, 112, 74, INK); down('一杯', 249, 308, 62, INK); down('二十六块', 107, 118, 74, RED);
      // the teapot at the head of the page
      x.fillStyle = G; x.beginPath(); x.ellipse(514, 148, 32, 27, 0, 0, 7); x.fill(); shape(x, [[500, 122], [514, 112, 528, 122]], G); x.beginPath(); x.arc(514, 112, 5, 0, 7); x.fill(); line(x, [[484, 156], [474, 140], [470, 130]], G, 9); x.strokeStyle = G; x.lineWidth = 6; x.beginPath(); x.arc(548, 146, 14, -1.3, 1.5); x.stroke(); }),
    // yellow, off a pad, with a splash of chilli oil
    '09': () => C(470, 600, (x, w, h) => { x.fillStyle = '#efd98a'; x.fillRect(0, 0, w, h); x.fillStyle = '#f1e8d8'; for (let i = 0; i < 16; i++) { x.beginPath(); x.arc(i * 31 + 2, 0, 8, 0, 7); x.fill(); } line(x, [[0, 34], [w, 34]], 'rgba(120,90,30,.35)', 2, [3, 9]);
      say(x, 'No.', 34, 94, 28, '#8d7434', EN); say(x, '0427', 84, 95, 38, RED, SERIF); for (const y of [122, 262, 402, 542]) line(x, [[34, y], [w - 34, y]], '#c2a64f', 2); line(x, [[344, 122], [344, 542]], '#c2a64f', 2);
      say(x, '饺子', 56, 228, 100, BIRO, ZH, 'left', -.03); strike(x, 44, 192, 250, BIRO, 8); strike(x, 52, 206, 236, BIRO, 5); say(x, '面条儿', 50, 366, 92, BIRO, ZH, 'left', -.03); tick(x, 366, 334, 58, BIRO, 8); say(x, '不辣！', 56, 506, 92, BIRO, ZH, 'left', -.03);
      for (const [X, Y, r, a] of [[392, 492, 40, .55], [346, 548, 13, .6], [428, 432, 9, .6], [438, 556, 17, .5], [306, 440, 6, .6]]) { const g = x.createRadialGradient(X, Y, r * .2, X, Y, r); g.addColorStop(0, `rgba(190,56,24,${a * .55})`); g.addColorStop(.9, `rgba(172,40,18,${a})`); g.addColorStop(1, 'rgba(172,40,18,0)'); x.fillStyle = g; x.beginPath(); x.ellipse(X, Y, r, r * .9, .4, 0, 7); x.fill(); } }),
    // a white napkin, unfolded, in Li Ming's biro
    '10': () => cut(C(560, 560, (x, w, h) => { const E = []; const n = 20, s = w / n; for (let i = 0; i < n; i++) E.push([i * s, 7], [(i + .5) * s, -7, (i + 1) * s, 7]); for (let i = 0; i < n; i++) E.push([w - 7, i * s + 3], [w + 7, (i + .5) * s, w - 7, (i + 1) * s]); for (let i = n; i > 0; i--) E.push([i * s, h - 7], [(i - .5) * s, h + 7, (i - 1) * s, h - 7]); for (let i = n; i > 0; i--) E.push([7, i * s], [-7, (i - .5) * s, 7, (i - 1) * s + 3]); shape(x, E, '#fbf9f4');
      x.fillStyle = '#dcd6ca'; for (let i = 0; i < 26; i++) for (const q of [26, 42]) for (const [X, Y] of [[q + i * (w - 2 * q) / 25, q], [q + i * (w - 2 * q) / 25, h - q], [q, q + i * (h - 2 * q) / 25], [w - q, q + i * (h - 2 * q) / 25]]) { x.beginPath(); x.arc(X, Y, 2.6, 0, 7); x.fill(); } fold(x, [w / 2, 10], [w / 2, h - 10], 9); fold(x, [10, h / 2], [w - 10, h / 2], 9);
      const B = '#2c4f9e'; say(x, '鸡蛋', 76, 142, 74, B, ZH, 'left', -.05); strike(x, 66, 112, 172, B, 6); say(x, '水果', 306, 160, 74, B, ZH, 'left', .03); strike(x, 296, 138, 172, B, 6); say(x, '面条儿', 92, 258, 74, B, ZH, 'left', -.03); strike(x, 80, 232, 246, B, 6); say(x, '大包子', 78, 424, 112, B, ZH, 'left', -.05); tick(x, 432, 380, 74, B, 9); line(x, [[84, 458], [230, 436, 424, 446]], B, 6); })),
    // off the jacket: card with cut corners, string through the eye, her marker pen
    '11': () => cut(C(660, 430, (x, w, h) => { shape(x, [[132, 62], [w - 14, 62], [w - 14, h - 14], [132, h - 14], [52, h - 84], [52, 132]], '#2f5358'); x.strokeStyle = '#7fa0a0'; x.lineWidth = 3; x.stroke(new Path2D('M140 78H630V400H140L68 338V140Z'));
      shape(x, [[170, 96], [w - 34, 96], [w - 34, h - 34], [170, h - 34]], '#f3ead8'); x.fillStyle = '#e2c383'; x.beginPath(); x.arc(108, 239, 21, 0, 7); x.fill(); x.fillStyle = '#4a3830'; x.beginPath(); x.arc(108, 239, 11, 0, 7); x.fill(); line(x, [[104, 236], [30, 190, 60, 110], [110, 24, 322, 0]], '#cdb88e', 6); line(x, [[112, 236], [84, 170, 116, 118], [170, 44, 338, 0]], '#dccba8', 6);
      say(x, '一百二十块', 200, 168, 62, '#6f675c', ZH); strike(x, 190, 148, 330, RED, 8); strike(x, 196, 160, 318, RED, 5); say(x, '九十块', 196, 322, 124, RED, ZH, 'left', -.04); x.strokeStyle = INK; x.lineWidth = 4; x.beginPath(); x.arc(572, 146, 34, 0, 7); x.stroke(); say(x, '大', 572, 163, 46, INK, ZH, 'center'); })),
    // pink, printed as a grid. Her pen took the eggs off, and the total down
    '12': () => C(480, 640, (x, w, h) => { x.fillStyle = '#eecdc4'; x.fillRect(0, 0, w, h); x.fillStyle = '#97413a'; x.fillRect(0, 0, w, 78); say(x, 'Dinner', 32, 52, 34, '#f8e6dd', SERIF); say(x, 'Table 7', w - 32, 51, 26, '#f8e6dd', EN, 'right'); const L = '#c98d83'; for (const y of [176, 270, 364, 458]) line(x, [[32, y], [w - 32, y]], L, 2); line(x, [[312, 100], [312, 458]], L, 2);
      [['饺子', 30], ['鸡蛋', 20], ['包子', 12], ['茶', 18]].forEach(([z, n], i) => { const Y = 156 + i * 94; say(x, z, 48, Y, 66, INK, ZH); say(x, n, w - 48, Y - 4, 46, INK, SERIF, 'right'); }); strike(x, 40, 226, 402, RED, 7); strike(x, 46, 238, 392, RED, 5);
      say(x, '80', 54, 556, 62, '#8d6a62', SERIF); strike(x, 42, 538, 104, RED, 7); say(x, '六十块', 176, 566, 88, RED, ZH, 'left', -.04); line(x, [[178, 590], [300, 574, 440, 578]], RED, 5); })
  });
})();
