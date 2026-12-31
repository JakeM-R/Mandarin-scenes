// node workshop/test/lessons_16_18.js: checks Lessons 16 to 18. Works with or without Lessons 13 to 15 in the folder.
// No word before it's taught, every answer has one outcome and an English meaning, hints are right and can be built, every version is reachable,
// clock times add up, nothing said that isn't recorded, and what comes back from earlier lessons.
const fs = require('fs'), path = require('path'), R = path.join(__dirname, '../..'); global.window = global;
for (const f of ['countries.js', ...fs.readdirSync(R).filter(f => /^lesson\d+\.js$/.test(f)).sort()]) eval(fs.readFileSync(path.join(R, f), 'utf8'));
let bad = 0; const no = (...a) => { bad++; console.log(...a); }, norm = s => s.replace(/[，。！？…]/g, '');
// from the course plan. 上海 is the city in Lesson 15's conversation
const PLAN = { 13: '请问 在 这儿 前 边 超市 洗手间 那儿 里 后 商店', 14: '怎么 这边 那 医院 书店 知道 左 右 上 下 那边', 15: '火车 坐 今天 明天 下午 回 来 车 上午 时候 上海', 16: '现在 点 半 小时 开 晚 分 分钟 时间 还', 17: '喂 打电话 给 晚上 中午 忙 见 星期 饭 找 怎么样', 18: '' };
const SAY = { 16: '现在 点 半 小时 开 晚', 17: '喂 打电话 给 晚上 中午 忙 见 星期', 18: '' };
const BACK = { 16: '今天 坐 来 明天 回 下午 这儿 边 前 在 洗手间 超市 面条儿 饺子 好吃 辣 便宜 右', 17: '半 现在 开 小时 晚 鸡蛋 早上 包子 喜欢 大 慢 一遍 再 会 这个 再见 贵 那 火车', 18: '这儿 洗手间 那 书店 今天 明天 回 火车 下午 半 开 小时 忙 中午 给 打电话 星期' };
const known = id => new Set(['好', '不', '李明', '王兰', '{N}', '{C}', ...Object.keys(LESSONS).filter(i => i < '13').flatMap(i => LESSONS[i].words.map(w => w[0])), ...Object.keys(PLAN).filter(i => i <= id).flatMap(i => PLAN[i].split(' ').filter(Boolean))]);
const spell = (t, K) => { const m = { 0: 1 }; for (let i = 0; i < t.length; i++) if (m[i]) for (let n = 1; n < 6; n++) if (K.has(t.slice(i, i + n))) m[i + n] = 1; return m[t.length]; };
const memo = {}, solve = (k, T) => { if (!k) return 1; const key = k + '/' + T.join(); return memo[key] ??= T.some((t, i) => k.startsWith(t) && solve(k.slice(t.length), T.filter((_, j) => j != i))) ? 1 : 0; };
const BASE = ['你', '我', '叫', '是', '不是', '什么', '名字', '吗', '{N}'];
let total = 0;
for (const id of ['16', '17', '18']) {
  const L = LESSONS[id], K = known(id), upto = Object.keys(LESSONS).filter(i => i <= id), all = k => Object.assign({}, ...upto.map(i => LESSONS[i][k] || {})), gl = all('gl'), clips = all('clips'), py = all('py'), en = all('en'), tone = all('tone'), says = all('says'), said = new Set();
  const ch = (w, t) => spell(norm(t), K) || no(id, w, 'uses a word not taught yet:', t), clip = c => { clips[c] || no(id, 'no line', c); said.add(c); };
  const cut = t => { t = norm(t); const o = []; while (t) { const k = [5, 4, 3, 2].map(i => t.slice(0, i)).find(x => py[x]) || t[0]; o.push(k); t = t.slice(k.length); } return o; };
  const NEW = PLAN[id].split(' ').filter(Boolean);
  if (L.words.map(w => w[0]).sort().join(' ') != [...NEW].sort().join(' ')) no(id, 'word list differs from the plan', L.words.map(w => w[0]).join(' '));
  if (L.words.filter(w => w[3]).map(w => w[0]).sort().join(' ') != SAY[id].split(' ').filter(Boolean).sort().join(' ')) no(id, 'words you say differ from the plan');
  for (const c of L.uses || []) clips[c] && !L.clips[c] || no(id, 'nothing to reuse', c);
  const marks = p => (p.normalize('NFD').match(/[\u0304\u0301\u030c\u0300]/g) || []).length;
  for (const w in L.py) { py[w] && tone[w] || no(id, 'no tones', w); if (tone[w].length != [...w].filter(c => c != '儿').length || tone[w].filter(Boolean).length != marks(L.py[w])) no(id, 'pinyin and tones differ', w, L.py[w], tone[w]); const order = [...L.py[w].normalize('NFD')].map(c => ({ '\u0304': 1, '\u0301': 2, '\u030c': 3, '\u0300': 4 })[c]).filter(Boolean); const spoken = order.map((n, i) => n == 3 && order[i + 1] == 3 && [...w].length > 1 ? 2 : n); if (order.join() != tone[w].filter(Boolean).join() && spoken.join() != tone[w].filter(Boolean).join()) no(id, 'wrong tone mark', w, L.py[w], tone[w]); }
  // 不 is bú before a fourth tone, so those pairs need their own pinyin
  const bu = (w, t) => { const c = cut(t); c.forEach((x, i) => { if (x == '不' && c[i + 1] && (tone[c[i + 1]] || [])[0] == 4) no(id, w, 'should be bú:', x + c[i + 1], 'in', t); }); };
  for (const [k, c] of Object.entries(L.clips)) { ch(k, c.t); bu(k, c.t); says[k.replace(/-s$/, '')] || says[k] || no(id, 'no English for', k); cut(c.t).forEach(w => py[w] || no(id, 'no pinyin', w, 'in', k)); }
  for (const P of L.parts) for (const b of P.beats || []) {
    for (const w of [...(b.line || []), ...(b.tiles || []), ...Object.values(b.to || {})]) { ch(P.t, w); py[w] || no(id, P.t, 'no pinyin', w); tone[w] || no(id, P.t, 'no tones', w); }
    if (b.k == 'free') { if (b.c) no(id, 'no voice in From memory', b.c); for (const x of b.ok) { ch(P.t, x); bu(P.t, x); en[x] || no(id, P.t, 'no English', x); solve(x, b.tiles) || no(id, P.t, 'cannot build', x); } }
    if (b.k == 'fill') { for (const w of b.tiles) gl[w] || BASE.includes(w) || no(id, P.t, 'no meaning for the tile', w); solve(b.ok.join(''), b.tiles) || no(id, P.t, 'cannot fill', b.ok.join('')); en[b.ok.join('')] || no(id, P.t, 'no English', b.ok.join('')); }
    if (/tap|swap/.test(b.k)) { const l = b.line.map((w, i) => (b.to || {})[i] || w).join(''); en[l] || no(id, P.t, 'no English', l); }
    for (const c of [b.c, b.then, ...(b.r || []).map(x => x[0])].filter(Boolean)) clip(c);
    for (const [g, c] of [[b.g, b.c], [b.tg, b.then]]) if (g && c) cut(clips[c].t).length == g.length || no(id, P.t, 'meanings do not match words', c, cut(clips[c].t).join('/'), g.length); }
  const saved = {};
  for (const t of L.turns) { const vs = t.v || {}, V = t.v ? Object.entries(vs) : [['', t]], used = new Set(V.filter(([, v]) => !v.later).map(x => x[0])), seen = {};
    if (id == '18' && !L.people[t.who]) no(id, t.id, 'nobody there'); if (t.at || V.some(([, v]) => v.at)) V.forEach(([, v]) => !v.at || L.places[v.at] || no(id, t.id, 'no place', v.at));
    if (t.pick) { const ks = [].concat(t.pick).map(k => [...(saved[k] || no(id, t.id, 'nothing saves', k) || [])]).reduce((a, l) => a.flatMap(x => l.map(y => x === null ? '' + y : x + '.' + y)), [null]); for (const k of ks) if (!vs[k] && !t.only) no(id, t.id, 'no version for', k); for (const k of used) if (!ks.includes(k)) no(id, t.id, 'never played', k); }
    for (const [k, r] of Object.entries(t.r)) { if (!k) continue; for (const x of k.split('|')) { if (seen[x]) no(id, t.id, 'two outcomes for', x); seen[x] = 1; if (V.some(([, v]) => solve(x, v.tiles || t.tiles))) { ch(t.id, x); bu(t.id, x); en[x] || no(id, t.id, 'no English', x); } }
      for (const [vk, q] of [['', r], ...Object.entries(r.v || {})]) { [...(q.say || []), ...(q.any || []).flat()].forEach(clip); if (q.then) { vs[q.then] || no(id, t.id, 'no version', q.then); used.add(q.then); } if (vk && !vs[vk]) no(id, t.id, 'answer for a version that is not there', vk); if (q.quiet && q.ok) no(id, t.id, 'quiet and right', k.slice(0, 20)); for (const f in q.set || {}) (saved[f] = saved[f] || new Set()).add('' + q.set[f]); } }
    if (t.keep) saved[t.keep] = new Set(Object.keys(vs).filter(k => !vs[k].later));
    for (const [k, v] of V) { if (k && !used.has(k)) no(id, t.id, 'never played', k); v.ask.flat().forEach(clip); const T = v.tiles || t.tiles; T.forEach(w => { ch(t.id, w); w[0] == '{' || py[w] && (tone[w] || no(id, t.id, 'no tones', w)) || no(id, t.id, 'no pinyin', w); }); if (T.length > 18) no(id, t.id, k, 'too many tiles', T.length);
      for (const g of v.good) { const x = norm(g), key = Object.keys(t.r).find(q => q.split('|').includes(x)), r = key && (t.r[key].v ? t.r[key].v[k] : t.r[key]); if (!r || !r.ok) no(id, t.id, k, 'a good answer that is not right:', g); solve(x, T) || no(id, t.id, k, 'cannot build', g); en[x] || no(id, t.id, 'no English', x); } } }
  L.fin.forEach(clip); for (const c in L.clips) if (!said.has(c) && !/what$/.test(c)) no(id, 'line never said', c);
  // 'txt.met' has an ending for everything that can be saved
  if (L.txt.met.by) for (const k of saved[L.txt.met.by]) L.txt.met[k] || no(id, 'no ending for', k);
  const conv = L.turns.flatMap(t => [t.tiles, ...Object.values(t.v || {}).map(v => v.tiles || [])]).flat(), mem = L.parts.flatMap(P => P.again ? P.beats.flatMap(b => b.tiles) : []), PAIR = { 前: ['前边'], 右: ['右边'], 边: ['前边', '右边'], 回: ['回来'], 来: ['回来'] }, has = (l, w) => [w, ...(PAIR[w] || [])].some(x => l.includes(x));
  // a new word has to be needed: at least one hint in the conversation uses it
  const hints = L.turns.flatMap(t => t.v ? Object.values(t.v) : [t]).flatMap(v => v.good).join(' '); for (const w of SAY[id].split(' ').filter(Boolean)) hints.includes(w) || no(id, 'new word not needed in the conversation', w);
  const b = BACK[id].split(' '), heard = Object.values(L.clips).map(c => c.t).join(' '); total += Object.keys(L.clips).length;
  console.log(id, 'recordings:', Object.keys(L.clips).length, '| comes back, said by you:', b.filter(w => has(conv, w) || has(mem, w)).join(' '), '| only heard:', b.filter(w => !has(conv, w) && !has(mem, w)).map(w => w + (heard.includes(w) ? '' : ' (missing)')).join(' ') || 'none');
}
// Lesson 16: what he says is right when the clock says the same, half an hour out when it doesn't, and the train always leaves after both
{ const L = LESSONS['16'], t = id => L.turns.find(x => x.id == id), D = { 八: 8, 九: 9, 十: 10 }, U = { 五: 5, 十: 10, 四十五: 45, 五十: 50 }, mins = z => { const m = norm(z).match(/([八九十])点(半|(.+)分)?/); return D[m[1]] * 60 + (m[2] == '半' ? 30 : m[3] ? U[m[3]] : 0); };
  for (const [k, v] of Object.entries(t('time').v)) { const [h, m] = v.clock.split(':').map(Number), now = h * 60 + m, first = Object.values(t('time').r)[0].v[k].say[0], leaves = Object.values(t('leaves').r)[0].v[k].say[0], he = mins(L.clips[first].t), d = mins(L.clips[leaves].t); if (now - he != (k.endsWith('slow') ? 30 : 0)) no('16 clock', k, now, he); if (d - now < 10) no('16 train', k, d - now);
    if (k.endsWith('slow')) { const g = t('eat16').v['late' + k[0]].good[2], n = { 十: 10, 十五: 15, 二十: 20 }[g.match(/还有(.+)分钟/)[1]]; if (n != d - now) no('16 minutes left', k, n, d - now); } } }
console.log(total, 'recordings.', bad ? bad + ' problems' : 'All good');
