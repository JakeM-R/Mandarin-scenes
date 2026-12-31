// Lesson 11: Too expensive, with the stallholder from Lesson 7, now selling clothes at the same market at night. Same shape as lesson05.js.
// The haggling is one turn, 'price', made of rungs: a0 is her first price on ladder a, a3 her lowest. What you say decides how far she drops.
//   太贵了 one rung · 便宜一点儿吧 two · walking away with 再见, straight to the bottom · 好，我买这件 takes whatever she last said.
// 百 is only ever hers to say. 'tray', 'set', 'pick' and 'quiet' are as in Lessons 7 to 9. An ending chosen 'by' something is new: workshop/lessons-10-12-needs.md.
// s- is her voice, shared with Lesson 7. Lesson 11's own lines start s-11-. 'uses' are Lesson 7's.
(window.LESSONS = window.LESSONS || {})['11'] = (() => {
  const en = {}, J = (...c) => c.reduce((a, b) => a.flatMap(([z, e]) => b.map(([y, f]) => [z + y, [e, f].filter(Boolean).join(' ')]))).map(([z, e]) => { en[z] = (e[0].toUpperCase() + e.slice(1)).replace(/\.$/, ''); return z; }).join('|');
  const N = { 180: '一百八十', 150: '一百五十', 120: '一百二十', 100: '一百', 90: '九十', 80: '八十' }, LADDER = { a: [120, 100, 90, 80], b: [150, 120, 100, 90], c: [180, 150, 120, 100] };
  const rungs = f => Object.fromEntries(Object.keys(LADDER).flatMap(l => [0, 1, 2, 3].map(i => [l + i, f(l, i, LADDER[l][i])])));
  // at the bottom she won't move: she says so and says the price again
  const push = n => ({ v: rungs((l, i) => i == 3 ? { ok: 1, say: ['s-11-low'], then: l + 3 } : { ok: 1, then: l + Math.min(3, i + n) }) });
  const HI = [['', ''], ['你好', 'Hello.']], DEAR = [['太贵了', 'Too expensive!'], ['这件太贵了', 'This one’s too expensive!']], LESS = [['便宜一点儿吧', 'Make it a bit cheaper.'], ['便宜一点儿', 'A bit cheaper.'], ['可以便宜一点儿吗', 'Can you make it a bit cheaper?'], ['便宜一点儿可以吗', 'A bit cheaper, OK?']];
  const SMALL = [['太小了', 'Too small.'], ['这件太小了', 'This one’s too small.']], MORE = [['有大一点儿的吗', 'Is there a bigger one?'], ['有大的吗', 'Is there a big one?'], ['我要大一点儿的', 'I want a bigger one.'], ['我想要大一点儿的', 'I’d like a bigger one.']];
  // a version that isn't named in an answer's 'v' gets what's beside it
  const FILL = t => { if (t.v) for (const r of Object.values(t.r)) if (r.v) { const { v, ...d } = r; r.v = { ...Object.fromEntries(Object.keys(t.v).map(k => [k, d])), ...v }; } return t; };
  return {
    words: [['买', 'mǎi', 'to buy', 1], ['贵', 'guì', 'expensive', 1], ['便宜', 'piányi', 'cheap', 1], ['衣服', 'yīfu', 'clothes', 1], ['件', 'jiàn', 'counting word for clothes', 1], ['小', 'xiǎo', 'small', 1], ['看', 'kàn', 'to look', 1], ['一下', 'yíxià', 'a quick go, briefly', 1], ['可以', 'kěyǐ', 'can, may', 1], ['好看', 'hǎokàn', 'good-looking'], ['百', 'bǎi', 'hundred']],
    id: '11', title: 'Too expensive', uses: ['s-good', 's-yes', 's-what', 's-bye'],
    can: 'Say what you want to buy, ask for a different size, and bargain, all the way to walking off.',
    icon: '<svg width="42" height="42" viewBox="0 0 48 48" fill="none" stroke="#ffd0a0" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path fill="#ffd0a0" fill-opacity=".24" d="M17 7L6 14l4 10 5-2v20h18V22l5 2 4-10-11-7c-2 5-12 5-14 0z"/><path d="M24 11v31"/></svg>',
    bg: 'bg11.jpg', bgAlt: 'The market at night, now selling clothes', dusk: 0,
    // e, m, under, lean, back, cross and head are Lesson 3's, to be replaced by the stallholder's from the pictures chat
    who: { she: 1, img: 'st-', alt: 'The stallholder from the morning market', voice: 's-', under: 16, lean: 1.06, e: [138, 75, 116, 61], m: [156, 142, 78, 44], desk: 'front11.png', back: 1180 / 1688, cross: 345 },
    noise: 'street',
    scene: { arrive: [], meet: [], cut: [[], [], [], [], [], []] },
    fin: ['s-bye', 's-bye'],
    txt: { met: { by: 'deal', full: 'You paid full price. You’ve made her evening.', some: 'You got a jacket, and some money off.', low: 'You got a jacket, at her lowest price.' }, wrong: 'You’ve bought a jacket that stops at your elbows.', fix: 'Next time say 太小了 before you pay.', silent: 'It was your turn to speak.', believes: 'She believes you.', still: 'She believes you.' },
    arrive: [['The market’s still open, and it sells clothes at night.', 3000], ['You know that voice.', 2100], ['She sold you fruit. She remembers.', 2700]],
    parts: [
      { t: 'Having a look', beats: [
        { k: 'tap', c: 's-11-buyq-s', g: ['you', 'would like', 'buy', 'what'], n: '买 is buy, and 衣服 is clothes. Tell her: I’d like to buy some clothes.', line: ['我', '想', '买', '衣服'], then: 's-11-look', tg: ['good', 'look', 'a quick go', 'go on'] },
        { k: 'tap', n: '可以 is can, when you’re asking if it’s OK. 一下 keeps it light: just a quick look.', line: ['可以', '看', '一下', '吗'], q: 1, then: 's-11-can', tg: ['you can', 'this', 'one', 'very', 'good-looking'], served: ['i11-small'], tn: '件 counts clothes, the way 个 counts nearly everything else. 这件 is this one.' },
        { k: 'fill', c: 's-11-buyq', hide: 1, n: 'Tell her you’d like to buy clothes, and ask to have a look.', ok: ['我', '想', '买', '衣服', '可以', '看', '一下', '吗'], tiles: ['看', '衣服', '吗', '我', '可以', '要', '买', '一下', '想'], then: 's-11-can' },
        { k: 'ear', n: '好吃 is good to eat, and 好看 is good to look at. Which is it?', o: ['Good to eat', 'Good to look at'], r: [['s-11-nice', 1], ['s-11-tasty', 0], ['s-11-tasty', 0], ['s-11-nice', 1]] } ] },
      { t: 'Too small', beats: [
        { k: 'tap', c: 's-11-fit-s', g: ['good-looking', '?'], tray: ['i11-small'], n: 'You try it on, and it stops at your elbows. 小 is small. Tell her this one’s too small.', line: ['这', '件', '太', '小', '了'], then: 's-11-bigger', tg: ['there is', 'this', 'one', 'big', 'a bit'], served: ['i11-big'], tn: 'You know 一点儿 from 慢一点儿, a bit slower. 大一点儿 is a bit bigger.' },
        { k: 'tap', n: 'You can ask for it yourself. With 的 on the end it means a bigger one.', line: ['有', '大', '一点儿', '的', '吗'], q: 1, then: 's-11-bigger', tray: ['i11-small'], served: ['i11-big'] },
        { k: 'fill', c: 's-11-fit', hide: 1, tray: ['i11-small'], n: 'Say it’s too small, and ask if there’s a bigger one.', ok: ['太', '小', '了', '有', '大', '一点儿', '的', '吗'], tiles: ['吗', '大', '了', '小', '的', '有', '很', '一点儿', '太'], then: 's-11-bigger', served: ['i11-big'] },
        { k: 'ear', n: 'Which one has she found you?', o: ['A bigger one', 'A smaller one'], r: [['s-11-bigger', 0], ['s-11-smaller', 1], ['s-11-smaller', 1], ['s-11-bigger', 0]] } ] },
      { t: 'Too expensive', beats: [
        { k: 'tap', c: 's-11-120-s', g: ['this', 'one', 'one hundred', 'two', 'tens', 'kuai'], tray: ['i11-big'], n: '百 is a hundred, so that’s 120. 贵 is expensive. Tell her it’s too much.', line: ['太', '贵', '了'], then: 's-11-d100', tg: ['one hundred', 'yuan', 'how about'], tn: 'Three words, and it’s twenty cheaper.' },
        { k: 'tap', tray: ['i11-big'], n: '便宜 is cheap. 便宜一点儿吧 is how you ask for a bit off.', line: ['便宜', '一点儿', '吧'], then: 's-11-d90', tg: ['nine', 'tens', 'yuan', 'how about'] },
        { k: 'ear', n: 'Is that a hundred or more, or under a hundred?', o: ['100 or more', 'Under 100'], r: [['s-11-d90', 1], ['s-11-120', 0], ['s-11-d80', 1], ['s-11-150', 0]] },
        { k: 'fill', c: 's-11-180', hide: 1, tray: ['i11-big'], n: 'Say it’s too expensive, and ask for a bit off.', ok: ['太', '贵', '了', '便宜', '一点儿', '吧'], tiles: ['吧', '贵', '一点儿', '小', '太', '便宜', '了'], then: 's-11-d150' } ] },
      { t: 'Walking away', beats: [
        { k: 'tap', c: 's-11-d150', hide: 1, tray: ['i11-big'], n: 'Still a lot. So say goodbye, and start walking.', line: ['再见'], then: 's-good', tn: 'It works because you mean it. She’ll call you back with her lowest price.' },
        { k: 'fill', c: 's-11-d90', hide: 1, tray: ['i11-big'], n: 'That’s fair. Say OK, you’ll buy this one.', ok: ['好', '我', '买', '这', '件'], tiles: ['件', '买', '看', '我', '这', '好'], then: 's-11-thx' },
        { k: 'ear', n: 'Is she still coming down, or is that her lowest?', o: ['Coming down', 'Her lowest'], r: [['s-11-low', 1], ['s-11-d120', 0], ['s-11-d90', 0], ['s-11-low', 1]] } ] },
      { t: 'From memory', again: 1, beats: [
        { k: 'free', n: 'Say you’d like to buy clothes, and ask to have a look.', ok: ['我想买衣服可以看一下吗', '我要买衣服可以看一下吗'], tiles: ['看', '我', '吗', '买', '一下', '想', '可以', '衣服', '要'], then: 's-11-can' },
        { k: 'free', n: 'Say this one’s too small, and ask for a bigger one.', ok: ['这件太小了有大一点儿的吗', '太小了有大一点儿的吗', '这件太小了有大的吗', '太小了有大的吗'], tiles: ['大', '太', '件', '吗', '这', '小', '有', '一点儿', '的', '了'], then: 's-11-bigger' },
        { k: 'free', n: 'Say it’s too expensive, and ask for a bit off.', ok: ['太贵了便宜一点儿吧', '太贵了可以便宜一点儿吗', '太贵了便宜一点儿'], tiles: ['便宜', '了', '吧', '太', '可以', '贵', '一点儿', '吗'], then: 's-11-d90' },
        { k: 'free', n: 'She’s asking about breakfast. Say you have buns and eggs in the morning.', ok: ['我早上吃包子和鸡蛋', '早上我吃包子和鸡蛋', '我早上吃鸡蛋和包子', '早上我吃鸡蛋和包子', '早上吃包子和鸡蛋', '早上吃鸡蛋和包子'], tiles: ['包子', '我', '和', '早上', '吃', '鸡蛋', '喝'], then: 's-yes' },
        { k: 'free', n: 'That restaurant over there has good noodles. Say you like them.', ok: ['我喜欢那个饭店的面条儿', '我很喜欢那个饭店的面条儿', '那个饭店的面条儿很好吃', '那个饭店的面条儿好吃', '那个饭店的面条儿很好吃我喜欢', '我喜欢吃那个饭店的面条儿'], tiles: ['好吃', '那个', '很', '面条儿', '的', '饭店', '我', '喜欢', '吃'], then: 's-yes' },
        { k: 'free', n: 'Now she thinks you’re from here. Say you speak a little Chinese.', ok: ['我会说一点儿中文', '会说一点儿中文', '我会说一点儿', '会说一点儿', '我会一点儿', '会一点儿', '我会一点儿中文', '会一点儿中文'], tiles: ['说', '可以', '一点儿', '我', '中文', '会', '看'] },
        { k: 'free', n: 'All this bargaining is thirsty work. Ask for a cup of water.', ok: ['我要一杯水', '我想要一杯水', '一杯水谢谢', '我要一杯水谢谢', '我想要一杯水谢谢'], tiles: ['水', '我', '一杯', '想', '要', '谢谢', '茶'], then: 's-good' } ] },
      { t: 'At the night market', meet: 1, go: 'Go up to her', intro: 'You want a jacket that fits. The price is up to you: how you ask decides how far she drops, and she knows exactly where she’ll stop.' }
    ],
    py: { '买': 'mǎi', '贵': 'guì', '不贵': 'bú guì', '便宜': 'piányi', '衣服': 'yīfu', '件': 'jiàn', '小': 'xiǎo', '看': 'kàn', '一下': 'yíxià', '可以': 'kěyǐ', '好看': 'hǎokàn', '百': 'bǎi', '一百': 'yì bǎi', '一件': 'yí jiàn' },
    tone: { '买': [3], '贵': [4], '不贵': [2, 4], '便宜': [2, 0], '衣服': [1, 0], '件': [4], '小': [3], '看': [4], '一下': [2, 4], '可以': [2, 3], '好看': [3, 4], '百': [3], '一百': [4, 3], '一件': [2, 4] },
    gl: { '买': 'buy', '贵': 'expensive', '不贵': 'not expensive', '便宜': 'cheap', '衣服': 'clothes', '件': 'the counting word for clothes', '小': 'small', '看': 'look', '一下': 'a quick go', '可以': 'can', '好看': 'good-looking' },
    why: { '太贵': '太 likes a 了 on the end: 太贵了.', '太小': '太 likes a 了 on the end: 太小了.', '这件太小': '太 likes a 了 on the end: 太小了.', '一点儿便宜': '一点儿 comes after 便宜.', '一点儿便宜吧': '一点儿 comes after 便宜.', '太贵了一点儿便宜吧': '一点儿 comes after 便宜.', '有一点儿大的吗': '一点儿 comes after 大.', '太小了有一点儿大的吗': '一点儿 comes after 大.', '这件太小了有一点儿大的吗': '一点儿 comes after 大.', '我买想衣服': '想 comes before 买.', '我想衣服买': '买 comes before 衣服.', '看可以一下吗': '可以 comes before 看.', '可以一下看吗': '一下 comes after 看.', '我是买衣服': 'There’s no 是 before 买.' },
    turns: [
      { id: 'again11', part: 0, tray: [], task: 'She remembers you. Say hello, and tell her what you’d like to buy.', ask: [['s-11-you'], ['s-11-youfruit']], good: ['你好！我想买衣服。', '我想买衣服。'], tiles: ['你好', '是', '我', '想', '要', '买', '看', '衣服', '水果', '不'],
        r: { [J(HI, [['我想买衣服', 'I’d like to buy clothes.'], ['我要买衣服', 'I want to buy clothes.'], ['想买衣服', 'I’d like to buy clothes.'], ['买衣服', 'Buying clothes.'], ['我想看衣服', 'I’d like to look at clothes.'], ['我想要衣服', 'I’d like some clothes.']])]: { ok: 1, say: ['s-good'] },
          '你好|是我|你好是我': { mood: 'happy' }, [J(HI, [['我想买水果', 'I’d like to buy fruit.'], ['我要买水果', 'I want to buy fruit.'], ['买水果', 'Buying fruit.']])]: { say: ['s-11-nofruit'], mood: 'happy' }, '我不买衣服|我不想买衣服|不买衣服': { say: ['s-what'], mood: 'puzzled' } } },

      { id: 'look', part: 0, task: 'Ask if you can have a look.', ask: [[]], good: ['可以看一下吗？', '我可以看一下吗？', '我想看一下。'], tiles: ['我', '可以', '看', '一下', '吗', '想', '买', '衣服', '这', '件', '好看'],
        r: { '可以看一下吗|我可以看一下吗|可以看一下衣服吗|我可以看一下衣服吗|可以看吗|我可以看吗|可以看衣服吗|可以看一下这件吗|我可以看一下这件吗|这件可以看一下吗|这件衣服可以看一下吗|可以看一下这件衣服吗|我想看一下|我想看一下衣服|我想看一下这件|我想看一下这件衣服|看一下可以吗|我看一下可以吗|看一下': { ok: 1, say: ['s-11-can'], tray: ['i11-small'] }, '可以|可以看|可以看一下|我可以看一下': { say: ['s-what'], mood: 'puzzled' }, '可以买吗|可以买衣服吗|我可以买衣服吗': { say: ['s-yes'], mood: 'happy' } } },

      // Say it's lovely and buy it, and you've bought a jacket that doesn't fit
      { id: 'size', part: 1, task: 'You try it on. The sleeves stop at your elbows. Answer her.', ask: [['s-11-fit']], good: ['这件太小了。有大一点儿的吗？', '太小了！', '有大一点儿的吗？'], tiles: ['这', '件', '太', '小', '了', '有', '大', '一点儿', '的', '吗', '很', '好看', '我', '买', '要', '想'],
        r: { [[J([['', ''], ['很好看', 'Very nice.'], ['好看', 'Nice.']], SMALL, [['', ''], ...MORE]), J([['', ''], ['很好看', 'Very nice.'], ['好看', 'Nice.']], MORE), J([['这件很小', 'This one’s very small.'], ['很小', 'Very small.']]), J([['这件有大一点儿的吗', 'Does this one come a bit bigger?'], ['大一点儿的', 'A bigger one.'], ['有大一点儿的这件吗', 'Is there a bigger version of this one?']])].join('|')]: { ok: 1, say: ['s-11-bigger'], set: { jacket: 'big' }, tray: ['i11-big'] },
          '很好看|好看|这件很好看|这件好看': { say: ['s-11-very'], mood: 'happy' }, '太大了|这件太大了': { say: ['s-what'], mood: 'puzzled' },
          '我买|我买这件|很好看我买|很好看我买这件|好看我买|好看我买这件|我要买这件|我要这件|很好看我要这件|买这件': { say: ['s-good'], wang: 1, quiet: 1, set: { jacket: 'small' }, mood: 'happy' } } },

      { id: 'howmuch', part: 2, task: 'Now find out the price.', ask: [[]], good: ['多少钱？', '这件多少钱？'], tiles: ['这', '件', '多少', '钱', '几', '贵', '吗', '衣服', '太', '了'],
        r: { '多少钱|这件多少钱|这件衣服多少钱|这多少钱': { ok: 1 }, '贵吗|这件贵吗|这件衣服贵吗': { ok: 1, say: ['s-11-notdear'] }, '太贵了|这件太贵了': { say: ['s-what'], mood: 'puzzled' } } },

      { id: 'price', part: 2, task: 'Buy it, or bring the price down. What do you say?', v: rungs((l, i, n) => ({ ...(i ? { later: 1 } : {}), ask: [[i ? `s-11-d${n}` : `s-11-${n}`]], good: i == 3 ? ['好，我买这件。', '好！'] : ['太贵了！便宜一点儿吧。', '太贵了！', '再见！', '好，我买这件。'] })),
        tiles: ['太', '贵', '了', '便宜', '一点儿', '吧', '可以', '吗', '好', '我', '买', '这', '件', '再见'],
        r: { [J([...DEAR, ['好贵', 'That’s expensive!']])]: push(1), [J([['', ''], ...DEAR], LESS)]: push(2),
          [J([['', ''], ...DEAR], [['再见', 'Goodbye!']])]: { v: rungs((l) => ({ ok: 1, say: ['s-good'], then: l + 3, away: 1 })) },
          '好我买这件|我买这件|好我买|我买|好|可以|可以我买这件|好买这件|买这件|可以我买|好吧|好吧我买这件|好吧我买|这件我买|好这件我买': { v: rungs((l, i, n) => ({ ok: 1, say: ['s-11-thx'], set: { deal: i == 0 ? 'full' : i == 3 ? 'low' : 'some' } })) },
          '便宜|很便宜': { say: ['s-11-low'], mood: 'happy' } } },

      { id: 'more', part: 3, here: 1, pick: 'jacket', task: 'You only want the jacket. Answer her.', v: Object.fromEntries(['big', 'small'].map(j => [j, { tray: ['i11-' + j, 'i11-jumper'], ask: [['s-11-jumper']], good: ['不要，谢谢！', '不要。', '谢谢，我不买。'] }])), tiles: ['不要', '谢谢', '我', '不', '买', '这', '件', '好', '太', '贵', '了', '好看'],
        r: { [J([['', ''], ['好看', 'Nice.'], ['谢谢', 'Thank you.']], [['不要', 'No, thanks.'], ['我不要', 'I don’t want it.'], ['我不买', 'I’m not buying it.'], ['不买', 'Not buying.'], ['我不要这件', 'I don’t want this one.'], ['不要这件', 'Not this one.'], ['我不买这件', 'I’m not buying this one.'], ['太贵了', 'Too expensive!']], [['', ''], ['谢谢', 'Thank you.']])]: { ok: 1, say: ['s-good'] },
          '好|好我买这件|我买这件|我买|好看|这件好看|好看我买': { say: ['s-11-thx'], mood: 'happy' }, '不好看|这件不好看': { ok: 1, say: ['s-11-very'] }, '谢谢': { mood: 'happy' } } },

      { id: 'bye', part: 3, tray: [], task: 'Thank her, and say goodbye.', ask: [[]], good: ['谢谢！再见！', '再见！'], tiles: ['谢谢', '再见', '你', '早上', '好', '对不起', '贵'],
        r: { '谢谢再见|谢谢你再见|谢谢|谢谢你|再见谢谢|再见谢谢你': { ok: 1, say: ['s-11-welcome'] }, '再见': { ok: 1 }, '早上好|你好': { say: ['s-what'], mood: 'puzzled' }, '对不起': { say: ['s-what'], mood: 'puzzled' } } }
    ].map(FILL),
    says: { 's-11-you': 'Hello! It’s you!', 's-11-youfruit': 'It’s you! You like fruit!', 's-11-nofruit': 'No fruit! There are clothes!', 's-11-buyq': 'What would you like to buy?', 's-11-look': 'OK! Have a look!', 's-11-can': 'Of course! This one’s lovely!', 's-11-nice': 'This one’s very good-looking!', 's-11-tasty': 'The fruit’s very good!', 's-11-fit': 'Does it look good?', 's-11-very': 'It looks lovely!', 's-11-bigger': 'There is! This one’s a bit bigger.', 's-11-smaller': 'There is! This one’s a bit smaller.', 's-11-notdear': 'It’s not expensive!', 's-11-120': 'This one’s 120 kuai.', 's-11-150': 'This one’s 150 kuai.', 's-11-180': 'This one’s 180 kuai.', ...Object.fromEntries([150, 120, 100, 90, 80].map(n => [`s-11-d${n}`, `How about ${n} kuai?`])), 's-11-low': 'It’s not expensive! It’s very cheap already!', 's-11-thx': 'Good! Thank you, thank you!', 's-11-jumper': 'What about this one? It’s lovely too!', 's-11-welcome': 'You’re welcome!' },
    en: Object.assign(en, { '我想买衣服': 'I’d like to buy clothes', '可以看一下吗': 'Can I have a look?', '我想买衣服可以看一下吗': 'I’d like to buy clothes. Can I have a look?', '我要买衣服可以看一下吗': 'I want to buy clothes. Can I have a look?', '便宜一点儿吧': 'Make it a bit cheaper', '好我买这件': 'OK, I’ll buy this one', '我早上吃包子和鸡蛋': 'I have buns and eggs in the morning', '早上我吃包子和鸡蛋': 'In the morning I have buns and eggs', '我早上吃鸡蛋和包子': 'I have eggs and buns in the morning', '早上我吃鸡蛋和包子': 'In the morning I have eggs and buns', '早上吃包子和鸡蛋': 'Buns and eggs in the morning', '早上吃鸡蛋和包子': 'Eggs and buns in the morning', '我喜欢那个饭店的面条儿': 'I like that restaurant’s noodles', '我很喜欢那个饭店的面条儿': 'I really like that restaurant’s noodles', '我喜欢吃那个饭店的面条儿': 'I like eating that restaurant’s noodles', '那个饭店的面条儿很好吃': 'That restaurant’s noodles are very good', '那个饭店的面条儿好吃': 'That restaurant’s noodles are good', '那个饭店的面条儿很好吃我喜欢': 'That restaurant’s noodles are very good. I like them', '我会说一点儿中文': 'I speak a little Chinese', '我要一杯水': 'I want a cup of water', '我想要一杯水': 'I’d like a cup of water', '一杯水谢谢': 'A cup of water, thanks', '我要一杯水谢谢': 'I want a cup of water, thanks', '我想要一杯水谢谢': 'I’d like a cup of water, thanks',
      '是我': 'It’s me', '你好是我': 'Hello, it’s me', '我不买衣服': 'I’m not buying clothes', '我不想买衣服': 'I don’t want to buy clothes', '不买衣服': 'Not buying clothes',
      '我可以看一下吗': 'Can I have a look?', '可以看一下衣服吗': 'Can I have a look at the clothes?', '我可以看一下衣服吗': 'Can I have a look at the clothes?', '可以看吗': 'Can I look?', '我可以看吗': 'Can I look?', '可以看衣服吗': 'Can I look at the clothes?', '可以看一下这件吗': 'Can I have a look at this one?', '我可以看一下这件吗': 'Can I have a look at this one?', '这件可以看一下吗': 'Can I have a look at this one?', '这件衣服可以看一下吗': 'Can I have a look at this one?', '可以看一下这件衣服吗': 'Can I have a look at this one?', '我想看一下': 'I’d like to have a look', '我想看一下衣服': 'I’d like to look at the clothes', '我想看一下这件': 'I’d like to have a look at this one', '我想看一下这件衣服': 'I’d like to have a look at this one', '看一下可以吗': 'Can I have a look?', '我看一下可以吗': 'Can I have a look?', '看一下': 'A quick look', '可以': 'OK', '可以看': 'You can look', '可以看一下': 'You can have a look', '我可以看一下': 'I can have a look', '可以买吗': 'Can I buy it?', '可以买衣服吗': 'Can I buy clothes?', '我可以买衣服吗': 'Can I buy clothes?',
      '很好看': 'Very nice', '好看': 'Nice', '这件很好看': 'This one’s very nice', '这件好看': 'This one’s nice', '太大了': 'Too big', '这件太大了': 'This one’s too big', '我买': 'I’ll buy it', '我买这件': 'I’ll buy this one', '很好看我买': 'Very nice. I’ll buy it', '很好看我买这件': 'Very nice. I’ll buy this one', '好看我买': 'Nice. I’ll buy it', '好看我买这件': 'Nice. I’ll buy this one', '我要买这件': 'I want to buy this one', '我要这件': 'I want this one', '很好看我要这件': 'Very nice. I want this one', '买这件': 'This one, please',
      '多少钱': 'How much is it?', '这件多少钱': 'How much is this one?', '这件衣服多少钱': 'How much is this one?', '这多少钱': 'How much is this?', '贵吗': 'Is it expensive?', '这件贵吗': 'Is this one expensive?', '这件衣服贵吗': 'Is this one expensive?',
      '好我买': 'OK, I’ll buy it', '可以我买这件': 'OK, I’ll buy this one', '好买这件': 'OK, this one, please', '可以我买': 'OK, I’ll buy it', '好吧': 'All right then', '好吧我买这件': 'All right then, I’ll buy this one', '好吧我买': 'All right then, I’ll buy it', '这件我买': 'I’ll buy this one', '好这件我买': 'OK, I’ll buy this one', '便宜': 'Cheap', '很便宜': 'Very cheap', '不好看': 'It’s not nice', '这件不好看': 'This one’s not nice', '谢谢再见': 'Thank you, goodbye', '早上好': 'Good morning' }),
    clips: Object.fromEntries(Object.entries({
      's-11-you': '你好！是你！', 's-11-youfruit': '是你！你喜欢水果！', 's-11-nofruit': '没有水果！有衣服！', 's-11-buyq': '你想买什么？', 's-11-buyq-s': '你想买什么？', 's-11-look': '好！看一下吧！', 's-11-can': '可以！这件很好看！', 's-11-nice': '这件很好看！', 's-11-tasty': '水果很好吃！', 's-11-fit': '好看吗？', 's-11-fit-s': '好看吗？', 's-11-very': '很好看！', 's-11-bigger': '有！这件大一点儿。', 's-11-smaller': '有！这件小一点儿。', 's-11-notdear': '不贵！', 's-11-120-s': '这件一百二十块。', ...Object.fromEntries([120, 150, 180].map(n => [`s-11-${n}`, `这件${N[n]}块。`])), ...Object.fromEntries([150, 120, 100, 90, 80].map(n => [`s-11-d${n}`, `${N[n]}块吧！`])), 's-11-low': '不贵！很便宜了！', 's-11-thx': '好！谢谢！谢谢！', 's-11-jumper': '这件呢？也很好看！', 's-11-welcome': '不客气！'
    }).map(([k, t]) => [k, { t, m: '' }]))
  };
})();
