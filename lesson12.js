// Lesson 12, ALONE: Dinner. No teaching, no new words, no help: one conversation, like lesson06.js.
// Choose dumplings or noodles. What you choose picks a 'bill': your main dish, a dish you never ordered, and one of four sets of prices.
// The stray dish is on the table with your food and on the bill. Pay, and nothing in English says it's wrong until the end.
// Send it back while you eat and it leaves the table, but it's still on the bill.
// BILLS: main, buns, tea, and the stray dish. The first three always add up to what you pay once it comes off.
// 'tray', 'set', 'pick' and 'quiet' are as in Lessons 7 to 9. 'slip', the bill on screen, is new: workshop/lessons-10-12-needs.md.
(window.LESSONS = window.LESSONS || {})['12'] = (() => {
  const en = {}, J = (...c) => c.reduce((a, b) => a.flatMap(([z, e]) => b.map(([y, f]) => [z + y, [e, f].filter(Boolean).join(' ')]))).map(([z, e]) => { en[z] = (e[0].toUpperCase() + e.slice(1)).replace(/\.$/, ''); return z; }).join('|');
  const DISH = { dumpling: ['饺子', 'dumplings', 'i12-dumplings'], noodle: ['面条儿', 'noodles', 'i9-noodles'], egg: ['鸡蛋', 'eggs', 'i12-eggs'], rice: ['米饭', 'rice', 'i9-rice'], fruit: ['水果', 'fruit', 'i10-fruit'] };
  const BILLS = [[30, 12, 18, 20], [35, 15, 20, 15], [40, 16, 24, 18], [45, 20, 25, 30]], paid = b => b[0] + b[1] + b[2], asked = b => paid(b) + b[3];
  const ZH = { 60: '六十', 70: '七十', 80: '八十', 90: '九十', 85: '八十五', 98: '九十八', 120: '一百二十' };
  const STRAY = { dumpling: ['egg', 'rice', 'fruit', 'noodle'], noodle: ['egg', 'rice', 'fruit', 'dumpling'] };
  const ALL = Object.keys(STRAY).flatMap(m => STRAY[m].flatMap(x => BILLS.map((b, i) => ({ key: `${m}-${x}-${i}`, m, x, i, b })))), each = f => Object.fromEntries(ALL.map(o => [o.key, f(o)]));
  // what's saved: food (main dish and stray dish), bill (the same, with a set of prices), buns, tea, water
  const SP = [0, 1, 2, 3].flatMap(s => [0, 1, 2, 3].map(p => [s, p])), orders = f => Object.fromEntries(SP.flatMap(([s, p]) => [[`${s}${p}`, f(s, p)], [`${s}${p}b`, f(s, p, 'b')]]));
  const choose = (m, more) => ({ v: orders((s, p) => ({ ok: 1, set: { food: `${m}-${STRAY[m][s]}`, bill: `${m}-${STRAY[m][s]}-${p}`, buns: 'big' }, ...(more ? { then: `${s}${p}b` } : {}) })) });
  const FOOD = Object.keys(STRAY).flatMap(m => STRAY[m].map(x => [m, x])), PIC = { big: ['i12-buns'], small: ['i10-bun', 'i10-bun'], hot: ['i12-pot', 'i12-cup'], cold: ['i8-teacold'], 0: [], 1: ['i12-water'] };
  const TRAYS = ['big', 'small'].flatMap(b => ['hot', 'cold'].flatMap(t => ['0', '1'].map(w => [b, t, w]))), pics = (m, l) => [DISH[m][2], ...l.flatMap(k => PIC[k])];
  // the stray dish is never in the same place on the bill
  const slip = o => { const l = [[DISH[o.m][0], o.b[0]], ['包子', o.b[1]], ['茶', o.b[2]]]; l.splice((STRAY[o.m].indexOf(o.x) + o.i) % 4, 0, [DISH[o.x][0], o.b[3]]); return l; };
  // the ways of ordering
  const HI = [['', ''], ['你好', 'Hello.']], I = [['', ''], ['我要', 'I’d like'], ['要', 'I’d like']], BUNS = [['两个大包子', 'two big buns.'], ['两个包子', 'two buns.']], AND = [['和', 'and'], ['也要', 'and also'], ['', 'and']];
  const NOT = { dumpling: [['', ''], ['不要面条儿', 'No noodles.']], noodle: [['', ''], ['不要饺子', 'No dumplings.']] };
  const order = m => [J(NOT[m], I.slice(1), [[DISH[m][0], DISH[m][1]]], AND, BUNS), J([[DISH[m][0], DISH[m][1]]], AND, BUNS), J(I, BUNS.map(([z, e]) => [z, e.slice(0, -1)]), AND, [[DISH[m][0], DISH[m][1] + '.']])].join('|');
  const only = m => [J(NOT[m], I.slice(1), [[DISH[m][0], DISH[m][1] + '.']]), J([[DISH[m][0], DISH[m][1] + '.']])].join('|');
  // the ways of ordering tea: hot if you say so, cold if you say that, and 'which' if you don't
  const DRINK = [['', ''], ['我想喝', 'I’d like'], ['想喝', 'I’d like'], ['我要', 'I want'], ['要', 'I want'], ['我喝', 'I’ll have'], ['喝', 'I’ll have']], W0 = [['', '']], W1 = [['和一杯水', 'And a glass of water.'], ['我也要一杯水', 'I want a glass of water too.'], ['也要一杯水', 'A glass of water too.']];
  const tea = (w, h) => [J(DRINK, [['热茶', 'hot tea.']].map(([z, e]) => h == 'hot' ? [z, e] : ['冷茶', 'cold tea.']), w), J(DRINK, [['茶', 'tea.']], h == 'hot' ? [['要热的', 'Hot.'], ['我要热的', 'I want it hot.'], ['热的', 'Hot.'], ['要热的不要冷的', 'Hot, not cold.'], ['不要冷的', 'Not cold.']] : [['要冷的', 'Cold.'], ['我要冷的', 'I want it cold.'], ['冷的', 'Cold.'], ['不要热的', 'Not hot.']], w)].join('|');
  const HOT = { tea: 'hot' }, COLD = { tea: 'cold' }, WATER = { water: '1' }, DRY = { water: '0' };
  const mine = x => J([['', ''], ['对不起', 'Sorry.'], ['太贵了', 'Too expensive!']], [[`这个${x}不是我的`, 'These aren’t mine.'], [`${x}不是我的`, 'These aren’t mine.'], [`我不要${x}`, 'I don’t want these.'], [`不要${x}`, 'Not these.'], [`不是我的${x}`, 'Not mine.']]);
  const NAMES = { 鸡蛋: 'eggs', 米饭: 'rice', 水果: 'fruit', 面条儿: 'noodles', 饺子: 'dumplings', 包子: 'buns' };
  const object = Object.fromEntries(Object.entries(NAMES).map(([z, e]) => { const k = mine(z); for (const s of k.split('|')) { const pre = s.startsWith('对不起') ? 'Sorry. ' : s.startsWith('太贵了') ? 'Too expensive! ' : '', one = /rice|fruit/.test(e); en[s] = pre + (/^(对不起|太贵了)?我不要/.test(s) ? `I don’t want ${one ? 'this' : 'these'} ${e}` : /^(对不起|太贵了)?不要/.test(s) ? `No ${e}` : /^(对不起|太贵了)?不是/.test(s) ? `Not my ${e}` : `${one ? 'This' : 'These'} ${e} ${one ? 'isn’t' : 'aren’t'} mine`); }
    return [k, { v: { ...each(o => DISH[o.x][0] == z ? { ok: 1, say: ['x-sorry'], then: 'p' + o.i } : { say: ['x-yours'], mood: 'puzzled' }) }, say: ['x-what'], mood: 'puzzled' }]; }));
  const later = f => Object.fromEntries(BILLS.map((b, i) => ['p' + i, f(b, i)]));
  // a version that isn't named in an answer's 'v' gets what's beside it
  const FILL = t => { if (t.v) for (const r of Object.values(t.r)) if (r.v) { const { v, ...d } = r; r.v = { ...Object.fromEntries(Object.keys(t.v).map(k => [k, d])), ...v }; } return t; };
  return {
    words: [], id: '12', title: 'Dinner', alone: 1,
    can: 'Order, react and pay in a busy restaurant, using everything from this chapter. No new words, and no help.',
    icon: '<svg width="42" height="42" viewBox="0 0 48 48" fill="none" stroke="#ffd0a0" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path fill="#ffd0a0" fill-opacity=".24" d="M12 13h24c7 6 7 16 0 22H12c-7-6-7-16 0-22z"/><path d="M24 5v8M16 13v22M24 13v22M32 13v22M24 35v8"/></svg>',
    bg: 'bg12.jpg', bgAlt: 'A busy restaurant in the evening, lit by red lanterns', dusk: 0,
    view: { s: 1.25, w: 1.13, ar: 0.5574, fill: '#3e120d', on: 5, light: 'sepia(.55) saturate(1.45) hue-rotate(-14deg) brightness(.82)' }, // Jake's sizes: him or her, and the picture's width in screens. fill: the front of the counter, below the picture. on: how far down things stand. light: the room’s, on them. rail: where clothes hang
    who: { she: 1, img: 'wt-', alt: 'The waitress, with a topknot and a coral hair clip', voice: 'x-', under: 16, lean: 1.06, head: 50, e: [138, 134, 114, 52], m: [158, 176, 75, 56], desk: 'front12.png', back: 0.6081, cross: 345 },
    noise: 'restaurant', bed: 'restaurant-bed',
    scene: { arrive: [], meet: [], cut: [[]] },
    fin: ['x-bye', 'x-bye'],
    txt: { met: 'Dinner’s done, and you only paid for what you ordered.', wrong: 'You paid for a dish you never ordered.', fix: 'It was on the bill, and on your table. 这个不是我的 takes it off.', silent: 'It was your turn to speak.', believes: '', still: '' },
    arrive: [['Seven in the evening, and every table’s full.', 2700], ['Except one.', 1700], ['The waitress has been on her feet since breakfast.', 3000]],
    parts: [{ t: 'Dinner', meet: 1, go: 'Sit down', intro: 'You’ve got a table to yourself, and you’re hungry. Order what you like, and remember what you ordered. No new words, and no help.' }],
    tone: {}, gl: { '不辣': 'not spicy' }, why: { '可以看一下': 'That’s “You can have a look.” Make it a question.', '我可以看一下': 'That’s “I can have a look.” Make it a question.', '不要热': 'Something’s missing. Hot ones, cold ones: they need 的.', '要热': 'Something’s missing. Hot ones, cold ones: they need 的.',
      ...Object.fromEntries(['饺子', '面条儿'].flatMap(d => ['我要', '要', ''].flatMap(i => ['二个大包子', '二个包子'].map(b => [`${i}${d}和${b}`, 'For two of something it’s 两, not 二: 两个.'])))) },
    turns: [
      { id: 'menu', part: 0, tray: [], task: 'You haven’t seen the menu. Ask to have a look.', ask: [['x-hi'], ['x-tired']], good: ['你好！可以看一下吗？', '可以看一下吗？', '有什么？'], tiles: ['你好', '我', '可以', '看', '一下', '吗', '想', '有', '什么', '没关系', '吃'],
        r: { [J([...HI, ['没关系', 'No problem.']], [['可以看一下吗', 'Can I have a look?'], ['我可以看一下吗', 'Can I have a look?'], ['我想看一下', 'I’d like to have a look.'], ['可以看吗', 'Can I look?'], ['看一下可以吗', 'Can I have a look?'], ['我看一下可以吗', 'Can I have a look?']])]: { ok: 1, say: ['x-menu'], tray: ['i12-menu'] },
          [J([...HI, ['没关系', 'No problem.']], [['有什么', 'What is there?']])]: { ok: 1, say: ['x-have'], tray: ['i12-menu'] }, '你好|没关系|你好没关系|没关系你好': { mood: 'happy' }, '我想吃|想吃': { say: ['x-what'], mood: 'puzzled' } } },

      { id: 'spicy', part: 0, task: 'Find out if the dumplings are spicy.', ask: [[]], good: ['饺子辣吗？', '辣吗？'], tiles: ['饺子', '面条儿', '辣', '吗', '是', '有点儿', '太', '好吃', '的'],
        r: { '饺子辣吗|辣吗|饺子是辣的吗|是辣的吗|饺子有点儿辣吗|饺子太辣吗|饺子面条儿辣吗|面条儿饺子辣吗': { ok: 1, say: ['x-spicy'] }, '面条儿辣吗|面条儿是辣的吗|面条儿有点儿辣吗': { ok: 1, say: ['x-spicy'] }, '饺子好吃吗|面条儿好吃吗|好吃吗': { say: ['x-goodq'], mood: 'happy' } } },

      // the dumplings or the noodles: your choice, and it decides the bill
      { id: 'order', part: 0, task: 'Order the dumplings or the noodles, and two big buns.', v: orders((s, p, b) => b ? { later: 1, ask: [['x-bunsq']], good: ['要两个大包子。', '两个大包子。'], tiles: ['我', '要', '不要', '两', '二', '个', '大', '包子', '是', '的'] }
          : { ask: [['x-order']], good: ['我要饺子和两个大包子。', '我要面条儿和两个大包子。', '不要面条儿，我要饺子和两个大包子。'] }),
        tiles: ['我', '要', '要', '也', '不要', '饺子', '面条儿', '和', '两', '二', '个', '大', '包子'],
        r: { [order('dumpling')]: choose('dumpling'), [order('noodle')]: choose('noodle'),
          [only('dumpling')]: choose('dumpling', 1), [only('noodle')]: choose('noodle', 1),
          [J(I, BUNS)]: { v: orders((s, p, b) => b ? { ok: 1 } : { say: ['x-mainq'] }) }, '要|是|要包子|我要包子|要大包子|我要大包子|我要大的|要大的': { v: orders((s, p, b) => b ? { say: ['x-howmany'], mood: 'happy' } : { say: ['x-what'], mood: 'puzzled' }) }, '不要|不要包子|我不要包子': { say: ['x-goodbuns'], mood: 'puzzled' },
          [J(I, [['饺子和面条儿', 'dumplings and noodles.'], ['面条儿和饺子', 'noodles and dumplings.']])]: { say: ['x-what'], mood: 'puzzled' } } },

      // agree to small ones and you get small ones
      { id: 'size', part: 0, tray: [], task: 'She’s checking your buns. Answer her.', v: {
          big: { ask: [['x-bigq']], good: ['是。', '是，两个大包子。'] },
          small: { ask: [['x-smallq']], good: ['不是，两个大包子。', '不要小的，要大的。', '不是小包子，是大包子。'] } },
        tiles: ['是', '不是', '不要', '我', '我', '要', '两', '个', '大', '小', '的', '的', '包子', '包子'],
        r: { '是|是大包子|是两个大包子|是大的|是要大的|是我要大的': { v: { big: { ok: 1, say: ['x-okbig'] }, small: { say: ['x-oksmall'], quiet: 1, set: { buns: 'small' }, mood: 'happy' } } },
          '两个大包子|大包子|大的|要大的|我要大的|要大包子|我要大包子|我要两个大包子|要两个大包子|我要两个大的|两个大的|要两个大的|我要大的不要小的|要大的不要小的': { ok: 1, say: ['x-okbig'] },
          [J([['不是', 'No.'], ['不要小的', 'Not small ones.'], ['我不要小的', 'I don’t want small ones.'], ['不要小包子', 'No small buns.'], ['不是小的', 'Not small ones.'], ['不是小包子', 'Not small buns.']], [['两个大包子', 'Two big buns.'], ['我要大包子', 'I want big buns.'], ['要大包子', 'Big buns.'], ['我要两个大包子', 'I want two big buns.'], ['要两个大包子', 'Two big buns.'], ['是大包子', 'They’re big buns.'], ['是两个大包子', 'It’s two big buns.'], ['要大的', 'Big ones.'], ['我要大的', 'I want big ones.'], ['是大的', 'Big ones.'], ['大包子', 'Big buns.'], ['大的', 'Big ones.']].filter(([z]) => !/^大/.test(z))) + '|不要小的|我不要小的|不要小包子|我不要小包子|不是小的|不是小包子|不是|不是大包子|不是大的']: { v: { small: { ok: 1, say: ['x-okbig'] } }, say: ['x-what'], mood: 'puzzled' },
          '小包子|两个小包子|小的|我要小的|我要小包子|是小包子|是两个小包子|是小的': { say: ['x-oksmall'], quiet: 1, set: { buns: 'small' }, mood: 'happy' } } },

      { id: 'drink', part: 0, task: 'Tea, and say how you want it. Water too, if you like.', v: {
          all: { ask: [['x-drink']], good: ['我想喝茶，要热的。我也要一杯水。', '我想喝热茶。', '茶，要热的，不要冷的。'] },
          which: { later: 1, ask: [['x-hotq']], good: ['要热的。', '要热的，不要冷的。'], tiles: ['要', '要', '不要', '热', '冷', '的', '的', '是', '我'] } },
        tiles: ['我', '我', '想', '喝', '要', '要', '不要', '茶', '热', '冷', '的', '的', '也', '和', '一杯', '水'],
        r: { [tea(W0, 'hot')]: { ok: 1, say: ['x-okhot'], set: { ...HOT, ...DRY } }, [tea(W1, 'hot')]: { ok: 1, say: ['x-okhot'], set: { ...HOT, ...WATER } }, [tea(W0, 'cold')]: { ok: 1, say: ['x-okcold'], set: { ...COLD, ...DRY } }, [tea(W1, 'cold')]: { ok: 1, say: ['x-okcold'], set: { ...COLD, ...WATER } },
          [J(DRINK, [['茶', 'tea.']])]: { ok: 1, then: 'which', set: DRY }, [J(DRINK, [['茶', 'tea.']], W1)]: { ok: 1, then: 'which', set: WATER },
          '要|是|热的|要热的|我要热的|是热的|是要热的|是我要热的|要热的不要冷的|我要热的不要冷的|不要冷的|不要冷的要热的|热的不要冷的': { v: { which: { ok: 1, say: ['x-okhot'], set: HOT } }, say: ['x-what'], mood: 'puzzled' },
          '不要|冷的|要冷的|我要冷的|不要热的|我不要热的|不要热的要冷的|要冷的不要热的|冷的不要热的|我要冷的不要热的': { v: { which: { ok: 1, say: ['x-okcold'], set: COLD } }, say: ['x-what'], mood: 'puzzled' },
          [J(DRINK, [['一杯水', 'a glass of water.'], ['水', 'water.']])]: { say: ['x-teaq'], mood: 'happy' } } },

      { id: 'coat', part: 0, task: 'She’s noticed your new jacket. Answer her.', ask: [['x-coat']], good: ['谢谢！这件衣服很便宜。', '谢谢！不贵。', '有点儿贵。'], tiles: ['谢谢', '这', '件', '衣服', '不贵', '贵', '很', '便宜', '有点儿', '太', '了'],
        r: { [J([['', ''], ['谢谢', 'Thank you.'], ['这件衣服', 'This jacket?'], ['谢谢这件衣服', 'Thank you. This jacket?'], ['这件', 'This one?'], ['谢谢这件', 'Thank you. This one?']], [['不贵', 'It wasn’t expensive.'], ['很便宜', 'It was very cheap.'], ['便宜', 'It was cheap.'], ['不贵很便宜', 'Not expensive. Very cheap.'], ['太便宜了', 'It was so cheap.'], ['不是很贵', 'It wasn’t very expensive.'], ['不太贵', 'It wasn’t too expensive.']], [['', '']])]: { ok: 1, say: ['x-metoo'] },
          [J([['', ''], ['谢谢', 'Thank you.'], ['这件衣服', 'This jacket?'], ['谢谢这件衣服', 'Thank you. This jacket?'], ['这件', 'This one?'], ['谢谢这件', 'Thank you. This one?']], [['贵', 'It was expensive.'], ['很贵', 'It was very expensive.'], ['太贵了', 'It was too expensive!'], ['有点儿贵', 'It was a bit expensive.'], ['不便宜', 'It wasn’t cheap.']])]: { ok: 1, say: ['x-worth'] }, '谢谢': { mood: 'happy' } } },

      // the food's here, and so is something you didn't ask for. She hopes you won't mind
      { id: 'eat', part: 0, pick: ['food', 'buns', 'tea', 'water'], task: 'The food’s here. Answer her.',
        v: Object.fromEntries([...FOOD.flatMap(([m, x]) => TRAYS.map(l => [[`${m}-${x}`, ...l].join('.'), { tray: [...pics(m, l), DISH[x][2]], ask: [['x-tasty']], good: ['非常好吃！', '很好吃！', '好吃！'] }])), ...Object.keys(STRAY).flatMap(m => TRAYS.map(l => [[m, ...l].join('.'), { later: 1, tray: pics(m, l), ask: [['x-tasty']], good: ['非常好吃！', '很好吃！', '好吃！'] }]))]),
        tiles: ['非常', '很', '好吃', '不', '太', '辣', '了', '有点儿', '这个', '不是', '我', '的'],
        r: { '非常好吃|很好吃|好吃|太好吃了|这个很好吃|这个非常好吃|这个好吃': { ok: 1, say: ['x-glad'] }, '有点儿辣|太辣了|很辣|这个太辣了|这个有点儿辣|很好吃有点儿辣|好吃有点儿辣|非常好吃有点儿辣|有点儿辣很好吃|很好吃太辣了|太辣了很好吃|不好吃|这个不好吃|太辣了不好吃|不好吃太辣了|不太好吃': { ok: 1, say: ['x-sorry'] },
          '这个不是我的|不是我的': { v: Object.fromEntries(FOOD.flatMap(([m, x]) => TRAYS.map(l => [[`${m}-${x}`, ...l].join('.'), { ok: 1, say: ['x-sorry'], set: { food: m }, then: [m, ...l].join('.') }]))), say: ['x-yours'], mood: 'happy' } } },

      { id: 'howmuch', part: 0, pick: 'food', task: 'You’re full. Ask how much it is.', v: Object.fromEntries([...FOOD.map(([m, x]) => [`${m}-${x}`, ['i12-plate', DISH[x][2]]]), ...Object.keys(STRAY).map(m => [m, ['i12-plate']])].map(([k, tray]) => [k, { tray, ask: [[]], good: ['多少钱？'] }])), tiles: ['多少', '钱', '几', '个', '块', '是', '贵', '吗'],
        r: { '多少钱|是多少钱|几块钱|是几块钱|几块|多少': { ok: 1 }, '贵吗|是贵吗': { say: ['x-cheap'], mood: 'happy' }, '几个|多少个': { say: ['x-what'], mood: 'puzzled' } } },

      // She says the total and puts the bill down. p0 to p3 are the right totals, once the stray dish is off
      { id: 'bill', part: 0, pick: 'bill', task: 'Answer her.', v: { ...each(o => ({ later: 1, slip: slip(o), tiles: ['这个', '不是', '我', '的', '不要', DISH[o.x][0], DISH[o.m][0], '包子', '太', '贵', '了', '好', '谢谢'], ask: [[`x-t${asked(o.b)}`]], good: [`这个${DISH[o.x][0]}不是我的。`, '这个不是我的。', `我不要${DISH[o.x][0]}。`] })),
          ...later(b => ({ later: 1, tray: ['i12-plate'], ask: [[`x-t${paid(b)}`]], good: ['好，谢谢！', `${ZH[paid(b)]}块，谢谢！`, '谢谢！'], tiles: ['好', '谢谢', '六', '七', '八', '九', '十', '块', '太', '贵', '了'] })) },
        tiles: ['这个', '不是', '我', '的', '好', '谢谢'],
        r: { ...object, '这个不是我的|不是我的|太贵了这个不是我的|我不要这个|不要这个|太贵了我不要这个': { v: { ...each(o => ({ ok: 1, say: ['x-sorry'], then: 'p' + o.i })), ...later(() => ({ say: ['x-yours'], mood: 'puzzled' })) } },
          '好谢谢|谢谢|好|谢谢你|好谢谢你|是谢谢|是': { v: { ...each(() => ({ say: ['x-okthx'], wang: 1, quiet: 1, mood: 'happy' })), ...later(b => ({ ok: 1, say: ['x-okthx'] })) } },
          // read the right price back and that's fine too. Read back another and she says it again
          ...Object.fromEntries(BILLS.map((b, i) => [J([['', ''], ['好', 'OK.']], [[ZH[paid(b)] + '块', `${paid(b)} kuai.`]], [['', ''], ['谢谢', 'Thank you.']]), { v: later((c, j) => j == i ? { ok: 1, say: ['x-okthx'] } : { say: ['x-no', `x-t${paid(c)}`], asked: 1, mood: 'puzzled' }), say: ['x-what'], mood: 'puzzled' }])),
          '太贵了': { say: ['x-cheap'], mood: 'wait' }, '太贵了谢谢|太贵了不要谢谢': { say: ['x-cheap'], mood: 'wait' } } },

      { id: 'bye', part: 0, task: 'Say goodbye.', ask: [[]], good: ['谢谢！再见！', '再见！'], tiles: ['谢谢', '再见', '你', '早上', '好', '对不起', '请'], r: { '谢谢再见|谢谢你再见|再见|再见谢谢|再见谢谢你|谢谢|谢谢你': { ok: 1 }, '早上好': { say: ['x-morning'], mood: 'happy' }, '你好|对不起': { say: ['x-what'], mood: 'puzzled' } } }
    ].map(FILL),
    says: { 'x-hi': 'Hello! What would you like to eat?', 'x-tired': 'Good morning! Sorry! Hello! What would you like to eat?', 'x-menu': 'Of course! The dumplings are very good, and very cheap.', 'x-have': 'There are dumplings, noodles and buns.', 'x-spicy': 'The dumplings aren’t spicy. The noodles are a bit spicy.', 'x-goodq': 'Yes, they’re very good!', 'x-order': 'What would you like?', 'x-mainq': 'And dumplings? Or noodles?', 'x-bunsq': 'Would you like buns?', 'x-howmany': 'How many?', 'x-goodbuns': 'The buns are delicious!', 'x-bigq': 'Two big buns, right?', 'x-smallq': 'Two small buns, right?', 'x-okbig': 'OK, big ones!', 'x-oksmall': 'OK, small ones!', 'x-drink': 'What would you like to drink?', 'x-teaq': 'And tea?', 'x-hotq': 'Do you want it hot?', 'x-okhot': 'OK, hot tea!', 'x-okcold': 'OK, a cold one!', 'x-coat': 'Your jacket’s lovely! Was it expensive?', 'x-metoo': 'I’d like to buy one too!', 'x-worth': 'But it’s lovely!', 'x-tasty': 'Is it good?', 'x-glad': 'Thank you!', 'x-sorry': 'Sorry, sorry!', ...Object.fromEntries(Object.keys(ZH).map(n => [`x-t${n}`, `${n} kuai.`])), 'x-cheap': 'It’s not expensive!', 'x-yours': 'Those are yours!', 'x-no': 'No, no!', 'x-okthx': 'Good, thank you!', 'x-morning': 'Good morning! Oh, sorry! Goodbye!', 'x-bye': 'Goodbye!', 'x-what': 'What?' },
    en: Object.assign(en, { '你好没关系': 'Hello. No problem', '没关系你好': 'No problem. Hello', '没关系': 'No problem', '我想吃': 'I’d like to eat', '想吃': 'I’d like to eat', '可以看一下': 'You can have a look', '我可以看一下': 'I can have a look',
      '饺子辣吗': 'Are the dumplings spicy?', '辣吗': 'Is it spicy?', '饺子是辣的吗': 'Are the dumplings spicy ones?', '是辣的吗': 'Are they spicy?', '饺子有点儿辣吗': 'Are the dumplings a bit spicy?', '饺子太辣吗': 'Are the dumplings too spicy?', '饺子面条儿辣吗': 'Dumplings, noodles: are they spicy?', '面条儿饺子辣吗': 'Noodles, dumplings: are they spicy?', '面条儿辣吗': 'Are the noodles spicy?', '面条儿是辣的吗': 'Are the noodles spicy ones?', '面条儿有点儿辣吗': 'Are the noodles a bit spicy?', '饺子好吃吗': 'Are the dumplings good?', '面条儿好吃吗': 'Are the noodles good?', '好吃吗': 'Is it good?',
      '是': 'Yes', '不是': 'No', '要': 'Yes, please', '不要': 'No, thanks', '要包子': 'I’d like buns', '我要包子': 'I’d like buns', '要大包子': 'I’d like big buns', '我要大包子': 'I’d like big buns', '不要包子': 'No buns', '我不要包子': 'I don’t want buns',
      '是大包子': 'Yes, big buns', '是两个大包子': 'Yes, two big buns', '是大的': 'Yes, big ones', '是要大的': 'Yes, big ones', '是我要大的': 'Yes, I want big ones', '大包子': 'Big buns', '大的': 'Big ones', '要大的': 'Big ones', '我要大的': 'I want big ones', '我要两个大的': 'I want two big ones', '两个大的': 'Two big ones', '要两个大的': 'Two big ones', '我要大的不要小的': 'I want big ones, not small ones', '要大的不要小的': 'Big ones, not small ones', '不要小的': 'Not small ones', '我不要小的': 'I don’t want small ones', '不要小包子': 'No small buns', '我不要小包子': 'I don’t want small buns', '不是小的': 'Not small ones', '不是小包子': 'Not small buns', '不是大包子': 'No, big buns', '不是大的': 'No, big ones', '小包子': 'Small buns', '两个小包子': 'Two small buns', '小的': 'Small ones', '我要小的': 'I want small ones', '我要小包子': 'I want small buns', '是小包子': 'Yes, small buns', '是两个小包子': 'Yes, two small buns', '是小的': 'Yes, small ones',
      '热的': 'Hot', '要热的': 'I want it hot', '我要热的': 'I want it hot', '是热的': 'Yes, hot', '是要热的': 'Yes, I want it hot', '是我要热的': 'Yes, I want it hot', '要热的不要冷的': 'Hot, not cold', '我要热的不要冷的': 'I want it hot, not cold', '不要冷的': 'Not cold', '不要冷的要热的': 'Not cold, hot', '热的不要冷的': 'Hot, not cold', '冷的': 'Cold', '要冷的': 'I want it cold', '我要冷的': 'I want it cold', '不要热的': 'Not hot', '我不要热的': 'I don’t want it hot', '不要热的要冷的': 'Not hot, cold', '要冷的不要热的': 'Cold, not hot', '冷的不要热的': 'Cold, not hot', '我要冷的不要热的': 'I want it cold, not hot',
      '非常好吃': 'Delicious', '很好吃': 'Very good', '好吃': 'It’s good', '太好吃了': 'So good!', '这个很好吃': 'This is very good', '这个非常好吃': 'This is delicious', '这个好吃': 'This is good', '有点儿辣': 'It’s a bit spicy', '太辣了': 'It’s too spicy!', '很辣': 'It’s very spicy', '这个太辣了': 'This is too spicy!', '这个有点儿辣': 'This is a bit spicy', '很好吃有点儿辣': 'Very good. A bit spicy', '好吃有点儿辣': 'It’s good. A bit spicy', '非常好吃有点儿辣': 'Delicious. A bit spicy', '有点儿辣很好吃': 'A bit spicy. Very good', '很好吃太辣了': 'Very good. Too spicy!', '太辣了很好吃': 'Too spicy! Very good', '不好吃': 'It’s not good', '这个不好吃': 'This isn’t good', '太辣了不好吃': 'Too spicy! Not good', '不好吃太辣了': 'Not good. Too spicy!', '不太好吃': 'Not that good', '这个不是我的': 'This isn’t mine', '不是我的': 'Not mine',
      '多少钱': 'How much is it?', '是多少钱': 'How much is it?', '几块钱': 'How many kuai?', '是几块钱': 'How many kuai is it?', '几块': 'How many kuai?', '多少': 'How much?', '贵吗': 'Is it expensive?', '是贵吗': 'Is it expensive?', '几个': 'How many?', '多少个': 'How many of them?',
      '太贵了这个不是我的': 'Too expensive! This isn’t mine', '我不要这个': 'I don’t want this', '不要这个': 'Not this', '太贵了我不要这个': 'Too expensive! I don’t want this', '好谢谢': 'OK, thank you', '好': 'OK', '谢谢你': 'Thank you', '好谢谢你': 'OK, thank you', '是谢谢': 'Yes, thank you', '太贵了': 'Too expensive!', '太贵了谢谢': 'Too expensive! Thank you', '太贵了不要谢谢': 'Too expensive! No, thanks', '谢谢再见': 'Thank you, goodbye', '早上好': 'Good morning' }),
    py: { '不辣': 'bú là' },
    clips: Object.fromEntries(Object.entries({
      'x-hi': '您好！想吃什么？', 'x-tired': '早上好！对不起！您好！想吃什么？', 'x-menu': '可以！饺子很好吃，也很便宜。', 'x-have': '有饺子，有面条儿，也有包子。', 'x-spicy': '饺子不辣。面条儿有点儿辣。', 'x-goodq': '是，非常好吃！', 'x-order': '您要什么？', 'x-mainq': '饺子呢？面条儿呢？', 'x-bunsq': '要包子吗？', 'x-howmany': '要几个？', 'x-goodbuns': '包子非常好吃！', 'x-bigq': '两个大包子，是吗？', 'x-smallq': '两个小包子，是吗？', 'x-okbig': '好，大的！', 'x-oksmall': '好，小的！', 'x-drink': '喝什么？', 'x-teaq': '茶呢？', 'x-hotq': '要热的吗？', 'x-okhot': '好，热茶！', 'x-okcold': '好，冷的！', 'x-coat': '您的衣服很好看！贵吗？', 'x-metoo': '我也想买一件！', 'x-worth': '很好看！', 'x-tasty': '好吃吗？', 'x-glad': '谢谢！', 'x-sorry': '对不起，对不起！', ...Object.fromEntries(Object.entries(ZH).map(([n, z]) => [`x-t${n}`, z + '块。'])), 'x-cheap': '不贵！', 'x-yours': '是您的！', 'x-no': '不是，不是！', 'x-okthx': '好，谢谢！', 'x-morning': '早上好！对不起！再见！', 'x-bye': '再见！', 'x-what': '什么？'
    }).map(([k, t]) => [k, { t, m: ({"x-hi": "00222233200002322222202200", "x-tired": "003323203200000022222000022203200000220022202000", "x-menu": "00332000003322222233223200002322222222000", "x-have": "0232232022000222222220000222022202000", "x-spicy": "00332020223300000022202222222222000", "x-goodq": "002232000322320320222000", "x-order": "002223322222200", "x-mainq": "00333022200000222022222000", "x-bunsq": "0033233302222000", "x-howmany": "03322222000", "x-goodbuns": "023322220222220220022000", "x-bigq": "003323233033222200222222000", "x-smallq": "003323223233222200222222000", "x-okbig": "0023330003332220000", "x-oksmall": "002332002332222000", "x-drink": "00332222200", "x-teaq": "23333332000", "x-hotq": "0023322322222000", "x-okhot": "002332000232222200", "x-okcold": "000333002322222000", "x-coat": "002232222220022232232000023222000", "x-metoo": "023323223233222222000", "x-worth": "22232032000", "x-tasty": "023223332000", "x-glad": "233222200", "x-sorry": "0233232222000332222222000", "x-t60": "023222232000", "x-t70": "023222332000", "x-t80": "03322223200", "x-t85": "02332232202322000", "x-t90": "03322233200", "x-t98": "002322323322222000", "x-t120": "0222332332220232000", "x-cheap": "223322000", "x-yours": "22322223200", "x-no": "22223022232000", "x-okthx": "0033320002322222000", "x-morning": "003322322222000002222220000032022000", "x-bye": "032222000", "x-what": "3233200"})[k] || '' }]))
  };
})();
