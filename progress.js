// What the app remembers about your practice. Used by the lessons (which write it) and the notebook (which shows it).
// Saved in 'scene': w = { word: { n: strokes 0 to 5, seen, miss, ms, last: day, up: day it gained a stroke, down: day it lost one } }, days = ['2026-12-29', ...]
window.PROGRESS = {
  today(d = new Date()) { return [d.getFullYear(), d.getMonth() + 1, d.getDate()].map(x => String(x).padStart(2, '0')).join('-'); },
  ago(day) { const p = s => { const [y, m, d] = s.split('-').map(Number); return Date.UTC(y, m - 1, d); }; return Math.round((p(this.today()) - p(day)) / 864e5); },
  known(LS) { const o = {}; for (const id of Object.keys(LS).sort()) for (const [z, p, e, say] of LS[id].words || []) o[z] = { z, p, e, say, id }; return o; },
  day(S) { const d = this.today(); S.days = S.days || []; if (!S.days.includes(d)) S.days.push(d); if (S.days.length > 400) S.days.shift(); },
  // you met it, with help on screen
  seen(S, K, list) { this.day(S); S.w = S.w || {}; for (const z of new Set(list)) if (K[z]) { const o = S.w[z] = S.w[z] || { n: 0, seen: 0, miss: 0 }; o.seen++; o.last = this.today(); } },
  // you said it from memory: right first time gains a stroke, wrong loses one, each at most once a day
  test(S, K, right, wrong, ms) { const t = this.today(); this.seen(S, K, [...right, ...wrong]);
    for (const z of new Set(wrong)) if (K[z]) { const o = S.w[z]; o.miss++; o.bad = 1; if (o.down != t) { o.n = Math.max(0, o.n - 1); o.down = t; } }
    for (const z of new Set(right)) if (K[z] && !wrong.includes(z)) { const o = S.w[z]; o.tested = 1; if (ms) o.ms = o.ms ? Math.round(o.ms * .6 + ms * .4) : ms; if (o.up != t && o.down != t) { o.n = Math.min(5, o.n + 1); o.up = t; o.bad = 0; } } },
  // which words most need another go, and why
  weak(S, K) { const W = S.w || {}, F = new Set(S.finished || []), WAIT = [0, 1, 2, 4, 8, 16];
    return Object.values(K).filter(k => k.say && F.has(k.id)).map(k => { const o = W[k.z] || { n: 0 }, d = o.last ? this.ago(o.last) : null; let why = '', s = 0;
      if (o.bad) { s = 6; why = 'missed last time'; } else if (!o.tested) { s = 4; why = 'not tested yet'; } else if (d >= WAIT[o.n]) { s = 2 + Math.min(3, d / (WAIT[o.n] + 1)); why = d > 1 ? `${d} days since you used it` : d ? 'last used yesterday' : ''; if (o.ms > 7000) { s += 1; why = 'slow to come'; } } else if (o.ms > 7000) { s = 1.5; why = 'slow to come'; }
      return { ...k, n: o.n, why, s: s ? s + (5 - o.n) * .3 : 0 }; }).filter(k => k.s && k.why).sort((a, b) => b.s - a.s); }
};
