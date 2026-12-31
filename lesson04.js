// Lesson 04: The taxi. Same shape as lesson03.js, with the driver.
// He stands outside his taxi: at the airport rank, then outside a hotel. Nobody talks in the car (Jake, 29 December).
// 'at' on a part, a beat or a turn is the place it happens in, one of 'places'. The ride is a silent cutscene whenever the place
// goes from 'rank' to a hotel.
// The joke it runs on: you say 你好 and he hears 你好饭店, the Hello Hotel. Your hotel is 中国饭店, the China Hotel.
// Clips have no mouth movements ("m") until they're recorded. Clips ending -f are far too fast, on purpose. Clips ending -s are slow.
(window.LESSONS = window.LESSONS || {})['04'] = {
  // Small photos for the phone he shows you: file, then left, top and width of the crop, on a 780 x 1688 picture
  pics: { china: ['bg4b.jpg', 75, 420, 230], hello: ['bg4c.jpg', 410, 200, 300] },
  words: [['去', 'qù', 'to go', 1], ['饭店', 'fàndiàn', 'hotel, restaurant', 1], ['这', 'zhè', 'this', 1], ['这个', 'zhège', 'this one', 1], ['那个', 'nàge', 'that one', 1], ['再见', 'zàijiàn', 'goodbye', 1], ['您', 'nín', 'you, politely'], ['哪儿', 'nǎr', 'where'], ['到', 'dào', 'to arrive'], ['了', 'le', 'shows something has happened'], ['不客气', 'bú kèqi', 'you’re welcome']],
  id: '04', title: 'The taxi',
  can: 'Tell a taxi driver where you’re going, put him right when he picks the wrong place, check you’ve arrived, and say goodbye.',
  icon: '<svg width="42" height="42" viewBox="0 0 48 48" fill="none" stroke="#ffd0a0" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path fill="#ffd0a0" fill-opacity=".24" d="M5 33v-8l5-2 5-9h18l5 9 5 2v8z"/><path d="M10 23h28M20 14V9h8v5"/><circle cx="14" cy="34" r="4"/><circle cx="34" cy="34" r="4"/></svg>',
  bg: 'bg4.jpg', bgAlt: 'A line of green taxis outside the airport on a wet night', dusk: 0,
  view: { s: 1.15, w: 1.35, q: 1, ar: .43097, o: .02753, back: .4006, old: [0, .02753, 1] }, // Jake's sizes, 31 December: him or her, and the picture's width in screens. The rest is explained above fit() in lesson.html
  places: { rank: 'bg4.jpg', right: 'bg4b.jpg', wrong: 'bg4c.jpg' },
  // Jake left the backgrounds at the hotels as they were, so their view takes the taxi rank's numbers off again.
  // Outside each hotel: where the picture starts and settles (px sideways), his light, and the taxi: picture, the point it drives to, and its picture from behind
  spots: { right: { view: { w: 0, ar: 0, o: 0, back: 0, old: 0 }, px: [75, -60], light: .88, taxi: ['taxi4b.png', '51.4% 38.4%'] }, wrong: { view: { w: 0, ar: 0, o: 0, back: 0, old: 0 }, px: [-75, 75], light: .88, taxi: ['taxi4c.png', '38.2% 37.9%', 'taxi4c-away.png'] } },
  rides: 'ride4.js',
  // e, m, under, lean, back and cross come from workshop/README.md, 'The driver'. Nothing is drawn over him
  who: { img: 'dr-', alt: 'The taxi driver, standing beside his taxi', voice: 't-', under: 16, lean: 1.06, e: [135, 63, 125, 55], m: [150, 116, 95, 58], back: .4, cross: 92 },
  noise: 'street',
  scene: { arrive: [], meet: [], cut: [[], [], [], [], [], []] },
  fin: ['t-bye', 't-bye'],
  txt: { met: 'You got to the right hotel.', wrong: 'You’re at the Hello Hotel.', fix: 'Next time ask 这是中国饭店吗？ before he drives off.', silent: 'It was your turn to speak.', believes: 'He believes you.', still: 'He’s driven off. This is the Hello Hotel.' },
  arrive: [['Li Ming has found you a taxi.', 2300], ['You’re staying at the China Hotel, 中国饭店.', 3200], ['It’s small and old, with a green door and a red lantern.', 3800, 'right']],
  parts: [
    { t: 'Where to?', at: 'rank', beats: [
      { k: 'tap', c: 't-where-s', g: ['you', 'good', 'go', 'where'], n: '您 is a politer 你. He wants to know where to go. 饭店 is hotel, so tell him: I’m going to the China Hotel.', line: ['我', '去', '中国', '饭店'], then: 't-okcn', tn: '饭店 can mean a restaurant too. In a hotel’s name, it’s the hotel.' },
      { k: 'fill', c: 't-where', hide: 1, n: 'Say hello, then tell him where you’re going.', ok: ['你好', '我', '去', '中国', '饭店'], tiles: ['饭店', '我', '你好', '是', '中国', '去'], then: 't-helloq', tg: ['hello', 'hotel', 'right?'], tn: 'You said 你好, so he thinks you want the Hello Hotel.' },
      { k: 'fill', c: 't-helloq', hide: 1, m: 'puzzled', n: 'Say no, and tell him again.', ok: ['不是', '我', '去', '中国', '饭店'], tiles: ['去', '中国', '你好', '不是', '饭店', '我'], then: 't-okcn' },
      { k: 'ear', n: 'Which hotel does he mean?', o: ['China Hotel', 'Hello Hotel'], r: [['t-helloq', 1], ['t-cnq', 0], ['t-cngo', 0], ['t-hellogo', 1]] } ] },
    { t: 'This one, that one', at: 'rank', beats: [
      { k: 'swap', show: ['hello', 'china'], c: 't-thisq-s', g: ['is', 'this one', '?'], n: 'He’s showing you two hotels on his phone, and pointing at the wrong one. Tap 这个 to make it that one.', line: ['是', '这个'], to: { 1: '那个' }, say: 'It’s that one. Tell him.', then: 't-okthat' },
      { k: 'fill', show: ['hello', 'china'], c: 't-thisq', hide: 1, n: 'Wrong again. Say it’s not this one, it’s that one.', ok: ['不是', '这个', '是', '那个'], tiles: ['那个', '是', '去', '不是', '这个'], then: 't-okthat' },
      { k: 'swap', show: ['china'], n: 'If he can’t catch the name, hold up your own phone. Tap 中国 to say this hotel.', line: ['我', '去', '中国', '饭店'], to: { 2: '这个' }, say: 'I’m going to this hotel. Tell him.', then: 't-okcn', tn: 'This works for anywhere you can show him.' },
      { k: 'tap', n: 'He talks fast, so he may drive fast. 慢一点儿 slowed down her words in Lesson 3. It works on taxis too.', line: ['请', '慢', '一点儿'], then: 't-okok' },
      { k: 'ear', n: 'This one or that one?', o: ['This one', 'That one'], r: [['t-thisq', 0], ['t-thatq', 1], ['t-okthat', 1], ['t-okthis', 0]] } ] },
    { t: 'Are we there?', at: 'right', beats: [
      { k: 'tap', c: 't-here-s', g: ['arrive', 'done'], n: '到了 is “we’re here”. But where? 这 is this. Ask him: is this the China Hotel?', line: ['这', '是', '中国', '饭店', '吗'], q: 1, then: 't-yeshere' },
      { k: 'fill', at: 'wrong', c: 't-here', hide: 1, n: 'Now a different ride. Check before he drives off.', ok: ['这', '是', '中国', '饭店', '吗'], tiles: ['吗', '饭店', '这', '去', '中国', '是'], then: 't-nohello', tn: 'Good thing you asked. That’s the Hello Hotel.' },
      { k: 'ear', at: 'stay', n: 'Is this where you’re staying?', o: ['Yes, it’s mine', 'No, wrong hotel'], r: [['t-iscn', 0], ['t-nohello', 1], ['t-yeshello', 1], ['t-iscn', 0]] } ] },
    { t: 'Goodbye', at: 'right', beats: [
      { k: 'tap', c: 't-bye-s', g: ['goodbye'], n: 'That’s goodbye. Say it back.', line: ['再见'], tn: 'It’s the 再 from “say it again”. 再见 is “see you again”.' },
      { k: 'fill', n: 'Thank him, and say goodbye.', ok: ['谢谢', '再见'], tiles: ['再见', '你好', '谢谢', '对不起'], then: 't-welcome', tn: '不客气 is the answer to thank you: you’re welcome.' },
      { k: 'ear', n: 'What must you have said to him?', o: ['Thank you', 'Sorry'], r: [['t-welcome', 0], ['t-nop', 1], ['t-welcome', 0], ['t-nop', 1]] } ] },
    { t: 'From memory', at: 'right', again: 1, beats: [
      { k: 'free', n: 'Tell him you’re going to the China Hotel.', ok: ['我去中国饭店', '去中国饭店', '请去中国饭店'], tiles: ['中国', '去', '请', '是', '饭店', '我'], then: 't-okcn' },
      { k: 'free', show: ['hello', 'china'], n: 'Tell him it’s not this one, it’s that one.', ok: ['不是这个是那个', '是那个不是这个'], tiles: ['是', '那个', '去', '这个', '不是', '我'], then: 't-okthat' },
      { k: 'free', n: 'Ask him if this is the hotel.', ok: ['这是饭店吗', '这个是饭店吗', '是这个饭店吗', '是饭店吗'], tiles: ['饭店', '这个', '吗', '是', '去', '这'], then: 't-yeshere' },
      { k: 'free', n: 'You missed that. Ask him to say it again.', ok: ['请再说一遍', '再说一遍'], tiles: ['说', '慢', '一遍', '请', '再', '去'], then: 't-where-s' },
      { k: 'free', n: 'Tell him you speak a little Chinese.', ok: ['我会说一点儿中文', '我会说一点儿', '会说一点儿', '会说一点儿中文', '我会一点儿中文', '会一点儿中文', '我会一点儿', '会一点儿'], tiles: ['中文', '会', '一点儿', '我', '说', '是'] },
      { k: 'free', n: 'Before you get in, ask him to go slowly.', ok: ['请慢一点儿', '慢一点儿'], tiles: ['一点儿', '说', '请', '再', '慢'], then: 't-okok' } ] },
    { t: 'To the hotel', at: 'rank', meet: 1, go: 'Go up to him', intro: 'Back to the airport, and now for real. You’re going to the China Hotel, 中国饭店. Don’t end up at the other one.' }
  ],
  tone: { '你好': [2, 3], '您': [2], '去': [4], '哪儿': [3], '饭店': [4, 4], '这': [4], '这个': [4, 0], '那个': [4, 0], '到': [4], '了': [0], '再见': [4, 4], '不客气': [2, 4, 0] },
  gl: { '你好': 'hello', '您': 'you, politely', '好': 'good', '去': 'go', '哪儿': 'where', '饭店': 'hotel', '这': 'this', '这个': 'this one', '那个': 'that one', '再见': 'goodbye' },
  why: { '我是去中国饭店': 'There’s no 是 before 去.', '我中国饭店去': '去 comes before the place.', '中国饭店我去': '去 comes before the place.', '中国饭店去': '去 comes before the place.', '请一点儿慢': '一点儿 comes after 慢.', '请说慢一点儿': 'That’s for how he speaks. Leave out 说 for his driving.', '说慢一点儿': 'That’s for how he speaks. Leave out 说 for his driving.', '请慢一点儿说': 'That’s for how he speaks. Leave out 说 for his driving.', '这饭店是吗': '吗 goes on the end, after the whole sentence.' },
  turns: [
    { id: 'where', part: 0, at: 'rank', v: {
        calm: { ask: [['t-where'], ['t-hiwhere']], good: ['你好！我去中国饭店。', '我去这个饭店。'], tiles: ['你好', '我', '去', '中国', '饭店', '这个', '请', '你', '是'] },
        fast: { ask: [['t-where-f']], good: ['我去中国饭店。', '请再说一遍。', '请说慢一点儿。'], tiles: ['你好', '我', '去', '中国', '饭店', '请', '再', '说', '一遍', '慢', '一点儿'] },
        slow: { later: 1, ask: [['t-where-s']], good: ['你好！我去中国饭店。'], tiles: ['你好', '我', '去', '中国', '饭店', '这个', '请', '你', '是'] } },
      task: 'Answer him.', tiles: ['你好', '我', '去', '中国', '饭店', '这个', '请', '你', '是'],
      r: { '我去中国饭店|你好我去中国饭店|去中国饭店|你好去中国饭店|中国饭店|你好中国饭店|请去中国饭店|你好请去中国饭店|我去这个饭店|你好我去这个饭店|去这个饭店|你好去这个饭店|这个饭店|你好这个饭店|请去这个饭店|你好请去这个饭店|我去这个|你好我去这个|去这个|你好去这个': { ok: 1 },
        '请再说一遍|再说一遍|请说慢一点儿|说慢一点儿|慢一点儿|请慢一点儿|请慢一点儿说|请再说慢一点儿': { ok: 1, then: 'slow' },
        '你好': { mood: 'happy' }, '你好饭店|去你好饭店|我去你好饭店|请去你好饭店': { say: ['t-helloq', 't-where'], asked: 1, mood: 'puzzled' }, '我是中国饭店|你去中国饭店': { say: ['t-what'], mood: 'puzzled' } } },

    { id: 'which', part: 0, at: 'rank', task: 'Is that right? Answer him.', v: {
        hello: { ask: [['t-helloq'], ['t-hellogo']], good: ['不是，我去中国饭店。', '不是你好饭店，是中国饭店。', '不是。'] },
        china: { ask: [['t-cnq'], ['t-cngo']], good: ['是。', '是，我去中国饭店。'] },
        again: { later: 1, ask: [['t-where']], good: ['我去中国饭店。'] } },
      tiles: ['不是', '是', '我', '去', '中国', '你好', '饭店', '饭店'],
      r: { '是': { v: { china: { ok: 1, say: ['t-okcn'] }, hello: { say: ['t-okhello'], wang: 1, knows: 1, next: 1, mood: 'happy' } }, say: ['t-what'], mood: 'puzzled' },
        '我去中国饭店|去中国饭店|中国饭店|是中国饭店|是我去中国饭店|是去中国饭店|你好我去中国饭店|你好去中国饭店|你好中国饭店': { ok: 1, say: ['t-okcn'] },
        '不是|不是你好饭店|我不是去你好饭店': { v: { hello: { ok: 1, then: 'again' } }, say: ['t-what'], mood: 'puzzled' },
        '不是我去中国饭店|不是去中国饭店|不是是中国饭店|不是你好饭店是中国饭店|不是你好饭店我去中国饭店': { v: { hello: { ok: 1, say: ['t-okcn'] }, again: { ok: 1, say: ['t-okcn'] } }, say: ['t-what'], mood: 'puzzled' },
        '你好饭店|是你好饭店|我去你好饭店|去你好饭店|是我去你好饭店|是去你好饭店': { say: ['t-okhello'], wang: 1, knows: 1, next: 1, mood: 'happy' } } },

    // skipped if he already thinks you want the Hello Hotel (knows + the id 'find')
    { id: 'find', part: 1, at: 'rank', task: 'He shows you two hotels on his phone. Tell him which one.', v: {
        that: { show: ['hello', 'china'], ask: [['t-pair-that']], good: ['我去那个。', '不是这个，是那个。', '那个饭店。'] },
        this: { show: ['china', 'hello'], ask: [['t-pair-this']], good: ['我去这个。', '不是那个，是这个。', '这个饭店。'] } },
      tiles: ['我', '去', '这个', '那个', '不是', '是', '中国', '饭店'],
      r: { '那个|是那个|去那个|我去那个|那个饭店|是那个饭店|去那个饭店|我去那个饭店|不是这个|不是这个是那个|不是这个去那个|不是这个我去那个|不是这个饭店|不是这个是那个饭店|是那个不是这个': { v: { that: { ok: 1, say: ['t-okthat'] }, this: { say: ['t-okthat'], wang: 1, next: 1, mood: 'happy' } } },
        '这个|是这个|去这个|我去这个|这个饭店|是这个饭店|去这个饭店|我去这个饭店|不是那个|不是那个是这个|不是那个去这个|不是那个我去这个|不是那个饭店|不是那个是这个饭店|是这个不是那个': { v: { this: { ok: 1, say: ['t-okthis'] }, that: { say: ['t-okthis'], wang: 1, next: 1, mood: 'happy' } } },
        '中国饭店|我去中国饭店|去中国饭店|是中国饭店|是我去中国饭店|是去中国饭店|不是我去中国饭店|不是去中国饭店': { ok: 1, say: ['t-okcn'] },
        '那个是中国饭店': { v: { that: { ok: 1, say: ['t-okthat'] }, this: { say: ['t-what', 't-pair-this'], asked: 1, mood: 'puzzled' } } }, '这个是中国饭店': { v: { this: { ok: 1, say: ['t-okthis'] }, that: { say: ['t-what', 't-pair-that'], asked: 1, mood: 'puzzled' } } } } },

    // The ride comes before this turn. 'bad' is the Hello Hotel, a glass tower: he drove you there because you agreed to it.
    // 'ride' on an answer is another ride, to the right hotel; 'after' is what he says when you get there
    { id: 'check', part: 2, task: 'You’re outside a hotel. Check it’s yours before he drives off.', wrong: 'bad', v: {
        right: { at: 'right', ask: [['t-here'], ['t-okhere']], good: ['这是中国饭店吗？', '这是饭店吗？'] },
        bad: { at: 'wrong', ask: [['t-here'], ['t-okhere']], good: ['这是中国饭店吗？', '这是饭店吗？'] },
        fix: { later: 1, at: 'wrong', ask: [['t-cngo']], good: ['是，我去中国饭店。', '是。'] } },
      tiles: ['这', '这个', '是', '不是', '中国', '饭店', '吗', '我', '去', '谢谢'],
      r: { '这是中国饭店吗|这个是中国饭店吗|是中国饭店吗|中国饭店吗|是这个吗|这个是吗': { v: { right: { ok: 1, say: ['t-yeshere'] }, bad: { ok: 1, say: ['t-nohello'], then: 'fix' }, fix: { say: ['t-nohello', 't-cngo'], asked: 1 } } },
        '这是饭店吗|这个是饭店吗|是这个饭店吗|是饭店吗': { v: { right: { ok: 1, say: ['t-yeshere'] }, bad: { ok: 1, say: ['t-yeshello'], then: 'fix' }, fix: { say: ['t-yeshello', 't-cngo'], asked: 1 } } },
        '不是这个|不是这个饭店|这不是中国饭店|这个不是中国饭店|不是中国饭店|不是这个是中国饭店|这不是中国饭店吗': { v: { right: { say: ['t-iscn'], mood: 'puzzled' }, bad: { ok: 1, then: 'fix' } }, say: ['t-what'], mood: 'puzzled' },
        '我去中国饭店|去中国饭店|不是我去中国饭店|是我去中国饭店|中国饭店|是中国饭店|是去中国饭店': { v: { right: { say: ['t-iscn'], mood: 'puzzled' }, bad: { ok: 1, say: ['t-sorrycn'], ride: 'right', after: ['t-okhere'] }, fix: { ok: 1, say: ['t-sorrycn'], ride: 'right', after: ['t-okhere'] } } },
        '是': { v: { fix: { ok: 1, say: ['t-sorrycn'], ride: 'right', after: ['t-okhere'] }, bad: { wang: 1, end: 1, next: 1, mood: 'happy' } }, say: ['t-what'], mood: 'puzzled' },
        '谢谢|是谢谢': { v: { bad: { wang: 1, end: 1, next: 1, mood: 'happy' }, fix: { say: ['t-what'], mood: 'puzzled' }, right: { say: ['t-welcome'] } } },
        '不是': { v: { bad: { ok: 1, then: 'fix' }, right: { say: ['t-iscn'], mood: 'puzzled' }, fix: { say: ['t-what'], mood: 'puzzled' } } } } },

    { id: 'bye', part: 3, at: 'stay', task: 'Thank him, and say goodbye.', ask: [[]], good: ['谢谢！再见！', '谢谢。', '再见。'], tiles: ['谢谢', '再见', '您', '你好', '对不起', '不是', '去'],
      r: { '谢谢再见|谢谢|谢谢您|谢谢您再见|再见谢谢|再见谢谢您': { ok: 1, say: ['t-welcome'] }, '再见': { ok: 1 }, '对不起': { say: ['t-nop'], mood: 'puzzled' }, '你好': { say: ['t-what'], mood: 'puzzled' } } }
  ],
  says: { 't-where': 'Hello! Where to?', 't-hiwhere': 'Hello! Where are you going?', 't-where-f': 'Hello! Where to?', 't-okcn': 'OK, the China Hotel!', 't-okhello': 'OK, the Hello Hotel!', 't-helloq': 'The Hello Hotel, right?', 't-hellogo': 'Are you going to the Hello Hotel?', 't-cnq': 'The China Hotel, right?', 't-cngo': 'Are you going to the China Hotel?', 't-thisq': 'Is it this one?', 't-thatq': 'Is it that one?', 't-okthis': 'OK, this one!', 't-okthat': 'OK, that one!', 't-pair-that': 'This one’s the Hello Hotel. That one’s the China Hotel.', 't-pair-this': 'This one’s the China Hotel. That one’s the Hello Hotel.', 't-here': 'We’re here!', 't-okhere': 'OK, we’re here!', 't-yeshere': 'Yes, we’re here!', 't-iscn': 'This is the China Hotel!', 't-nohello': 'No! This is the Hello Hotel!', 't-yeshello': 'Yes, this is the Hello Hotel!', 't-sorrycn': 'Sorry! OK, the China Hotel!', 't-okok': 'OK, OK!', 't-welcome': 'You’re welcome!', 't-nop': 'No problem!', 't-bye': 'Goodbye!', 't-what': 'What?' },
  en: { '再说一遍': 'Say it again', '你好我去这个': 'Hello, I’m going to this one', '你好去这个': 'Hello, to this one', '那个是中国饭店': 'That one’s the China Hotel', '我会一点儿中文': 'I know a little Chinese', '会一点儿中文': 'I know a little Chinese', '我去中国饭店': 'I’m going to the China Hotel', '你好我去中国饭店': 'Hello, I’m going to the China Hotel', '去中国饭店': 'To the China Hotel', '你好去中国饭店': 'Hello, to the China Hotel', '中国饭店': 'The China Hotel', '你好中国饭店': 'Hello, the China Hotel', '请去中国饭店': 'To the China Hotel, please', '你好请去中国饭店': 'Hello, to the China Hotel, please', '我去这个饭店': 'I’m going to this hotel', '你好我去这个饭店': 'Hello, I’m going to this hotel', '去这个饭店': 'To this hotel', '你好去这个饭店': 'Hello, to this hotel', '这个饭店': 'This hotel', '你好这个饭店': 'Hello, this hotel', '请去这个饭店': 'To this hotel, please', '你好请去这个饭店': 'Hello, to this hotel, please',
    '你好饭店': 'The Hello Hotel', '去你好饭店': 'To the Hello Hotel', '我去你好饭店': 'I’m going to the Hello Hotel', '请去你好饭店': 'To the Hello Hotel, please', '我是中国饭店': 'I am the China Hotel', '你去中国饭店': 'You’re going to the China Hotel', '是中国饭店': 'It’s the China Hotel', '是我去中国饭店': 'Yes, I’m going to the China Hotel', '是去中国饭店': 'Yes, to the China Hotel', '不是你好饭店': 'Not the Hello Hotel', '我不是去你好饭店': 'I’m not going to the Hello Hotel', '不是我去中国饭店': 'No, I’m going to the China Hotel', '不是去中国饭店': 'No, to the China Hotel', '不是是中国饭店': 'No, it’s the China Hotel', '不是中国饭店': 'It’s not the China Hotel', '不是你好饭店是中国饭店': 'Not the Hello Hotel, the China Hotel', '不是你好饭店我去中国饭店': 'Not the Hello Hotel. I’m going to the China Hotel', '不是去你好饭店是去中国饭店': 'Not to the Hello Hotel, to the China Hotel', '是你好饭店': 'It’s the Hello Hotel', '是我去你好饭店': 'Yes, I’m going to the Hello Hotel', '是去你好饭店': 'Yes, to the Hello Hotel',
    '那个': 'That one', '是那个': 'It’s that one', '去那个': 'To that one', '我去那个': 'I’m going to that one', '那个饭店': 'That hotel', '是那个饭店': 'It’s that hotel', '去那个饭店': 'To that hotel', '我去那个饭店': 'I’m going to that hotel', '不是这个': 'Not this one', '不是这个是那个': 'Not this one, that one', '是那个不是这个': 'It’s that one, not this one', '是这个不是那个': 'It’s this one, not that one', '不是这个去那个': 'Not this one. To that one', '不是这个我去那个': 'Not this one. I’m going to that one', '不是这个饭店': 'Not this hotel', '不是这个是那个饭店': 'Not this one, that hotel',
    '这个': 'This one', '是这个': 'It’s this one', '去这个': 'To this one', '我去这个': 'I’m going to this one', '是这个饭店': 'It’s this hotel', '不是那个': 'Not that one', '不是那个是这个': 'Not that one, this one', '不是那个去这个': 'Not that one. To this one', '不是那个我去这个': 'Not that one. I’m going to this one', '不是那个饭店': 'Not that hotel', '不是那个是这个饭店': 'Not that one, this hotel',
    '这是中国饭店吗': 'Is this the China Hotel?', '这个是中国饭店吗': 'Is this one the China Hotel?', '是中国饭店吗': 'Is it the China Hotel?', '中国饭店吗': 'The China Hotel?', '是这个吗': 'Is it this one?', '这个是吗': 'Is this one it?', '这是饭店吗': 'Is this the hotel?', '这个是饭店吗': 'Is this one the hotel?', '是这个饭店吗': 'Is it this hotel?', '是饭店吗': 'Is it the hotel?', '这是中国饭店': 'This is the China Hotel', '这个是中国饭店': 'This one’s the China Hotel', '这是饭店': 'This is the hotel', '这不是中国饭店': 'This isn’t the China Hotel', '这个不是中国饭店': 'This one isn’t the China Hotel', '不是这个是中国饭店': 'Not this one, the China Hotel', '这不是中国饭店吗': 'Isn’t this the China Hotel?', '是谢谢': 'Yes, thank you',
    '谢谢再见': 'Thank you, goodbye', '谢谢您': 'Thank you', '谢谢您再见': 'Thank you, goodbye', '再见谢谢': 'Goodbye, thank you', '再见谢谢您': 'Goodbye, thank you', '再见': 'Goodbye', '您好': 'Hello' },
  py: { '你好': 'nǐ hǎo', '您': 'nín', '去': 'qù', '哪儿': 'nǎr', '饭店': 'fàndiàn', '这': 'zhè', '这个': 'zhège', '那个': 'nàge', '到': 'dào', '了': 'le', '再见': 'zàijiàn', '不客气': 'bú kèqi' },
  clips: Object.fromEntries(Object.entries({
    't-where': '您好！去哪儿？', 't-hiwhere': '您好！您去哪儿？', 't-where-s': '您好！去哪儿？', 't-where-f': '您好！去哪儿？', 't-okcn': '好，中国饭店！', 't-okhello': '好，你好饭店！', 't-helloq': '你好饭店，是吗？', 't-hellogo': '您去你好饭店吗？', 't-cnq': '中国饭店，是吗？', 't-cngo': '您去中国饭店吗？', 't-thisq': '是这个吗？', 't-thisq-s': '是这个吗？', 't-thatq': '是那个吗？', 't-okthis': '好，这个！', 't-okthat': '好，那个！', 't-pair-that': '这个是你好饭店，那个是中国饭店。', 't-pair-this': '这个是中国饭店，那个是你好饭店。', 't-here': '到了！', 't-here-s': '到了！', 't-okhere': '好，到了！', 't-yeshere': '是，到了！', 't-iscn': '这是中国饭店！', 't-nohello': '不是！这是你好饭店！', 't-yeshello': '是，这是你好饭店！', 't-sorrycn': '对不起！好，中国饭店！', 't-okok': '好，好！', 't-welcome': '不客气！', 't-nop': '没关系！', 't-bye': '再见！', 't-bye-s': '再见！', 't-what': '什么？'
  }).map(([k, t]) => [k, { t, m: ({"t-where": "0233322332000023332232000", "t-hiwhere": "023332332200022332333232000", "t-where-s": "0233332332200000233322222200", "t-where-f": "0233232000023332000", "t-okcn": "00233220003322222322222000", "t-okhello": "00233200023322222322322000", "t-helloq": "023322320322222000000222222000", "t-hellogo": "02332232222200232032222222000", "t-cnq": "0033322323222220000002222320000", "t-cngo": "0233323223322230033223233200", "t-thisq": "002332332323320000", "t-thisq-s": "022233233323233222000", "t-thatq": "00233333222332000", "t-okthis": "00233320023222222000", "t-okthat": "002332000033322220000", "t-pair-that": "003232233202322322322200000000023222220023322232232000", "t-pair-this": "00323223320332323322200000000033222320023222033232000", "t-here": "2332232000", "t-here-s": "3332233200", "t-okhere": "2333330000332233200", "t-yeshere": "00223320033322222000", "t-iscn": "0033222203332232322222200", "t-nohello": "023323220000232222000232232032232000", "t-yeshello": "00233200023222222220220322222000", "t-sorrycn": "0233232233200003320000000333222232232200", "t-okok": "002333220232332000", "t-welcome": "0233233223322000", "t-nop": "02333232222222000", "t-bye": "0322232000", "t-bye-s": "033223222000", "t-what": "02323322000"})[k] }]))
};
