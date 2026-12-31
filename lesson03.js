// Lesson 03: Sorry, say that again? Same shape as lesson01.js, with someone new: the desk woman.
// Clips ending -f are far too fast, on purpose. Clips ending -s are slow.
(window.LESSONS = window.LESSONS || {})['03'] = {
  // for the notebook: word, pinyin, English, 1 if you say it (not just understand it)
  words: [['对不起', 'duìbuqǐ', 'sorry', 1], ['请', 'qǐng', 'please', 1], ['再', 'zài', 'again', 1], ['说', 'shuō', 'to say, to speak', 1], ['一遍', 'yí biàn', 'one time through', 1], ['慢', 'màn', 'slow', 1], ['一点儿', 'yìdiǎnr', 'a bit', 1], ['会', 'huì', 'can', 1], ['不会', 'bú huì', 'can’t', 1], ['中文', 'Zhōngwén', 'Chinese', 1], ['谢谢', 'xièxie', 'thank you', 1], ['没关系', 'méi guānxi', 'no problem']],
  id: '03', title: 'Sorry, say that again?', country: 1,
  can: 'Get someone to repeat or slow down when you can’t follow, say you speak a little Chinese, and say thank you.',
  icon: '<svg width="42" height="42" viewBox="0 0 48 48" fill="none" stroke="#ffd0a0" stroke-width="2.6" stroke-linejoin="round" aria-hidden="true"><path fill="#ffd0a0" fill-opacity=".24" d="M5 12l12-5 14 5 12-5v29l-12 5-14-5-12 5z"/><path d="M17 7v29M31 12v29"/></svg>',
  bg: 'bg3.jpg', bgAlt: 'An airport information desk in the evening', glass: 'glass3.png', dusk: .02,
  view: { s: 1.05, w: 1.23, q: 1, ar: .36165, up: .09178, back: .50102, old: [0, -.04608, 1] }, // Jake's sizes, 31 December: him or her, and the picture's width in screens. The rest is explained above fit() in lesson.html
  who: { she: 1, img: 'dw-', alt: 'The woman at the desk, in a green blazer and a mustard scarf', voice: 'd-', under: 16, lean: 1.06, e: [138, 75, 116, 61], m: [156, 142, 78, 44], desk: 'desk3.webp', back: 1180 / 1688, cross: 345 },
  scene: { arrive: [['jet', 'land']], meet: [['jet', 'climb']], cut: [[], [['jet', 'climb']], [['jet', 'land']], [['jet', 'climb']], [['jet', 'land']], [['jet', 'climb']]] },
  sky: { land: { w: 60, from: [470, 640], to: [800, 850], a: 14, ms: 9000 }, climb: { w: 46, from: [800, 800], to: [460, 560], a: 17, flip: 1, ms: 10000 } },
  fin: ['d-cando', 'd-cando'],
  txt: { met: 'You lost her, and you got her back.', silent: '' },
  arrive: [['Li Ming has gone to find a taxi.', 2500], ['You wait by the information desk. It’s getting late.', 3000], ['The woman behind it has some questions. She talks fast.', 3400]],
  parts: [
    { t: 'Say that again', beats: [
      { k: 'tap', c: 'd-where-f', hide: 1, n: 'That was far too fast. Start with sorry. Tap it as you say it.', line: ['对不起'], then: 'd-ok', tg: ['no problem'], tn: '没关系 is the answer to sorry: no problem.' },
      { k: 'tap', c: 'd-again-s', g: ['please', 'again', 'say', 'one time'], n: 'This is how you ask to hear it again. Try it.', line: ['请', '再', '说', '一遍'], then: 'd-where', tn: 'You knew that one. It was just fast.' },
      { k: 'fill', c: 'd-name-f', hide: 1, n: 'Too fast again. Say sorry, and ask to hear it again.', ok: ['对不起', '请', '再', '说', '一遍'], tiles: ['一遍', '说', '对不起', '叫', '再', '请'], then: 'd-name' },
      { k: 'ear', n: 'Full speed, but you know both of these. Which is it?', o: ['Where I’m from', 'My name'], r: [['d-where-f', 0], ['d-name-f', 1], ['d-name-f', 1], ['d-where-f', 0]] } ] },
    { t: 'Slower, please', beats: [
      { k: 'tap', c: 'd-slow-s', g: ['please', 'say', 'slow', 'a bit'], n: '慢 is slow. This gets you the same words at a kinder speed.', line: ['请', '说', '慢', '一点儿'], then: 'd-where-s' },
      { k: 'fill', c: 'd-cnne-f', hide: 1, n: 'Ask her to say it more slowly.', ok: ['请', '说', '慢', '一点儿'], tiles: ['慢', '再', '一点儿', '请', '说', '一遍'], then: 'd-cnne-s' },
      { k: 'fill', c: 'd-cnne-s', hide: 1, n: 'Now you can follow her. Answer.', ok: ['我', '是', '{C}', '人'], tiles: ['人', '我', '{C}', '叫', '是', '你'], then: 'd-thx' },
      { k: 'ear', n: 'She can ask you too. What does she want?', o: ['Say it again', 'Say it slower'], r: [['d-again', 0], ['d-slow', 1], ['d-slow', 1], ['d-again', 0]] } ] },
    { t: 'A little Chinese', beats: [
      { k: 'tap', c: 'd-zh-s', g: ['you', 'can', 'speak', 'Chinese', '?'], n: '会 is can, for things you’ve learned. Tell her: I can speak a little.', line: ['我', '会', '说', '一点儿'], then: 'd-cando', tn: '“You speak Chinese!”' },
      { k: 'swap', n: 'What if you’d rather not? Tap 会 to make it can’t.', line: ['我', '会', '说', '中文'], to: { 1: '不会' }, say: 'Tell her you don’t speak Chinese.', then: 'd-cando', tn: 'She has a point. You just said it in Chinese.' },
      { k: 'fill', c: 'd-hizh', hide: 1, n: 'Answer her: you speak a little Chinese.', ok: ['我', '会', '说', '一点儿', '中文'], tiles: ['中文', '一点儿', '不会', '我', '说', '会'], then: 'd-cando' },
      { k: 'ear', n: 'Is she asking you or telling you? Listen for 吗.', o: ['Asking', 'Telling'], r: [['d-cando', 1], ['d-zh', 0], ['d-zh', 0], ['d-cando', 1]] } ] },
    { t: 'Thank you', beats: [
      { k: 'tap', c: 'd-thx', g: ['good', 'thank you'], n: '谢谢 is thank you. Say it back to her.', line: ['谢谢'], then: 'd-glad' },
      { k: 'fill', c: 'd-glad', hide: 1, n: 'Thank her, and say you’re glad too.', ok: ['谢谢', '我', '也', '很', '高兴'], tiles: ['也', '高兴', '谢谢', '你', '很', '我'] },
      { k: 'ear', n: 'Which one is it?', o: ['Thank you', 'No problem'], r: [['d-ok', 1], ['d-thx', 0], ['d-ok', 1]] } ] },
    { t: 'From memory', again: 1, beats: [
      { k: 'free', n: 'Say sorry, and ask her to say it again.', ok: ['对不起请再说一遍'], tiles: ['请', '一遍', '慢', '对不起', '说', '再'], then: 'd-name' },
      { k: 'free', n: 'Ask her to speak more slowly.', ok: ['请说慢一点儿', '请慢一点儿说', '请慢一点儿'], tiles: ['慢', '说', '再', '请', '一点儿', '会'], then: 'd-where-s' },
      { k: 'free', n: 'Tell her you speak a little Chinese.', ok: ['我会说一点儿中文', '我会说一点儿', '会说一点儿', '会说一点儿中文'], tiles: ['说', '中文', '不会', '一点儿', '我', '会', '是'], then: 'd-cando' },
      { k: 'free', n: 'Tell her where you’re from, then ask her back.', ok: ['我是{C}人你呢'], tiles: ['呢', '{C}', '我', '吗', '是', '你', '人'], then: 'd-cn' },
      { k: 'free', n: 'Say thank you, and that you’re glad too.', ok: ['谢谢我也很高兴'], tiles: ['很', '谢谢', '我', '是', '高兴', '也'] } ] },
    { t: 'At the desk', meet: 1, go: 'Go up to her', intro: 'Now for real. When she’s too fast, stop her and ask. If you did catch it, just answer.' }
  ],
  tone: { '对不起': [4, 0, 3], '请': [3], '再': [4], '说': [1], '一遍': [2, 4], '一点儿': [4, 3], '慢': [4], '会': [4], '不会': [2, 4], '中文': [1, 2], '谢谢': [4, 0], '没关系': [2, 1, 0] },
  gl: { '对不起': 'sorry', '请': 'please', '再': 'again', '说': 'say or speak', '一遍': 'one time', '一点儿': 'a bit', '慢': 'slow', '会': 'can', '不会': 'can’t', '中文': 'Chinese', '谢谢': 'thank you' },
  why: { '请说再一遍': '再 comes before 说.', '请说一遍再': '再 comes before 说.', '对不起请说再一遍': '再 comes before 说.', '请慢说一点儿': '慢 and 一点儿 stay together.', '请一点儿慢说': '一点儿 comes after 慢.', '请说一点儿慢': '一点儿 comes after 慢.', '我说会一点儿': '会 comes before 说.', '我说会中文': '会 comes before 说.', '我是会说中文': 'There’s no 是 before 会.', '我会说中文一点儿': '一点儿 comes before 中文.', '会说中文一点儿': '一点儿 comes before 中文.' },
  turns: [
    { id: 'zh', part: 2, task: 'Answer her.', ask: [['d-hizh']], good: ['会说一点儿。', '我会说一点儿中文。'], tiles: ['我', '你', '会', '不会', '说', '一点儿', '中文', '是'],
      r: { '会说一点儿|我会说一点儿|会说一点儿中文|我会说一点儿中文|会|我会|会说|我会说|我会说中文|会说中文|会一点儿|我会一点儿': { ok: 1, say: ['d-ok'] }, '不会|我不会说中文|不会说中文|我不会|不会说|我不会说': { ok: 1, say: ['d-cando'] }, '是': { say: ['d-what'], mood: 'puzzled' } } },

    { id: 'fast', part: 0, task: 'Answer her, or stop her.', v: {
        where: { ask: [['d-where-f']], good: ['对不起，请再说一遍。', '请说慢一点儿。'] },
        cnne: { ask: [['d-cnne-f']], good: ['对不起，请说慢一点儿。', '请再说一遍。'] },
        whereS: { later: 1, ask: [['d-okwhere-s']], good: ['我是{C}人。'], tiles: ['我', '你', '是', '{C}', '人', '叫', '{N}', '呢'] },
        cnneS: { later: 1, ask: [['d-okcnne-s']], good: ['我是{C}人。'], tiles: ['我', '你', '是', '{C}', '人', '叫', '{N}', '呢'] } },
      tiles: ['对不起', '请', '再', '说', '一遍', '慢', '一点儿', '我', '是', '{C}', '人'],
      r: { '对不起请再说一遍|请再说一遍|再说一遍|对不起再说一遍|请说慢一点儿|对不起请说慢一点儿|说慢一点儿|慢一点儿|请慢一点儿|请慢一点儿说|对不起请慢一点儿|对不起请慢一点儿说|请再说慢一点儿': { v: { where: { ok: 1, then: 'whereS' }, cnne: { ok: 1, then: 'cnneS' } }, say: ['d-what'], mood: 'puzzled' },
        '我是{C}人': { ok: 1, say: ['d-thx'] }, '我是{C}人你呢': { ok: 1, say: ['d-cn'] }, '对不起': { say: ['d-ok'] },
        '我叫{N}|我是{N}': { say: ['d-what'], mood: 'puzzled' } } },

    { id: 'fast2', part: 1, task: 'Answer her, or stop her.', v: {
        name: { ask: [['d-name-f']], good: ['对不起，请说慢一点儿。', '请再说一遍。'] },
        nameS: { later: 1, ask: [['d-okname-s']], good: ['我叫{N}。', '我是{N}。'], tiles: ['我', '你', '是', '{C}', '人', '叫', '{N}', '呢'] } },
      tiles: ['对不起', '请', '再', '说', '一遍', '慢', '一点儿', '我', '叫', '{N}', '是'],
      r: { '对不起请再说一遍|请再说一遍|再说一遍|对不起再说一遍|请说慢一点儿|对不起请说慢一点儿|说慢一点儿|慢一点儿|请慢一点儿|请慢一点儿说|对不起请慢一点儿|对不起请慢一点儿说|请再说慢一点儿': { v: { name: { ok: 1, then: 'nameS' } }, say: ['d-what'], mood: 'puzzled' },
        '我叫{N}|我是{N}|我叫{N}你呢|我是{N}你呢': { ok: 1, say: ['name!'] }, '对不起': { say: ['d-ok'] }, '我是{C}人': { say: ['d-what'], mood: 'puzzled' } } },

    { id: 'glad', part: 3, task: 'Answer her.', ask: [['d-glad']], good: ['谢谢，我也很高兴。', '我也很高兴。'], tiles: ['谢谢', '我', '你', '也', '很', '高兴', '是', '对不起'],
      r: { '谢谢我也很高兴|我也很高兴|谢谢|谢谢你|谢谢你我也很高兴|我很高兴|谢谢我很高兴|谢谢你我很高兴': { ok: 1 }, '对不起': { say: ['d-ok'], mood: 'puzzled' } } }
  ],
  says: { 'd-hi': 'Hello!', 'd-hi2': 'Hello, hello!', 'd-hizh': 'Hello! Do you speak Chinese?', 'd-zh': 'Do you speak Chinese?', 'd-cando': 'You speak Chinese!', 'd-where': 'Where are you from?', 'd-where-f': 'Where are you from?', 'd-name': 'What’s your name?', 'd-name-f': 'What’s your name?', 'd-cnne': 'I’m Chinese. And you?', 'd-cnne-f': 'I’m Chinese. And you?', 'd-cn': 'I’m Chinese.', 'd-ok': 'No problem!', 'd-okwhere': 'No problem! Where are you from?', 'd-okname': 'No problem! What’s your name?', 'd-okcnne': 'No problem! I’m Chinese. And you?', 'd-again': 'Please say it again.', 'd-slow': 'Please say it a bit slower.', 'd-thx': 'Good, thank you!', 'd-what': 'What?', 'd-glad': 'I’m very glad to meet you!', 'd-n-jake': 'Hello, {N}!', 'd-n-mark': 'Hello, {N}!', 'd-n-anna': 'Hello, {N}!', 'd-n-tom': 'Hello, {N}!', 'd-n-emma': 'Hello, {N}!', 'd-n-lisa': 'Hello, {N}!' },
  en: { '对不起': 'Sorry', '对不起请再说一遍': 'Sorry, please say it again', '请再说一遍': 'Please say it again', '再说一遍': 'Say it again', '对不起再说一遍': 'Sorry, say it again', '请说慢一点儿': 'Please say it a bit slower', '对不起请说慢一点儿': 'Sorry, please say it a bit slower', '说慢一点儿': 'Say it a bit slower', '慢一点儿': 'A bit slower', '请慢一点儿': 'A bit slower, please', '请慢一点儿说': 'Please speak a bit slower', '对不起请慢一点儿': 'Sorry, a bit slower, please', '对不起请慢一点儿说': 'Sorry, please speak a bit slower', '请再说慢一点儿': 'Please say it slower still',
    '我会说一点儿中文': 'I speak a little Chinese', '我会说一点儿': 'I speak a little', '会说一点儿': 'I speak a little', '会说一点儿中文': 'I speak a little Chinese', '会': 'Yes, I can', '我会': 'I can', '会说': 'I can speak it', '我会说': 'I can speak it', '我会说中文': 'I speak Chinese', '会说中文': 'I speak Chinese', '会一点儿': 'I can, a little', '我会一点儿': 'I can, a little', '不会': 'No, I can’t', '我不会': 'I can’t', '不会说': 'I can’t speak it', '我不会说': 'I can’t speak it', '我不会说中文': 'I don’t speak Chinese', '不会说中文': 'I don’t speak Chinese', '你会说中文': 'You speak Chinese', '你会说一点儿中文': 'You speak a little Chinese', '你会说一点儿': 'You speak a little', '你不会说中文': 'You don’t speak Chinese', '我是中文': 'I am the Chinese language',
    '谢谢': 'Thank you', '谢谢你': 'Thank you', '谢谢我也很高兴': 'Thank you, I’m very glad too', '谢谢你我也很高兴': 'Thank you, I’m very glad too', '谢谢我很高兴': 'Thank you, I’m very glad', '谢谢你我很高兴': 'Thank you, I’m very glad' },
  py: { '对不起': 'duìbuqǐ', '请': 'qǐng', '再': 'zài', '说': 'shuō', '一遍': 'yí biàn', '一点儿': 'yìdiǎnr', '慢': 'màn', '会': 'huì', '不会': 'bú huì', '中文': 'Zhōngwén', '谢谢': 'xièxie', '没关系': 'méi guānxi' },
  clips: {"d-hi2": {"t": "你好，你好！", "m": "0033322320002332222200000"}, "d-hizh": {"t": "你好！你会说中文吗？", "m": "003322320000023033223023222222000"}, "d-zh": {"t": "你会说中文吗？", "m": "0233033223202332222220000"}, "d-cando": {"t": "你会说中文！", "m": "003322322033022222220000"}, "d-where": {"t": "你是哪国人？", "m": "00332223222002322220000"}, "d-name": {"t": "你叫什么名字？", "m": "02332322022333222222000"}, "d-cnne": {"t": "我是中国人，你呢？", "m": "00332220333233222200002322220000"}, "d-cn": {"t": "我是中国人。", "m": "00232222033302222220000"}, "d-ok": {"t": "没关系！", "m": "00333232202220000"}, "d-again": {"t": "请再说一遍。", "m": "0023330332033322223220000"}, "d-slow": {"t": "请说慢一点儿。", "m": "00233202332332223222222000"}, "d-thx": {"t": "好，谢谢！", "m": "00233320000332022220000"}, "d-what": {"t": "什么？", "m": "223233200000"}, "d-glad": {"t": "认识你很高兴！", "m": "002332022023222202220220000"}, "d-n-jake": {"t": "你好，杰克！", "m": "0033322222000222222200000"}, "d-n-mark": {"t": "你好，马克！", "m": "0033302220023220222200000"}, "d-n-anna": {"t": "你好，安娜！", "m": "003332232000232222200000"}, "d-n-tom": {"t": "你好，汤姆！", "m": "0033322322002233322200000"}, "d-n-emma": {"t": "你好，艾玛！", "m": "0033322320002322220200000"}, "d-n-lisa": {"t": "你好，丽莎！", "m": "003332232000232202220000"}, "d-zh-s": {"t": "你会说中文吗？", "m": "002320332023202332222222000000"}, "d-where-s": {"t": "你是哪国人？", "m": "002332222222202232222200000"}, "d-name-s": {"t": "你叫什么名字？", "m": "0023303322022333222202200000"}, "d-cnne-s": {"t": "我是中国人，你呢？", "m": "00232222003330222222000000332222000000"}, "d-okwhere-s": {"t": "没关系！你是哪国人？", "m": "00333223320220000000232233320023322220000"}, "d-okname-s": {"t": "没关系！你叫什么名字？", "m": "0023330332002000000000232332222233222222220000"}, "d-okcnne-s": {"t": "没关系！我是中国人，你呢？", "m": "00333223220220000000032220233222222200000023222220000"}, "d-again-s": {"t": "请再说一遍。", "m": "000233203322023322220322220000"}, "d-slow-s": {"t": "请说慢一点儿。", "m": "00023320233203322023222222200000"}, "d-where-f": {"t": "你是哪国人？", "m": "003233203322000"}, "d-name-f": {"t": "你叫什么名字？", "m": "0223322222220000"}, "d-cnne-f": {"t": "我是中国人，你呢？", "m": "0222233332220023220000"}}
};
