// Lesson 05: The hotel desk. The desk woman again, on her night job. Same shape as lesson03.js.
// ROOMS are the numbers you can be given. All are easy to mix up with 235, which is Wang Lan's in Lesson 6, and none has a 1 (said yāo).
// The number turn has one version per room, so the player's own random choice picks it. 'keep' saves which one, for Lesson 6.
(window.LESSONS = window.LESSONS || {})['05'] = (() => {
  const ROOMS = ['245', '234', '253', '325', '352', '435', '523', '532'], D = { 1: '一', 2: '二', 3: '三', 4: '四', 5: '五' }, zh = n => [...n].map(d => D[d]).join('');
  const each = f => Object.fromEntries(ROOMS.flatMap(f));
  const all = []; for (const a of '12345') for (const b of '12345') for (const c of '12345') if (a != b && b != c && a != c) all.push(a + b + c);
  // say the right number and it's right. Say any other and she says no, and tells you again
  const num = Object.fromEntries(all.map(n => [`${zh(n)}号|${zh(n)}|谢谢${zh(n)}号|${zh(n)}号谢谢`, { v: each(k => [[`r${k}`, k == n ? { ok: 1 } : { say: ['d-no', `d-r${k}`], asked: 1, mood: 'puzzled' }], [`r${k}s`, k == n ? { ok: 1 } : { say: ['d-no', `d-r${k}-s`], asked: 1, mood: 'puzzled' }]]) }]));
  const T = ['一', '二', '三', '四', '五', '号', '谢谢', '请', '再', '说', '一遍', '慢', '一点儿'];
  return {
    words: [['有', 'yǒu', 'to have, there is', 1], ['房间', 'fángjiān', 'room', 1], ['天', 'tiān', 'day', 1], ['一', 'yī', 'one', 1], ['一天', 'yì tiān', 'one day', 1], ['二', 'èr', 'two', 1], ['三', 'sān', 'three', 1], ['四', 'sì', 'four', 1], ['五', 'wǔ', 'five', 1], ['号', 'hào', 'number', 1], ['几', 'jǐ', 'how many, which number'], ['的', 'de', '’s, belonging to']],
    id: '05', title: 'The hotel desk',
    can: 'Ask for a room, say how many days, count to five, and catch your room number.',
    icon: '<svg width="42" height="42" viewBox="0 0 48 48" fill="none" stroke="#ffd0a0" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><circle fill="#ffd0a0" fill-opacity=".24" cx="15" cy="24" r="9"/><path d="M24 24h19v7M36 24v5"/></svg>',
    bg: 'bg5.jpg', bgAlt: 'A hotel lobby at night', dusk: 0,
    // back and cross are Lesson 3's desk, to be replaced by the hotel counter's from the pictures chat
    who: { she: 1, img: 'dw-', alt: 'The woman from the airport desk, now behind the hotel counter', voice: 'd-', under: 16, lean: 1.06, e: [138, 75, 116, 61], m: [156, 142, 78, 44], desk: 'front5.png', back: 1180 / 1688, cross: 345 },
    noise: 'lobby',
    uses: ['d-what', 'd-thx', 'd-hi2', 'd-n-jake', 'd-n-mark', 'd-n-anna', 'd-n-tom', 'd-n-emma', 'd-n-lisa'],
    scene: { arrive: [], meet: [], cut: [[], [], [], [], [], []] },
    fin: ['d-bye', 'd-bye'],
    txt: { met: 'You’re checked in. Don’t forget your number.', wrong: 'You’re checked in, for the wrong number of days.', fix: 'You’re staying three days. Tell her 不是 next time.', silent: '', believes: 'She believes you. That isn’t how long you’re staying.', still: 'She believes you. That isn’t how long you’re staying.' },
    arrive: [['The China Hotel, at last.', 2400], ['You know the woman behind the desk.', 2700], ['This is her night job.', 2400]],
    parts: [
      { t: 'Is there a room?', beats: [
        { k: 'tap', c: 'd-you', g: ['hello', 'it’s', 'you'], n: 'She remembers you. 有 is there is, and 房间 is room. Ask her: is there a room?', line: ['有', '房间', '吗'], q: 1, then: 'd-have', tg: ['there is', 'there is', 'room'], tn: '有 on its own is how you say yes to 有…吗.' },
        { k: 'ear', n: 'Is she asking or telling? Listen for 吗.', o: ['Asking', 'Telling'], r: [['d-have', 1], ['d-haveq', 0], ['d-have', 1], ['d-haveq', 0]] },
        { k: 'fill', c: 'd-hello', hide: 1, n: 'Say hello, and ask if there’s a room.', ok: ['你好', '有', '房间', '吗'], tiles: ['房间', '你好', '是', '吗', '有'], then: 'd-have' } ] },
      { t: 'How many days?', beats: [
        { k: 'tap', c: 'd-count-s', g: ['one', 'two', 'three', 'four', 'five'], n: 'You’ll need numbers. Count with her.', line: ['一', '二', '三', '四', '五'], then: 'd-count' },
        { k: 'ear', n: 'How many days is that?', o: ['Three days', 'Four days'], r: [['d-ok3', 0], ['d-ok4', 1], ['d-4q', 1], ['d-3q', 0]] },
        { k: 'tap', c: 'd-days-s', g: ['how many', 'day', 'one day'], n: '几 is how many, and 天 is day. You’re staying three.', line: ['三', '天'], then: 'd-ok3', tn: '一 changes its tone: yī when you count, but yì tiān for one day.' },
        { k: 'fill', c: 'd-days', hide: 1, n: 'She’s guessing one. Say it’s not one day, it’s three.', ok: ['不是', '一天', '是', '三', '天'], tiles: ['天', '四', '是', '一天', '不是', '三'], then: 'd-ok3' } ] },
      { t: 'Your room number', beats: [
        { k: 'tap', c: 'd-r245-s', g: ['you', '’s', 'room', 'is', 'two', 'four', 'five', 'number'], n: '的 works like ’s, so 您的 is your. Say the number back.', line: ['二', '四', '五', '号'], tn: 'Room numbers go one digit at a time: two, four, five.' },
        { k: 'fill', c: 'd-r352', hide: 1, n: 'New room. Say the number back.', ok: ['三', '五', '二', '号'], tiles: ['二', '号', '五', '四', '三'] },
        { k: 'ear', n: 'Is it room 245, or 253?', o: ['245', '253'], r: [['d-r253', 1], ['d-r245', 0], ['d-r245', 0], ['d-r253', 1]] },
        { k: 'fill', c: 'd-which', n: 'Now she’s asking which number your room is. It’s 245. Say it in full.', g: ['you', '’s', 'room', 'is', 'which', 'number'], ok: ['我', '的', '房间', '是', '二', '四', '五', '号'], tiles: ['五', '是', '我', '号', '二', '房间', '的', '四'], then: 'd-thx' } ] },
      { t: 'Which room?', beats: [
        { k: 'swap', n: 'The door she’s pointing at isn’t yours. Tap 这个 to make it that room.', line: ['是', '这个', '房间'], to: { 1: '那个' }, say: 'It’s that room. Tell her.', then: 'd-okthat' },
        { k: 'fill', c: 'd-name2', hide: 1, n: 'She’s being formal tonight. You know this one. Answer her.', ok: ['我', '叫', '{N}'], tiles: ['叫', '有', '我', '{N}', '您'], then: 'name!' },
        { k: 'ear', n: 'What does she need?', o: ['My name', 'My room number'], r: [['d-which', 1], ['d-name2', 0], ['d-which', 1], ['d-name2', 0]] } ] },
      { t: 'From memory', again: 1, beats: [
        { k: 'free', n: 'Count to five.', ok: ['一二三四五'], tiles: ['四', '二', '五', '一', '三'] },
        { k: 'free', n: 'Tell her it’s not one day, it’s three.', ok: ['不是一天是三天', '是三天不是一天', '三天不是一天', '不是一天三天'], tiles: ['三', '是', '天', '一天', '不是', '有'], then: 'd-ok3' },
        { k: 'free', n: 'Your room is 325. Tell her the number.', ok: ['三二五号', '三二五'], tiles: ['五', '四', '号', '三', '二', '一'] },
        { k: 'free', n: 'Ask if this is the China Hotel.', ok: ['这是中国饭店吗', '这个是中国饭店吗', '是中国饭店吗'], tiles: ['饭店', '是', '这个', '吗', '中国', '这'], then: 'd-iscn' },
        { k: 'free', n: 'Tell her it’s not this room, it’s that room.', ok: ['不是这个房间是那个房间', '是那个房间不是这个房间', '不是这个是那个房间', '不是这个房间是那个', '不是这个是那个'], tiles: ['那个', '房间', '是', '这个', '不是', '房间'], then: 'd-okthat' },
        { k: 'free', n: 'Thank her, and say goodbye.', ok: ['谢谢再见'], tiles: ['你好', '再见', '再', '谢谢'], then: 'd-bye' } ] },
      { t: 'Checking in', meet: 1, go: 'Go up to her', intro: 'Now for real. You’re staying three days. She’ll tell you your room number once, and you’ll need it in the next lesson.' }
    ],
    tone: { '有': [3], '房间': [2, 1], '天': [1], '一': [1], '一天': [4, 1], '二': [4], '三': [1], '四': [4], '五': [3], '号': [4], '几': [3], '的': [0] },
    gl: { '有': 'have, there is', '房间': 'room', '天': 'day', '一': 'one', '一天': 'one day', '二': 'two', '三': 'three', '四': 'four', '五': 'five', '号': 'number', '几': 'how many', '的': 'the ’s word' },
    why: { '房间有吗': '有 comes before 房间.', '是房间吗': 'That’s “Is it a room?” Use 有 for “is there”.', '二天': 'Two days is 两天. You’ll learn 两 in Lesson 7. You’re staying three.', '号二四五': '号 goes after the number.', '号三二五': '号 goes after the number.', '不是三天是一天': 'Other way round. You’re staying three days.' },
    turns: [
      { id: 'ask', part: 0, task: 'Say hello, and find out if there’s a room.', ask: [['d-you'], ['d-hello']], good: ['你好！有房间吗？', '有房间吗？'], tiles: ['你好', '有', '房间', '吗', '这个', '饭店', '我', '是'],
        r: { '有房间吗|你好有房间吗|这个饭店有房间吗|你好这个饭店有房间吗': { ok: 1, say: ['d-have'] }, '你好|是|是我|你好是我': { mood: 'happy' }, '有房间|我有房间|是房间吗|有这个房间吗': { say: ['d-what'], mood: 'puzzled' }, '是饭店吗|是这个饭店吗': { say: ['d-iscn'], mood: 'puzzled' } } },

      { id: 'days', part: 1, task: 'You’re staying three days. Answer her.', v: {
          one: { ask: [['d-days']], good: ['不是一天，是三天。', '三天。', '不是，三天。'] },
          open: { ask: [['d-howmany']], good: ['三天。'] } },
        tiles: ['不是', '是', '一天', '二', '三', '四', '五', '天'],
        r: { '三天|是三天': { ok: 1, say: ['d-ok3'] }, '不是一天是三天|不是三天|不是是三天|不是一天三天|是三天不是一天|三天不是一天': { v: { one: { ok: 1, say: ['d-ok3'] } }, say: ['d-what'], mood: 'puzzled' }, '不是|不是一天': { v: { one: { ok: 1, then: 'open' } }, say: ['d-what'], mood: 'puzzled' },
          '一天|是一天': { say: ['d-ok1'], wang: 1, next: 1, mood: 'happy' }, '是': { v: { one: { say: ['d-ok1'], wang: 1, next: 1, mood: 'happy' } }, say: ['d-what'], mood: 'puzzled' },
          '二天|四天|五天|是四天|是五天': { say: ['d-what', 'd-howmany'], asked: 1, mood: 'puzzled' } } },

      { id: 'name', part: 3, task: 'Answer her.', ask: [['d-name2']], good: ['我叫{N}。', '我是{N}。'], tiles: ['我', '您', '叫', '是', '{N}', '有', '房间', '呢'],
        r: { '我叫{N}|我是{N}': { ok: 1, say: ['name!'] }, '我有房间|有房间': { say: ['d-what'], mood: 'puzzled' }, '您叫{N}|您是{N}': { say: ['d-notme'], mood: 'puzzled' } } },

      { id: 'check', part: 1, task: 'She’s checking your booking. Answer her.', wrong: 'still', v: {
          yes: { ask: [['d-3q']], good: ['是。', '是，三天。'] },
          no: { ask: [['d-4q']], good: ['不是四天，是三天。', '不是，三天。', '不是。'] },
          still: { ask: [['d-1q']], good: ['不是一天，是三天。', '不是，三天。', '不是。'] },
          open: { later: 1, ask: [['d-howmany']], good: ['三天。'] } },
        tiles: ['不是', '是', '一天', '三', '四', '天', '天'],
        r: { '三天|是三天': { ok: 1, say: ['d-ok3'] }, '是': { v: { yes: { ok: 1 }, no: { wang: 1, next: 1, say: ['d-thx'], mood: 'happy' }, still: { wang: 1, next: 1, end: 1, mood: 'happy' } }, say: ['d-what'], mood: 'puzzled' },
          '不是': { v: { no: { ok: 1, then: 'open' }, still: { ok: 1, then: 'open' } }, say: ['d-what', 'd-3q'], asked: 1, mood: 'puzzled' },
          '不是三天|不是是三天': { v: { no: { ok: 1, say: ['d-ok3'] }, still: { ok: 1, say: ['d-ok3'] } }, say: ['d-what', 'd-3q'], asked: 1, mood: 'puzzled' },
          '不是四天是三天|是三天不是四天|三天不是四天|不是四天三天|不是四天': { v: { no: { ok: 1, say: ['d-ok3'] } }, say: ['d-what'], mood: 'puzzled' }, '不是一天是三天|是三天不是一天|三天不是一天|不是一天三天|不是一天': { v: { still: { ok: 1, say: ['d-ok3'] } }, say: ['d-what'], mood: 'puzzled' },
          '四天|是四天|一天|是一天': { wang: 1, next: 1, say: ['d-thx'], mood: 'happy' } } },

      { id: 'room', part: 2, keep: 'hotel', once: 1, task: 'Say your room number back to her.', tiles: T,
        v: each(k => [[`r${k}`, { ask: [[`d-r${k}`]], good: [`${zh(k)}号。`, '请再说一遍。', '请说慢一点儿。'] }], [`r${k}s`, { later: 1, ask: [[`d-r${k}-s`]], good: [`${zh(k)}号。`] }]]),
        r: { ...num, '请再说一遍|再说一遍|请说慢一点儿|说慢一点儿|慢一点儿|请慢一点儿|请慢一点儿说|请再说慢一点儿': { v: each(k => [[`r${k}`, { ok: 1, then: `r${k}s` }], [`r${k}s`, { ok: 1, then: `r${k}s` }]]) }, '谢谢': { mood: 'happy' } } }
    ],
    says: { 'd-you': 'Hello! It’s you!', 'd-hello': 'Hello!', 'd-have': 'Yes, there’s a room.', 'd-haveq': 'Do you have a room?', 'd-count': 'One, two, three, four, five.', 'd-days': 'How many days? One?', 'd-howmany': 'How many days?', 'd-ok1': 'OK, one day!', 'd-ok3': 'OK, three days!', 'd-ok4': 'OK, four days!', 'd-1q': 'One day, right?', 'd-3q': 'Three days, right?', 'd-4q': 'Four days, right?', 'd-which': 'What number is your room?', 'd-okthat': 'OK, that room!', 'd-name2': 'What’s your name?', 'd-notme': 'No! What’s your name?', 'd-iscn': 'Yes, this is the China Hotel.', 'd-no': 'No, no!', 'd-bye': 'OK, goodbye!', ...Object.fromEntries(ROOMS.map(n => [`d-r${n}`, `Your room is number ${n}.`])) },
    en: { ...Object.fromEntries(all.flatMap(n => [[zh(n) + '号', `Number ${n}`], [zh(n), n], ['谢谢' + zh(n) + '号', `Thank you. Number ${n}`], [zh(n) + '号谢谢', `Number ${n}, thank you`]])),
      '有房间吗': 'Is there a room?', '你好有房间吗': 'Hello, is there a room?', '这个饭店有房间吗': 'Does this hotel have a room?', '你好这个饭店有房间吗': 'Hello, does this hotel have a room?', '是我': 'It’s me', '你好是我': 'Hello, it’s me', '有房间': 'There’s a room', '我有房间': 'I have a room', '是房间吗': 'Is it a room?', '有这个房间吗': 'Does this room exist?',
      '三天': 'Three days', '是三天不是一天': 'It’s three days, not one', '是三天不是四天': 'It’s three days, not four', '是那个房间不是这个房间': 'It’s that room, not this room', '是三天': 'It’s three days', '三天不是一天': 'Three days, not one', '三天不是四天': 'Three days, not four', '不是一天是三天': 'Not one day, three', '不是三天': 'No, three days', '不是是三天': 'No, it’s three days', '不是一天三天': 'Not one day. Three', '不是一天': 'Not one day', '一天': 'One day', '是一天': 'Yes, one day', '四天': 'Four days', '五天': 'Five days', '二天': 'Two days', '是四天': 'It’s four days', '是五天': 'It’s five days', '不是四天是三天': 'Not four days, three', '不是四天三天': 'Not four days. Three', '不是四天': 'Not four days',
      '您叫{N}': 'You’re called {N}', '您是{N}': 'You’re {N}', '我的房间是二四五号': 'My room is number 245', '一二三四五': 'One, two, three, four, five', '不是这个房间是那个房间': 'Not this room, that room', '不是这个是那个房间': 'Not this one, that room', '不是这个房间是那个': 'Not this room, that one', '不是这个房间': 'Not this room', '是那个房间': 'It’s that room', '是这个房间': 'It’s this room',
      '好': 'OK', '好谢谢': 'OK, thank you' },
    py: { '有': 'yǒu', '房间': 'fángjiān', '天': 'tiān', '一': 'yī', '一天': 'yì tiān', '二': 'èr', '三': 'sān', '四': 'sì', '五': 'wǔ', '号': 'hào', '几': 'jǐ', '的': 'de' },
    clips: Object.fromEntries(Object.entries({
      'd-you': '你好！是你！', 'd-hello': '您好！您好！', 'd-have': '有，有房间。', 'd-haveq': '您有房间吗？', 'd-count': '一，二，三，四，五。', 'd-count-s': '一，二，三，四，五。', 'd-days': '几天？一天？', 'd-days-s': '几天？一天？', 'd-howmany': '几天？', 'd-ok1': '好，一天！', 'd-ok3': '好，三天！', 'd-ok4': '好，四天！', 'd-1q': '一天，是吗？', 'd-3q': '三天，是吗？', 'd-4q': '四天，是吗？', 'd-which': '您的房间是几号？', 'd-okthat': '好，那个房间！', 'd-name2': '您叫什么名字？', 'd-notme': '不是！您叫什么名字？', 'd-iscn': '是，这是中国饭店。', 'd-no': '不是，不是！', 'd-bye': '好，再见！',
      ...each(n => [[`d-r${n}`, `您的房间是${zh(n)}号。`], [`d-r${n}-s`, `您的房间是${zh(n)}号。`]])
    }).map(([k, t]) => [k, { t, m: ({"d-you": "023320322000002322222000", "d-hello": "0233322220000222202220000", "d-have": "003332000232023222222000", "d-haveq": "0233333203232322220000", "d-count": "0233300033220003332000232000222200", "d-count-s": "02333200033220000033320000232000022222000", "d-days": "00232033320000233022222000", "d-days-s": "002320333200000233022222000", "d-howmany": "0332233200", "d-ok1": "002333200232223222000", "d-ok3": "00233320000333023222000", "d-ok4": "0023322000032023222000", "d-1q": "033322322000003322200", "d-3q": "0033322220000023322200", "d-4q": "002322322000002322200", "d-which": "0233332032323220222022022000", "d-okthat": "002332200003333302232222000", "d-name2": "023330322022333222022000", "d-notme": "0233222000000333033202223222022000", "d-iscn": "00233200003222203332320322222000", "d-no": "023323320022202222000", "d-bye": "0023332000333223222000", "d-r245": "0233330223232000232322023220022000", "d-r245-s": "0233332032322320000232232200232200222000", "d-r234": "02333302232320002303320222022022000", "d-r234-s": "023333202232232000023223220222202220220000", "d-r253": "02333302222320000232322220222022000", "d-r253-s": "023333302222032000002322322222022220220000", "d-r325": "0233330223032000022033222222022000", "d-r325-s": "02333330222203200000230033222222200220000", "d-r352": "02333302222320000220233222222022000", "d-r352-s": "0233333022220320000023202333222232202220000", "d-r435": "023333223223220000230232233322022000", "d-r435-s": "02333332032322322000003302320233322003220000", "d-r523": "02333302222320002322222220222020000", "d-r523-s": "023333302222032000002322220322022202220000", "d-r532": "02333302220320000232220320220022000", "d-r532-s": "023333302223032000002322220232022200220000"})[k] }]))
  };
})();
