// Lesson 06, ALONE: The wrong room. No teaching and no new words, so there's one part: the conversation.
// Wang Lan's room is always 235. Yours is the number you were given in Lesson 5 ('pick' reads what 'keep' saved there).
// ROOMS must stay the same as in lesson05.js.
(window.LESSONS = window.LESSONS || {})['06'] = (() => {
  const ROOMS = ['245', '234', '253', '325', '352', '435', '523', '532'], D = { 2: '二', 3: '三', 4: '四', 5: '五' }, zh = n => [...n].map(d => D[d]).join('');
  const each = f => Object.fromEntries(ROOMS.flatMap(f)), both = (k, a, b = a) => [[`r${k}`, a], [`r${k}s`, b]];
  const all = []; for (const a of '2345') for (const b of '2345') for (const c of '2345') if (a != b && b != c && a != c) all.push(a + b + c);
  // your number is right. 235 is hers, and she says so. Anything else isn't on your key
  const num = Object.fromEntries(all.map(n => [`${zh(n)}号|${zh(n)}`, { v: each(k => both(k, k == n ? { ok: 1 } : { say: [n == '235' ? 'w-hers' : 'w-no', 'w-num-s'], asked: 1, mood: 'puzzled' })) }]));
  const STOP = '对不起请再说一遍|请再说一遍|再说一遍|对不起再说一遍|请说慢一点儿|对不起请说慢一点儿|说慢一点儿|慢一点儿|请慢一点儿|请慢一点儿说|对不起请慢一点儿|对不起请慢一点儿说|请再说慢一点儿';
  return {
    words: [], id: '06', title: 'The wrong room', country: 1, alone: 1,
    can: 'Get through a whole conversation with a stranger, using everything so far. No new words, and no help.',
    icon: '<svg width="42" height="42" viewBox="0 0 48 48" fill="none" stroke="#ffd0a0" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path fill="#ffd0a0" fill-opacity=".24" d="M12 43V6h24v37z"/><path d="M6 43h36M30 25h.1"/></svg>',
    bg: 'bg6.jpg', bgAlt: 'A hotel corridor late at night', dusk: 0,
    px: -7.5,
    view: { s: .9, w: 1.24, shut: { w: 1.14 }, q: .95557, ar: .32999, up: .23432, back: .52243, cx: .51215, floor: .64852, grow: .00104988, old: [-.0111, 0, 1.0465] }, // Jake's sizes, 1 January: her, and the picture's width in screens, with the door open and shut. The rest is explained above fit() in lesson.html
    // e, m, under, lean, back and cross are the desk woman's, to be replaced by Wang Lan's from the pictures chat
    who: { she: 1, img: 'wl-', alt: 'A woman in the open doorway', voice: 'w-', under: 16, lean: 1, head: 62, full: ['wl-full.webp', 845, 814.4], shut: 'bg6s.jpg', e: [151, 108, 85, 46], m: [166, 152, 56, 36], desk: 'front6.webp', back: 1180 / 1688, cross: 345 },
    noise: 'corridor',
    scene: { arrive: [], meet: [], cut: [[]] },
    fin: ['w-bye', 'w-bye'],
    txt: { met: 'So that’s Wang Lan. Li Ming waited all evening for her.', wrong: '', fix: '', silent: 'It was your turn to speak.', believes: '', still: '' },
    arrive: [['It’s late. You find your room and try the key.', 3000], ['It doesn’t work. You try it again.', 2700], ['There’s a light on inside.', 2400]],
    parts: [{ t: 'The wrong room', meet: 1, go: 'Knock', intro: 'It’s late, and your key won’t open the door. There’s a light on inside. No new words tonight, and no help. If she’s too fast, you know what to say.' }],
    tone: {}, gl: { '人': 'person' }, why: { '有人': 'That’s “There’s someone here.” Make it a question.' },
    turns: [
      { id: 'knock', part: 0, behind: 1, task: 'Ask if there’s anyone there.', ask: [[]], good: ['有人吗？', '你好！有人吗？'], tiles: ['你好', '有', '人', '吗', '房间', '是', '我'],
        r: { '有人吗|你好有人吗': { ok: 1, say: ['w-someone'] }, '你好': { ok: 1, say: ['w-someone'] }, '有人|有房间吗|你好有房间吗|是我|你好是我|我是人': { say: ['w-what'], mood: 'puzzled' } } },

      { id: 'hers', part: 0, task: 'The door opens, and it’s a stranger. Say sorry, and ask if this is her room.', ask: [['w-hi']], good: ['对不起！这是你的房间吗？', '这是你的房间吗？'], tiles: ['对不起', '这', '这个', '是', '你', '我', '的', '房间', '吗'],
        r: { '对不起这是你的房间吗|这是你的房间吗|对不起这个是你的房间吗|这个是你的房间吗|对不起这个房间是你的吗|这个房间是你的吗|对不起是你的房间吗|是你的房间吗|这是你的吗|对不起这是你的吗|这个是你的吗|对不起这个是你的吗': { ok: 1, say: ['w-mine'] },
          '对不起这是我的房间吗|这是我的房间吗|这个是我的房间吗|对不起这个是我的房间吗|这个房间是我的吗|对不起这个房间是我的吗': { ok: 1, say: ['w-notyours'] },
          '对不起': { say: ['w-ok'] }, '这是我的房间|这个是我的房间|对不起这是我的房间|对不起这个是我的房间|这个房间是我的': { say: ['w-notyours'], mood: 'puzzled' } } },

      { id: 'num', part: 0, pick: 'hotel', task: 'Answer her, or stop her.', tiles: ['二', '三', '四', '五', '号', '对不起', '请', '再', '说', '一遍', '慢', '一点儿'],
        v: each(k => [[`r${k}`, { ask: [['w-num-f']], good: [`${zh(k)}号。`, '对不起，请再说一遍。', '请说慢一点儿。'] }], [`r${k}s`, { later: 1, ask: [['w-num-s']], good: [`${zh(k)}号。`] }]]),
        r: { ...num, [STOP]: { v: each(k => both(k, { ok: 1, then: `r${k}s` })) }, '对不起': { say: ['w-ok'] } } },

      { id: 'that', part: 0, pick: 'hotel', task: 'Answer her.', tiles: ['对不起', '谢谢', '我', '去', '那个', '这个', '房间', '你'],
        v: each(k => [[`r${k}`, { ask: [[`w-that${k}`]], good: ['对不起！我去那个房间。', '谢谢！', '对不起！'] }]]),
        r: { '谢谢|对不起|对不起谢谢|谢谢你|对不起谢谢你|我去那个房间|去那个房间|我去那个|对不起我去那个房间|谢谢我去那个房间|对不起我去那个|谢谢我去那个|谢谢你我去那个房间|对不起谢谢我去那个房间|对不起去那个房间|谢谢去那个房间|去那个|对不起去那个': { ok: 1, say: ['w-ok'] },
          '我去这个房间|去这个房间|我去这个|对不起我去这个房间|谢谢我去这个房间': { say: ['w-notyours'], mood: 'puzzled' } } },

      { id: 'zh', part: 0, task: 'Answer her.', ask: [['w-cando']], good: ['会一点儿。', '我会说一点儿中文。'], tiles: ['我', '你', '会', '不会', '说', '一点儿', '中文', '是'],
        r: { '会说一点儿|我会说一点儿|会说一点儿中文|我会说一点儿中文|会|我会|会说|我会说|我会说中文|会说中文|会一点儿|我会一点儿|会一点儿中文|我会一点儿中文': { ok: 1 }, '不会|我不会说中文|不会说中文|我不会|不会说|我不会说': { ok: 1, say: ['w-cando'] }, '是': { say: ['w-what'], mood: 'puzzled' } } },

      { id: 'name', part: 0, task: 'Answer her.', ask: [['w-name']], good: ['我叫{N}。你呢？', '我叫{N}。', '我是{N}。'], tiles: ['我', '你', '叫', '是', '{N}', '呢', '什么', '名字'],
        r: { '我叫{N}你呢|我是{N}你呢': { ok: 1, knows: 1, say: ['w-iam'] }, '我叫{N}|我是{N}': { ok: 1, say: ['name!'] }, '你呢|你叫什么名字|你叫什么': { knows: 1, say: ['w-iam', 'w-name'], asked: 1 }, '你叫{N}|你是{N}': { say: ['w-notme', 'w-name'], knows: 1, asked: 1, mood: 'puzzled' } } },

      // skipped if you've already asked her
      { id: 'find', part: 0, task: 'She hasn’t told you hers. Find out.', ask: [[]], good: ['你呢？', '你叫什么名字？', '你叫什么？'], tiles: ['你', '我', '叫', '什么', '名字', '呢', '是'],
        r: { '你呢|你叫什么名字|你叫什么': { ok: 1, say: ['w-iam'] }, '我呢|我叫什么|我叫什么名字': { say: ['w-what'], mood: 'puzzled' } } },

      { id: 'from', part: 0, task: 'Answer her.', ask: [['w-where']], good: ['我是{C}人。', '我是{C}人。你呢？'], tiles: ['我', '你', '是', '{C}', '人', '呢', '叫', '{N}'],
        r: { '我是{C}人': { ok: 1 }, '我是{C}人你呢': { ok: 1, say: ['w-cn'] }, '我叫{N}|我是{N}': { say: ['w-what'], mood: 'puzzled' } } },

      { id: 'hotel', part: 0, task: 'Is it any good? Tell her what you think.', ask: [['w-hotelq']], good: ['很好！', '这个饭店很好。', '不好。'], tiles: ['这个', '饭店', '很', '好', '不', '是', '我'],
        r: { '很好|这个饭店很好|好|这个很好|是很好|饭店很好|是饭店很好': { ok: 1, say: ['w-good'] }, '不好|这个不好|这个饭店不好|很不好|这个饭店很不好|不是很好|这个饭店不是很好|饭店不好': { ok: 1, say: ['w-bad'] }, '我很好|我好': { say: ['w-what'], mood: 'puzzled' } } },

      { id: 'glad', part: 0, task: 'Answer her.', ask: [['w-glad']], good: ['我也很高兴。', '我很高兴。'], tiles: ['我', '你', '也', '很', '高兴', '是', '谢谢'],
        r: { '我也很高兴|我很高兴|也很高兴|谢谢我也很高兴|谢谢你我也很高兴|谢谢我很高兴|谢谢你我很高兴': { ok: 1 }, '谢谢|谢谢你': { say: ['w-what'], mood: 'puzzled' } } },

      { id: 'bye', part: 0, task: 'It’s very late. Thank her, and say goodbye.', ask: [[]], good: ['谢谢！再见！', '再见！'], tiles: ['谢谢', '再见', '你', '你好', '对不起', '去', '再'],
        r: { '谢谢再见|谢谢你再见|再见|对不起再见|再见谢谢|再见谢谢你|对不起谢谢再见|对不起谢谢|对不起谢谢你|谢谢|谢谢你': { ok: 1 }, '你好': { say: ['w-what'], mood: 'puzzled' }, '对不起': { say: ['w-ok'] } } }
    ],
    says: { 'w-someone': 'Someone’s in here!', 'w-hi': 'Hello?', 'w-mine': 'Yes, this is my room.', 'w-notyours': 'No! This is my room!', 'w-ok': 'No problem!', 'w-num': 'What number is your room?', 'w-num-f': 'What number is your room?', 'w-hers': 'Number 235 is my room!', 'w-no': 'No, no!', 'w-cando': 'You speak Chinese!', 'w-name': 'What’s your name?', 'w-notme': 'No! I’m called Wang Lan.', 'w-iam': 'I’m called Wang Lan.', 'w-where': 'Where are you from?', 'w-cn': 'I’m Chinese.', 'w-hotelq': 'Is this hotel any good?', 'w-good': 'Yes, very good!', 'w-bad': 'It’s not good?', 'w-glad': 'I’m very glad to meet you!', 'w-bye': 'Goodbye!', 'w-what': 'What?', 'w-hi2': 'Hello, hello!', ...Object.fromEntries(['jake', 'mark', 'anna', 'tom', 'emma', 'lisa'].map(n => [`w-n-${n}`, 'Hello, {N}!'])), ...Object.fromEntries(ROOMS.map(n => [`w-that${n}`, `This is number 235! That one’s ${n}.`])) },
    en: { ...Object.fromEntries(all.flatMap(n => [[zh(n) + '号', `Number ${n}`], [zh(n), n]])),
      '有人吗': 'Is there anyone there?', '你好有人吗': 'Hello, is there anyone there?', '有人': 'There’s someone here', '你好有房间吗': 'Hello, is there a room?', '我是人': 'I’m a person',
      ...Object.fromEntries([['', ''], ['对不起', 'Sorry. ']].flatMap(([z, e]) => [['这是你的房间吗', 'Is this your room?'], ['这个是你的房间吗', 'Is this one your room?'], ['这个房间是你的吗', 'Is this room yours?'], ['是你的房间吗', 'Is it your room?'], ['这是我的房间吗', 'Is this my room?'], ['这个是我的房间吗', 'Is this one my room?'], ['这个房间是我的吗', 'Is this room mine?'], ['这是我的房间', 'This is my room'], ['这个是我的房间', 'This one’s my room'], ['这个房间是我的', 'This room’s mine'], ['我去那个房间', 'I’ll go to that room'], ['我去这个房间', 'I’ll go into this room'], ['我去那个', 'I’ll go to that one'], ['谢谢', 'Thank you'], ['谢谢你', 'Thank you'], ['谢谢我去那个房间', 'Thank you. I’ll go to that room'], ['再见', 'Goodbye'], ['谢谢再见', 'Thank you. Goodbye']].map(([a, b]) => [z + a, e + b]))),
      '去那个房间': 'To that room', '去这个房间': 'Into this room', '谢谢我去那个房间': 'Thank you. I’ll go to that room', '谢谢你我去那个房间': 'Thank you. I’ll go to that room', '谢谢我去那个': 'Thank you. I’ll go to that one', '谢谢我去这个房间': 'Thank you. I’ll go into this room',
      '很好': 'Very good', '是很好': 'Yes, very good', '饭店很好': 'The hotel’s very good', '是饭店很好': 'Yes, the hotel’s very good', '不是很好': 'It’s not very good', '这个饭店不是很好': 'This hotel isn’t very good', '饭店不好': 'The hotel isn’t good', '也很高兴': 'Very glad too', '会一点儿中文': 'I know a little Chinese', '我会一点儿中文': 'I know a little Chinese', '这是你的吗': 'Is this yours?', '对不起这是你的吗': 'Sorry. Is this yours?', '这个是你的吗': 'Is this one yours?', '对不起这个是你的吗': 'Sorry. Is this one yours?', '对不起去那个房间': 'Sorry. To that room', '谢谢去那个房间': 'Thank you. To that room', '去那个': 'To that one', '对不起去那个': 'Sorry. To that one', '这个饭店很好': 'This hotel’s very good', '这个很好': 'This one’s very good', '不好': 'Not good', '这个饭店不好': 'This hotel isn’t good', '这个不好': 'This one isn’t good', '很不好': 'Really not good', '这个饭店很不好': 'This hotel really isn’t good', '我很好': 'I’m very well', '我好': 'I’m well', '谢谢你再见': 'Thank you, goodbye', '再见谢谢你': 'Goodbye, thank you' },
    py: {},
    clips: Object.fromEntries(Object.entries({
      'w-someone': '有人！有人！', 'w-hi': '你好？', 'w-mine': '是，这是我的房间。', 'w-notyours': '不是！这是我的房间！', 'w-ok': '没关系！', 'w-num-f': '你的房间是几号？', 'w-num-s': '你的房间是几号？', 'w-hers': '二三五号是我的房间！', 'w-no': '不是，不是！', 'w-cando': '你会说中文！', 'w-name': '你叫什么名字？', 'w-notme': '不是！我叫王兰。', 'w-iam': '我叫王兰。', 'w-where': '你是哪国人？', 'w-cn': '我是中国人。', 'w-hotelq': '这个饭店好吗？', 'w-good': '是，很好！', 'w-bad': '不好吗？', 'w-glad': '认识你很高兴！', 'w-bye': '再见！', 'w-what': '什么？', 'w-hi2': '你好，你好！', 'w-n-jake': '你好，杰克！', 'w-n-mark': '你好，马克！', 'w-n-anna': '你好，安娜！', 'w-n-tom': '你好，汤姆！', 'w-n-emma': '你好，艾玛！', 'w-n-lisa': '你好，丽莎！',
      ...each(n => [[`w-that${n}`, `这是二三五号！那个是${zh(n)}号。`]])
    }).map(([k, t]) => [k, { t, m: ({"w-someone": "003333320000033232200000", "w-hi": "2332332000", "w-mine": "00023200022222220322222000", "w-notyours": "0222233200002322222332232200", "w-ok": "0033233202222000", "w-num-f": "0223323322233000", "w-num-s": "002233032223220222220332200", "w-hers": "0232232222233222222222222000", "w-no": "023233200002323333000", "w-cando": "02222322323223220000", "w-name": "00222322222222222000", "w-notme": "0222232000022033232232000", "w-iam": "00332332322322000", "w-where": "0022222330232220000", "w-cn": "0033222322332322000", "w-hotelq": "022233033232232222200", "w-good": "00223200032033322000", "w-bad": "023233233222200", "w-glad": "00222222220220330220000", "w-bye": "2322222000", "w-what": "32332000", "w-hi2": "022223332022223222000", "w-n-jake": "0022233200022223220000", "w-n-mark": "0222233300232003320000", "w-n-anna": "022323330003223220000", "w-n-tom": "0222233300023222222000", "w-n-emma": "022323330003322222000", "w-n-lisa": "02232333200332333200", "w-that245": "00222233232222320000003222223302222032000", "w-that234": "00222233032220330000002222223223202222200", "w-that253": "00222233032220330000002322223322032032000", "w-that325": "00222233032220332000002322230323220232000", "w-that352": "00222233232222320000003232222322232232000", "w-that435": "00222232232222320000003222222223222023200", "w-that523": "00222233232222320000003232222232032032000", "w-that532": "00223233032220330000002332222203232022000"})[k] }]))
  };
})();
