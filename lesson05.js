// Lesson 05: The hotel desk, with the hotel's owner: about 65, looks strict, is kind (Jake, 29 December: not the airport desk woman). Same shape as lesson03.js.
// ROOMS are the numbers you can be given. All are easy to mix up with 235, which is Wang Lan's in Lesson 6, and none has a 1 (said yāo).
// The number turn has one version per room, so the player's own random choice picks it. 'keep' saves which one, for Lesson 6.
(window.LESSONS = window.LESSONS || {})['05'] = (() => {
  const ROOMS = ['245', '234', '253', '325', '352', '435', '523', '532'], D = { 1: '一', 2: '二', 3: '三', 4: '四', 5: '五' }, zh = n => [...n].map(d => D[d]).join('');
  const each = f => Object.fromEntries(ROOMS.flatMap(f));
  const all = []; for (const a of '12345') for (const b of '12345') for (const c of '12345') if (a != b && b != c && a != c) all.push(a + b + c);
  // say the right number and it's right. Say any other and she says no, and tells you again
  const num = Object.fromEntries(all.map(n => [`${zh(n)}号|${zh(n)}|谢谢${zh(n)}号|${zh(n)}号谢谢`, { v: each(k => [[`r${k}`, k == n ? { ok: 1 } : { say: ['h-no', `h-r${k}`], asked: 1, mood: 'puzzled' }], [`r${k}s`, k == n ? { ok: 1 } : { say: ['h-no', `h-r${k}-s`], asked: 1, mood: 'puzzled' }]]) }]));
  const T = ['一', '二', '三', '四', '五', '号', '谢谢', '请', '再', '说', '一遍', '慢', '一点儿'];
  return {
    words: [['有', 'yǒu', 'to have, there is', 1], ['房间', 'fángjiān', 'room', 1], ['天', 'tiān', 'day', 1], ['一', 'yī', 'one', 1], ['一天', 'yì tiān', 'one day', 1], ['二', 'èr', 'two', 1], ['三', 'sān', 'three', 1], ['四', 'sì', 'four', 1], ['五', 'wǔ', 'five', 1], ['号', 'hào', 'number', 1], ['几', 'jǐ', 'how many, which number'], ['的', 'de', '’s, belonging to']],
    id: '05', title: 'The hotel desk',
    can: 'Ask for a room, say how many days, count to five, and catch your room number.',
    icon: '<svg width="42" height="42" viewBox="0 0 48 48" fill="none" stroke="#ffd0a0" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><circle fill="#ffd0a0" fill-opacity=".24" cx="15" cy="24" r="9"/><path d="M24 24h19v7M36 24v5"/></svg>',
    bg: 'bg5.jpg', bgAlt: 'A hotel lobby at night', dusk: 0,
    view: { s: 1, w: 1.06, q: .79487, ar: .31596, up: .26687, back: .60135, old: [-.12903, 0, 1.25806] }, // Jake's sizes, 31 December: him or her, and the picture's width in screens. The rest is explained above fit() in lesson.html
    // back and cross are Lesson 3's desk, to be replaced by the hotel counter's from the pictures chat
    who: { she: 1, img: 'ho-', alt: 'The hotel’s owner, a woman of about 65, behind the counter', voice: 'h-', under: 16, lean: 1.06, head: 97, e: [156, 138, 80, 38], m: [168, 175, 56, 33], desk: 'front5.webp', back: 1180 / 1688, cross: 345 },
    noise: 'lobby',
    scene: { arrive: [], meet: [], cut: [[], [], [], [], [], []] },
    fin: ['h-bye', 'h-bye'],
    txt: { met: 'You’re checked in. Don’t forget your number.', wrong: 'You’re checked in, for the wrong number of days.', fix: 'You’re staying three days. Tell her 不是 next time.', silent: '', believes: 'She believes you. That isn’t how long you’re staying.', still: 'She believes you. That isn’t how long you’re staying.' },
    arrive: [['The China Hotel, at last.', 2400], ['The owner’s still up. She looks you over.', 2800], ['She doesn’t smile.', 2200]],
    parts: [
      { t: 'Is there a room?', beats: [
        { k: 'tap', c: 'h-hello1', g: ['you', 'good'], n: '有 is there is, and 房间 is room. Ask her: is there a room?', line: ['有', '房间', '吗'], q: 1, then: 'h-have', tg: ['there is', 'there is', 'room'], tn: '有 on its own is how you say yes to 有…吗.' },
        { k: 'ear', n: 'Is she asking or telling? Listen for 吗.', o: ['Asking', 'Telling'], r: [['h-have', 1], ['h-haveq', 0], ['h-have', 1], ['h-haveq', 0]] },
        { k: 'fill', c: 'h-hello', hide: 1, n: 'Say hello, and ask if there’s a room.', ok: ['你好', '有', '房间', '吗'], tiles: ['房间', '你好', '是', '吗', '有'], then: 'h-have' } ] },
      { t: 'How many days?', beats: [
        { k: 'tap', c: 'h-count-s', g: ['one', 'two', 'three', 'four', 'five'], n: 'You’ll need numbers. Count with her.', line: ['一', '二', '三', '四', '五'], then: 'h-count' },
        { k: 'ear', n: 'How many days is that?', o: ['Three days', 'Four days'], r: [['h-ok3', 0], ['h-ok4', 1], ['h-4q', 1], ['h-3q', 0]] },
        { k: 'tap', c: 'h-days-s', g: ['how many', 'day', 'one day'], n: '几 is how many, and 天 is day. You’re staying three.', line: ['三', '天'], then: 'h-ok3', tn: '一 changes its tone: yī when you count, but yì tiān for one day.' },
        { k: 'fill', c: 'h-days', hide: 1, n: 'She’s guessing one. Say it’s not one day, it’s three.', ok: ['不是', '一天', '是', '三', '天'], tiles: ['天', '四', '是', '一天', '不是', '三'], then: 'h-ok3' } ] },
      { t: 'Your room number', beats: [
        { k: 'tap', c: 'h-r245-s', g: ['you', '’s', 'room', 'is', 'two', 'four', 'five', 'number'], n: '的 works like ’s, so 您的 is your. Say the number back.', line: ['二', '四', '五', '号'], tn: 'Room numbers go one digit at a time: two, four, five.' },
        { k: 'fill', c: 'h-r352', hide: 1, n: 'New room. Say the number back.', ok: ['三', '五', '二', '号'], tiles: ['二', '号', '五', '四', '三'] },
        { k: 'ear', n: 'Is it room 245, or 253?', o: ['245', '253'], r: [['h-r253', 1], ['h-r245', 0], ['h-r245', 0], ['h-r253', 1]] },
        { k: 'fill', c: 'h-which', n: 'Now she’s asking which number your room is. It’s 245. Say it in full.', g: ['you', '’s', 'room', 'is', 'which', 'number'], ok: ['我', '的', '房间', '是', '二', '四', '五', '号'], tiles: ['五', '是', '我', '号', '二', '房间', '的', '四'], then: 'h-thx' } ] },
      { t: 'Which room?', beats: [
        { k: 'swap', n: 'The door she’s pointing at isn’t yours. Tap 这个 to make it that room.', line: ['是', '这个', '房间'], to: { 1: '那个' }, say: 'It’s that room. Tell her.', then: 'h-okthat' },
        { k: 'fill', c: 'h-name2', hide: 1, n: 'You know this one, with 您 for 你. Answer her.', ok: ['我', '叫', '{N}'], tiles: ['叫', '有', '我', '{N}', '您'], then: 'name!' },
        { k: 'ear', n: 'What does she need?', o: ['My name', 'My room number'], r: [['h-which', 1], ['h-name2', 0], ['h-which', 1], ['h-name2', 0]] } ] },
      { t: 'From memory', again: 1, beats: [
        { k: 'free', n: 'Count to five.', ok: ['一二三四五'], tiles: ['四', '二', '五', '一', '三'] },
        { k: 'free', n: 'Tell her it’s not one day, it’s three.', ok: ['不是一天是三天', '是三天不是一天', '三天不是一天', '不是一天三天'], tiles: ['三', '是', '天', '一天', '不是', '有'], then: 'h-ok3' },
        { k: 'free', n: 'Your room is 325. Tell her the number.', ok: ['三二五号', '三二五'], tiles: ['五', '四', '号', '三', '二', '一'] },
        { k: 'free', n: 'Ask if this is the China Hotel.', ok: ['这是中国饭店吗', '这个是中国饭店吗', '是中国饭店吗'], tiles: ['饭店', '是', '这个', '吗', '中国', '这'], then: 'h-iscn' },
        { k: 'free', n: 'Tell her it’s not this room, it’s that room.', ok: ['不是这个房间是那个房间', '是那个房间不是这个房间', '不是这个是那个房间', '不是这个房间是那个', '不是这个是那个'], tiles: ['那个', '房间', '是', '这个', '不是', '房间'], then: 'h-okthat' },
        { k: 'free', n: 'Thank her, and say goodbye.', ok: ['谢谢再见'], tiles: ['你好', '再见', '再', '谢谢'], then: 'h-bye' } ] },
      { t: 'Checking in', meet: 1, go: 'Go up to her', intro: 'Now for real. You’re staying three days. She’ll tell you your room number once, and you’ll need it in the next lesson.' }
    ],
    tone: { '有': [3], '房间': [2, 1], '天': [1], '一': [1], '一天': [4, 1], '二': [4], '三': [1], '四': [4], '五': [3], '号': [4], '几': [3], '的': [0] },
    gl: { '有': 'have, there is', '房间': 'room', '天': 'day', '一': 'one', '一天': 'one day', '二': 'two', '三': 'three', '四': 'four', '五': 'five', '号': 'number', '几': 'how many', '的': 'the ’s word' },
    why: { '房间有吗': '有 comes before 房间.', '是房间吗': 'That’s “Is it a room?” Use 有 for “is there”.', '二天': 'Two days is 两天. You’ll learn 两 in Lesson 7. You’re staying three.', '号二四五': '号 goes after the number.', '号三二五': '号 goes after the number.', '不是三天是一天': 'Other way round. You’re staying three days.' },
    turns: [
      { id: 'ask', part: 0, task: 'Say hello, and find out if there’s a room.', ask: [['h-hello1'], ['h-hello']], good: ['你好！有房间吗？', '有房间吗？'], tiles: ['你好', '有', '房间', '吗', '这个', '饭店', '我', '是'],
        r: { '有房间吗|你好有房间吗|这个饭店有房间吗|你好这个饭店有房间吗': { ok: 1, say: ['h-have'] }, '你好|是|是我|你好是我': { mood: 'happy' }, '有房间|我有房间|是房间吗|有这个房间吗': { say: ['h-what'], mood: 'puzzled' }, '是饭店吗|是这个饭店吗': { say: ['h-iscn'], mood: 'puzzled' } } },

      { id: 'days', part: 1, task: 'You’re staying three days. Answer her.', v: {
          one: { ask: [['h-days']], good: ['不是一天，是三天。', '三天。', '不是，三天。'] },
          open: { ask: [['h-howmany']], good: ['三天。'] } },
        tiles: ['不是', '是', '一天', '二', '三', '四', '五', '天'],
        r: { '三天|是三天': { ok: 1, say: ['h-ok3'] }, '不是一天是三天|不是三天|不是是三天|不是一天三天|是三天不是一天|三天不是一天': { v: { one: { ok: 1, say: ['h-ok3'] } }, say: ['h-what'], mood: 'puzzled' }, '不是|不是一天': { v: { one: { ok: 1, then: 'open' } }, say: ['h-what'], mood: 'puzzled' },
          '一天|是一天': { say: ['h-ok1'], wang: 1, next: 1, mood: 'happy' }, '是': { v: { one: { say: ['h-ok1'], wang: 1, next: 1, mood: 'happy' } }, say: ['h-what'], mood: 'puzzled' },
          '二天|四天|五天|是四天|是五天': { say: ['h-what', 'h-howmany'], asked: 1, mood: 'puzzled' } } },

      { id: 'name', part: 3, task: 'Answer her.', ask: [['h-name2']], good: ['我叫{N}。', '我是{N}。'], tiles: ['我', '您', '叫', '是', '{N}', '有', '房间', '呢'],
        r: { '我叫{N}|我是{N}': { ok: 1, say: ['name!'] }, '我有房间|有房间': { say: ['h-what'], mood: 'puzzled' }, '您叫{N}|您是{N}': { say: ['h-notme'], mood: 'puzzled' } } },

      { id: 'check', part: 1, task: 'She’s checking your booking. Answer her.', wrong: 'still', v: {
          yes: { ask: [['h-3q']], good: ['是。', '是，三天。'] },
          no: { ask: [['h-4q']], good: ['不是四天，是三天。', '不是，三天。', '不是。'] },
          still: { ask: [['h-1q']], good: ['不是一天，是三天。', '不是，三天。', '不是。'] },
          open: { later: 1, ask: [['h-howmany']], good: ['三天。'] } },
        tiles: ['不是', '是', '一天', '三', '四', '天', '天'],
        r: { '三天|是三天': { ok: 1, say: ['h-ok3'] }, '是': { v: { yes: { ok: 1 }, no: { wang: 1, next: 1, say: ['h-thx'], mood: 'happy' }, still: { wang: 1, next: 1, end: 1, mood: 'happy' } }, say: ['h-what'], mood: 'puzzled' },
          '不是': { v: { no: { ok: 1, then: 'open' }, still: { ok: 1, then: 'open' } }, say: ['h-what', 'h-3q'], asked: 1, mood: 'puzzled' },
          '不是三天|不是是三天': { v: { no: { ok: 1, say: ['h-ok3'] }, still: { ok: 1, say: ['h-ok3'] } }, say: ['h-what', 'h-3q'], asked: 1, mood: 'puzzled' },
          '不是四天是三天|是三天不是四天|三天不是四天|不是四天三天|不是四天': { v: { no: { ok: 1, say: ['h-ok3'] } }, say: ['h-what'], mood: 'puzzled' }, '不是一天是三天|是三天不是一天|三天不是一天|不是一天三天|不是一天': { v: { still: { ok: 1, say: ['h-ok3'] } }, say: ['h-what'], mood: 'puzzled' },
          '四天|是四天|一天|是一天': { wang: 1, next: 1, say: ['h-thx'], mood: 'happy' } } },

      { id: 'room', part: 2, keep: 'hotel', once: 1, task: 'Say your room number back to her.', tiles: T,
        v: each(k => [[`r${k}`, { ask: [[`h-r${k}`]], good: [`${zh(k)}号。`, '请再说一遍。', '请说慢一点儿。'] }], [`r${k}s`, { later: 1, ask: [[`h-r${k}-s`]], good: [`${zh(k)}号。`] }]]),
        r: { ...num, '请再说一遍|再说一遍|请说慢一点儿|说慢一点儿|慢一点儿|请慢一点儿|请慢一点儿说|请再说慢一点儿': { v: each(k => [[`r${k}`, { ok: 1, then: `r${k}s` }], [`r${k}s`, { ok: 1, then: `r${k}s` }]]) }, '谢谢': { mood: 'happy' } } }
    ],
    says: { 'h-hello1': 'Hello!', 'h-what': 'What?', 'h-thx': 'Good, thank you!', 'h-hi2': 'Hello, hello!', ...Object.fromEntries(['jake', 'mark', 'anna', 'tom', 'emma', 'lisa'].map(n => [`h-n-${n}`, 'Hello, {N}!'])), 'h-hello': 'Hello!', 'h-have': 'Yes, there’s a room.', 'h-haveq': 'Do you have a room?', 'h-count': 'One, two, three, four, five.', 'h-days': 'How many days? One?', 'h-howmany': 'How many days?', 'h-ok1': 'OK, one day!', 'h-ok3': 'OK, three days!', 'h-ok4': 'OK, four days!', 'h-1q': 'One day, right?', 'h-3q': 'Three days, right?', 'h-4q': 'Four days, right?', 'h-which': 'What number is your room?', 'h-okthat': 'OK, that room!', 'h-name2': 'What’s your name?', 'h-notme': 'No! What’s your name?', 'h-iscn': 'Yes, this is the China Hotel.', 'h-no': 'No, no!', 'h-bye': 'OK, goodbye!', ...Object.fromEntries(ROOMS.map(n => [`h-r${n}`, `Your room is number ${n}.`])) },
    en: { ...Object.fromEntries(all.flatMap(n => [[zh(n) + '号', `Number ${n}`], [zh(n), n], ['谢谢' + zh(n) + '号', `Thank you. Number ${n}`], [zh(n) + '号谢谢', `Number ${n}, thank you`]])),
      '有房间吗': 'Is there a room?', '你好有房间吗': 'Hello, is there a room?', '这个饭店有房间吗': 'Does this hotel have a room?', '你好这个饭店有房间吗': 'Hello, does this hotel have a room?', '是我': 'It’s me', '你好是我': 'Hello, it’s me', '有房间': 'There’s a room', '我有房间': 'I have a room', '是房间吗': 'Is it a room?', '有这个房间吗': 'Does this room exist?',
      '三天': 'Three days', '是三天不是一天': 'It’s three days, not one', '是三天不是四天': 'It’s three days, not four', '是那个房间不是这个房间': 'It’s that room, not this room', '是三天': 'It’s three days', '三天不是一天': 'Three days, not one', '三天不是四天': 'Three days, not four', '不是一天是三天': 'Not one day, three', '不是三天': 'No, three days', '不是是三天': 'No, it’s three days', '不是一天三天': 'Not one day. Three', '不是一天': 'Not one day', '一天': 'One day', '是一天': 'Yes, one day', '四天': 'Four days', '五天': 'Five days', '二天': 'Two days', '是四天': 'It’s four days', '是五天': 'It’s five days', '不是四天是三天': 'Not four days, three', '不是四天三天': 'Not four days. Three', '不是四天': 'Not four days',
      '您叫{N}': 'You’re called {N}', '您是{N}': 'You’re {N}', '我的房间是二四五号': 'My room is number 245', '一二三四五': 'One, two, three, four, five', '不是这个房间是那个房间': 'Not this room, that room', '不是这个是那个房间': 'Not this one, that room', '不是这个房间是那个': 'Not this room, that one', '不是这个房间': 'Not this room', '是那个房间': 'It’s that room', '是这个房间': 'It’s this room',
      '好': 'OK', '好谢谢': 'OK, thank you' },
    py: { '有': 'yǒu', '房间': 'fángjiān', '天': 'tiān', '一': 'yī', '一天': 'yì tiān', '二': 'èr', '三': 'sān', '四': 'sì', '五': 'wǔ', '号': 'hào', '几': 'jǐ', '的': 'de' },
    clips: Object.fromEntries(Object.entries({
      'h-hello1': '您好！', 'h-what': '什么？', 'h-thx': '好，谢谢！', 'h-hi2': '你好，你好！', 'h-n-jake': '你好，杰克！', 'h-n-mark': '你好，马克！', 'h-n-anna': '你好，安娜！', 'h-n-tom': '你好，汤姆！', 'h-n-emma': '你好，艾玛！', 'h-n-lisa': '你好，丽莎！', 'h-hello': '您好！您好！', 'h-have': '有，有房间。', 'h-haveq': '您有房间吗？', 'h-count': '一，二，三，四，五。', 'h-count-s': '一，二，三，四，五。', 'h-days': '几天？一天？', 'h-days-s': '几天？一天？', 'h-howmany': '几天？', 'h-ok1': '好，一天！', 'h-ok3': '好，三天！', 'h-ok4': '好，四天！', 'h-1q': '一天，是吗？', 'h-3q': '三天，是吗？', 'h-4q': '四天，是吗？', 'h-which': '您的房间是几号？', 'h-okthat': '好，那个房间！', 'h-name2': '您叫什么名字？', 'h-notme': '不是！您叫什么名字？', 'h-iscn': '是，这是中国饭店。', 'h-no': '不是，不是！', 'h-bye': '好，再见！',
      ...each(n => [[`h-r${n}`, `您的房间是${zh(n)}号。`], [`h-r${n}-s`, `您的房间是${zh(n)}号。`]])
    }).map(([k, t]) => [k, { t, m: ({"h-hello1": "033322322000", "h-what": "00233322000", "h-thx": "00233220022332022220000", "h-hi2": "023322332002333223222000", "h-n-jake": "023322322002233022322000", "h-n-mark": "023322332002322022322000", "h-n-anna": "023332332000233322220000", "h-n-tom": "023322322002222333222000", "h-n-emma": "0233322322000002333222222000", "h-n-lisa": "023322332000333223222000", "h-hello": "02333233200002333222222000", "h-have": "0033320023202322223222000", "h-haveq": "02333332032222222222000", "h-count": "0233200033222003320002233300022222000", "h-count-s": "02232200033220000033220002223200000232222000", "h-days": "002330233200000332003322000", "h-days-s": "02233302233220000000223330223332000", "h-howmany": "023302332000", "h-ok1": "022332200023332233200", "h-ok3": "00233220022332033320000", "h-ok4": "0023322002232023222000", "h-1q": "023320233200222222222000", "h-3q": "0023220232200222222220000", "h-4q": "0023322332000223323220000", "h-which": "023333223220332002322220232000", "h-okthat": "002332200233230032322332000", "h-name2": "0233223222332333222222000", "h-notme": "00322220000023322322232333222020000", "h-iscn": "0022320002322220233223203320220000", "h-no": "0233223302332223322000", "h-bye": "0023332002332023332000", "h-r245": "02333303332332000223233222233222022000", "h-r245-s": "02333320333223220002232032222223222002320000", "h-r234": "0233330333233200022323332233222230022000", "h-r234-s": "023333203232232200002330332223222222202220000", "h-r253": "02333303332232000223023322222322022000", "h-r253-s": "02333320333223220002230232202222232202220000", "h-r325": "0233330333223200023222332332220232000", "h-r325-s": "0233332033322222000223222332222022200220000", "h-r352": "02333303332232000232233322203220220000", "h-r352-s": "02333320333223220002232223332220222200220000", "h-r435": "02333303332232000023222322333220232000", "h-r435-s": "0233332033322322000022322223222333222003220000", "h-r523": "0233330333223200023322203322332022000", "h-r523-s": "02333320333223220002232222023222232202220000", "h-r532": "02333303332232000233222233203220022000", "h-r532-s": "02333320333223220002232222222322022200220000"})[k] }]))
  };
})();
