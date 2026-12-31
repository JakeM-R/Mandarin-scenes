// node workshop/test/lessons_22_24.js: checks Lessons 22 to 24. Works with or without Lessons 19 to 21 in the folder. Made from lessons_16_18.js.
// No word before it's taught, every answer has one outcome and an English meaning, hints are right and can be built, every version is reachable,
// nothing said that isn't recorded, what comes back from earlier lessons, and that each catch works the way the script says.
const fs = require('fs'), path = require('path'), R = path.join(__dirname, '../..'); global.window = global;
for (const f of ['countries.js', ...fs.readdirSync(R).filter(f => /^lesson\d+\.js$/.test(f)).sort()]) eval(fs.readFileSync(path.join(R, f), 'utf8'));
let bad = 0; const no = (...a) => { bad++; console.log(...a); }, norm = s => s.replace(/[，。！？]/g, '');
// from the course plan. 上海 is the city in Lesson 15's conversation
const PLAN = { 13: '请问 在 这儿 前 边 超市 洗手间 那儿 里 后 商店', 14: '怎么 这边 那 医院 书店 知道 左 右 上 下 那边', 15: '火车 坐 今天 明天 下午 回 来 车 上午 时候 上海', 16: '现在 点 半 小时 开 晚 分 分钟 时间 还', 17: '喂 打电话 给 晚上 中午 忙 见 星期 饭 找 怎么样', 18: '',
  19: '他 她 谁 男朋友 你们 真 朋友 女朋友 他们 大家', 20: '爸爸 妈妈 姐姐 弟弟 家 孩子 口 岁 哥哥 妹妹 多', 21: '工作 公司 上班 老师 医生 学 做 下班 学生', 22: '爱 电影 唱 歌 好听 觉得 电影院 听 玩', 23: '生病 睡觉 昨天 天气 下雨 没事 能 看病 休息', 24: '' };
