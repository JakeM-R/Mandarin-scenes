// node workshop/test/lessons_19_21.js: checks Lessons 19 to 21, to the same rules as lessons_16_18.js, plus the answers Lesson 20 reads by code.
const fs = require('fs'), path = require('path'), R = path.join(__dirname, '../..'); global.window = global;
for (const f of ['countries.js', ...fs.readdirSync(R).filter(f => /^lesson\d+\.js$/.test(f)).sort()]) eval(fs.readFileSync(path.join(R, f), 'utf8'));
let bad = 0; const no = (...a) => { bad++; console.log(...a); }, norm = s => s.replace(/[，。！？…]/g, '');
const PLAN = { 19: '他 她 谁 男朋友 你们 真 朋友 女朋友 他们 大家', 20: '爸爸 妈妈 姐姐 弟弟 家 孩子 口 岁 哥哥 妹妹 多', 21: '工作 公司 上班 老师 医生 学 做 下班 学生' };
const SAY = { 19: '他 她 谁 男朋友 你们 真', 20: '爸爸 妈妈 姐姐 弟弟 家 孩子 口 岁', 21: '工作 公司 上班 老师 医生 学' };
const BACK = { 19: '件 一下 便宜 可以 贵 衣服 小 看 买 前 超市 房间 号 二 三 天 左 这边 下午 小时', 20: '真 男朋友 谁 她 你们 他 喂 忙 中午 晚上 见 给 打电话 星期 请问 这儿 衣服 书店 半 晚', 21: '口 爸爸 孩子 家 岁 弟弟 姐姐 妈妈 边 洗手间 知道 怎么 左 医院 右 那 小 坐 现在 喂' };
const known = id => new Set(['好', '不', '李明', '王兰', '杰克', '马克', '安娜', '汤姆', '艾玛', '丽莎', '{N}', '上', '下', ...Object.keys(LESSONS).filter(i => i < '19').flatMap(i => LESSONS[i].words.map(w => w[0])), ...Object.keys(PLAN).filter(i => i <= id).flatMap(i => PLAN[i].split(' '))]);
const spell = (t, K) => { const m = { 0: 1 }; for (let i = 0; i < t.length; i++) if (m[i]) for (let n = 1; n < 6; n++) if (K.has(t.slice(i, i + n))) m[i + n] = 1; return m[t.length]; };
// 'many' are tiles that don't run out
const memo = {}, solve = (k, T, M = []) => { if (!k) return 1; const key = k + '/' + T.join() + '/' + M; return memo[key] ??= T.some((t, i) => k.startsWith(t) && solve(k.slice(t.length), M.includes(t) ? T : T.filter((_, j) => j != i), M)) ? 1 : 0; };
const BASE = ['你', '我', '叫', '是', '不是', '什么', '名字', '吗', '{N}'], CALL = ['n-jake', 'n-mark', 'n-anna', 'n-tom', 'n-emma', 'n-lisa', 'hi2'];
let total = 0;
for (const id of ['19', '20', '21']) {
  const L = LESSONS[id], K = known(id), upto = Object.keys(LESSONS).filter(i => i <= id), all = k => Object.assign({}, ...upto.map(i => LESSONS[i][k] || {})), gl = all('gl'), clips = all('clips'), py = all('py'), en = all('en'), tone = all('tone'), says = all('says'), said = new Set();
  const ch = (w, t) => spell(norm(t), K) || no(id, w, 'uses a word not taught yet:', t), clip = c => { if (c.endsWith('-!')) return CALL.forEach(x => clip(c.slice(0, -1) + x)); clips[c] || no(id, 'no line', c); L.clips[c] || (L.uses || []).includes(c) || no(id, 'not in uses, so not loaded', c); said.add(c); };
  const cut = t => { t = norm(t); const o = []; while (t) { const k = [5, 4, 3, 2].map(i => t.slice(0, i)).find(x => py[x]) || t[0]; o.push(k); t = t.slice(k.length); } return o; };
  if (L.words.map(w => w[0]).sort().join(' ') != PLAN[id].split(' ').sort().join(' ')) no(id, 'word list differs from the plan', L.words.map(w => w[0]).join(' '));
  if (L.words.filter(w => w[3]).map(w => w[0]).sort().join(' ') != SAY[id].split(' ').sort().join(' ')) no(id, 'words you say differ from the plan');
  for (const w of L.words) py[w[0]] == w[1] || no(id, 'pinyin differs from the word list', w[0]);
  for (const c of L.uses || []) clips[c] && !L.clips[c] || no(id, 'nothing to reuse', c);
  const marks = p => (p.normalize('NFD').match(/[\u0304\u0301\u030c\u0300]/g) || []).length;
  for (const w in L.py) { tone[w] || no(id, 'no tones', w); if (tone[w].length != [...w].filter(c => c != '儿').length || tone[w].filter(Boolean).length != marks(L.py[w])) no(id, 'pinyin and tones differ', w, L.py[w], tone[w]); const order = [...L.py[w].normalize('NFD')].map(c => ({ '\u0304': 1, '\u0301': 2, '\u030c': 3, '\u0300': 4 })[c]).filter(Boolean); if (order.join() != tone[w].filter(Boolean).join()) no(id, 'wrong tone mark', w, L.py[w], tone[w]); }
  // 不 is bú and 一 is yí before a fourth tone, so those pairs need their own pinyin. 一 is yì before the rest, unless it's part of a number
  const bu = (w, t) => { const c = cut(t); c.forEach((x, i) => { const n = c[i + 1] && (tone[c[i + 1]] || [])[0]; if (x == '不' && n == 4) no(id, w, 'should be bú:', x + c[i + 1], 'in', t); if (x == '一' && n && !/十|点|号/.test((c[i - 1] || '') + c[i + 1])) no(id, w, 'tone of 一:', x + c[i + 1], 'in', t); }); };
  for (const [k, c] of Object.entries(L.clips)) { ch(k, c.t); bu(k, c.t); says[k.replace(/-s$/, '')] || says[k] || no(id, 'no English for', k); cut(c.t).forEach(w => py[w] || no(id, 'no pinyin', w, 'in', k)); }
  for (const P of L.parts) for (const b of P.beats || []) {
    for (const w of [...(b.line || []), ...(b.tiles || []), ...Object.values(b.to || {})]) { ch(P.t, w); py[w] || no(id, P.t, 'no pinyin', w); tone[w] || no(id, P.t, 'no tones', w); }
    if (b.k == 'free') { if (b.c) no(id, 'no voice in From memory', b.c); for (const x of b.ok) { ch(P.t, x); bu(P.t, x); en[x] || no(id, P.t, 'no English', x); solve(x, b.tiles) || no(id, P.t, 'cannot build', x); } }
    if (b.k == 'fill') { for (const w of b.tiles) gl[w] || BASE.includes(w) || no(id, P.t, 'no meaning for the tile', w); solve(b.ok.join(''), b.tiles) || no(id, P.t, 'cannot fill', b.ok.join('')); en[b.ok.join('')] || no(id, P.t, 'no English', b.ok.join('')); }
    if (/tap|swap/.test(b.k)) { const l = b.line.map((w, i) => (b.to || {})[i] || w).join(''); en[l] || no(id, P.t, 'no English', l); }
    for (const c of [b.c, b.then, ...(b.r || []).map(x => x[0])].filter(Boolean)) clip(c);
    for (const [g, c] of [[b.g, b.c], [b.tg, b.then]]) if (g && c) cut(clips[c].t).length == g.length || no(id, P.t, 'meanings do not match words', c, cut(clips[c].t).join('/'), g.length); }
  const saved = { fn: new Set(), fam: new Set(), famask: new Set() };
  for (const t of L.turns) { const vs = t.v || {}, V = t.v ? Object.entries(vs) : [['', t]], used = new Set(V.filter(([, v]) => !v.later).map(x => x[0])), seen = {}, M = t.many || [];
    if (L.people) { t.who && L.people[t.who] || no(id, t.id, 'who are you talking to?'); }
    if (t.pick) { const ks = [].concat(t.pick).map(k => [...(saved[k] || no(id, t.id, 'nothing saves', k) || [])]).reduce((a, l) => a.flatMap(x => l.map(y => x === null ? '' + y : x + '.' + y)), [null]); for (const k of ks) if (!vs[k] && !t.only) no(id, t.id, 'no version for', k); for (const k of used) if (!ks.includes(k)) no(id, t.id, 'never played', k); }
    for (const [k, r] of Object.entries(t.r)) { if (!k) { no(id, t.id, 'empty answer'); continue; } for (const x of k.split('|')) { if (seen[x]) no(id, t.id, 'two outcomes for', x); seen[x] = 1; if (V.some(([, v]) => solve(x, v.tiles || t.tiles, M))) { ch(t.id, x); bu(t.id, x); en[x] || no(id, t.id, 'no English', x); } else if (process.argv.includes('-v')) console.log('note:', id, t.id, 'never happens', x); }
      for (const [vk, q] of [['', r], ...Object.entries(r.v || {})]) { [...(q.say || []), ...(q.any || []).flat()].forEach(clip); if (q.then) { vs[q.then] || no(id, t.id, 'no version', q.then); used.add(q.then); } if (vk && !vs[vk]) no(id, t.id, 'answer for a version that is not there', vk); if (q.quiet && q.ok) no(id, t.id, 'quiet and right', k.slice(0, 20)); for (const f in q.set || {}) (saved[f] = saved[f] || new Set()).add('' + q.set[f]); } }
    if (t.keep) saved[t.keep] = new Set(Object.keys(vs).filter(k => !vs[k].later));
    for (const [k, v] of V) { if (k && !used.has(k)) no(id, t.id, 'never played', k); v.ask.flat().forEach(clip); const T = v.tiles || t.tiles; T.forEach(w => { ch(t.id, w); w[0] == '{' || py[w] && (tone[w] || no(id, t.id, 'no tones', w)) || no(id, t.id, 'no pinyin', w); }); if (T.length > 18) no(id, t.id, k, 'too many tiles', T.length);
      if (t.which && t.id == 'recap20') continue;
      for (const g of v.good) { const x = norm(g), key = Object.keys(t.r).find(q => q.split('|').includes(x)), r = t.read && t.read(x, [], {}, k) || key && (t.r[key].v ? t.r[key].v[k] : t.r[key]); if (!r || !r.ok) no(id, t.id, k, 'a good answer that is not right:', g); solve(x, T, M) || no(id, t.id, k, 'cannot build', g); en[x] || no(id, t.id, 'no English', x); } } }
  // Lesson 20's code answers with these
  if (id == '20') ['w-20-got', 'w-20-oh', 'w-ok', 'w-20-iknow', 'w-20-sorry', 'w-20-howmany', 'w-20-whoq', 'w-what'].forEach(clip);
  L.fin.forEach(clip); for (const c in L.clips) if (!said.has(c)) no(id, 'line never said', c); for (const c of L.uses) if (!said.has(c) && !/what$/.test(c)) no(id, 'reused but never said', c);
  const conv = L.turns.flatMap(t => [t.tiles, ...Object.values(t.v || {}).map(v => v.tiles || [])]).flat(), mem = L.parts.flatMap(P => P.again ? P.beats.flatMap(b => b.tiles) : []), PAIR = { 前: ['前边'], 右: ['右边'], 左: ['左边'], 边: ['左边', '右边'] }, has = (l, w) => [w, ...(PAIR[w] || [])].some(x => l.includes(x));
  const need = L.parts.flatMap(P => P.again ? P.beats.map(b => b.ok[0]) : []).join(' '), hints = L.turns.flatMap(t => t.v ? Object.values(t.v) : [t]).flatMap(v => v.good).join(' ');
  for (const w of SAY[id].split(' ')) hints.includes(w) || no(id, 'new word not needed in the conversation', w);
  const b = BACK[id].split(' '); total += Object.keys(L.clips).length;
  console.log(id, 'recordings:', Object.keys(L.clips).length, '| comes back, needed in an answer:', b.filter(w => has([w].filter(x => need.includes(x) || hints.includes(x)), w) || (PAIR[w] || []).some(x => need.includes(x))).length, 'of', b.length, '| left:', b.filter(w => !(need.includes(w) || hints.includes(w))).join(' ') || 'none');
}
// ---------- Lesson 20: every kind of family, including none
{ const L = LESSONS['20'], t = id => L.turns.find(x => x.id == id), FAM = { gege: '哥哥', jiejie: '姐姐', didi: '弟弟', meimei: '妹妹', haizi: '孩子', baba: '爸爸', mama: '妈妈' }, F = Object.keys(FAM), many = i => t(i).many, D = ['', '一', '二', '三', '四', '五', '六', '七', '八', '九'], zh = n => (n > 19 ? D[Math.floor(n / 10)] : '') + (n > 9 ? '十' : '') + D[n % 10], q = n => n == 2 ? '两' : zh(n);
  const is = (what, r, want) => { const got = r ? r.ok ? 'ok' : r.quiet ? 'quiet' : 'no' : 'none'; if (got != want) no('20', what, 'is', got, 'not', want); if (r && !r.e && !r.why) no('20', what, 'has no English'); return r || {}; };
  for (let n = 1; n < 100; n++) for (const f of ['我家有#口人', '#口人', '我家有#个人', '我家#口人']) { const k = f.replace('#', q(n)), r = is(k, t('howmany20').read(k), 'ok'); if (r.set.fn != n) no('20 heard', k, 'as', r.set.fn); n % 11 && solve(k, t('howmany20').tiles, many('howmany20')) || n % 11 == 0 || no('20 cannot build', k); }
  for (const k of ['二口人', '我家有五人', '五口', '我家有', '人口']) t('howmany20').read(k)?.ok && no('20 count takes', k);
  let fams = 0; for (let m = 0; m < 128; m++) { const fam = F.filter((_, i) => m >> i & 1), z = fam.map(f => FAM[f]);
    for (const k of [z.join('') + '和我', z.join(''), '我有' + z.join('和'), z.map(x => '一个' + x).join('') + '我', '我家有' + z.join('') + '没有' + '孩子']) { if (!z.length && k != '和我') continue; if (/没有孩子$/.test(k) && fam.includes('haizi')) continue; const r = z.length ? is(k, t('who20').read(k, [], {}), 'ok') : { set: { fam: [], famask: null } }; fams++; if (z.length) { if (r.set.fam.slice().sort().join() != fam.slice().sort().join()) no('20 heard', k, 'as', r.set.fam); if (!fam.includes(r.set.famask)) no('20 would ask about', r.set.famask, 'after', k); solve(k, t('who20').tiles, many('who20')) || no('20 cannot build', k); } }
    // and what she says back: always answerable, never about anyone not named, unless it's the slip
    for (let n = 1; n < 13; n++) for (let i = 0; i < 12; i++) { const S = { fn: n, fam }, [vk, o] = t('recap20').which(S), v = t('recap20').v[vk]; if (!v) { no('20 recap has no', vk); continue; } const c = vk[0] == 'c', right = c ? vk == 'c' + n : fam.includes(vk.slice(2)); if (S.recap != vk) no('20 recap not kept'); if (!c && !right) { const P = { gege: 'didi', didi: 'gege', jiejie: 'meimei', meimei: 'jiejie' }; fam.includes(P[vk.slice(2)]) || no('20 invented', vk, 'for', fam); }
      for (const g of o.good) { is(vk + ' ' + g + ' ' + n + ' ' + fam, t('recap20').read(norm(g), [], S, vk), 'ok'); solve(norm(g), v.tiles, many('recap20')) || no('20 cannot build', g); }
      is(vk + ' 是', t('recap20').read('是', [], S, vk), right ? 'ok' : 'quiet'); const x = t('recap20').read('不是', [], S, vk); if (!x || x.ok || x.quiet) no('20 recap 不是', vk); S.recapok = 0; if (!right && /undefined|NaN/.test(L.txt.met(S))) no('20 ending', L.txt.met(S)); } }
  is('我', t('who20').read('我', [], {}), 'ok'); is('没有', t('who20').read('没有', [], {}), 'ok'); is('没有孩子', t('who20').read('我没有孩子', [], {}), 'ok').set.fam.length && no('20 kept somebody who is not there');
  for (const k of ['和', '爸爸和', '有', '两', '我有和爸爸']) t('who20').read(k, [], {})?.ok && no('20 list takes', k);
  for (let n = 1; n < 100; n++) for (const f of ['#岁', '他#岁', '我哥哥#岁']) is(f.replace('#', q(n)), t('one20').read(f.replace('#', q(n)), [], {}), 'ok');
  for (const k of ['他是二十岁', '二十', '二岁', '岁']) t('one20').read(k, [], {})?.ok && no('20 age takes', k);
  console.log('20: tried', fams, 'families'); for (const k of ['我家有五口人', '爸爸妈妈两个姐姐和我', '我有一个哥哥没有孩子', '我']) console.log('   ', k, '=', (t('howmany20').read(k) || t('who20').read(k, [], {})).e); }
// ---------- Lesson 19: only one of the versions is the trap, and half the time it comes. Lesson 21: earlier than she finishes is the only wrong time
{ const L = LESSONS['19'], m = L.turns.find(t => t.id == 'mix19'), yes = m.r['是'].v; for (const k of ['gf', 'gfb']) yes[k].quiet || no('19 trap', k); for (const k of ['wl', 'fr']) yes[k].ok || no('19 not a trap', k); for (const S of [{ thinks: 'gf' }, { thinks: 'n', gf: 'sh', gfsaid: 'bj' }, { thinks: 'n', gf: 'sh', gfsaid: 'sh' }]) console.log('19 ending:', L.txt.met(S));
  const W = LESSONS['21']; for (const S of [{ g21: 0, b21: 0, m21: '' }, { g21: 1 }, { b21: 1, bro21: 'doc' }, { m21: '三点半', fin21: 'f5' }]) console.log('21 ending:', W.txt.met(S)); }
console.log(total, 'recordings.', bad ? bad + ' problems' : 'All good');
