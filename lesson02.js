// Lesson 02: Where are you from? Same shape as lesson01.js.
// {C} is the learner's country. {G} and {H} are countries he guesses wrongly. {c} {g} {h} are their clips, {CE} "the UK", {CS} "UK".
(window.LESSONS = window.LESSONS || {})['02'] = {
  // for the notebook: word, pinyin, English, 1 if you say it (not just understand it)
  words: [['人', 'rén', 'person', 1], ['呢', 'ne', 'and…?', 1], ['也', 'yě', 'also, too', 1], ['很', 'hěn', 'very', 1], ['高兴', 'gāoxìng', 'glad, happy', 1], ['中国', 'Zhōngguó', 'China'], ['哪', 'nǎ', 'which'], ['国', 'guó', 'country'], ['认识', 'rènshi', 'to meet, to know']],
  id: '02', title: 'Where are you from?', country: 1,
  can: 'Say where you’re from, ask it back, put him right when he guesses wrong, and say you’re glad too.',
  icon: '<svg width="42" height="42" viewBox="0 0 48 48" fill="none" stroke="#ffd0a0" stroke-width="2.6" aria-hidden="true"><circle cx="24" cy="24" r="18"/><path d="M6 24h36M24 6c-7 5-10 11-10 18s3 13 10 18c7-5 10-11 10-18S31 11 24 6z"/></svg>',
  bg: 'bg2.jpg', bgAlt: 'The way out of the airport, just after sunset, with taxis waiting beyond the doors', glass: 'glass2.png', dusk: .03, dolly: .055, origin: '75% 40.39%',
  view: { s: 1.05, w: 1.22, q: 1, ar: .38093, up: .11655, mid: .43279, end: .82436 }, // Jake's sizes, 31 December: him or her, and the picture's width in screens. The rest is explained above fit() in lesson.html
  c: ['c-{c}', 'k-{c}'], g: ['c-{g}', 'k-{g}'], h: ['k-{h}'],
  uses: ['name', 'called', 'iam', 'iam-s', 'hi1', 'hi2', 'what', 'end'],
  scene: { enter: 0,
    arrive: [['coat', 1010, 300], ['jet', 'land'], ['case', 1060, 3200]], meet: [['pack', 1010], ['jet', 'climb']],
    cut: [[], [['pack', 1020, 400]], [['jet', 'climb'], ['coat', 1060, 300]], [['case', 1015, 200], ['pack', 1080, 1300]], [['jet', 'land'], ['coat', 1030, 500]], [['case', 1050, 300]]] },
  sky: { land: { w: 66, from: [-70, 590], to: [420, 760], a: 9, ms: 9000 }, climb: { w: 52, from: [-60, 800], to: [430, 520], a: -17, ms: 10000 } },
  fin: ['name!', 'c-{g}'],
  txt: { met: 'Li Ming knows where you’re from.', wrong: 'He still thinks you’re from {GE}.', fix: 'Tell him 不是 next time.', silent: 'It was your turn to ask.', believes: 'He believes you. You’re from {GE} until you correct him.', still: 'He believes you. You’re from {GE} now.' },
  arrive: [['Li Ming is walking you out to the taxis.', 2800], ['He knows your name now. Next he wants to know where you’re from.', 3600]],
  parts: [
    { t: 'Where you’re from', beats: [
      { k: 'swap', c: 'cn-s', g: ['I', 'am', 'China', 'person'], n: 'He’s a China person: he’s Chinese. Tap 中国 to put your country in.', line: ['我', '是', '中国', '人'], to: { 2: '{C}' }, say: 'Tell him, tapping as you speak.', then: 'c-{c}' },
      { k: 'fill', c: 'where-s', g: ['you', 'are', 'which', 'country', 'person'], n: 'That’s how people ask. Tell him, out loud or in your head.', ok: ['我', '是', '{C}', '人'], tiles: ['人', '{C}', '我', '是', '你'], then: 'cn' },
      { k: 'ear', n: 'What does he want to know?', o: ['Where I’m from', 'My name'], r: [['where', 0], ['name', 1], ['called', 1], ['where', 0]] } ] },
    { t: 'And you?', beats: [
      { k: 'tap', c: 'cnne-s', g: ['I', 'am', 'China', 'person', 'you', 'and…?'], n: '你呢 throws the same question back: and you? Try it.', line: ['你', '呢'], then: 'yescn' },
      { k: 'fill', c: 'iamne-s', g: ['I', 'am called', 'Li Ming', 'you', 'and…?'], n: 'He told you his name, so 你呢 means yours. Answer him.', ok: ['我', '叫', '{N}'], tiles: ['是', '叫', '{N}', '你', '我'], then: 'name!' },
      { k: 'ear', n: 'What should you tell him?', o: ['My name', 'My country'], r: [['iamne', 0], ['cnne', 1], ['cnne', 1], ['iamne', 0]] },
      { k: 'fill', c: 'where', hide: 1, n: 'Answer him, then ask him back.', ok: ['我', '是', '{C}', '人', '你', '呢'], tiles: ['呢', '{C}', '吗', '我', '人', '你', '是'], then: 'cn' } ] },
    { t: 'When he guesses wrong', beats: [
      { k: 'swap', c: 'k-{g}', m: 'puzzled', g: ['you', 'are', '{GS}', 'person', '?'], n: 'Wrong country. Tap 是 to make it not.', line: ['我', '是', '{G}', '人'], to: { 1: '不是' }, say: 'Tell him.', then: 'where' },
      { k: 'fill', c: 'k-{h}', m: 'puzzled', g: ['you', 'are', '{HS}', 'person', '?'], n: 'Wrong again. Say no, then where you’re from.', ok: ['不是', '我', '是', '{C}', '人'], tiles: ['我', '{C}', '不是', '人', '是', '你'], then: 'c-{c}' },
      { k: 'ear', n: 'Has he got you right?', o: ['Yes, that’s me', 'No, wrong country'], r: [['k-{g}', 1], ['k-{c}', 0], ['k-{h}', 1], ['k-{c}', 0]] } ] },
    { t: 'Glad to meet you', beats: [
      { k: 'tap', c: 'glad-s', g: ['meeting', 'you', 'very', 'glad'], n: 'He’s glad to meet you. Tell him you’re glad.', line: ['我', '很', '高兴'], tn: 'There’s no 是 here. Chinese goes straight from I to very glad.' },
      { k: 'fill', n: 'Now say you’re glad too. 也 is also, and it comes straight after 我.', pre: ['我'], ok: ['我', '也', '很', '高兴'], tiles: ['很', '高兴', '也'], after: 'Say it, tapping as you speak.', model: 'metoo-s' },
      { k: 'ear', n: 'Does he say too? Listen for 也.', o: ['Too', 'No too'], r: [['metoo', 0], ['me', 1], ['cnq', 0], ['cn', 1]] },
      { k: 'fill', c: 'glad', hide: 1, n: 'Answer him: you’re glad too.', ok: ['我', '也', '很', '高兴'], tiles: ['高兴', '是', '我', '很', '你', '也'] } ] },
    { t: 'From memory', again: 1, beats: [
      { k: 'free', n: 'Tell him where you’re from.', ok: ['我是{C}人'], tiles: ['人', '你', '{C}', '是', '叫', '我'], then: 'c-{c}' },
      { k: 'free', n: 'Tell him your name, then ask him back.', ok: ['我叫{N}你呢', '我是{N}你呢'], tiles: ['呢', '叫', '你', '{N}', '是', '我', '吗'], then: 'iam' },
      { k: 'free', n: 'Tell him you’re not from {GE}.', ok: ['我不是{G}人', '不是我不是{G}人'], tiles: ['不是', '人', '也', '我', '{G}', '不是', '你'], then: 'where' },
      { k: 'free', n: 'Say you’re glad too.', ok: ['我也很高兴'], tiles: ['很', '是', '我', '高兴', '也', '你'], then: 'glad' },
      { k: 'free', n: 'You’ve forgotten his name. Ask him.', ok: ['你叫什么名字', '你叫什么'], tiles: ['名字', '我', '什么', '叫', '呢', '你'], then: 'iam' } ] },
    { t: 'At the doors', meet: 1, go: 'I’m ready', intro: 'You’ve reached the doors. Li Ming starts again from the beginning, as if you’d never met. No help this time.' }
  ],
  tone: { '人': [2], '也': [3], '呢': [0], '很': [3], '高兴': [1, 4], '中国': [1, 2], '国': [2], '哪': [3], '认识': [4, 0] },
  gl: { '人': 'person', '也': 'also', '呢': 'the “and you?” word', '很': 'very', '高兴': 'glad', '中国': 'China', '国': 'country', '哪': 'which' },
  why: { '我是高兴': 'There’s no 是 before 高兴.', '我是很高兴': 'There’s no 是 before 很高兴.', '我也是很高兴': 'There’s no 是 before 很高兴.', '我是也很高兴': 'There’s no 是 before 很高兴.', '我高兴': 'Put 很 before 高兴.', '我也高兴': 'Put 很 before 高兴.', '也我很高兴': '也 comes after 我.', '我很也高兴': '也 comes before 很.' },
  turns: [
    { id: 'open', part: 1, task: 'Answer him.', ask: [['iamne']], good: ['我叫{N}。', '我是{N}。'], tiles: ['我', '你', '叫', '是', '{N}', '{C}', '人', '呢'],
      r: { '我叫{N}|我是{N}|我叫{N}你呢|我是{N}你呢': { ok: 1, say: ['name!'] }, '我是{C}人': { say: ['what', 'name'], asked: 1, mood: 'puzzled' }, '你呢': { say: ['iam', 'name'], asked: 1 } } },

    { id: 'who', part: 2, task: 'Answer him.', v: {
        guess: { ask: [['k-{g}']], good: ['不是，我是{C}人。', '我不是{G}人。', '不是。'] },
        lucky: { ask: [['k-{c}']], good: ['是，我是{C}人。', '是。'] },
        where: { ask: [['where']], good: ['我是{C}人。'] } },
      tiles: ['不是', '不是', '是', '是', '我', '你', '{C}', '{G}', '中国', '人'],
      r: { '我是{C}人': { ok: 1, v: { guess: { ok: 1, say: ['c-{c}'] }, where: { ok: 1, say: ['c-{c}'] } } },
        '不是我是{C}人': { v: { guess: { ok: 1, say: ['c-{c}'] } }, say: ['what', 'where'], then: 'where', asked: 1, mood: 'puzzled' },
        '是|是我是{C}人': { v: { lucky: { ok: 1 }, guess: { say: ['c-{g}'], wang: 1, next: 1, mood: 'happy' } }, say: ['what', 'where'], then: 'where', asked: 1, mood: 'puzzled' },
        '不是|我不是{G}人|不是我不是{G}人': { v: { guess: { ok: 1, then: 'where' } }, say: ['what', 'where'], then: 'where', asked: 1, mood: 'puzzled' },
        '我是{G}人|是我是{G}人': { say: ['c-{g}'], wang: 1, next: 1, mood: 'happy' },
        '我是中国人|是我是中国人|不是我是中国人': { say: ['cnq', 'where'], then: 'where', asked: 1, mood: 'puzzled' } } },

    { id: 'back', part: 1, task: 'Now find out where he’s from.', ask: [[]], good: ['你呢？', '你是哪国人？', '你是中国人吗？'], tiles: ['你', '我', '呢', '是', '哪', '国', '人', '中国', '吗'],
      r: { '你呢|你是哪国人': { ok: 1, say: ['cn'] }, '你是中国人吗|你是中国人': { ok: 1, say: ['yescn'] }, '我是中国人': { say: ['cnq'], mood: 'puzzled' } } },

    { id: 'glad', part: 3, task: 'Answer him.', v: {
        meet: { ask: [['glad']], good: ['我也很高兴。', '我很高兴。'] },
        are: { ask: [['happyq']], good: ['我很高兴。'] } },
      tiles: ['我', '你', '也', '很', '高兴', '是', '呢'],
      r: { '我也很高兴': { ok: 1 }, '我很高兴|我很高兴你呢': { ok: 1, v: { are: { ok: 1, say: ['metoo'] }, meet: { ok: 1 } } } } },

    { id: 'check', part: 2, task: 'Last check. Answer him.', wrong: 'still', v: {
        no: { ask: [['k-{h}']], good: ['不是，我是{C}人。', '不是。'] },
        yes: { ask: [['k-{c}']], good: ['是。', '是，我是{C}人。'] },
        still: { ask: [['k-{g}']], good: ['不是，我是{C}人。', '不是。'] } },
      tiles: ['不是', '不是', '是', '是', '我', '你', '{C}', '{G}', '{H}', '人'],
      r: { '我是{C}人': { ok: 1, end: 1 },
        '不是|不是我是{C}人|我不是{G}人|不是我不是{G}人|我不是{H}人|不是我不是{H}人': { v: { no: { ok: 1, end: 1 }, still: { ok: 1, end: 1 } }, say: ['what', 'k-{c}'], asked: 1, mood: 'puzzled' },
        '是|是我是{C}人': { v: { yes: { ok: 1, end: 1 }, still: { end: 1, wang: 1, next: 1 } }, say: ['what', 'where'], asked: 1, mood: 'puzzled' },
        '是我是{G}人|我是{G}人': { v: { still: { end: 1, wang: 1, next: 1 } }, say: ['what', 'where'], asked: 1, mood: 'puzzled' } } }
  ],
  says: { where: 'Where are you from?', cn: 'I’m Chinese.', cnne: 'I’m Chinese. And you?', iamne: 'I’m called Li Ming. And you?', yescn: 'Yes, I’m Chinese.', cnq: 'Are you Chinese too?', glad: 'I’m very glad to meet you!', metoo: 'I’m very glad too!', me: 'I’m very glad!', happyq: 'Are you glad?' },
  en: { '我是{G}人': 'I’m from {GE}', '我是{H}人': 'I’m from {HE}', '我是{C}人': 'I’m from {CE}', '我是中国人': 'I’m Chinese', '你是{C}人': 'You’re from {CE}', '你是{G}人': 'You’re from {GE}', '你是{H}人': 'You’re from {HE}', '我不是{G}人': 'I’m not from {GE}', '我不是{H}人': 'I’m not from {HE}', '我不是{C}人': 'I’m not from {CE}', '不是我是{C}人': 'No, I’m from {CE}', '是我是{C}人': 'Yes, I’m from {CE}', '是我是{G}人': 'Yes, I’m from {GE}', '是我是{H}人': 'Yes, I’m from {HE}', '不是我不是{G}人': 'No, I’m not from {GE}', '不是我不是{H}人': 'No, I’m not from {HE}', '我也是{G}人': 'I’m from {GE} too', '我不是中国人': 'I’m not Chinese', '是我是中国人': 'Yes, I’m Chinese', '不是我是中国人': 'No, I’m Chinese', '你是中国人': 'You’re Chinese', '你是中国人吗': 'Are you Chinese?', '我是中国人吗': 'Am I Chinese?', '你是哪国人': 'Where are you from?', '我是哪国人': 'Where am I from?', '你呢': 'And you?', '我呢': 'And me?', '我是{C}人你呢': 'I’m from {CE}. And you?', '我叫{N}你呢': 'I’m called {N}. And you?', '我是{N}你呢': 'I’m {N}. And you?', '我很高兴': 'I’m very glad', '我也很高兴': 'I’m very glad too', '我很高兴你呢': 'I’m very glad. And you?', '你很高兴': 'You’re very glad', '你也很高兴': 'You’re very glad too', '我是{C}': 'I’m a country called {CS}', '我是人': 'I’m a person', '我叫{C}人': 'I’m called a {CS} person', '我叫{C}': 'I’m called {CS}' },
  py: { '人': 'rén', '也': 'yě', '呢': 'ne', '很': 'hěn', '高兴': 'gāoxìng', '中国': 'Zhōngguó', '国': 'guó', '哪': 'nǎ', '认识': 'rènshi' },
  clips: {"where": {"t": "你是哪国人？", "m": "0033232320233220000"}, "cn": {"t": "我是中国人。", "m": "00332222222222200000"}, "cnne": {"t": "我是中国人，你呢？", "m": "023322022022222000020022000"}, "iamne": {"t": "我叫李明，你呢？", "m": "003323222022000022022000"}, "yescn": {"t": "是，我是中国人。", "m": "00233200232020320222220000"}, "cnq": {"t": "你也是中国人吗？", "m": "0033332232232033220320000"}, "glad": {"t": "认识你很高兴！", "m": "003322322222202322220000"}, "metoo": {"t": "我也很高兴！", "m": "003323202202320220000"}, "me": {"t": "我很高兴！", "m": "0033222023222200000"}, "happyq": {"t": "你高兴吗？", "m": "00322332220220000"}, "where-s": {"t": "你是哪国人？", "m": "0023223232023322000000"}, "cn-s": {"t": "我是中国人。", "m": "0033222032022222000000"}, "cnne-s": {"t": "我是中国人，你呢？", "m": "02332222220222220000020220000"}, "iamne-s": {"t": "我叫李明，你呢？", "m": "003323322202220000220220000"}, "glad-s": {"t": "认识你很高兴！", "m": "0223202320222020023200200000"}, "metoo-s": {"t": "我也很高兴！", "m": "00332232020023200200000"}, "cnq-s": {"t": "你也是中国人吗？", "m": "00332322330322033220330000"}, "happyq-s": {"t": "你高兴吗？", "m": "0023233322302222000"}}
};