const SAY = { 22: '爱 电影 唱 歌 好听 觉得', 23: '生病 睡觉 昨天 天气 下雨 没事 能', 24: '' };
const BACK = { 22: '医生 工作 学 上班 公司 老师 男朋友 谁 她 你们 他 这边 书店 今天 坐 来 买 明天 开 忙', 23: '爱 唱 觉得 好听 电影 歌 回 火车 下午 半 现在 开 小时 晚 点 喂 医院 忙 中午 晚上', 24: '男朋友 谁 她 口 爸爸 孩子 岁 姐姐 妈妈 医生 学 上班 老师 唱 好听 歌 睡觉 下雨 能 中午' };
const known = id => new Set(['好', '不', '李明', '王兰', '丽娜', '艾丽', '玛丽', '杰克', '马克', '安娜', '汤姆', '艾玛', '丽莎', '{N}', '{C}', ...Object.keys(LESSONS).filter(i => i < '13').flatMap(i => LESSONS[i].words.map(w => w[0])), ...Object.keys(PLAN).filter(i => i <= id).flatMap(i => PLAN[i].split(' ').filter(Boolean))]);
const spell = (t, K) => { const m = { 0: 1 }; for (let i = 0; i < t.length; i++) if (m[i]) for (let n = 1; n < 6; n++) if (K.has(t.slice(i, i + n))) m[i + n] = 1; return m[t.length]; };
const memo = {}, solve = (k, T) => { if (!k) return 1; const key = k + '/' + T.join(); return memo[key] ??= T.some((t, i) => k.startsWith(t) && solve(k.slice(t.length), T.filter((_, j) => j != i))) ? 1 : 0; };
const BASE = ['你', '我', '叫', '是', '不是', '什么', '名字', '吗', '{N}'];
let total = 0;
for (const id of ['22', '23', '24']) {
  const L = LESSONS[id], K = known(id), upto = Object.keys(LESSONS).filter(i => i <= id), all = k => Object.assign({}, ...upto.map(i => LESSONS[i][k] || {})), gl = all('gl'), clips = all('clips'), py = all('py'), en = all('en'), tone = all('tone'), says = all('says'), said = new Set();
  const ch = (w, t) => spell(norm(t), K) || no(id, w, 'uses a word not taught yet:', t), clip = c => { if (c == 'name!') { for (const n of ['hi2', 'n-jake', 'n-mark', 'n-anna', 'n-tom', 'n-emma', 'n-lisa']) clip('nc-' + n); return; } clips[c] || no(id, 'no line', c); said.add(c); };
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
  const saved = id == '24' ? { famask: new Set(['none', 'gege', 'jiejie', 'didi', 'meimei', 'haizi', 'baba', 'mama']) } : {};
  for (const t of L.turns) { const vs = t.v || {}, V = t.v ? Object.entries(vs) : [['', t]], used = new Set(V.filter(([, v]) => !v.later).map(x => x[0])), seen = {};
    if (id == '24' && !L.people[t.who]) no(id, t.id, 'nobody there'); if (t.at || V.some(([, v]) => v.at)) V.forEach(([, v]) => !v.at || L.places[v.at] || no(id, t.id, 'no place', v.at));
    if (t.pick) { const ks = [].concat(t.pick).map(k => [...(saved[k] || no(id, t.id, 'nothing saves', k) || [])]).reduce((a, l) => a.flatMap(x => l.map(y => x === null ? '' + y : x + '.' + y)), [null]); for (const k of ks) if (!vs[k] && !t.only) no(id, t.id, 'no version for', k); for (const k of used) if (!ks.includes(k)) no(id, t.id, 'never played', k); ks.forEach(k => vs[k] && used.add(k)); }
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
// ---------- the catches
const turn = (id, t) => LESSONS[id].turns.find(x => x.id == t), what = (t, vk, z) => { const k = Object.keys(t.r).find(q => q.split('|').includes(norm(z))); if (!k) return {}; const r = t.r[k]; return r.v ? r.v[vk] : r; }, must = (n, ok) => ok || no('catch:', n);
{ const f = turn('22', 'film');
  for (const [w, z, o] of [['L', '左边', '右边'], ['R', '右边', '左边']]) for (const h of 'LR') { const same = w == h, k = w + h;
    must('22 say yes ' + k, !!what(f, k, '好').ok == same && !!what(f, k, '好').wang == !same);
    must('22 no hint in what she says ' + k, same == (what(f, k, '好').say[0] == what(f, w + (w == 'L' ? 'R' : 'L'), '好').say[0]) || what(f, k, '好').say[0] == 'w-22-again');
    must('22 the one you want ' + k, what(f, k, `我觉得${z}的好看`).ok); must('22 the other one ' + k, what(f, k, `我觉得${o}的好看`).wang); must('22 plain no ' + k, same ? !what(f, k, '不好看').ok : what(f, k, '不好看').then == k + 's'); }
  const s = turn('22', 'song'); must('22 praise a bad song', what(s, 'bad', '真好听').say.includes('w-22-songbad2') && what(s, 'good', '真好听').say.length == 1); }
{ // Lesson 23: every way through the three offers ends somewhere, and only a kind no costs nothing
  const [d, f, w] = ['doctor', 'food', 'flask'].map(x => turn('23', x)), met = LESSONS['23'].txt.met, seen = new Set();
  for (const need of ['food', 'water', 'none']) for (const a of ['没事谢谢', '好']) for (const b of ['谢谢我不想吃', '好', '能吃一点儿']) for (const c of ['没事谢谢', '好谢谢']) {
    const x = what(d, '', a), g1 = x.set.got, y = what(f, need + '.' + g1, b); if (b == '能吃一点儿' && need != 'food') { must('23 no food', !y.ok && y.why); continue; }
    const g2 = y.set.got, q = what(w, need + '.' + g2, c); if (c == '没事谢谢' && need == 'water') { must('23 thirsty', !q.ok && q.why); continue; }
    const end = q.set.got, want = (a == '好' ? 'd' : '') + (b == '好' ? 'f' : '') + (c == '好谢谢' && need != 'water' ? 'w' : '') || 'n'; must(`23 ${need} ${a} ${b} ${c}: ${end}`, end == want && met[end]); seen.add(end); }
  must('23 all eight endings', seen.size == 8);
  for (const [t, k, z] of [[d, '', '不去'], [f, 'none.n', '不吃'], [w, 'none.n', '不要']]) must('23 a blunt no hurts ' + z, what(t, k, z).say[0] == 'l23-hurt'); }
{ // Lesson 24
  const F = turn('24', 'fam24'), first = Object.keys(F.v).filter(k => !F.v[k].later); must('24 nothing saved: only "none" can come up', first.join() == 'none');
  for (const k in F.v) for (const z of ['我不知道', ...(k == 'none' ? ['明天中午到家'] : ['很好', '很忙', '不太好'])]) must(`24 ${k} ${z}`, what(F, k, z).ok);
  const N = { lina: '丽娜', aili: '艾丽', mali: '玛丽' }, W = turn('24', 'wanglan');
  for (const l in N) { for (const m in N) for (const s of ['', 's']) { const r = what(W, 'no.' + l + s, '她叫' + N[m]); must('24 name ' + l + m, l == m ? r.ok && !r.wang : r.wang && r.quiet && r.say[0] == 'l24-hi-' + m); } must('24 yes', what(W, 'no.' + l, '是').wang && what(W, 'lm.' + l, '是').wang); must('24 no', what(W, 'no.' + l, '她不是王兰').then == 'no.' + l + 's' && what(W, 'lm.' + l, '她不是王兰').ok); }
  const A = turn('24', 'areyou'), SL = turn('24', 'slowly'); must('24 you say you are Li Ming', what(A, 'lina', '我是李明').set.nc == 'lm' && what(A, 'lina', '不是我叫{N}').set.nc == 'no');
  must('24 short is easy, long is not', what(SL, 'no', '没关系我不是李明').ok && !what(SL, 'no', '不是我叫{N}').ok);
  // everything she says is from Lessons 1 to 3
  const three = new Set(['好', '李明', '{N}', ...Object.values(N), '杰克', '马克', '安娜', '汤姆', '艾玛', '丽莎', ...['01', '02', '03'].flatMap(i => LESSONS[i].words.map(w => w[0]))]); for (const [k, c] of Object.entries(LESSONS['24'].clips)) if (/^nc-/.test(k)) spell(norm(c.t), three) || no('24 she says a word she has not learned:', c.t);
  for (const g of [...turn('24', 'slowly').v.no.good]) spell(norm(g), three) || no('24 a hint she could not follow', g); }
console.log(total, 'recordings.', bad ? bad + ' problems' : 'All good');
