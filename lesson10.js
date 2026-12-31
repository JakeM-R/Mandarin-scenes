// Lesson 10: Breakfast, with Li Ming. Same shape as lesson05.js. He's an old friend by now, so there's no 'who': he's the player's own Li Ming.
// The joke it runs on: he orders for you and gets it wrong, differently each time. Agree and that's what turns up on the table.
// The player needs what Lessons 7 to 9 ask for: 'tray' and 'served' (what's on the table), 'set' and 'pick' (carry something to a later turn), 'only', 'quiet'.
// workshop/lessons-10-12-needs.md says what's on the table and when.
// J builds every way of saying something out of its pieces, with the English, and returns them as one 'a|b|c' key.
(window.LESSONS = window.LESSONS || {})['10'] = (() => {
  const en = {}, J = (...c) => c.reduce((a, b) => a.flatMap(([z, e]) => b.map(([y, f]) => [z + y, [e, f].filter(Boolean).join(' ')]))).map(([z, e]) => { en[z] = (e[0].toUpperCase() + e.slice(1)).replace(/\.$/, ''); return z; }).join('|');
  const X = { egg: ['鸡蛋', 'eggs'], fruit: ['水果', 'fruit'], noodle: ['面条儿', 'noodles'] }, K = Object.keys(X), BIG = 'i10-bigbun';
  const no = x => [[`我不喜欢${X[x][0]}`, `I don’t like ${X[x][1]}.`], [`不喜欢${X[x][0]}`, `Don’t like ${X[x][1]}.`], [`我不要${X[x][0]}`, `I don’t want ${X[x][1]}.`], [`不要${X[x][0]}`, `No ${X[x][1]}.`]];
  const NO = [['不是', 'No.'], ['不喜欢', 'No, I don’t.'], ['我不喜欢', 'I don’t like it.'], ['不要', 'No, I don’t want that.'], ...K.flatMap(no)];
  const wants = b => [['我喜欢', 'I like '], ['喜欢', 'I like '], ['我要', 'I want '], ['要', 'I want '], ['', '']].map(([z, e]) => [z + b + '包子', b ? (e ? e + 'big buns.' : 'Big buns.') : (e ? e + 'buns.' : 'Buns.')]);
  // 'no' then 'I like big buns', never 'no' then a bare 'big buns': 不要大包子 means the opposite
  const swap = b => [J(NO, wants(b).filter(([z]) => z[0] == '我')), J(K.flatMap(no), wants(b).filter(([z]) => z[0] == '要'))].join('|');
  const bao = [['', ''], ['大包子', 'big buns.'], ['包子', 'buns.'], ['大的', 'big ones.']], many = (n, e) => J([['', ''], ['我要', 'I want'], ['要', 'I want']], [[n + '个', e]], bao);
  // each guess comes in two versions: agree on buns and either two turn up, or only one
  const TWO = ['two', 'one'], LK = [...K, 'open', 'big'].flatMap(x => TWO.map(n => [x, n])), likes = f => Object.fromEntries(LK.map(([x, n]) => [`${x}.${n}`, f(x, n)]).filter(a => a[1]));
  const yum = likes((x, n) => ({ ok: 1, say: ['l10-all'], set: { dish: n } })), which = likes((x, n) => ({ ok: 1, then: `big.${n}` })), HUH = { say: ['what'], mood: 'puzzled' };
  const gotit = x => ({ say: [`l10-ok${x}`], wang: 1, quiet: 1, set: { dish: x }, mood: 'happy' });
  const yes = Object.fromEntries(K.map(x => [J([['', ''], ['是', 'Yes,']], [[X[x][0], X[x][1] + '.'], ['我喜欢' + X[x][0], `I like ${X[x][1]}.`], ['喜欢' + X[x][0], `I like ${X[x][1]}.`], ['我要' + X[x][0], `I want ${X[x][1]}.`], ['要' + X[x][0], `I want ${X[x][1]}.`]]), { v: likes(q => q == x && gotit(x)), ...HUH }]));
  const agree = { v: likes(x => X[x] && gotit(x)), ...HUH };
  const wrong = f => Object.fromEntries(K.map(x => [x, f(x)]));
  // a version that isn't named in an answer's 'v' gets what's beside it
  const FILL = t => { if (t.v) for (const r of Object.values(t.r)) if (r.v) { const { v, ...d } = r; r.v = { ...Object.fromEntries(Object.keys(t.v).map(k => [k, d])), ...v }; } return t; };
  return {
    words: [['早上', 'zǎoshang', 'morning', 1], ['包子', 'bāozi', 'steamed bun', 1], ['鸡蛋', 'jīdàn', 'egg', 1], ['喜欢', 'xǐhuan', 'to like', 1], ['大', 'dà', 'big', 1], ['早饭', 'zǎofàn', 'breakfast'], ['水果', 'shuǐguǒ', 'fruit'], ['我们', 'wǒmen', 'we, us'], ['都', 'dōu', 'both, all'], ['吧', 'ba', 'let’s, go on']],
    id: '10', title: 'Breakfast', uses: ['what', 'hi2', 'n-jake', 'n-mark', 'n-anna', 'n-tom', 'n-emma', 'n-lisa'],
    can: 'Say good morning, say what you like and what you don’t, and send back a breakfast you never asked for.',
    icon: '<svg width="42" height="42" viewBox="0 0 48 48" fill="none" stroke="#ffd0a0" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path fill="#ffd0a0" fill-opacity=".24" d="M7 36c-3-13 6-22 17-22s20 9 17 22c-1 3-33 3-34 0z"/><path d="M24 14v8M16 17l4 6M32 17l-4 6"/></svg>',
    bg: 'bg10.jpg', bgAlt: 'A street breakfast stall in the early sun', dusk: 0,
    view: { s: 1.0, w: 1.16, ar: 0.5574, fill: '#432d22', on: 5.2, light: 'sepia(.2) saturate(1.15) brightness(.95)' }, // Jake's sizes: him or her, and the picture's width in screens. fill: the front of the counter, below the picture. on: how far down things stand. light: the room’s, on them. rail: where clothes hang
    // Li Ming behind a table, in early light. His eyes and mouth stay where they always are
    who: { li: 1, img: 'lm-', alt: 'Li Ming, in a navy jacket and red scarf', under: 38, lean: 1.06, head: 2, desk: 'front10.png', back: 0.5419, cross: 345 },
    noise: 'street',
    scene: { arrive: [], meet: [], cut: [[], [], [], [], [], []] },
    fin: ['l10-bye', 'l10-bye'],
    txt: { met: 'You got the breakfast you wanted.', wrong: 'You ate the breakfast he wanted.', fix: 'Next time tell him 我不喜欢, then what you do like.', silent: 'It was your turn to speak.', believes: 'He believes you.', still: 'He believes you.' },
    arrive: [['Half past six in the morning.', 2300], ['Li Ming knows the best breakfast in the street.', 2800], ['He also likes to order for everybody.', 2800]],
    parts: [
      { t: 'Good morning', beats: [
        { k: 'tap', c: 'l10-morning-s', g: ['morning', 'good'], n: '早上 is morning, so good morning is just “morning, good”. Say it back.', line: ['早上', '好'], then: 'l10-eat', tg: ['we', 'eat', 'breakfast', 'let’s'], tn: '吧 on the end makes it a suggestion: let’s have breakfast.' },
        { k: 'fill', c: 'l10-eat', hide: 1, n: 'Say OK, and ask what there is.', ok: ['好', '有', '什么'], tiles: ['有', '好', '是', '什么', '吃'], then: 'l10-menu', served: ['i10-steamer', 'i10-eggs', 'i10-fruit'], tg: ['there is', 'buns', 'there is', 'eggs', 'also', 'there is', 'fruit'] },
        { k: 'ear', n: 'Did he say there are buns?', o: ['Buns', 'No buns'], r: [['l10-menu', 0], ['l10-nobuns', 1], ['l10-hasbuns', 0], ['l10-nobuns', 1]] } ] },
      { t: 'What do you like?', beats: [
        { k: 'tap', c: 'l10-likebun-s', g: ['you', 'like', 'buns', '?'], n: '喜欢 is like, and 包子 are steamed buns. Tell him you like them.', line: ['我', '喜欢', '包子'], then: 'l10-metoo' },
        { k: 'tap', c: 'l10-likeegg', g: ['you', 'like', 'eggs', 'right?'], n: 'Now he’s guessing. 不 goes in front of 喜欢. Say you don’t like eggs.', line: ['我', '不', '喜欢', '鸡蛋'], then: 'l10-okno' },
        { k: 'fill', c: 'l10-likefruit', hide: 1, n: 'Wrong again. Say no, you like buns.', ok: ['不是', '我', '喜欢', '包子'], tiles: ['包子', '不是', '鸡蛋', '我', '要', '喜欢'], then: 'l10-metoo' },
        { k: 'ear', n: 'Does he like it or not?', o: ['He likes it', 'He doesn’t'], r: [['l10-metoo', 0], ['l10-idont', 1], ['l10-idont', 1], ['l10-metoo', 0]] } ] },
      { t: 'Two big ones', beats: [
        { k: 'tap', c: 'l10-bigq-s', g: ['want', 'big', 'buns', '?'], tray: ['i10-bun', BIG], n: '大 is big, and it goes straight in front. Tell him you like big buns.', line: ['我', '喜欢', '大', '包子'], then: 'l10-all', tg: ['good', 'we', 'both', 'eat', 'buns'], tn: '都 is both, or all. He’s having buns too.' },
        { k: 'fill', c: 'l10-howmany', hide: 1, n: 'Ask for two big buns.', ok: ['我', '要', '两', '个', '大', '包子'], tiles: ['大', '两', '我', '二', '包子', '个', '要'], then: 'l10-twook', served: [BIG, BIG], tn: '二 is for counting: one, two. For two of something, it’s always 两个.' },
        { k: 'ear', n: 'What’s he ordering?', o: ['Buns', 'Something else'], r: [['l10-twook', 0], ['l10-okegg', 1], ['l10-all', 0], ['l10-oknoodle', 1]] } ] },
      { t: 'That’s not mine', beats: [
        { k: 'tap', c: 'l10-youregg-s', g: ['you', '’s', 'eggs'], tray: ['i10-eggs'], n: 'He’s ordered you eggs anyway. Send them back: I don’t want this.', line: ['我', '不要', '这个'], then: 'l10-want', served: [], tg: ['sorry', 'you', 'want', 'what'] },
        { k: 'fill', c: 'l10-want', hide: 1, n: 'Say you don’t like eggs, you like big buns.', ok: ['我', '不', '喜欢', '鸡蛋', '我', '喜欢', '大', '包子'], tiles: ['包子', '我', '不', '喜欢', '大', '鸡蛋', '我', '喜欢'], then: 'l10-sorrybig', served: [BIG, BIG] },
        { k: 'ear', n: 'Is that what you wanted, two big buns?', o: ['Yes', 'No'], r: [['l10-yourfruit', 1], ['l10-twook', 0], ['l10-youregg', 1], ['l10-twook', 0]] } ] },
      { t: 'From memory', again: 1, beats: [
        { k: 'free', n: 'Say good morning, and ask what there is.', ok: ['早上好有什么', '早上好有什么吃的'], tiles: ['有', '好', '什么', '早上', '吃', '的', '是'], then: 'l10-menu' },
        { k: 'free', n: 'Say you don’t like eggs, you like big buns.', ok: ['我不喜欢鸡蛋我喜欢大包子', '不喜欢鸡蛋我喜欢大包子', '我喜欢大包子不喜欢鸡蛋', '我喜欢大包子我不喜欢鸡蛋'], tiles: ['我', '喜欢', '大', '包子', '不', '鸡蛋', '我', '喜欢'], then: 'l10-sorrybig' },
        { k: 'free', n: 'Ask him if the noodles are spicy.', ok: ['面条儿辣吗', '这个面条儿辣吗'], tiles: ['辣', '吗', '面条儿', '太', '这个', '饺子'], then: 'l10-notspicy' },
        { k: 'free', n: 'Now ask how much the dumplings are.', ok: ['饺子多少钱', '这个饺子多少钱'], tiles: ['钱', '饺子', '多少', '几', '这个', '面条儿'], then: 'l10-dumplings' },
        { k: 'free', n: 'He’s counting the buns, and he stops at five to eat one. Carry on, up to eight.', ok: ['六七八'], tiles: ['八', '九', '六', '七', '五'], then: 'l10-tasty' },
        { k: 'free', n: 'His mouth was full. Ask him to say it again, a bit slower.', ok: ['请再说一遍慢一点儿', '再说一遍慢一点儿', '请慢一点儿再说一遍', '慢一点儿再说一遍', '再说一遍请慢一点儿'], tiles: ['慢', '请', '一遍', '再', '一点儿', '说', '会'], then: 'l10-tasty' } ] },
      { t: 'Breakfast with Li Ming', meet: 1, go: 'Join him', intro: 'You’re hungry, and you know what you like: two big buns. Li Ming is ordering. Watch what turns up on the table.' }
    ],
    py: { '早上': 'zǎoshang', '包子': 'bāozi', '鸡蛋': 'jīdàn', '喜欢': 'xǐhuan', '大': 'dà', '早饭': 'zǎofàn', '水果': 'shuǐguǒ', '我们': 'wǒmen', '都': 'dōu', '吧': 'ba' },
    tone: { '早上': [3, 0], '包子': [1, 0], '鸡蛋': [1, 4], '喜欢': [3, 0], '大': [4], '早饭': [3, 4], '水果': [2, 3], '我们': [3, 0], '都': [1], '吧': [0] },
    gl: { '不': 'not', '早上': 'morning', '包子': 'buns', '鸡蛋': 'eggs', '喜欢': 'like', '大': 'big', '水果': 'fruit', '我们': 'we', '都': 'both', '吧': 'the “let’s” word' },
    why: { '好早上': '早上 comes first: 早上好.', '什么有': '有 comes before 什么.', '我不是喜欢鸡蛋': 'It’s 不 in front of 喜欢, not 不是.', '我喜欢包子大': '大 goes in front of 包子.', '我要两大包子': 'Something’s missing. It’s 两个 when you’re counting things.', '两大包子': 'Something’s missing. It’s 两个 when you’re counting things.', ...Object.fromEntries(['我不喜欢包子', '不喜欢包子', '我不要包子', '不要包子', '不是包子', '我不喜欢大包子', '不喜欢大包子', '我不要大包子', '不要大包子', '不是大包子'].map(z => [z, 'But buns are what you like. Say no to the other thing, then 我喜欢大包子.'])),
      ...Object.fromEntries(['二个大包子', '我要二个大包子', '要二个大包子', '二个包子', '我要二个包子'].map(z => [z, 'For two of something it’s 两, not 二: 两个.'])) },
    turns: [
      { id: 'morning', part: 0, tray: [], task: 'Answer him.', v: {
          usual: { ask: [['l10-morning']], good: ['早上好！'] },
          joke: { ask: [['l10-mwang']], good: ['早上好！我不是王兰！', '早上好！', '我不是王兰！'] } },
        tiles: ['早上', '好', '你好', '我', '不是', '是', '王兰', '叫', '有'],
        r: { '早上好|你好|你好早上好': { ok: 1, say: ['name!'] },
          '早上好我不是王兰|你好我不是王兰|我不是王兰|不是': { v: { joke: { ok: 1, say: ['l10-notwang'] } }, say: ['what'], mood: 'puzzled' },
          '我是王兰|是|是我是王兰|早上好我是王兰': { v: { joke: { say: ['l10-notwang2'], mood: 'happy' } }, say: ['what'], mood: 'puzzled' } } },

      { id: 'menu', part: 0, task: 'Say OK, and ask what there is.', ask: [['l10-eat']], good: ['好！有什么？', '有什么？', '好！有包子吗？'], tiles: ['好', '有', '什么', '包子', '吗', '吃', '的', '我们', '是'],
        r: { '好有什么|有什么|好有什么吃的|有什么吃的|好我们吃什么|我们吃什么|吃什么': { ok: 1, say: ['l10-menu'], tray: ['i10-steamer', 'i10-eggs', 'i10-fruit'] }, '有包子吗|好有包子吗': { ok: 1, say: ['l10-menu'], tray: ['i10-steamer', 'i10-eggs', 'i10-fruit'] }, '好': { mood: 'happy' }, '有包子|好有包子': { say: ['what'], mood: 'puzzled' } } },

      // He guesses, and he's always wrong. 'open' if you only say no, 'big' if you don't say which buns
      { id: 'likes', part: 1, task: 'You like big buns. Answer him.', v: likes(x => X[x] ? { ask: [[`l10-like${x}`]], good: [`我不喜欢${X[x][0]}，我喜欢大包子。`, '不是，我喜欢大包子。', '不喜欢，我要大包子。'], tiles: ['我', '我', '不是', '是', '不', '不要', '喜欢', '喜欢', '要', X[x][0], '大', '包子'] }
          : x == 'open' ? { later: 1, ask: [['l10-whatlike']], good: ['我喜欢大包子。'], tiles: ['我', '喜欢', '要', '大', '包子', '鸡蛋', '水果', '不', '吃'] } : { later: 1, ask: [['l10-big2q']], good: ['要大的。', '要。'], tiles: ['要', '不要', '大', '的', '是', '我', '喜欢', '包子'] }),
        tiles: ['我', '喜欢', '要', '大', '包子'],
        r: { [J(wants('大')) + '|' + swap('大')]: { v: yum }, [J(wants('大'), NO.slice(4))]: { v: yum },
          [J(wants('')) + '|' + swap('')]: { v: which }, [J(wants(''), NO.slice(4))]: { v: which },
          '我喜欢吃大包子': { v: yum }, '我喜欢吃包子': { v: which },
          '要大的|我要大的|大的|是|我喜欢大的|是我要大的|是要大的': { v: likes((x, n) => x == 'big' ? yum[`big.${n}`] : X[x] && gotit(x)), ...HUH },
          '要': { v: likes((x, n) => x == 'big' ? yum[`big.${n}`] : X[x] && gotit(x)), ...HUH },
          '不要大的|我不要大的': { say: ['what'], mood: 'puzzled' },
          [J(NO)]: { v: likes((x, n) => X[x] && { ok: 1, then: `open.${n}` }), ...HUH },
          '喜欢|我喜欢|是我喜欢': agree, ...yes } },

      { id: 'many', part: 2, here: 1, pick: 'dish', only: 1, task: 'You want two. Answer him.', v: Object.fromEntries(TWO.map(n => [n, { ask: [['l10-howmany']], good: ['两个。', '我要两个。', '要两个大包子。'] }])), tiles: ['我', '要', '一', '二', '两', '三', '个', '大', '包子', '的'],
        r: { [many('两', 'two')]: { ok: 1, say: ['l10-twook'] }, [many('一', 'one')]: { say: ['l10-oneq'], mood: 'puzzled' }, [many('三', 'three')]: { say: ['l10-threeq'], mood: 'puzzled' } } },

      // small talk while the food's on its way. Three days is what you told the hotel in Lesson 5
      { id: 'days', part: 4, tray: [], task: 'You’re staying three days. Answer both questions.', ask: [['l10-hotel']], good: ['很好！三天。', '三天。', '不好。三天。'], tiles: ['很', '好', '不', '饭店', '三', '四', '天', '一天', '是', '我'],
        r: { [J([['', ''], ['很好', 'Very good.'], ['好', 'Good.'], ['不好', 'Not good.'], ['饭店很好', 'The hotel’s very good.'], ['饭店不好', 'The hotel isn’t good.'], ['是很好', 'Yes, very good.']], [['三天', 'Three days.'], ['是三天', 'It’s three days.']])]: { ok: 1, say: ['l10-three'] }, [J([['', ''], ['很好', 'Very good.'], ['好', 'Good.']], [['一天', 'One day.'], ['四天', 'Four days.']])]: HUH, '很好|好|不好|饭店很好|饭店不好': { mood: 'happy' } } },

      // What turned up: two buns, only one, or whatever you agreed to
      { id: 'check', part: 3, pick: 'dish', task: 'Look at the table, and answer him.', v: {
          two: { later: 1, tray: [BIG, BIG], ask: [['l10-yourbun']], good: ['谢谢！'] },
          one: { later: 1, tray: [BIG], ask: [['l10-yourbun']], good: ['我要两个。', '我要两个大包子。'] },
          ...wrong(x => ({ later: 1, tray: [x == 'egg' ? 'i10-eggs' : x == 'fruit' ? 'i10-fruit' : 'i9-noodles'], ask: [[`l10-your${x}`]], good: [`我不要${X[x][0]}，我要大包子。`, `我不喜欢${X[x][0]}。`, '我不要这个，我要大包子。'], tiles: ['我', '我', '不', '不要', '喜欢', '喜欢', '要', '这个', X[x][0], '大', '包子', '谢谢'] })),
          again: { later: 1, tray: [], ask: [['l10-want']], good: ['我要大包子。', '我喜欢大包子。'], tiles: ['我', '要', '喜欢', '大', '包子', '鸡蛋', '不', '两', '个'] } },
        tiles: ['谢谢', '我', '要', '不要', '一', '两', '个', '大', '包子', '这个', '不是', '是'],
        r: { '谢谢|谢谢你': { v: { two: { ok: 1, say: ['l10-welcome'] }, again: { say: ['what'], mood: 'puzzled' } }, wang: 1, quiet: 1, mood: 'happy' },
          [many('两', 'two')]: { v: { two: { say: ['l10-two'], mood: 'puzzled' }, one: { ok: 1, say: ['l10-sorrytwo'], tray: [BIG, BIG] } }, ok: 1, say: ['l10-sorrybig'], tray: [BIG, BIG] },
          [J([['不是一个', 'Not one,']], [['是两个', 'two.'], ['我要两个', 'I want two.'], ['两个', 'two.']])]: { v: { one: { ok: 1, say: ['l10-sorrytwo'], tray: [BIG, BIG] } }, say: ['what'], mood: 'puzzled' },
          [[J([...wants('大'), ...wants('')]), swap('大'), swap(''), J([['我不要这个', 'I don’t want this.'], ['不要这个', 'Not this.'], ['我不喜欢这个', 'I don’t like this.']], [...wants('大'), ...wants('')].filter(([z]) => /^我|^要/.test(z)))].join('|')]: { v: { two: { say: ['l10-two'], mood: 'puzzled' }, one: { say: ['l10-two1'], mood: 'puzzled' } }, ok: 1, say: ['l10-sorrybig'], tray: [BIG, BIG] },
          [J([...NO.slice(1), ['我不要这个', 'I don’t want this.'], ['不要这个', 'Not this.'], ['我不喜欢这个', 'I don’t like this.']])]: { v: { two: { say: ['l10-two'], mood: 'puzzled' }, one: { say: ['l10-two1'], mood: 'puzzled' }, again: { say: ['what'], mood: 'puzzled' } }, ok: 1, then: 'again' },
          [J([['我喜欢', 'I like '], ['喜欢', 'I like ']], [['这个', 'this.'], ...K.map(x => [X[x][0], X[x][1] + '.'])])]: { v: { two: { ok: 1, say: ['l10-metoo'] }, one: { say: ['l10-two1'], mood: 'happy' }, again: { say: ['what'], mood: 'puzzled' } }, wang: 1, quiet: 1, mood: 'happy' } } },

      { id: 'tasty', part: 1, task: 'Answer him.', ask: [['l10-tasty']], good: ['很好吃！', '非常好吃！', '好吃！'], tiles: ['很', '非常', '好吃', '不', '太', '了', '我', '喜欢', '是'],
        r: { '很好吃|非常好吃|好吃|太好吃了|是很好吃|是好吃|很好吃我喜欢|非常好吃我喜欢|好吃我喜欢|我喜欢|我很喜欢|我非常喜欢|太好吃了我喜欢': { ok: 1, say: ['l10-very'], tray: ['i10-plate'] }, '不好吃|我不喜欢|不好吃我不喜欢|不太好吃|不是很好吃': { ok: 1, say: ['l10-poor'], tray: ['i10-plate'] } } },

      { id: 'pay', part: 4, task: 'You’ve finished. Ask how much it is.', ask: [[]], good: ['多少钱？'], tiles: ['多少', '钱', '几', '个', '块', '是', '我'],
        r: { '多少钱|是多少钱': { ok: 1, any: [['l10-p6', 'l10-mine'], ['l10-p7', 'l10-mine'], ['l10-p8', 'l10-mine']] }, '几块|几块钱|多少|是多少': { ok: 1, any: [['l10-p6', 'l10-mine'], ['l10-p7', 'l10-mine'], ['l10-p8', 'l10-mine']] }, '几个|多少个': { say: ['l10-two'], mood: 'puzzled' } } },

      { id: 'bye', part: 4, task: 'He’s pushed your money away. Thank him, and say goodbye.', ask: [[]], good: ['谢谢！再见！', '谢谢！'], tiles: ['谢谢', '再见', '你', '早上', '好', '不要', '对不起'],
        r: { '谢谢再见|谢谢你再见|谢谢|谢谢你|再见谢谢|再见谢谢你': { ok: 1, say: ['l10-welcome'] }, '再见': { mood: 'wait' }, '早上好': { say: ['l10-morning'], mood: 'puzzled' } } }
    ].map(FILL),
    says: { 'l10-morning': 'Good morning!', 'l10-mwang': 'Good morning, Wang Lan!', 'l10-notwang': 'Yes, yes! You’re not Wang Lan!', 'l10-notwang2': 'No, no! You’re not Wang Lan!', 'l10-eat': 'Let’s have breakfast.', 'l10-menu': 'There are buns, eggs and fruit.', 'l10-nobuns': 'There are eggs, and fruit too.', 'l10-hasbuns': 'There are buns, and noodles too.', 'l10-likebun': 'Do you like buns?', 'l10-metoo': 'I like buns too!', 'l10-likeegg': 'You like eggs, right?', 'l10-likefruit': 'You like fruit, right?', 'l10-likenoodle': 'You like noodles, right?', 'l10-okno': 'OK, no eggs!', 'l10-idont': 'I don’t like eggs.', 'l10-bigq': 'Do you want big buns?', 'l10-big2q': 'Do you want big ones?', 'l10-all': 'OK, buns for both of us!', 'l10-howmany': 'How many do you want?', 'l10-twook': 'OK, two big buns!', 'l10-oneq': 'One?', 'l10-threeq': 'Three?', 'l10-okegg': 'OK, eggs!', 'l10-okfruit': 'OK, fruit!', 'l10-oknoodle': 'OK, noodles!', 'l10-youregg': 'Your eggs!', 'l10-yourfruit': 'Your fruit!', 'l10-yournoodle': 'Your noodles!', 'l10-yourbun': 'Your buns!', 'l10-want': 'Sorry! What do you want?', 'l10-sorrytwo': 'Sorry! Two!', 'l10-sorrybig': 'Sorry! OK, big buns!', 'l10-two': 'That’s two!', 'l10-two1': 'That is a big bun!', 'l10-whatlike': 'What do you like?', 'l10-tasty': 'Is it good?', 'l10-very': 'It’s delicious!', 'l10-poor': 'It’s not good? I like it!', 'l10-p6': 'Six kuai.', 'l10-p7': 'Seven kuai.', 'l10-p8': 'Eight kuai.', 'l10-mine': 'No, no! I don’t want your money!', 'l10-welcome': 'You’re welcome!', 'l10-bye': 'Goodbye!', 'l10-hotel': 'Is your hotel good? How many days?', 'l10-three': 'Three days! Good!', 'l10-notspicy': 'Not spicy, and very good!', 'l10-dumplings': 'The dumplings are eight kuai.' },
    en: Object.assign(en, { '早上好': 'Good morning', '你好早上好': 'Hello, good morning', '好有什么': 'OK. What is there?', '有什么': 'What is there?', '早上好有什么': 'Good morning. What is there?', '早上好有什么吃的': 'Good morning. What is there to eat?', '好有什么吃的': 'OK. What is there to eat?', '有什么吃的': 'What is there to eat?', '好我们吃什么': 'OK. What shall we eat?', '我们吃什么': 'What shall we eat?', '吃什么': 'Eat what?', '有包子吗': 'Are there any buns?', '好有包子吗': 'OK. Are there any buns?', '有包子': 'There are buns', '好有包子': 'OK, there are buns',
      '我喜欢包子': 'I like buns', '我不喜欢鸡蛋': 'I don’t like eggs', '不是我喜欢包子': 'No, I like buns', '我喜欢大包子': 'I like big buns', '我要两个大包子': 'I want two big buns', '我不要这个': 'I don’t want this', '我喜欢吃大包子': 'I like eating big buns', '我喜欢吃包子': 'I like eating buns', '面条儿辣吗': 'Are the noodles spicy?', '这个面条儿辣吗': 'Are these noodles spicy?', '饺子多少钱': 'How much are the dumplings?', '这个饺子多少钱': 'How much are these dumplings?', '六七八': 'Six, seven, eight',
      '请再说一遍慢一点儿': 'Please say it again, a bit slower', '再说一遍慢一点儿': 'Say it again, a bit slower', '请慢一点儿再说一遍': 'A bit slower, please. Say it again', '慢一点儿再说一遍': 'A bit slower. Say it again', '再说一遍请慢一点儿': 'Say it again, a bit slower, please',
      '早上好我不是王兰': 'Good morning. I’m not Wang Lan!', '你好我不是王兰': 'Hello. I’m not Wang Lan!', '是我是王兰': 'Yes, I’m Wang Lan', '早上好我是王兰': 'Good morning. I’m Wang Lan',
      '要大的': 'Big ones', '我要大的': 'I want big ones', '大的': 'Big ones', '我喜欢大的': 'I like big ones', '是我要大的': 'Yes, I want big ones', '是要大的': 'Yes, big ones', '要': 'Yes, I do', '不要大的': 'Not big ones', '我不要大的': 'I don’t want big ones', '喜欢': 'Yes, I do', '我喜欢': 'I like it', '是我喜欢': 'Yes, I like it', '不要': 'No, I don’t want that',
      '很好吃': 'Very good', '非常好吃': 'Delicious', '好吃': 'It’s good', '太好吃了': 'So good!', '是很好吃': 'Yes, very good', '是好吃': 'Yes, it’s good', '很好吃我喜欢': 'Very good. I like it', '非常好吃我喜欢': 'Delicious. I like it', '好吃我喜欢': 'It’s good. I like it', '太好吃了我喜欢': 'So good! I like it', '我很喜欢': 'I like it a lot', '我非常喜欢': 'I really like it', '不好吃': 'Not good', '不好吃我不喜欢': 'Not good. I don’t like it', '不太好吃': 'Not that good', '不是很好吃': 'It’s not very good',
      '多少钱': 'How much is it?', '是多少钱': 'How much is it?', '几块': 'How many kuai?', '几块钱': 'How many kuai?', '多少': 'How much?', '是多少': 'How much is it?', '几个': 'How many?', '多少个': 'How many of them?', '谢谢再见': 'Thank you, goodbye' }),
    clips: Object.fromEntries(Object.entries({
      'l10-morning': '早上好！', 'l10-morning-s': '早上好！', 'l10-mwang': '早上好，王兰！', 'l10-notwang': '是，是！你不是王兰！', 'l10-notwang2': '不是，不是！你不是王兰！', 'l10-eat': '我们吃早饭吧！', 'l10-menu': '有包子，有鸡蛋，也有水果。', 'l10-nobuns': '有鸡蛋，也有水果。', 'l10-hasbuns': '有包子，也有面条儿。', 'l10-likebun-s': '你喜欢包子吗？', 'l10-metoo': '我也喜欢包子！', 'l10-likeegg': '你喜欢鸡蛋，是吗？', 'l10-likefruit': '你喜欢水果，是吗？', 'l10-likenoodle': '你喜欢面条儿，是吗？', 'l10-okno': '好，不要鸡蛋！', 'l10-idont': '我不喜欢鸡蛋。', 'l10-bigq-s': '要大包子吗？', 'l10-big2q': '要大的吗？', 'l10-all': '好，我们都吃包子！', 'l10-howmany': '要几个？', 'l10-twook': '好，两个大包子！', 'l10-oneq': '一个吗？', 'l10-threeq': '三个吗？', 'l10-okegg': '好，鸡蛋！', 'l10-okfruit': '好，水果！', 'l10-oknoodle': '好，面条儿！', 'l10-youregg': '你的鸡蛋！', 'l10-youregg-s': '你的鸡蛋！', 'l10-yourfruit': '你的水果！', 'l10-yournoodle': '你的面条儿！', 'l10-yourbun': '你的包子！', 'l10-want': '对不起！你要什么？', 'l10-sorrytwo': '对不起！两个！', 'l10-sorrybig': '对不起！好，大包子！', 'l10-two': '这是两个！', 'l10-two1': '这是大包子！', 'l10-whatlike': '你喜欢什么？', 'l10-tasty': '好吃吗？', 'l10-very': '非常好吃！', 'l10-poor': '不好吃吗？我喜欢！', 'l10-p6': '六块。', 'l10-p7': '七块。', 'l10-p8': '八块。', 'l10-mine': '不要，不要！我不要你的钱！', 'l10-welcome': '不客气！', 'l10-bye': '再见！', 'l10-hotel': '你的饭店好吗？几天？', 'l10-three': '三天！好！', 'l10-notspicy': '不辣，很好吃！', 'l10-dumplings': '饺子八块。'
    }).map(([k, t]) => [k, { t, m: ({"l10-morning": "032233222000", "l10-morning-s": "0033320322222222000", "l10-mwang": "00332232022000222220000", "l10-notwang": "0033200003200000202202220220000", "l10-notwang2": "02332320002222320000002202223222220000", "l10-eat": "023220232222022220000", "l10-menu": "0232332222000220223200000023220022220000", "l10-nobuns": "023222232000023220022022000", "l10-hasbuns": "0232332222000232222220222000", "l10-likebun-s": "023322220330333222222000", "l10-metoo": "023333002022022202000", "l10-likeegg": "02332223202333200002322200", "l10-likefruit": "023222232033232000023222000", "l10-likenoodle": "023222232232222200002322000", "l10-okno": "0023320003332222220000", "l10-idont": "02332320202202222000", "l10-bigq-s": "0033223222332220200000", "l10-big2q": "003322222222000", "l10-all": "002332002322032022232222000", "l10-howmany": "233222232000", "l10-twook": "0023320023202232022222000", "l10-oneq": "02223220000", "l10-threeq": "02322222000", "l10-okegg": "00233200222320000", "l10-okfruit": "002332000232322000", "l10-oknoodle": "0023220023202222200", "l10-youregg": "0032322222220000", "l10-youregg-s": "02333023233200000", "l10-yourfruit": "0032320332322000", "l10-yournoodle": "00323233202222000", "l10-yourbun": "0233323332222000", "l10-want": "02322222220000022320222000", "l10-sorrytwo": "02330222220002220022000", "l10-sorrybig": "0232222220000022000022222202000", "l10-two": "0033232200222000", "l10-two1": "0033020322222222000", "l10-whatlike": "023322203302232000", "l10-tasty": "003203332000", "l10-very": "023222220200222000", "l10-poor": "023222023220000002332220220000", "l10-p6": "0330232000", "l10-p7": "0232320000", "l10-p8": "033233200", "l10-mine": "023333200023332000002223322002222000", "l10-welcome": "23233222000", "l10-bye": "032032000", "l10-hotel": "0232323322320222200000022022000", "l10-three": "00332033200000222000", "l10-notspicy": "0233320000222220022200", "l10-dumplings": "02332020220222000"})[k] || '' }]))
  };
})();
