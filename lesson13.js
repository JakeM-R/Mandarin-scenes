// Lesson 13: Where is it? With the waitress from Lesson 12 on her day off, on the street outside her own restaurant. Same shape as lesson05.js.
// You answer by tapping a place in the picture. A tapped place comes back as Chinese ('去超市'), so everything else works as usual. MAP says where they are.
// The buildings never move, so what changes is where the toilet is ('wc'), how she says it, and how many eggs she asks you to buy ('eggs').
// The mistake nobody mentions: you're alone at the egg shelf, and she's too kind to say you got the number wrong.
// 'tap', 'map', 'see', 'near', 'slow' and the beat 'place' are new: workshop/lessons-13-15-needs.md.
(window.LESSONS = window.LESSONS || {})['13'] = (() => {
  const en = {}, J = (...c) => c.reduce((a, b) => a.flatMap(([z, e]) => b.map(([y, f]) => [z + y, [e, f].filter(Boolean).join(' ')]))).map(([z, e]) => { en[z] = (e[0].toUpperCase() + e.slice(1)).replace(/\.$/, ''); return z; }).join('|');
  const from = (l, f) => Object.fromEntries(l.flatMap(f));
  const S = '去超市', H = '去商店', R = '去饭店', P = '去饭店后边', ALL = [S, H, R, P];
  // where the toilet is, and how she says it. 'to' is the place to tap
  const WC = { super: { to: S, c: 'x-13-insuper' }, behind: { to: S, c: 'x-13-behindsuper' }, shop: { to: H, c: 'x-13-frontshop' }, rest: { to: R, c: 'x-13-rest' }, park: { to: P, c: 'x-13-park' } }, WK = Object.keys(WC);
  const THERE = { [S]: 'Past the vegetables, at the back. There it is.', [H]: 'Past the kettles, at the back. There it is.', [R]: 'Past the tables she isn’t waiting on today. There it is.', [P]: 'Through the gate behind the restaurant. There it is.' };
  const NOPE = { [S]: 'Trolleys, vegetables and a long queue. No toilet.', [H]: 'Towels, kettles and baskets. No toilet.', [R]: 'Red lanterns, and someone offering you a table. No toilet.', [P]: 'A gate, some trees and a bench. No toilet.' };
  // the second place: the supermarket, unless you've just been there
  const NEXT = k => WC[k].to == S ? { to: H, z: '商店', e: 'shop', task: 'Now you want a towel, so you need the small shop. Ask her where it is.', c: [['x-13-front'], ['x-13-notback']], ok: 'Towels, all the way up to the ceiling.' } : { to: S, z: '超市', e: 'supermarket', task: 'You’re thirsty, so you need the supermarket. Ask her where it is.', c: [['x-13-behind'], ['x-13-notfront']], ok: 'Water, a whole wall of it.' };
  const WRONG = { [S]: 'Trolleys and vegetables. No towels.', [H]: 'Towels and kettles. Nothing to drink.', [R]: 'Red lanterns and a menu.', [P]: 'A gate, some trees and a bench.' };
  const EGGS = { 3: '三', 4: '四', 8: '八', 9: '九', 10: '十' }, EK = Object.keys(EGGS);
  const PRE = [['', ''], ['请问', 'Excuse me,'], ['你好', 'Hello.'], ['你好请问', 'Hello. Excuse me,'], ['对不起', 'Sorry,'], ['对不起请问', 'Sorry, excuse me,']];
  const STOP = J([['', ''], ['对不起', 'Sorry.']], [['请再说一遍', 'Please say it again.'], ['再说一遍', 'Say it again.'], ['请说慢一点儿', 'A bit slower, please.'], ['说慢一点儿', 'A bit slower.'], ['请慢一点儿', 'A bit slower, please.'], ['慢一点儿', 'A bit slower.'], ['请再说一遍慢一点儿', 'Please say it again, a bit slower.']]), SAY = ['对不起', '请', '再', '说', '一遍', '慢', '一点儿', '去', '超市', '商店', '饭店', '后边'];
  const where = (z, e) => J(PRE, [[`${z}在哪儿`, `where’s the ${e}?`], [`${z}在这儿吗`, `is the ${e} here?`], [`${z}在前边吗`, `is the ${e} in front?`], [`${z}在那儿吗`, `is the ${e} over there?`], [`哪儿有${z}`, `where is there a ${e}?`], [`有${z}吗`, `is there a ${e}?`], [`这儿有${z}吗`, `is there a ${e} here?`]]);
  const n = EK.map(k => J([['', ''], ['我要', 'I’d like'], ['要', 'I’d like'], ['我想买', 'I’d like to buy'], ['买', 'Buying']], [[EGGS[k] + '个鸡蛋', `${k} eggs.`], [EGGS[k] + '个', `${k}.`]]));
  Object.assign(en, { [S]: 'To the supermarket', [H]: 'To the shop', [R]: 'To the restaurant', [P]: 'Behind the restaurant' });
  return {
    words: [['请问', 'qǐngwèn', 'excuse me, may I ask', 1], ['在', 'zài', 'to be at, in', 1], ['这儿', 'zhèr', 'here', 1], ['前边', 'qiánbian', 'in front', 1], ['超市', 'chāoshì', 'supermarket', 1], ['洗手间', 'xǐshǒujiān', 'toilet', 1], ['那儿', 'nàr', 'there'], ['里', 'lǐ', 'inside'], ['后边', 'hòubian', 'behind'], ['商店', 'shāngdiàn', 'shop']],
    id: '13', title: 'Where is it?', uses: ['x-what', 'x-bye'],
    can: 'Ask where something is, follow the answer, and check you’re in the right place.',
    icon: '<svg width="42" height="42" viewBox="0 0 48 48" fill="none" stroke="#ffd0a0" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path fill="#ffd0a0" fill-opacity=".24" d="M24 43C14 31 10 25 10 18a14 14 0 0 1 28 0c0 7-4 13-14 25z"/><circle cx="24" cy="18" r="5"/></svg>',
    bg: 'bg13.jpg', bgAlt: 'A city street at midday: a restaurant and a park gate on the left, a small shop on the right with a supermarket behind it', dusk: 0,
    // left, top, width, height, as a percentage of bg13.jpg. They fit the whole of l13-street, 780 wide, with pavement added below
    map: { [S]: [58, 27, 23, 24], [H]: [81, 31, 19, 27], [R]: [0, 33, 20, 23], [P]: [21, 38, 14, 14] },
    // under, lean, e, m, back and cross are the driver's, to be replaced by hers from the pictures chat
    who: { she: 1, img: 'wd-', alt: 'The waitress on her day off, with the same topknot and coral hair clip', voice: 'x-', under: 16, lean: 1.06, e: [135, 63, 125, 55], m: [150, 116, 95, 58], back: .4, cross: 92 },
    noise: 'street',
    scene: { arrive: [], meet: [], cut: [[], [], [], [], []] },
    fin: ['x-bye', 'x-bye'],
    txt: { met: 'You found everything, and her eggs too.', wrong: 'You found everything, and bought the wrong number of eggs.', fix: 'She said 没关系, which was kind of her. Next time, ask her to say it again.', silent: 'It was your turn to speak.', believes: '', still: '' },
    arrive: [['Midday, and the sun’s out.', 2200], ['Someone’s waving at you from across the street.', 2700], ['You know that topknot. You’ve never seen her awake.', 3000]],
    parts: [
      { t: 'Excuse me, where is it?', beats: [
        { k: 'tap', c: 'x-13-where-s', g: ['you', 'go', 'where'], n: '洗手间 is toilet, and 在 is is at. 请问 is excuse me, when you’re about to ask something. Ask her where the toilet is.', line: ['请问', '洗手间', '在', '哪儿'], q: 1, then: 'x-13-insuper', tg: ['at', 'there', 'at', 'supermarket', 'inside'], tn: '那儿 is there. And inside comes last: 超市里 is “supermarket, inside”.' },
        { k: 'fill', c: 'x-13-where', hide: 1, n: 'Say excuse me, and ask where the supermarket is.', ok: ['请问', '超市', '在', '哪儿'], tiles: ['在', '超市', '是', '请问', '洗手间', '哪儿'], then: 'x-13-there' },
        { k: 'ear', n: 'Is it here, or over there?', o: ['Here', 'There'], r: [['x-13-here', 0], ['x-13-there', 1], ['x-13-there', 1], ['x-13-here', 0]] } ] },
      { t: 'In front or behind?', beats: [
        { k: 'tap', n: '前边 is in front. Ask: is the supermarket in front?', line: ['超市', '在', '前边', '吗'], q: 1, then: 'x-13-notfront', tg: ['not at', 'front', 'at', 'shop', 'behind'], tn: '商店 is shop, and 后边 is behind. Behind the shop is “shop, behind”.' },
        { k: 'place', c: 'x-13-behind', a: S, n: 'What’s behind the shop? Tap it.', see: { [H]: 'That’s the shop. You want what’s behind it.', [R]: 'That’s the restaurant.', [P]: 'That’s the park gate.' } },
        { k: 'place', c: 'x-13-frontshop', a: H, n: '的 ties it together: the shop in front of the supermarket. Tap where she’s sending you.', see: { [S]: 'That’s the supermarket. She said the shop in front of it.', [R]: 'That’s the restaurant.', [P]: 'That’s the park gate.' } },
        { k: 'fill', n: 'Ask her if the toilet is in front of the supermarket.', ok: ['洗手间', '在', '超市', '前边', '吗'], tiles: ['前边', '在', '吗', '洗手间', '哪儿', '超市'], then: 'x-13-inside' } ] },
      { t: 'Is it here?', beats: [
        { k: 'tap', n: '这儿 is here. You’re at a door, and you’re not sure. Ask: is it here?', line: ['是', '这儿', '吗'], q: 1, then: 'x-13-yes' },
        { k: 'place', c: 'x-13-rest', a: R, n: '饭店 can be a hotel or a restaurant. Tap where she’s sending you.', see: { [S]: 'That’s the supermarket.', [H]: 'That’s the shop.', [P]: 'That’s the park gate.' }, tn: '我不去 is “I’m not going”. It’s where she works, and it’s her day off.' },
        { k: 'place', c: 'x-13-park', a: P, n: 'Not inside it, this time. Tap where she’s sending you.', see: { [S]: 'That’s the supermarket.', [H]: 'That’s the shop.', [R]: 'She said not inside it.' } },
        { k: 'ear', n: 'Is it in the supermarket?', o: ['Yes', 'No'], r: [['x-13-behindsuper', 0], ['x-13-frontshop', 1], ['x-13-park', 1], ['x-13-insuper', 0]] } ] },
      { t: 'From memory', again: 1, beats: [
        { k: 'free', n: 'Say excuse me, and ask where the toilet is.', ok: ['请问洗手间在哪儿', '请问哪儿有洗手间'], tiles: ['哪儿', '洗手间', '请问', '在', '有', '是'], then: 'x-13-insuper' },
        { k: 'free', n: 'You’re lost in a hotel corridor. Say excuse me, and ask where room 839 is.', ok: ['请问八三九号房间在哪儿', '请问八三九号在哪儿', '请问八三九房间在哪儿'], tiles: ['房间', '九', '在', '八', '请问', '号', '哪儿', '三'], then: 'x-13-there' },
        { k: 'free', n: 'At a restaurant: four people, you want dumplings, and nothing spicy.', ok: ['四个人要饺子不要辣的', '我们四个人要饺子不要辣的', '四个人我们要饺子不要辣的'], tiles: ['人', '要', '辣', '四', '饺子', '个', '不要', '的', '我们'] },
        { k: 'free', n: 'Say you’d like hot buns in the morning.', ok: ['我早上想吃热包子', '早上我想吃热包子', '我想早上吃热包子', '早上想吃热包子'], tiles: ['热', '早上', '吃', '我', '包子', '想', '冷'] },
        { k: 'free', n: 'There’s a jacket in a shop window. Ask how much it is.', ok: ['这件衣服多少钱', '这件多少钱', '请问这件衣服多少钱', '请问这件多少钱'], tiles: ['钱', '件', '多少', '这', '衣服', '个', '请问'] },
        { k: 'free', n: 'She’s asking how many days you’ve been here. Say three days, and that you like it here.', ok: ['三天我很喜欢这儿', '三天我喜欢这儿', '三天很喜欢这儿', '三天了我很喜欢这儿', '三天了我喜欢这儿'], tiles: ['喜欢', '天', '我', '这儿', '三', '很', '哪儿', '了'], then: 'x-13-metoo' } ] },
      { t: 'On her day off', meet: 1, go: 'Cross the street', intro: 'She knows this street better than anyone. You need a toilet, then something from a shop. When she tells you where, tap the place, and off you go.' }
    ],
    py: { '请问': 'qǐngwèn', '在': 'zài', '不在': 'bú zài', '不去': 'bú qù', '这儿': 'zhèr', '那儿': 'nàr', '前': 'qián', '后': 'hòu', '边': 'biān', '前边': 'qiánbian', '后边': 'hòubian', '里': 'lǐ', '超市': 'chāoshì', '洗手间': 'xǐshǒujiān', '商店': 'shāngdiàn' },
    tone: { '请问': [3, 4], '在': [4], '不在': [2, 4], '不去': [2, 4], '这儿': [4], '那儿': [4], '前边': [2, 0], '后边': [4, 0], '里': [3], '超市': [1, 4], '洗手间': [2, 3, 1], '商店': [1, 4] },
    gl: { '请问': 'excuse me', '在': 'is at', '不在': 'isn’t at', '这儿': 'here', '那儿': 'there', '前边': 'in front', '后边': 'behind', '里': 'inside', '超市': 'supermarket', '洗手间': 'toilet', '商店': 'shop', '哪儿': 'where' },
    why: { '洗手间哪儿在': '在 comes before 哪儿.', '请问洗手间哪儿在': '在 comes before 哪儿.', '在哪儿洗手间': 'Say what you’re looking for first: 洗手间在哪儿？', '请问在哪儿洗手间': 'Say what you’re looking for first: 洗手间在哪儿？', '洗手间是哪儿': 'Where something is needs 在, not 是.', '请问洗手间是哪儿': 'Where something is needs 在, not 是.', '超市是哪儿': 'Where something is needs 在, not 是.', '请问超市是哪儿': 'Where something is needs 在, not 是.', '商店是哪儿': 'Where something is needs 在, not 是.', '请问商店是哪儿': 'Where something is needs 在, not 是.', '在这儿吗': 'That’s “Is it at this spot?” To check the place itself, use 是.', '四人要饺子不要辣的': 'Something’s missing. It’s 四个人.' },
    turns: [
      { id: 'hi13', part: 0, task: 'She remembers you. Answer her.', ask: [['x-13-you'], ['x-13-coat']], good: ['你好！', '谢谢！你好！', '你好！很高兴！'], tiles: ['你好', '谢谢', '很', '高兴', '是', '我', '也', '不'],
        r: { [J([['', ''], ['你好', 'Hello.'], ['谢谢', 'Thank you.'], ['谢谢你好', 'Thank you. Hello.'], ['你好谢谢', 'Hello. Thank you.']], [['我很高兴', 'I’m very glad.'], ['很高兴', 'Very glad.'], ['是我', 'It’s me.']])]: { ok: 1, say: ['x-13-off'] }, '你好|谢谢|你好谢谢|谢谢你好|是|是谢谢': { ok: 1, say: ['x-13-off'] }, '不是|不是我|你好不是我': { say: ['x-13-isyou'], mood: 'happy' } } },

      // where it is changes every time
      { id: 'wc', part: 0, keep: 'wc', task: 'You need a toilet. Say excuse me, and ask her where it is.', tiles: ['请问', '你好', '洗手间', '在', '哪儿', '有', '吗', '是', '这儿', '超市'], v: from(WK, k => [[k, { ask: [[]], good: ['请问，洗手间在哪儿？', '洗手间在哪儿？'] }]]),
        r: { [where('洗手间', 'toilet')]: { ok: 1 }, '请问|你好|你好请问': { mood: 'happy' }, [where('超市', 'supermarket')]: { say: ['x-what'], mood: 'puzzled', why: 'You asked for the supermarket. You need a toilet.' } } },

      { id: 'wcgo', part: 1, pick: 'wc', tap: 1, task: 'Where’s she sending you? Tap it.', tiles: SAY,
        v: from(WK, k => [[k, { ask: [[WC[k].c]], good: [WC[k].to + '。'] }], [k + 's', { later: 1, slow: 1, ask: [[WC[k].c]], good: [WC[k].to + '。'] }]]),
        r: { ...from(ALL, p => [[p, { v: from(WK, k => ['', 's'].map(s => [k + s, WC[k].to == p ? { ok: 1, see: THERE[p] } : { see: NOPE[p], why: 'It isn’t there.', mood: 'happy' }])) }]]), [STOP]: { v: from(WK, k => ['', 's'].map(s => [k + s, { ok: 1, then: k + 's' }])) }, '对不起|去': { mood: 'happy' } } },

      { id: 'shop13', part: 1, pick: 'wc', task: 'Ask her where it is.', tiles: ['请问', '超市', '商店', '在', '哪儿', '前边', '吗', '是', '这儿', '有'],
        v: from(WK, k => { const x = NEXT(k); return [[k, { task: x.task, ask: [[]], good: [`请问，${x.z}在哪儿？`, `${x.z}在哪儿？`, `${x.z}在前边吗？`] }]]; }),
        r: from([['超市', 'supermarket'], ['商店', 'shop']], ([z, e]) => [[where(z, e), { v: from(WK, k => [[k, NEXT(k).z == z ? { ok: 1 } : { say: ['x-what'], mood: 'puzzled', why: `You need the ${NEXT(k).e}.` }]]) }]]) },

      { id: 'shopgo', part: 1, pick: 'wc', tap: 1, task: 'Where is it? Tap it.', tiles: SAY,
        v: from(WK, k => { const x = NEXT(k); return [[k, { ask: x.c, good: [x.to + '。'] }], [k + 's', { later: 1, slow: 1, ask: x.c, good: [x.to + '。'] }]]; }),
        r: { ...from(ALL, p => [[p, { v: from(WK, k => ['', 's'].map(s => [k + s, NEXT(k).to == p ? { ok: 1 } : { see: WRONG[p], why: `That isn’t the ${NEXT(k).e}.`, mood: 'happy' }])) }]]), [STOP]: { v: from(WK, k => ['', 's'].map(s => [k + s, { ok: 1, then: k + 's' }])) }, '对不起|去': { mood: 'happy' } } },

      { id: 'here', part: 2, pick: 'wc', task: 'You’re at the door, and there’s no English on it. Call back to her: is it here?', tiles: ['是', '这儿', '吗', '在', '哪儿', '超市', '商店', '这'],
        v: from(WK, k => { const x = NEXT(k); return [[k, { near: x.to, ask: [[]], good: ['是这儿吗？', `${x.z}在这儿吗？`, `这是${x.z}吗？`] }]]; }),
        r: { '是这儿吗': { ok: 1, say: ['x-13-yes'] }, ...from([['超市', 'supermarket'], ['商店', 'shop']], ([z, e]) => [[J([[`${z}在这儿吗`, `Is the ${e} here?`], [`这是${z}吗`, `Is this the ${e}?`], [`这儿是${z}吗`, `Is this the ${e}, here?`], [`是${z}吗`, `Is it the ${e}?`], [`${z}是这儿吗`, `The ${e}: is it here?`]]), { v: from(WK, k => [[k, NEXT(k).z == z ? { ok: 1, say: ['x-13-yes'] } : { say: ['x-13-no'], mood: 'happy' }]]) }]]) } },

      // she says the number once. 四 and 十 are the ones people mix up
      { id: 'favour', part: 1, keep: 'eggs', task: 'She wants something too. Say yes. If you missed it, ask her to say it again.', tiles: ['好', '可以', '我', '去', '不', '请', '再', '说', '一遍', '慢', '一点儿', '对不起'],
        v: from(EK, k => [['e' + k, { ask: [['x-13-e' + k]], good: ['可以！', '好！', '请再说一遍。'] }], ['e' + k + 's', { later: 1, slow: 1, ask: [['x-13-e' + k]], good: ['可以！', '好！'] }]]),
        r: { [J([['好', 'OK.'], ['可以', 'I can.'], ['好可以', 'OK, I can.'], ['可以可以', 'Of course.'], ['我去', 'I’ll go.'], ['好我去', 'OK, I’ll go.'], ['可以我去', 'Of course, I’ll go.'], ['我可以去', 'I can go.']])]: { ok: 1, say: ['x-13-great'] }, [STOP]: { v: from(EK, k => ['', 's'].map(s => ['e' + k + s, { ok: 1, then: 'e' + k + 's' }])) }, '不可以|我不去|不去|对不起我不去|对不起不可以|对不起': { say: ['x-13-please'], mood: 'happy' } } },

      { id: 'shelf', part: 1, pick: 'eggs', task: 'You’re by the eggs, and she’s outside. How many did she want? Say it.', tiles: ['三', '四', '八', '九', '十', '个', '鸡蛋', '我', '要', '想', '买'],
        v: from(EK, k => [['e' + k, { near: S, ask: [[]], good: [`${EGGS[k]}个鸡蛋。`, `${EGGS[k]}个。`] }]]),
        r: from(EK, (k, i) => [[n[i], { v: from(EK, q => [['e' + q, q == k ? { ok: 1, say: ['x-13-thx'] } : { quiet: 1, wang: 1, mood: 'happy', say: ['x-13-fine'] }]]) }]]) },

      { id: 'bye13', part: 2, task: 'Thank her, and say goodbye.', ask: [[]], good: ['谢谢！再见！', '谢谢你！再见！', '再见！'], tiles: ['谢谢', '再见', '你', '请问', '对不起', '早上', '好'],
        r: { '谢谢再见|谢谢你再见|再见|谢谢|谢谢你|再见谢谢|再见谢谢你': { ok: 1 }, '早上好': { say: ['x-13-notmorning'], mood: 'happy' }, '你好|请问|对不起': { say: ['x-what'], mood: 'puzzled' } } }
    ],
    says: { 'x-13-where': 'Where are you going?', 'x-13-insuper': 'Over there, in the supermarket.', 'x-13-there': 'Over there.', 'x-13-here': 'Right here.', 'x-13-notfront': 'Not in front. Behind the shop.', 'x-13-behind': 'Behind the shop.', 'x-13-frontshop': 'In the shop in front of the supermarket.', 'x-13-behindsuper': 'In the supermarket behind the shop.', 'x-13-inside': 'Not in front. In the supermarket.', 'x-13-yes': 'Yes!', 'x-13-no': 'No!', 'x-13-rest': 'In that restaurant. I’m not going!', 'x-13-park': 'Not in the restaurant. Behind the restaurant.', 'x-13-front': 'In front of the supermarket.', 'x-13-notback': 'Not behind. In front of the supermarket.', 'x-13-metoo': 'I like it here too!', 'x-13-you': 'It’s you! Hello!', 'x-13-coat': 'It’s you! Your jacket’s lovely!', 'x-13-isyou': 'It is you!', 'x-13-off': 'I’m not at the restaurant, and I’m very happy!', ...from(EK, k => [['x-13-e' + k, `Are you going to the supermarket? Can you buy ${k} eggs?`]]), 'x-13-great': 'Thank you, thank you!', 'x-13-please': 'Please go! I want eggs!', 'x-13-thx': 'Thank you! The restaurant’s eggs are too expensive!', 'x-13-fine': 'It’s fine, it’s fine! Thank you!', 'x-13-notmorning': 'It isn’t morning! Goodbye!' },
    en: Object.assign(en, { '请问超市在哪儿': 'Excuse me, where’s the supermarket?', '超市在前边吗': 'Is the supermarket in front?', '洗手间在超市前边吗': 'Is the toilet in front of the supermarket?', '是这儿吗': 'Is it here?', '请问八三九号房间在哪儿': 'Excuse me, where’s room 839?', '请问八三九号在哪儿': 'Excuse me, where’s number 839?', '请问八三九房间在哪儿': 'Excuse me, where’s room 839?', '四个人要饺子不要辣的': 'Four people. We’d like dumplings, nothing spicy', '我们四个人要饺子不要辣的': 'There are four of us. Dumplings, nothing spicy', '四个人我们要饺子不要辣的': 'Four people. We’d like dumplings, nothing spicy', '我早上想吃热包子': 'I’d like hot buns in the morning', '早上我想吃热包子': 'In the morning I’d like hot buns', '我想早上吃热包子': 'I’d like to have hot buns in the morning', '早上想吃热包子': 'I’d like hot buns in the morning', '这件衣服多少钱': 'How much is this jacket?', '这件多少钱': 'How much is this one?', '请问这件衣服多少钱': 'Excuse me, how much is this jacket?', '请问这件多少钱': 'Excuse me, how much is this one?', '三天我很喜欢这儿': 'Three days. I really like it here', '三天我喜欢这儿': 'Three days. I like it here', '三天很喜欢这儿': 'Three days. Really like it here', '三天了我很喜欢这儿': 'Three days now. I really like it here', '三天了我喜欢这儿': 'Three days now. I like it here',
      '你好': 'Hello', '谢谢': 'Thank you', '你好谢谢': 'Hello. Thank you', '谢谢你好': 'Thank you. Hello', '是': 'Yes', '是谢谢': 'Yes, thank you', '不是': 'No', '不是我': 'It’s not me', '你好不是我': 'Hello. It’s not me', '请问': 'Excuse me', '你好请问': 'Hello. Excuse me', '对不起': 'Sorry', '去': 'Go', '不可以': 'I can’t', '我不去': 'I’m not going', '不去': 'Not going', '对不起我不去': 'Sorry, I’m not going', '对不起不可以': 'Sorry, I can’t', '谢谢再见': 'Thank you. Goodbye', '谢谢你再见': 'Thank you. Goodbye', '再见': 'Goodbye', '谢谢你': 'Thank you', '再见谢谢': 'Goodbye. Thank you', '再见谢谢你': 'Goodbye. Thank you', '早上好': 'Good morning' }),
    clips: Object.fromEntries(Object.entries({ 'x-13-where': '你去哪儿？', 'x-13-where-s': '你去哪儿？', 'x-13-insuper': '在那儿，在超市里。', 'x-13-there': '在那儿。', 'x-13-here': '在这儿。', 'x-13-notfront': '不在前边，在商店后边。', 'x-13-behind': '在商店后边。', 'x-13-frontshop': '在超市前边的商店里。', 'x-13-behindsuper': '在商店后边的超市里。', 'x-13-inside': '不在前边，在超市里。', 'x-13-yes': '是，是！', 'x-13-no': '不是，不是！', 'x-13-rest': '在那个饭店里。我不去！', 'x-13-park': '不在饭店里，在饭店后边。', 'x-13-front': '在超市前边。', 'x-13-notback': '不在后边，在超市前边。', 'x-13-metoo': '我也很喜欢这儿！', 'x-13-you': '是你！你好！', 'x-13-coat': '是你！你的衣服很好看！', 'x-13-isyou': '是你，是你！', 'x-13-off': '我不在饭店，我很高兴！', ...from(EK, k => [['x-13-e' + k, `你去超市吗？可以买${EGGS[k]}个鸡蛋吗？`]]), 'x-13-great': '谢谢，谢谢！', 'x-13-please': '请你去吧！我想吃鸡蛋！', 'x-13-thx': '谢谢！饭店的鸡蛋太贵了！', 'x-13-fine': '没关系，没关系！谢谢！', 'x-13-notmorning': '不是早上！再见！' }).map(([k, t]) => [k, { t, m: '' }]))
  };
})();
