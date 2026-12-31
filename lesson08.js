// Lesson 08: Ordering tea. Same shape as lesson07.js, with the teahouse owner: about 70, straight-faced. He's back in Lesson 14.
// He brings exactly what you asked for. Nothing says it's wrong: you see it on the counter ('tray') and put it right in Chinese.
//   say tea with no number of cups: a teapot and no cup. Say yes to cold: cold tea. Say one when you wanted two: one.
//   water always comes hot, as it does in China, unless you ask for it cold.
// GOALS is what you've come for: how many teas (t) and whether Li Ming wants a cold water (w). It changes every time.
// The 'tea' turn has a version for every goal and every way of getting it wrong: goal.cups.temperature, such as 'tw.p.h' (p is the pot).
// 'pick' with a list joins the saved values with dots. 'only' skips the turn if there's no such version. See workshop/lessons-7-9-needs.md.
(window.LESSONS = window.LESSONS || {})['08'] = (() => {
  const D = ['', '一', '二', '三', '四', '五', '六', '七', '八', '九'], zh = n => (n > 19 ? D[Math.floor(n / 10)] : '') + (n > 9 ? '十' : '') + D[n % 10];
  const from = (list, f) => Object.fromEntries(list.flatMap(f)), cross = (...a) => a.reduce((x, y) => x.flatMap(p => y.map(q => [...p, q])), [[]]);
  const GOALS = { tw: { t: 1, w: 1, task: 'You want one tea, and Li Ming wants one water. Order the drinks.', cups: 'One tea and one water. Tell him.', check: 'You wanted one hot tea.' }, tt: { t: 2, w: 0, task: 'You and Li Ming both want tea. Order it.', cups: 'You want two teas. Tell him.', check: 'You wanted two hot teas.' }, ttw: { t: 2, w: 1, task: 'You want two teas, and a water for Li Ming. Order the drinks.', cups: 'Two teas and one water. Tell him.', check: 'You wanted two hot teas.' } }, GK = Object.keys(GOALS), BILLS = [26, 37, 48, 59];
  const CUP = { 1: '一杯', 2: '两杯' }, NUM = { 1: 'one', 2: 'two' }, en = {}, add = (z, e) => (en[z] = en[z] || e, z);
  // ---------- ordering: every way of saying it, and what it comes to. t is teas ('p' if you gave no number), w is waters
  const teas = [['茶', 'p', 'tea'], ['一杯茶', 1, 'one tea'], ['两杯茶', 2, 'two teas']], waters = [['水', 1, 'water', 1], ['一杯水', 1, 'one water'], ['两杯水', 2, 'two waters']];
  const orders = [...teas.map(([z, t, e]) => ({ z, t, w: 0, e, n: t != 'p' })), ...waters.map(([z, w, e, bare]) => ({ z, t: 0, w, e, n: !bare })), ...cross(teas, waters).flatMap(([[a, t, x], [b, w, y, bare]]) => t == 2 && w == 2 ? [] : [{ z: `${a}和${b}`, t, w, e: `${x} and ${y}`, n: t != 'p' || !bare }, { z: `${b}和${a}`, t, w, e: `${y} and ${x}`, n: t != 'p' || !bare }])];
  const ASKS = [['', ''], ['我想喝', 'I’d like to drink '], ['想喝', 'I’d like to drink '], ['我要', 'I want '], ['要', 'I want '], ['我想要', 'I’d like '], ['我要喝', 'I want to drink ']];
  const up = s => s[0].toUpperCase() + s.slice(1), order = {}, cups = {};
  for (const o of orders) {
    const all = ASKS.map(([z, e]) => add(z + o.z, up(e + o.e))), set = { teas: o.t, waters: o.w }, exact = g => o.t == g.t && o.w == g.w;
    if (!o.t) { order[all.join('|')] = cups[all.join('|')] = { say: ['o-andtea'], mood: 'puzzled' }; continue; }
    // no numbers yet: he'll ask how many cups. Leaving the water out is fine too, because you can still add it then
    order[all.join('|')] = { v: from(GK, g => [[g, o.n ? { [exact(GOALS[g]) ? 'ok' : 'quiet']: 1, set, knows: 1, say: ['o-good'] } : { [o.w > GOALS[g].w ? 'quiet' : 'ok']: 1, say: ['o-good'] }]]) };
    cups[all.join('|')] = { v: from(GK, g => [[g, { [exact(GOALS[g]) ? 'ok' : 'quiet']: 1, set, say: ['o-good'] }]]) }; }
  for (const n of [1, 2]) cups[add(CUP[n], n == 1 ? 'One cup' : 'Two cups') + '|' + add('我要' + CUP[n], `I want ${NUM[n]} cup${n > 1 ? 's' : ''}`) + '|' + add('要' + CUP[n], `I want ${NUM[n]} cup${n > 1 ? 's' : ''}`)] = { v: from(GK, g => [[g, { [GOALS[g].t == n && !GOALS[g].w ? 'ok' : 'quiet']: 1, set: { teas: n, waters: 0 }, say: ['o-good'] }]]) };
  // ---------- putting it right. what: h or c, and n, a new number of cups
  const HOT = [['要热的', 'I want a hot one'], ['我要热的', 'I want a hot one'], ['热的', 'A hot one'], ['我想要热的', 'I’d like a hot one'], ['不要冷的', 'Not a cold one'], ['我不要冷的', 'I don’t want a cold one'], ['不要冷的要热的', 'Not a cold one. I want a hot one'], ['我不要冷的要热的', 'I don’t want a cold one. I want a hot one'], ['不要冷的我要热的', 'Not a cold one. I want a hot one'], ['我要热的不要冷的', 'I want a hot one, not a cold one'], ['要热的不要冷的', 'A hot one, not a cold one'], ['热的不要冷的', 'A hot one, not a cold one'], ['不是冷的是热的', 'Not a cold one, a hot one']];
  const flip = a => a.map(([z, e]) => [z.replace(/[冷热]/g, c => c == '冷' ? '热' : '冷'), e.replace(/hot|cold/g, c => c == 'hot' ? 'cold' : 'hot')]);
  const noun = (n, hot, N, E) => [[N, ''], ['我要' + N, 'I want '], ['要' + N, 'I want '], ['我想要' + N, 'I’d like ']].map(([z, e]) => [z.replace(N, n + N), up(e + E)]);
  const fixes = (N, E, nums) => { const o = [...HOT.map(x => [...x, { k: 'h' }]), ...flip(HOT).map(x => [...x, { k: 'c' }])];
    for (const [z, e, k] of [['热', 'hot ', 'h'], ['冷', 'cold ', 'c'], ['热的', 'hot ', 'h'], ['冷的', 'cold ', 'c']]) { o.push(...noun('', 0, z + N, e + E).map(x => [...x, { k }]), [`不要${z}${N}`, `Not ${e}${E}`, { k: k == 'h' ? 'c' : 'h' }]); for (const n of nums) o.push(...noun(CUP[n], 0, z + N, `${NUM[n]} ${e}${E}${n > 1 ? 's' : ''}`).map(x => [...x, { k, n }])); if (z.length > 1) for (const n of nums) o.push(...noun(CUP[n], 0, z, `${NUM[n]} ${e}one${n > 1 ? 's' : ''}`).map(x => [...x, { k, n }])); }
    for (const n of nums) o.push(...noun(CUP[n], 0, N, `${NUM[n]} ${E}${n > 1 ? 's' : ''}`).map(x => [...x, { n }]), ...noun(CUP[n], 0, '', `${NUM[n]} cup${n > 1 ? 's' : ''}`).map(x => [...x, { n }])); return o; };
  const THANKS = '谢谢|谢谢您|好谢谢|好', LOOK = 'Look at the counter. Is that what you wanted?';
  const teaKeys = cross(GK, ['p', '1', '2'], ['h', 'c']), off = (g, t, k) => (t != GOALS[g].t) + (k != 'h');
  const teaTray = (t, k) => t == 'p' ? ['i8-pot'] : Array(+t).fill(k == 'h' ? 'i8-tea' : 'i8-teacold');
  const teaFix = {}; for (const [z, e, d] of fixes('茶', 'tea', [1, 2])) { add(z, e); teaFix[z] = { v: from(teaKeys, ([g, t, k]) => { const T = String(d.n || t), K = d.k || k, now = off(g, t, k), next = off(g, T, K), to = `${g}.${T}.${K}`;
    return [[`${g}.${t}.${k}`, next < now ? { ok: 1, say: [d.k && K != k ? 'o-okhot' : 'o-good'], then: to } : T == t && K == k ? (d.k == 'h' && !d.n ? { say: ['o-ishot'], mood: 'happy' } : { say: ['o-tea'], asked: 1, mood: 'happy', why: 'That’s what he’s brought you.' }) : { say: ['o-good', 'o-tea'], asked: 1, then: to, mood: 'happy', why: LOOK }]]; }) }; }
  // the water. Keys are goal.waters, with c once it's cold. tt.1 and tt.2 are water that nobody wanted
  const WG = GK.filter(g => GOALS[g].w), waterKeys = [...cross(WG, ['0', '1', '2'], ['h', 'c'])].filter(([, n, k]) => !(n == '0' && k == 'c')), wk = (g, n, k) => `${g}.${n}${k == 'c' ? 'c' : ''}`, woff = (n, k) => (n != 1) + (k != 'c');
  const waterFix = {}; for (const [z, e, d] of fixes('水', 'water', [1])) { add(z, e); const v = from(waterKeys, ([g, n, k]) => { const N = String(d.n || (n == '0' ? 1 : n)), K = d.k || k, now = woff(n, k), next = woff(N, K), to = wk(g, N, K);
    return [[wk(g, n, k), next < now ? { ok: 1, say: [d.k == 'c' ? 'o-okcold' : 'o-good'], then: to } : N == n && K == k ? { say: ['o-water'], asked: 1, mood: 'happy', why: k == 'h' ? 'Look at the steam. It’s already hot.' : 'That’s what he’s brought you.' } : { say: ['o-good', 'o-water'], asked: 1, then: to, mood: 'happy', why: LOOK }]]; }); waterFix[z] = { v, say: ['o-water'], asked: 1, mood: 'happy' }; }
  for (const [z, e] of [['水', 'Water'], ['我要水', 'I want water'], ['要水', 'I want water'], ['我想要水', 'I’d like water']]) { add(z, e); waterFix[z] = { v: from(waterKeys, ([g, n, k]) => [[wk(g, n, k), n == '0' ? { ok: 1, say: ['o-good'], then: wk(g, '1', 'h') } : { say: ['o-water'], asked: 1, mood: 'happy', why: 'He’s brought you water.' }]]) }; }
  const cup = n => CUP[n], teaGood = ([g, t, k]) => { const G = GOALS[g].t; return !off(g, t, k) ? ['谢谢。', '好，谢谢。'] : t == G ? ['不要冷的，要热的。', '我要热的。', '我要热茶。'] : k == 'h' ? [`我要${cup(G)}茶。`, `${cup(G)}茶。`] : [`我要${cup(G)}热茶。`, '不要冷的，要热的。', `我要${cup(G)}茶。`]; };
  const sum = Array.from({ length: 60 }, (x, i) => i + 1), STOP = '对不起请再说一遍|请再说一遍|再说一遍|对不起再说一遍|请说慢一点儿|对不起请说慢一点儿|说慢一点儿|慢一点儿|请慢一点儿|请慢一点儿说|对不起请慢一点儿|对不起请慢一点儿说|请再说慢一点儿';
  Object.assign(en, { '好': 'OK', '谢谢您': 'Thank you', '好谢谢': 'OK, thank you' });
  return {
    words: [['喝', 'hē', 'to drink', 1], ['茶', 'chá', 'tea', 1], ['水', 'shuǐ', 'water', 1], ['想', 'xiǎng', 'would like to', 1], ['热', 'rè', 'hot', 1], ['冷', 'lěng', 'cold', 1], ['不要', 'bú yào', 'not want, no', 1], ['和', 'hé', 'and', 1], ['杯', 'bēi', 'cup of', 1], ['一杯', 'yì bēi', 'one cup of', 1], ['牛奶', 'niúnǎi', 'milk']],
    id: '08', title: 'Ordering tea',
    can: 'Order drinks, hot or cold, say how many cups, and put it right when the wrong thing arrives.',
    icon: '<svg width="42" height="42" viewBox="0 0 48 48" fill="none" stroke="#ffd0a0" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path fill="#ffd0a0" fill-opacity=".24" d="M9 22h28c0 11-5 18-14 18S9 33 9 22z"/><path d="M37 25c7-1 7 9-2 9M18 15c-3-3 3-5 0-9M28 15c-3-3 3-5 0-9"/></svg>',
    bg: 'bg8.jpg', bgAlt: 'An old wooden teahouse in the late morning', dusk: 0,
    view: { s: 1.2, w: 1.0, ar: 0.5574, fill: '#5c3313', on: 5.2, light: 'sepia(.22) saturate(1.15) brightness(.97)' }, // Jake's sizes: him or her, and the picture's width in screens. fill: the front of the counter, below the picture. on: how far down things stand. light: the room’s, on them. rail: where clothes hang
    who: { img: 'to-', alt: 'The teahouse owner, with silver hair and round glasses', voice: 'o-', under: 16, lean: 1.06, head: 87, e: [152, 139, 89, 53], m: [169, 199, 63, 37], desk: 'front8.png', back: 0.5625, cross: 345 },
    noise: 'teahouse',
    scene: { arrive: [], meet: [], cut: [[], [], [], [], []] },
    fin: ['o-bye', 'o-bye'],
    txt: { met: 'You got what you asked for, in the end.', wrong: '', fix: '', silent: 'It was your turn to speak.', believes: '', still: '' },
    arrive: [['Li Ming is meeting you at a teahouse. He’s late.', 3000], ['The owner has worked here for fifty years.', 2700], ['He brings exactly what people ask for. Exactly.', 3000]],
    parts: [
      { t: 'What would you like?', beats: [
        { k: 'tap', c: 'o-drink-s', g: ['you', 'would like to', 'drink', 'what'], n: '想 is would like to, and 喝 is drink. Tell him you’d like to drink tea: 茶.', line: ['我', '想', '喝', '茶'], then: 'o-have', tg: ['there’s', 'tea', 'there’s', 'water', 'also', 'there’s', 'milk'] },
        { k: 'fill', c: 'o-drink', hide: 1, n: '水 is water. Tell him you’d like to drink water.', ok: ['我', '想', '喝', '水'], tiles: ['茶', '喝', '水', '是', '想', '我'], then: 'o-good' },
        { k: 'ear', n: 'What’s he bringing?', o: ['Tea', 'Water'], r: [['o-tea', 0], ['o-water', 1], ['o-water', 1], ['o-tea', 0]] } ] },
      { t: 'Hot or cold?', beats: [
        { k: 'tap', c: 'o-hotq-s', g: ['tea', 'want', 'hot', 'one', '?'], n: '热 is hot, and 热的 is a hot one. Say you want a hot one.', line: ['要', '热', '的'], then: 'o-okhot' },
        { k: 'swap', c: 'o-coldq', g: ['tea', 'want', 'cold', 'one', '?'], n: '冷 is cold. Tap 要 to turn it down.', line: ['要', '冷', '的'], to: { 0: '不要' }, say: 'I don’t want a cold one. Tell him.', then: 'o-good' },
        { k: 'fill', tray: ['i8-teacold'], c: 'o-tea', hide: 1, n: 'There’s no steam on that. Say not a cold one, you want a hot one.', ok: ['不要', '冷', '的', '要', '热', '的'], tiles: ['要', '的', '冷', '不要', '的', '热'], then: 'o-okhot' },
        { k: 'ear', n: 'What’s he offering you?', o: ['Hot tea', 'Cold tea'], r: [['o-coldq', 1], ['o-hotq', 0], ['o-hotq', 0], ['o-coldq', 1]] } ] },
      { t: 'How many cups?', beats: [
        { k: 'tap', tray: ['i8-pot'], c: 'o-cups-s', g: ['want', 'how many', 'cups'], n: 'You said 茶, so he brought tea. For a cup of it, say 一杯茶.', line: ['一杯', '茶'], then: 'o-tea', served: ['i8-tea'] },
        { k: 'fill', c: 'o-cups', hide: 1, n: 'One for Li Ming too. Say you want two cups of tea.', ok: ['我', '要', '两', '杯', '茶'], tiles: ['杯', '二', '我', '茶', '两', '要'], then: 'o-tea', served: ['i8-tea', 'i8-tea'] },
        { k: 'tap', n: '和 is and. One tea and one water.', line: ['一杯', '茶', '和', '一杯', '水'], then: 'o-water', served: ['i8-tea', 'i8-hotwater'], tn: 'There’s steam on the water. In China water often comes hot unless you ask.' },
        { k: 'fill', tray: ['i8-tea', 'i8-hotwater'], n: 'Li Ming wants his water cold. Tell him: I want cold water.', ok: ['我', '要', '冷', '水'], tiles: ['水', '热', '冷', '我', '茶', '要'], then: 'o-okcold', served: ['i8-tea', 'i8-water'] } ] },
      { t: 'From memory', again: 1, beats: [
        { k: 'free', n: 'You’d like to drink some tea. Say so.', ok: ['我想喝茶', '想喝茶', '我要喝茶', '我想喝一杯茶', '想喝一杯茶', '我要喝一杯茶', '我要茶', '我要一杯茶'], tiles: ['喝', '我', '茶', '一杯', '想', '要', '水'], then: 'o-good' },
        { k: 'free', n: 'Order one tea and one water.', ok: ['一杯茶和一杯水', '一杯水和一杯茶'], tiles: ['水', '一杯', '和', '茶', '一杯', '是'], then: 'o-good' },
        { k: 'free', n: 'You don’t want a cold one, you want a hot one. Say both.', ok: ['不要冷的要热的', '要热的不要冷的'], tiles: ['热', '的', '要', '冷', '不要', '的'], then: 'o-okhot' },
        { k: 'free', n: 'How many people? Two. Say it.', ok: ['两个人', '两个'], tiles: ['人', '两', '二', '个', '杯'], then: 'o-good' },
        { k: 'free', n: 'Ask how much it is.', ok: ['多少钱', '这个多少钱'], tiles: ['钱', '多少', '什么', '这个', '要'], then: 'o-b37' },
        { k: 'free', n: 'Ask him his name, politely.', ok: ['您叫什么名字', '您叫什么'], tiles: ['叫', '您', '名字', '什么', '是', '我'] },
        { k: 'free', n: 'Your hotel room is number 342. Tell him which room you’re in.', ok: ['我的房间是三四二号', '三四二号', '三四二', '我的房间是三四二'], tiles: ['四', '房间', '号', '我', '二', '是', '三', '的'], then: 'o-good' } ] },
      { t: 'At the teahouse', meet: 1, go: 'Go in', intro: 'Now for real. Order for you and Li Ming. Watch what lands on the counter. If it isn’t what you wanted, it’s probably what you said.' }
    ],
    tone: { '喝': [1], '茶': [2], '水': [3], '想': [3], '热': [4], '冷': [3], '不要': [2, 4], '和': [2], '杯': [1], '一杯': [4, 1], '牛奶': [2, 3] },
    gl: { '喝': 'drink', '茶': 'tea', '水': 'water', '想': 'would like to', '热': 'hot', '冷': 'cold', '不要': 'don’t want', '和': 'and', '杯': 'cup of', '一杯': 'one cup of', '的': 'the word that makes it “a hot one”', '牛奶': 'milk' },
    why: { '我喝想茶': '想 comes before 喝.', '我想茶': 'That’s “I miss tea.” Add 喝, to drink.', '想茶': 'That’s “missing tea.” Add 喝, to drink.', '我想水': 'That’s “I miss water.” Add 喝, to drink.', '茶一杯': 'The number and 杯 come before 茶.', '茶两杯': 'The number and 杯 come before 茶.', '水一杯': 'The number and 杯 come before 水.', '二个人': 'Two people is 两个人.', '二个': 'Two of something is 两个.', '要热': 'Add 的: 热的 is a hot one.', '我要热': 'Add 的: 热的 is a hot one.', '不要冷': 'Add 的: 冷的 is a cold one.', '不要冷要热': 'Add 的 to each: 冷的, 热的.' },
    turns: [
      { id: 'order', part: 0, keep: 'goal', tray: [], task: 'Order the drinks.', tiles: ['我', '想', '喝', '要', '茶', '水', '和', '一杯', '一杯', '两', '杯'],
        v: from(GK, g => [[g, { task: GOALS[g].task, ask: [['o-open']], good: g == 'tt' ? ['我想喝茶。', '我要两杯茶。'] : ['我想喝茶和水。', `我要${CUP[GOALS[g].t]}茶和一杯水。`] }]]), r: order },

      { id: 'temp', part: 1, task: 'You want it hot. Answer him.', tiles: ['要', '不要', '是', '不是', '我', '热', '冷', '的', '的'],
        v: { hot: { ask: [['o-hotq']], good: ['要热的。', '要。', '要热的，不要冷的。'] }, cold: { ask: [['o-coldq']], good: ['不要冷的，要热的。', '不要。', '要热的。'] } },
        r: { [add('要', 'Yes, I do') + '|' + add('我要', 'I do') + '|' + '是']: { v: { hot: { ok: 1, set: { temp: 'h' }, say: ['o-okhot'] }, cold: { quiet: 1, set: { temp: 'c' }, say: ['o-okcold'] } } }, [['不要', '我不要', '不是'].join('|')]: { v: { hot: { quiet: 1, set: { temp: 'c' }, say: ['o-okcold'] }, cold: { ok: 1, set: { temp: 'h' }, say: ['o-okhot'] } } },
          [[...HOT.map(x => add(...x)), add('是热的', 'Yes, a hot one'), add('是要热的', 'Yes, I want a hot one'), add('不是要热的', 'No, I want a hot one'), add('不是我要热的', 'No, I want a hot one'), add('是我要热的', 'Yes, I want a hot one')].join('|')]: { ok: 1, set: { temp: 'h' }, say: ['o-okhot'] },
          [[...flip(HOT).map(x => add(...x)), add('是冷的', 'Yes, a cold one'), add('是要冷的', 'Yes, I want a cold one'), add('是我要冷的', 'Yes, I want a cold one'), add('不是要冷的', 'No, I want a cold one'), add('不是我要冷的', 'No, I want a cold one')].join('|')]: { quiet: 1, set: { temp: 'c' }, say: ['o-okcold'] } } },

      // called 'find' because the player skips a turn with that name once you've 'knows': here, if you gave the numbers when you ordered
      { id: 'find', part: 2, pick: 'goal', task: 'Tell him how many cups.', tiles: ['我', '要', '想', '喝', '茶', '水', '和', '一杯', '一杯', '两', '杯'],
        v: from(GK, g => [[g, { task: GOALS[g].cups, ask: [['o-cups']], good: [`${CUP[GOALS[g].t]}茶${GOALS[g].w ? '和一杯水' : ''}。`, `我要${CUP[GOALS[g].t]}茶${GOALS[g].w ? '和一杯水' : ''}。`] }]]), r: cups },

      { id: 'tea', part: 1, pick: ['goal', 'teas', 'temp'], task: 'Look at the tea. Is it what you wanted? If not, tell him.', tiles: ['谢谢', '好', '我', '要', '不要', '热', '冷', '的', '的', '一杯', '两', '杯', '茶'],
        v: from(teaKeys, k => [[k.join('.'), { task: GOALS[k[0]].check + ' Is that what’s on the counter? If not, tell him.', tray: teaTray(k[1], k[2]), ask: [['o-tea']], good: teaGood(k) }]]),
        r: { ...teaFix, [THANKS]: { v: from(teaKeys, k => [[k.join('.'), off(...k) ? { say: ['o-welcome'], mood: 'happy', why: LOOK } : { ok: 1, say: ['o-welcome'] }]]) }, '茶|我要茶|要茶': { say: ['o-tea'], asked: 1, mood: 'happy', why: 'You asked for tea, and he’s brought tea. Say how many cups.' }, '不要茶|我不要茶|不要|我不要|不要谢谢': { say: ['o-what'], mood: 'puzzled' } } },

      { id: 'water', part: 2, only: 1, pick: ['goal', 'waters'], task: 'Li Ming wanted one cold water. Is that it? If not, tell him.', tiles: ['谢谢', '好', '我', '要', '不要', '热', '冷', '的', '的', '一杯', '水'],
        v: { ...from(waterKeys, ([g, n, k]) => [[wk(g, n, k), { ...(k == 'c' ? { later: 1 } : {}), tray: [...teaTray(GOALS[g].t, 'h'), ...Array(+n).fill(k == 'c' ? 'i8-water' : 'i8-hotwater')], ...(n == '0' ? { task: 'Li Ming’s water hasn’t come. He wants it cold. Ask for one.' } : {}), ask: n == '0' ? [[]] : [['o-water']], good: !woff(n, k) ? ['谢谢。', '好，谢谢。'] : k == 'c' ? ['一杯水。', '我要一杯水。'] : n == '1' ? ['不要热的，要冷的。', '我要冷水。', '我要冷的。'] : ['我要一杯冷水。', '一杯冷水。'] }]]),
          ...from([1, 2], n => [[`tt.${n}`, { task: 'You ordered water, so he’s brought water. Neither of you wants it. Tell him.', tray: [...teaTray(2, 'h'), ...Array(n).fill('i8-hotwater')], ask: [['o-water']], good: ['不要水，谢谢。', '不要水。'] }]]) },
        r: { ...waterFix, [THANKS]: { v: { ...from(waterKeys, ([g, n, k]) => [[wk(g, n, k), woff(n, k) ? { mood: 'happy', say: n == '0' ? ['o-what'] : ['o-welcome'], why: n == '0' ? 'There’s no water yet.' : k == 'h' ? 'Look at the steam. Li Ming wanted it cold.' : LOOK } : { ok: 1, say: ['o-welcome'] }]]), ...from([1, 2], n => [[`tt.${n}`, { say: ['o-welcome'], mood: 'happy', why: 'You don’t want it. Say 不要.' }]]) } },
          '不要水|我不要水|不要|我不要|不要谢谢|我不要谢谢|不要水谢谢|我不要水谢谢|谢谢不要|谢谢我不要|谢谢不要水|谢谢我不要水': { v: from([1, 2], n => [[`tt.${n}`, { ok: 1, say: ['o-nowater'], tray: teaTray(2, 'h') }]]), say: ['o-water'], asked: 1, mood: 'puzzled', why: 'Li Ming does want water, just a cold one.' } } },

      { id: 'bill', part: 3, keep: 'bill', task: 'Time to go. Ask how much it is.', tiles: ['多少', '钱', '这个', '什么', '几', '杯', '是', '我', '要'], v: from(BILLS, b => [[`b${b}`, { ask: [[]], good: ['多少钱？'] }]]), r: { '多少钱|这个多少钱|是多少钱|这个是多少钱': { ok: 1 }, '我要这个': { say: ['o-what'], mood: 'puzzled' } } },

      { id: 'pay', part: 3, pick: 'bill', once: 1, pay: 1, task: 'Pay him. If you missed it, ask him to say it again.', tiles: ['对不起', '请', '再', '说', '一遍', '慢', '一点儿'],
        v: from(BILLS, b => [[`b${b}`, { ask: [[`o-b${b}`]], good: [`${zh(b)}块。`, '请再说一遍。', '请说慢一点儿。'] }], [`b${b}s`, { later: 1, ask: [[`o-b${b}-s`]], good: [`${zh(b)}块。`] }]]),
        r: { ...from(sum, n => [[`${zh(n)}块`, { v: from(BILLS, b => ['', 's'].map(s => [`b${b}${s}`, n == b ? { ok: 1, say: ['o-thx'] } : { say: ['o-no', `o-b${b}-s`], asked: 1, mood: 'puzzled' }])) }]]), [STOP]: { v: from(BILLS, b => ['', 's'].map(s => [`b${b}${s}`, { ok: 1, then: `b${b}s` }])) }, '对不起': { mood: 'happy' } } }
    ],
    says: { 'o-open': 'Hello! What would you like to drink? There’s tea, water and milk.', 'o-drink': 'What would you like to drink?', 'o-have': 'There’s tea, there’s water, and there’s milk too.', 'o-good': 'All right.', 'o-andtea': 'And tea?', 'o-hotq': 'Do you want the tea hot?', 'o-coldq': 'Do you want the tea cold?', 'o-okhot': 'All right, hot.', 'o-okcold': 'All right, cold.', 'o-cups': 'How many cups?', 'o-tea': 'Your tea.', 'o-water': 'Your water.', 'o-ishot': 'This one is hot.', 'o-nowater': 'All right, no water.', 'o-thx': 'Good, thank you!', 'o-no': 'No, no.', 'o-welcome': 'You’re welcome.', 'o-what': 'What?', 'o-bye': 'Thank you! Goodbye!', ...from(BILLS, b => [[`o-b${b}`, `${b} kuai.`]]) },
    en: { ...en, ...from(sum, n => [[zh(n) + '块', `${n} kuai`]]), '要冷的': 'I want a cold one', '不要水': 'No water', '我不要水': 'I don’t want water', '不要水谢谢': 'No water, thank you', '我不要水谢谢': 'I don’t want water, thank you', '谢谢不要水': 'Thank you, but no water', '谢谢我不要水': 'Thank you, but I don’t want water', '不要茶': 'No tea', '我不要茶': 'I don’t want tea', '不是': 'No',
      '是多少钱': 'How much is it?', '我想喝茶': 'I’d like to drink tea', '两个人': 'Two people', '两个': 'Two', '您叫什么名字': 'What’s your name?', '您叫什么': 'What are you called?', '我的房间是三四二号': 'My room is number 342', '我的房间是三四二': 'My room is 342', '三四二号': 'Number 342', '三四二': '342' },
    py: { '喝': 'hē', '茶': 'chá', '水': 'shuǐ', '想': 'xiǎng', '热': 'rè', '冷': 'lěng', '不要': 'bú yào', '和': 'hé', '杯': 'bēi', '一杯': 'yì bēi', '牛奶': 'niúnǎi' },
    clips: Object.fromEntries(Object.entries({
      'o-open': '您好！您想喝什么？有茶，有水，也有牛奶。', 'o-drink': '您想喝什么？', 'o-drink-s': '您想喝什么？', 'o-have': '有茶，有水，也有牛奶。', 'o-good': '好，好。', 'o-andtea': '茶呢？', 'o-hotq': '茶要热的吗？', 'o-hotq-s': '茶要热的吗？', 'o-coldq': '茶要冷的吗？', 'o-okhot': '好，热的。', 'o-okcold': '好，冷的。', 'o-cups': '要几杯？', 'o-cups-s': '要几杯？', 'o-tea': '您的茶。', 'o-water': '您的水。', 'o-ishot': '这个是热的。', 'o-nowater': '好，不要水。', 'o-thx': '好，谢谢！', 'o-no': '不是，不是。', 'o-welcome': '不客气。', 'o-what': '什么？', 'o-bye': '谢谢！再见！',
      ...from(BILLS, b => [[`o-b${b}`, `${zh(b)}块。`], [`o-b${b}-s`, `${zh(b)}块。`]])
    }).map(([k, t]) => [k, { t, m: ({"o-open": "023223200022222023000000000000000033022200232222000003320222000", "o-drink": "0233202220330202000", "o-drink-s": "0233202220033020222000", "o-have": "023200222000222020000000002332202222000", "o-good": "333202323000", "o-andtea": "002233200", "o-hotq": "000332320332222000", "o-hotq-s": "00022222223222020000", "o-coldq": "000333332320222200", "o-okhot": "0232200033202000", "o-okcold": "000333200332022000", "o-cups": "03322222200", "o-cups-s": "03320222222000", "o-tea": "233330222000", "o-water": "233330202000", "o-ishot": "03222222320000", "o-nowater": "003332000233320222000", "o-thx": "023220002320222000", "o-no": "023303200000220222000", "o-welcome": "23032022000", "o-what": "003233000", "o-bye": "003322220000232022000", "o-b26": "02332022332022000", "o-b26-s": "02332002233202222000", "o-b37": "02332220032220000", "o-b37-s": "00332022003302222000", "o-b48": "0033022232022000", "o-b48-s": "00233002222200222000", "o-b59": "023320332200320000", "o-b59-s": "023330033022002322000"})[k] }]))
  };
})();
