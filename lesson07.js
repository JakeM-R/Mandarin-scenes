// Lesson 07: How many, how much? Same shape as lesson05.js, with the stallholder: about 48, quick and loud. She's back in Lesson 11.
// 这个 is the peaches (in front of you, on the left), 那个 is the pears (on the right).
// PAIRS are the two prices she can give, peaches then pears. You buy two or three of the cheaper ones, so the total is one of TOTALS.
// 'keep', 'set' and 'pick' carry the prices from one turn to the next. New for this lesson, see workshop/lessons-7-9-needs.md: 'pay', 'set', 'quiet'.
// Clips have no mouth movements ("m") until they're recorded. Clips ending -s are slow.
(window.LESSONS = window.LESSONS || {})['07'] = (() => {
  const D = ['', '一', '二', '三', '四', '五', '六', '七', '八', '九'], zh = n => (n > 19 ? D[Math.floor(n / 10)] : '') + (n > 9 ? '十' : '') + D[n % 10];
  const PAIRS = [[7, 9], [8, 6], [9, 7], [6, 8]], UNITS = [6, 7, 8, 9], TOTALS = [12, 14, 16, 18, 21, 24, 27];
  const from = (list, f) => Object.fromEntries(list.flatMap(f)), pairs = f => from(PAIRS, ([a, b]) => [[`p${a}${b}`, f(a, b)]]);
  const THIS = '这个|我要这个|要这个|是这个|是我要这个|不是那个我要这个|不是那个是这个', THAT = THIS.replace(/[这那]/g, c => c == '这' ? '那' : '这');
  const pickOne = (price, cheap) => ({ v: pairs((a, b) => cheap(a, b) ? { ok: 1, say: ['s-good'], set: { unit: `u${price(a, b)}` } } : { quiet: 1, wang: 1, say: ['s-good'], set: { unit: `u${price(a, b)}` } }) });
  const many = n => ({ v: from(UNITS, u => [[`u${u}`, { ok: 1, say: [`s-ok${n}`], set: { total: `t${u * n}` } }]]) });
  const STOP = '对不起请再说一遍|请再说一遍|再说一遍|对不起再说一遍|请说慢一点儿|对不起请说慢一点儿|说慢一点儿|慢一点儿|请慢一点儿|请慢一点儿说|对不起请慢一点儿|对不起请慢一点儿说|请再说慢一点儿';
  // whatever you put down is read as that many kuai, so the amounts are answers like any other
  const paid = Array.from({ length: 60 }, (x, i) => i + 1), amount = Object.fromEntries(paid.map(n => [`${zh(n)}块`, { v: from(TOTALS, t => ['', 's'].map(s => [`t${t}${s}`, n == t ? { ok: 1, say: ['s-thx'] } : { say: ['s-no', `s-t${t}-s`], asked: 1, mood: 'puzzled' }])) }]));
  return {
    words: [['多少', 'duōshao', 'how much, how many', 1], ['钱', 'qián', 'money', 1], ['六', 'liù', 'six', 1], ['七', 'qī', 'seven', 1], ['八', 'bā', 'eight', 1], ['九', 'jiǔ', 'nine', 1], ['十', 'shí', 'ten', 1], ['要', 'yào', 'to want', 1], ['个', 'gè', 'for counting things', 1], ['一个', 'yí gè', 'one of something', 1], ['两', 'liǎng', 'two of something', 1], ['块', 'kuài', 'kuai, everyday word for yuan']],
    id: '07', title: 'How many, how much?',
    can: 'Ask what something costs, catch the price, say how many you want, and pay the right money.',
    icon: '<svg width="42" height="42" viewBox="0 0 48 48" fill="none" stroke="#ffd0a0" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path fill="#ffd0a0" fill-opacity=".24" d="M24 16c-5-5-17-3-17 9 0 10 9 17 17 17s17-7 17-17c0-12-12-14-17-9z"/><path d="M24 16c0-5 3-9 9-10-1 6-4 9-9 10zM24 16c-3 5-3 10 0 15"/></svg>',
    bg: 'bg7.jpg', bgAlt: 'A fruit stall in a morning market', dusk: 0,
    view: { s: 1.1, w: 1.11, ar: 0.5574, fill: '#323d30' }, // Jake's sizes: him or her, and the picture's width in screens. fill: the front of the counter, below the picture
    who: { she: 1, img: 'st-', alt: 'The stallholder, in a straw hat and a green apron', voice: 's-', under: 16, lean: 1.06, head: 42, e: [143, 118, 100, 56], m: [166, 178, 64, 40], desk: 'front7.png', back: 0.605, cross: 345 },
    noise: 'market',
    scene: { arrive: [], meet: [], cut: [[], [], [], [], [], []] },
    fin: ['s-bye', 's-bye'],
    txt: { met: 'You bought the cheaper ones, and got one free.', wrong: 'You got one free, but you bought the dearer ones.', fix: 'You can ask 这个多少钱？ as often as you like.', silent: 'It was your turn to speak.', believes: '', still: '' },
    arrive: [['Your first morning in China. There’s a market outside the hotel.', 3300], ['Everyone else pays by phone. You’ve got cash.', 2900], ['The fruit seller has already seen you.', 2400]],
    parts: [
      { t: 'How much is it?', beats: [
        { k: 'tap', n: '多少 is how much, and 钱 is money. Point at the peaches and ask: how much is this one?', line: ['这个', '多少', '钱'], q: 1, then: 's-u7-s', tg: ['seven', 'kuai', 'one'], tn: '块 is what people call a yuan. 七块一个 is seven kuai for one.' },
        { k: 'tap', c: 's-u7', g: ['seven', 'kuai', 'one'], n: 'Say the price back, so you’re sure of it: seven kuai.', line: ['七', '块'], then: 's-yes' },
        { k: 'fill', n: 'Now the pears, over there. Ask how much that one is.', ok: ['那个', '多少', '钱'], tiles: ['钱', '这个', '什么', '那个', '多少'], then: 's-u9', tg: ['nine', 'kuai', 'one'] },
        { k: 'fill', c: 's-u9', hide: 1, n: 'Say that price back to her.', ok: ['九', '块'], tiles: ['七', '块', '钱', '九'], then: 's-yes' } ] },
      { t: 'Prices keep changing', beats: [
        { k: 'tap', c: 's-u6-s', g: ['six', 'kuai', 'one'], n: 'The peaches just got cheaper. Check it: six kuai.', line: ['六', '块'], then: 's-yes' },
        { k: 'tap', c: 's-u8-s', g: ['eight', 'kuai', 'one'], n: 'And now they’re dearer. Eight kuai.', line: ['八', '块'], then: 's-yes' },
        { k: 'ear', n: 'Six and nine rhyme: liù, jiǔ. Which is it?', o: ['Six', 'Nine'], r: [['s-u6', 0], ['s-u9', 1], ['s-u9', 1], ['s-u6', 0]] },
        { k: 'pay', c: 's-u8', sum: 8, n: 'Buy one. She’s told you the price, so put the money down.', then: 's-thx' } ] },
      { t: 'Two, please', beats: [
        { k: 'tap', c: 's-howmany-s', g: ['want', 'how many', 'of them'], n: '要 is want. 个 goes after a number when you count things. Say you want three.', line: ['我', '要', '三', '个'], then: 's-ok3' },
        { k: 'swap', n: 'Three is a lot of peaches. Tap 三 to make it two.', line: ['我', '要', '三', '个'], to: { 2: '两' }, say: 'I want two. Tell her.', then: 's-ok2', tn: 'Two of something is 两, never 二. 二 is for counting, and inside bigger numbers.' },
        { k: 'fill', c: 's-howmany', hide: 1, n: 'Tell her you want two.', ok: ['我', '要', '两', '个'], tiles: ['二', '个', '要', '两', '是', '我'], then: 's-ok2' },
        { k: 'ear', n: 'How many is she giving you?', o: ['Two', 'Three'], r: [['s-ok3', 1], ['s-ok2', 0], ['s-ok2', 0], ['s-ok3', 1]] } ] },
      { t: 'Bigger numbers', beats: [
        { k: 'tap', c: 's-t12-s', g: ['ten', 'two', 'kuai'], n: '十 is ten. Ten and two is twelve. Check it with her.', line: ['十', '二', '块'], then: 's-yes', tn: 'Here it’s 二, because it’s inside a bigger number.' },
        { k: 'tap', c: 's-t24-s', g: ['two', 'ten', 'four', 'kuai'], n: 'Turn it round and 二十 is two tens. Two tens and four is 24.', line: ['二', '十', '四', '块'], then: 's-yes' },
        { k: 'ear', n: 'Twelve, or twenty? Listen to which comes first.', o: ['12', '20'], r: [['s-t20', 1], ['s-t12', 0], ['s-t20', 1], ['s-t12', 0]] },
        { k: 'pay', c: 's-t18', sum: 18, n: 'That’s for two pears. Put the right money down.', then: 's-thx' } ] },
      { t: 'From memory', again: 1, beats: [
        { k: 'free', n: 'Point at something close to you, and ask how much it is.', ok: ['这个多少钱', '多少钱', '这个多少钱一个', '多少钱一个', '这个一个多少钱', '一个多少钱', '这个是多少钱'], tiles: ['多少', '一个', '这个', '什么', '钱', '是'], then: 's-u7' },
        { k: 'free', n: 'You know what this one costs. Now ask: and that one?', ok: ['那个呢', '那个多少钱', '那个是多少钱'], tiles: ['那个', '这个', '呢', '多少', '钱', '是'], then: 's-u9' },
        { k: 'free', n: 'Say you want two of them.', ok: ['我要两个', '要两个', '两个'], tiles: ['两', '要', '二', '个', '我', '是'], then: 's-ok2' },
        { k: 'free', n: 'You think the price was 18 kuai. Check: 18, right?', ok: ['十八块是吗', '十八块吗', '是十八块吗'], tiles: ['八', '块', '是', '十', '吗', '六'], then: 's-yes' },
        { k: 'free', n: 'Say you want that one.', ok: ['我要那个', '要那个', '那个'], tiles: ['要', '这个', '我', '那个', '去', '是'], then: 's-good' },
        { k: 'free', n: 'You missed the price. Ask to hear it again.', ok: ['请再说一遍', '再说一遍'], tiles: ['说', '一遍', '请', '慢', '再', '多少'], then: 's-t14-s' } ] },
      { t: 'At the stall', meet: 1, go: 'Go up to her', intro: 'Now for real. Find out both prices, and buy the cheaper fruit. She’ll say what you owe once, and you pay in cash.' }
    ],
    tone: { '多少': [1, 0], '钱': [2], '六': [4], '七': [1], '八': [1], '九': [3], '十': [2], '要': [4], '个': [4], '一个': [2, 4], '两': [3], '块': [4], '不要': [2, 4] },
    gl: { '二': 'two when you’re counting, not two of something', '多少': 'how much', '钱': 'money', '六': 'six', '七': 'seven', '八': 'eight', '九': 'nine', '十': 'ten', '要': 'want', '个': 'the counting word', '一个': 'one of them', '两': 'two of something', '块': 'kuai', '不要': 'not want' },
    why: { '多少钱这个': '这个 goes first here.', '多少钱那个': '那个 goes first here.', '我要二个': 'That’s “two”, but the wrong one. Two of something is 两个.', '二个': 'That’s “two”, but the wrong one. Two of something is 两个.', '要二个': 'That’s “two”, but the wrong one. Two of something is 两个.', '我要两': '个 goes after the number.', '我要三': '个 goes after the number.', '两': '个 goes after the number.', '三': '个 goes after the number.', '多少这个': '钱 is missing: how much money?', '这个多少': '钱 is missing: how much money?', '那个多少': '钱 is missing: how much money?' },
    turns: [
      { id: 'price', part: 0, keep: 'fruit', task: 'The peaches are right in front of you. Ask how much they are.', tiles: ['你好', '这个', '那个', '多少', '钱', '一个', '呢', '是', '要', '我'],
        v: pairs(() => ({ ask: [['s-hi'], ['s-want0']], good: ['你好！这个多少钱？', '这个多少钱？'] })),
        r: { [['', '你好'].flatMap(h => ['这个多少钱', '多少钱', '这个多少钱一个', '多少钱一个', '这个一个多少钱', '一个多少钱', '这个是多少钱'].map(s => h + s)).join('|')]: { v: pairs(a => ({ ok: 1, say: [`s-u${a}`] })) },
          '那个多少钱|那个呢|你好那个多少钱|那个多少钱一个|那个是多少钱': { v: pairs((a, b) => ({ say: [`s-u${b}`], mood: 'happy' })) }, '你好|我要这个|我要那个|你好我要这个|你好我要那个|我要一个|你好我要一个|要这个|要那个|要一个': { mood: 'happy' } } },

      { id: 'other', part: 0, pick: 'fruit', task: 'Now find out about the pears, over there.', tiles: ['这个', '那个', '多少', '钱', '一个', '呢', '是', '要', '我'],
        v: pairs(() => ({ ask: [[]], good: ['那个呢？', '那个多少钱？'] })),
        r: { '那个呢|那个多少钱|那个多少钱一个|那个一个多少钱|那个是多少钱': { v: pairs((a, b) => ({ ok: 1, say: [`s-u${b}`] })) }, '这个多少钱|这个呢|这个多少钱一个|这个一个多少钱|这个是多少钱': { v: pairs(a => ({ say: [`s-u${a}`] })) }, '多少钱|多少钱一个|一个多少钱': { say: ['s-what'], mood: 'puzzled' }, '我要这个|我要那个|要这个|要那个|我要一个': { mood: 'happy' } } },

      // the dearer ones aren't marked wrong: she sells them to you, and you find out at the end
      { id: 'which', part: 0, pick: 'fruit', task: 'Buy the cheaper ones. The peaches are 这个, the pears are 那个.', tiles: ['我', '要', '这个', '那个', '不是', '是', '多少', '钱'],
        v: pairs((a, b) => ({ ask: [['s-want']], good: [a < b ? '我要这个。' : '我要那个。'] })),
        r: { [THIS]: pickOne(a => a, (a, b) => a < b), [THAT]: pickOne((a, b) => b, (a, b) => b < a),
          '这个多少钱|这个是多少钱': { v: pairs((a, b) => ({ ok: 1, say: [`s-u${a}`], then: `p${a}${b}` })) }, '那个多少钱|那个是多少钱': { v: pairs((a, b) => ({ ok: 1, say: [`s-u${b}`], then: `p${a}${b}` })) }, '多少钱': { say: ['s-what'], mood: 'puzzled' }, '不是这个|不是那个': { say: ['s-what'], mood: 'puzzled' } } },

      { id: 'many', part: 2, pick: 'unit', task: 'You want two or three. Tell her.', tiles: ['我', '要', '一个', '二', '两', '三', '个', '是'],
        v: from(UNITS, u => [[`u${u}`, { ask: [['s-howmany']], good: ['我要两个。', '我要三个。'] }]]),
        r: { '两个|我要两个|要两个|是两个': many(2), '三个|我要三个|要三个|是三个': many(3), '二个|我要二个|要二个|是二个': { say: ['s-liang', 's-howmany'], asked: 1, mood: 'happy' }, '一个|我要一个|要一个|是一个': { say: ['s-one', 's-howmany'], asked: 1, mood: 'puzzled' } } },

      // you answer with money. 'Say something' opens the tiles, for asking her to repeat it
      { id: 'total', part: 3, pick: 'total', once: 1, pay: 1, task: 'Pay her. If you missed it, ask her to say it again.', tiles: ['对不起', '请', '再', '说', '一遍', '慢', '一点儿'],
        v: from(TOTALS, t => [[`t${t}`, { ask: [[`s-t${t}`]], good: [`${zh(t)}块。`, '请再说一遍。', '请说慢一点儿。'] }], [`t${t}s`, { later: 1, ask: [[`s-t${t}-s`]], good: [`${zh(t)}块。`] }]]),
        r: { ...amount, [STOP]: { v: from(TOTALS, t => ['', 's'].map(s => [`t${t}${s}`, { ok: 1, then: `t${t}s` }])) }, '对不起': { mood: 'happy' } } },

      { id: 'gift', part: 0, task: 'She’s holding one more out to you. Answer her.', ask: [['s-gift']], good: ['谢谢！', '谢谢您！再见！'], tiles: ['谢谢', '您', '再见', '多少', '钱', '这个', '不要', '吗', '我'],
        r: { '谢谢|谢谢您|谢谢再见|谢谢您再见|再见谢谢|再见谢谢您': { ok: 1 }, '不要钱吗|这个不要钱吗|谢谢不要钱吗': { ok: 1, say: ['s-nomoney'] }, '多少钱|这个多少钱|谢谢多少钱|谢谢这个多少钱': { say: ['s-nomoney'], mood: 'happy' }, '不要|我不要|不要谢谢|谢谢不要|谢谢我不要|我不要谢谢|我不要这个|不要这个': { say: ['s-nomoney'], mood: 'puzzled' }, '再见': { say: ['s-gift'], asked: 1, mood: 'puzzled' } } }
    ],
    says: { 's-hi': 'Hello! Hello!', 's-want0': 'Hello! What would you like?', 's-want': 'What would you like?', 's-yes': 'Yes, yes!', 's-good': 'OK, good!', 's-howmany': 'How many do you want?', 's-ok2': 'OK, two!', 's-ok3': 'OK, three!', 's-liang': 'Not 二个, 两个!', 's-one': 'One? Two, two!', 's-thx': 'Good, thank you!', 's-no': 'No, no!', 's-what': 'What?', 's-gift': 'You speak Chinese! This one’s free!', 's-nomoney': 'It’s free! It’s free!', 's-bye': 'Goodbye!', ...Object.fromEntries(UNITS.map(n => [`s-u${n}`, `${n} kuai each.`])), ...Object.fromEntries([...TOTALS, 20].map(n => [`s-t${n}`, `${n} kuai.`])) },
    en: { ...Object.fromEntries(paid.map(n => [zh(n) + '块', `${n} kuai`])),
      ...Object.fromEntries([['', ''], ['你好', 'Hello! ']].flatMap(([h, e]) => [['这个', 'this one'], ['那个', 'that one']].flatMap(([z, t]) => [['多少钱', `How much is ${t}?`], ['是多少钱', `How much is ${t}?`], ['多少钱一个', `How much is ${t}, each?`], ['一个多少钱', `How much is one of ${t == 'this one' ? 'these' : 'those'}?`], ['呢', `And ${t}?`]].map(([a, b]) => [h + z + a, e + b])).concat([[h + '多少钱', e + 'How much is it?'], [h + '多少钱一个', e + 'How much each?'], [h + '一个多少钱', e + 'How much for one?']]))),
      ...Object.fromEntries([['这个', 'this one', 'that one', '那个'], ['那个', 'that one', 'this one', '这个']].flatMap(([z, t, o, y]) => [[z, t[0].toUpperCase() + t.slice(1)], ['我要' + z, `I want ${t}`], ['要' + z, `I want ${t}`], ['你好我要' + z, `Hello! I want ${t}`], ['是' + z, `It’s ${t}`], ['是我要' + z, `Yes, I want ${t}`], [`不是${y}我要${z}`, `Not ${o}. I want ${t}`], [`不是${y}是${z}`, `Not ${o}, ${t}`], ['不是' + z, `Not ${t}`]])),
      ...Object.fromEntries([['两个', 'two'], ['三个', 'three'], ['一个', 'one'], ['二个', 'two, but with the wrong word for two']].flatMap(([z, e]) => [[z, e[0].toUpperCase() + e.slice(1)], ['我要' + z, `I want ${e}`], ['要' + z, `I want ${e}`], ['是' + z, `It’s ${e}`]])), '你好我要一个': 'Hello! I want one',
      '十八块是吗': '18 kuai, right?', '十八块吗': '18 kuai?', '是十八块吗': 'Is it 18 kuai?', '请再说一遍': 'Please say it again',
      '不要钱吗': 'Is it free?', '这个不要钱吗': 'Is this one free?', '谢谢不要钱吗': 'Thank you. Is it free?', '谢谢多少钱': 'Thank you. How much is it?', '谢谢这个多少钱': 'Thank you. How much is this one?', '不要': 'I don’t want it', '我不要': 'I don’t want it', '不要谢谢': 'No, thank you', '谢谢不要': 'Thank you, but no', '谢谢我不要': 'Thank you, but I don’t want it', '我不要谢谢': 'I don’t want it, thank you', '我不要这个': 'I don’t want this one', '不要这个': 'Not this one' },
    py: { '多少': 'duōshao', '钱': 'qián', '六': 'liù', '七': 'qī', '八': 'bā', '九': 'jiǔ', '十': 'shí', '要': 'yào', '个': 'gè', '一个': 'yí gè', '两': 'liǎng', '块': 'kuài', '不要': 'bú yào' },
    clips: Object.fromEntries(Object.entries({
      's-hi': '您好！您好！', 's-want0': '您好！您要什么？', 's-want': '您要什么？', 's-yes': '是，是！', 's-good': '好，好！', 's-howmany': '要几个？', 's-howmany-s': '要几个？', 's-ok2': '好，两个！', 's-ok3': '好，三个！', 's-liang': '不是二个，是两个！', 's-one': '一个？两个，两个！', 's-thx': '好，谢谢！', 's-no': '不是，不是！', 's-what': '什么？', 's-gift': '你会说中文！这个不要钱！', 's-nomoney': '不要钱，不要钱！', 's-bye': '再见！',
      ...from(UNITS, n => [[`s-u${n}`, `${zh(n)}块一个。`]]), ...from([6, 7, 8], n => [[`s-u${n}-s`, `${zh(n)}块一个。`]]),
      ...from(TOTALS, n => [[`s-t${n}`, `${zh(n)}块。`], [`s-t${n}-s`, `${zh(n)}块。`]]), 's-t20': '二十块。'
    }).map(([k, t]) => [k, { t, m: ({"s-hi": "02333223220002223222220000", "s-want0": "023332232000002332322222222000", "s-want": "023333322222322000", "s-yes": "00233322023322000", "s-good": "00233320002233220000000", "s-howmany": "23322220222000", "s-howmany-s": "02332223223322000", "s-ok2": "00233320233323332000", "s-ok3": "232222333332200", "s-liang": "0233233033323320002333322232200", "s-one": "0033233200000332223320023222222000", "s-thx": "0023322002233223222000", "s-no": "023322330002322332200", "s-what": "333332000", "s-gift": "023322222332233222200000002323202232222222000", "s-nomoney": "003333222323200023332222222000", "s-bye": "03322332000", "s-u6": "02333223322222332200", "s-u7": "00233223322223332200", "s-u8": "02332233322223322000", "s-u9": "00233223322223332200", "s-u6-s": "003333203322222233222000", "s-u7-s": "002233223322222233222000", "s-u8-s": "02332233322232233222000", "s-t12": "02233322332200", "s-t12-s": "022333330233222000", "s-t14": "022332323322000", "s-t14-s": "022332233233322200", "s-t16": "022333302322000", "s-t16-s": "022333330233222000", "s-t18": "022333322332000", "s-t18-s": "002233323322333223200", "s-t21": "00333222233223322200", "s-t21-s": "002333222223322332222000", "s-t24": "02333222322232232222000", "s-t24-s": "0033332223222320232222200", "s-t27": "003332232223223222000", "s-t27-s": "0033332222223322332222000", "s-t20": "03322222322000"})[k] }]))
  };
})();
