// Lesson 01: Meeting someone. Everything the lesson teaches, says and accepts lives here.
// {N} is the learner's own name. Clip names match the files in a/. 'name!' is their recorded name, if they have one.
(window.LESSONS = window.LESSONS || {})['01'] = {
  // for the notebook: word, pinyin, English, 1 if you say it (not just understand it)
  words: [['你好', 'nǐ hǎo', 'hello', 1], ['你', 'nǐ', 'you', 1], ['我', 'wǒ', 'I, me', 1], ['叫', 'jiào', 'to be called', 1], ['什么', 'shénme', 'what', 1], ['名字', 'míngzi', 'name', 1], ['是', 'shì', 'am, is, are', 1], ['不是', 'bú shì', 'is not, no', 1], ['吗', 'ma', 'makes it a question', 1]],
  id: '01', title: 'Meeting someone',
  can: 'Say hello, give your name, ask someone theirs, and put them right when they get it wrong.',
  names: { jake: ['n-jake', '杰克', 'Jiékè'], jack: ['n-jake', '杰克', 'Jiékè'], mark: ['n-mark', '马克', 'Mǎkè'], anna: ['n-anna', '安娜', 'Ānnà'], tom: ['n-tom', '汤姆', 'Tāngmǔ'], emma: ['n-emma', '艾玛', 'Àimǎ'], lisa: ['n-lisa', '丽莎', 'Lìshā'] },
  // Beats. tap: say it, tapping each word. swap: change a sentence into a new one, then say it.
  // fill: put your answer together, corrected word by word. ear: quick listening. free: from memory.
  // c: what he says. g: meaning of each of his words. hide: he speaks, but you only hear it.
  bg: 'bg.jpg', bgAlt: 'An airport arrivals hall at sunset', frames: 'frames.png', dusk: .09,
  scene: {
    arrive: [['jet', 'land'], ['case', 1040, 900], ['coat', 1000, 2600], ['pack', 1100, 5200]], meet: [['pack', 1000], ['jet', 'climb']],
    cut: [[], [['coat', 1010], ['pack', 1080, 700]], [['jet', 'climb'], ['pack', 1030], ['case', 1095, 1100]], [['coat', 1090], ['case', 1000, 500]], [['jet', 'land'], ['case', 1060], ['coat', 1015, 900]], [['pack', 1000], ['coat', 1050, 500], ['jet', 'climb']]] },
  sky: { land: { w: 120, from: [120, 470], to: [760, 770], a: 7, ms: 9500 }, climb: { w: 84, from: [100, 700], to: [800, 330], a: -13, ms: 12000 }, low: { w: 330, from: [-260, 520], to: [900, 300], a: -7, ms: 4400, c: '#1a1c34' } },
  fin: ['end!', 'endwang'],
  txt: { met: 'You met Li Ming.', wrong: 'He still thinks you’re Wang Lan.', fix: 'Tell him 不是 next time.', silent: 'You had to find out who he was.', believes: 'He believes you. He’ll call you Wang Lan until you correct him.', still: 'He believes you. You’re Wang Lan now.' },
  arrive: [['You’ve just landed in China.', 2600], ['It’s evening, and someone has come to meet you.', 3000], ['His name is Li Ming. He’ll give you your first words.', 3600]],
  parts: [
    { t: 'Giving your name', x: 0, beats: [
      { k: 'tap', c: 'hi1-s', g: ['you', 'good'], n: 'That’s hello. Say it back, tapping each word as you say it.', line: ['你', '好'], then: 'hi1', tn: 'The little lines show how your voice moves. 你 usually dips, but before 好 it rises.' },
      { k: 'swap', c: 'iam-s', g: ['I', 'am called', 'Li Ming'], n: 'That’s his name. Tap it to put yours in.', line: ['我', '叫', '李明'], to: { 2: '{N}' }, say: 'Now tell him, tapping as you speak.', then: 'hi2' },
      { k: 'fill', c: 'name-s', g: ['you', 'are called', 'what', 'name'], n: 'Now he wants yours. Tell him, out loud or in your head.', ok: ['我', '叫', '{N}'], tiles: ['叫', '{N}', '我', '你'], then: 'name!' } ] },
    { t: 'Asking for theirs', x: 34, beats: [
      { k: 'swap', n: 'Turn it round to ask him. Tap the two bright words.', line: ['我', '叫', '{N}'], to: { 0: '你', 2: '什么' }, say: '什么 is what: you are called what? Ask him.', then: 'iam' },
      { k: 'tap', c: 'name-s', g: ['you', 'are called', 'what', 'name'], n: 'His version was longer. 名字 is name. Try it his way.', line: ['你', '叫', '什么', '名字'], q: 1 },
      { k: 'ear', n: 'What’s he doing?', o: ['Asking my name', 'Telling me his'], r: [['called', 0], ['iam', 1], ['name', 0]] },
      { k: 'fill', c: 'called', hide: 1, n: 'Answer him.', ok: ['我', '叫', '{N}'], tiles: ['什么', '{N}', '你', '叫', '我'], then: 'name!' } ] },
    { t: 'Checking who’s who', x: -34, beats: [
      { k: 'swap', c: 'iamlm-s', g: ['I', 'am', 'Li Ming'], n: '是 says two things are the same. Make it about you.', line: ['我', '是', '李明'], to: { 2: '{N}' }, say: 'Say it.' },
      { k: 'fill', n: 'That says “You’re Li Ming.” Add 吗 and it’s a question.', pre: ['你', '是', '李明'], ok: ['你', '是', '李明', '吗'], tiles: ['吗'], after: 'Ask him, tapping as you speak.', model: 'lmq-s', then: 'yes1', tg: ['yes', 'I', 'am', 'Li Ming'], tn: '是 on its own is how you say yes.' },
      { k: 'ear', n: 'Is that a question? Listen for 吗.', o: ['Question', 'Not a question'], r: [['iamlm', 1], ['wang', 0], ['yes3', 1], ['lmq-s', 0]] } ] },
    { t: 'Saying no', x: 26, beats: [
      { k: 'swap', c: 'wang-s', m: 'puzzled', g: ['you', 'are', 'Wang Lan', '?'], n: 'Wrong person. Tap 是 to make it not.', line: ['我', '是', '王兰'], to: { 1: '不是' }, say: '不 is not, and here it rises: bú shì. Tell him.' },
      { k: 'fill', c: 'wangq-s', m: 'puzzled', g: ['you', 'are called', 'Wang Lan', 'right?'], n: 'Not convinced. Say no, then your name.', ok: ['不是', '我', '叫', '{N}'], tiles: ['叫', '是', '不是', '{N}', '我'], then: 'name!' },
      { k: 'ear', n: 'He’s teasing you now. Is he Li Ming?', o: ['He says he is', 'He says he isn’t'], r: [['tease1', 1], ['yes1', 0], ['tease1', 1], ['notme', 0]] } ] },
    { t: 'From memory', x: -20, again: 1, beats: [
      { k: 'free', n: 'Ask his name.', ok: ['你叫什么名字', '你叫什么'], tiles: ['我', '什么', '名字', '是', '叫', '你'], then: 'iam' },
      { k: 'free', n: 'Tell him you’re not Wang Lan.', ok: ['我不是王兰', '不是我不是王兰'], tiles: ['不是', '王兰', '不是', '你', '我', '叫'], then: 'hi2' },
      { k: 'free', n: 'Ask if he’s Li Ming.', ok: ['你是李明吗', '你叫李明吗'], tiles: ['我', '李明', '叫', '吗', '你', '是'], then: 'yes2' } ] },
    { t: 'Strangers', x: 0, meet: 1, intro: 'Back to the moment you landed. This time Li Ming is a stranger, and he’s also waiting for someone called Wang Lan.' }
  ],
  tone: { '你': [3], '好': [3], '我': [3], '叫': [4], '是': [4], '不是': [2, 4], '什么': [2, 0], '名字': [2, 0], '李明': [3, 2], '王兰': [2, 2], '吗': [0], '是吗': [4, 0], '不': [4] },
  turns: [
    { id: 'hello', part: 0, task: 'Answer him.', ask: [['hi1'], ['hi2']], good: ['你好！'], tiles: ['你', '好', '不是', '什么'],
      r: { '你好': { ok: 1 }, '不是': { say: ['what'], mood: 'puzzled' }, '什么': { slow: 1 } } },

    { id: 'who', part: 3, task: 'Answer him.', v: {
        wang: { ask: [['wang']], good: ['不是，我叫{N}。', '我不是王兰。', '不是。'] },
        name: { ask: [['name'], ['called']], good: ['我叫{N}。', '我是{N}。'] } },
      tiles: ['不是', '不是', '是', '是', '我', '你', '叫', '{N}', '王兰', '什么'],
      r: { '我叫{N}|我是{N}|不是我叫{N}|不是我是{N}': { ok: 1, noise: 1, say: ['hi1'] },
        '不是|我不是王兰|不是我不是王兰|我不叫王兰': { v: { wang: { ok: 1, then: 'name' } }, say: ['what'], mood: 'puzzled' },
        '是|是我是王兰|我是王兰|我叫王兰|是我叫王兰': { v: { name: { say: ['what'], mood: 'puzzled' } }, say: ['hiwang'], wang: 1, next: 1, mood: 'happy' },
        '你叫什么名字|你叫什么': { say: ['iam', 'name'], knows: 1, then: 'name', asked: 1 },
        '你叫{N}|你是{N}': { say: ['notme', 'name'], knows: 1, then: 'name', asked: 1, mood: 'puzzled' },
        '我不是{N}': { say: ['what', 'name'], then: 'name', asked: 1, mood: 'puzzled' } } },

    { id: 'again', part: 0, task: 'The plane drowned you out. Tell him again.', noise: 1, ask: [['what'], ['whatname'], ['called']], good: ['我叫{N}。', '我是{N}。'], tiles: ['我', '你', '叫', '是', '什么', '{N}'],
      r: { '我叫{N}|我是{N}': { ok: 1, say: ['hi1'] }, '你好': { say: ['hi1', 'called'], asked: 1 }, '是': { say: ['what', 'name'], asked: 1, mood: 'puzzled' } } },

    { id: 'find', part: 2, task: 'Is this Li Ming? Find out.', ask: [[]], good: ['你是李明吗？', '你叫什么名字？', '你叫李明吗？'], tiles: ['你', '我', '是', '不是', '叫', '什么', '名字', '李明', '吗'],
      r: { '你是李明吗|你是李明': { ok: 1, any: [['yes1'], ['yes2']], tease: 1 }, '你叫李明吗|你叫李明': { ok: 1, say: ['yes3'] }, '你叫什么名字|你叫什么': { ok: 1, say: ['iam'] },
        '我是李明|我叫李明': { say: ['younot'], mood: 'happy', next: 1 }, '你不是李明|你不是李明吗': { say: ['iamlm'], next: 1 } } },

    { id: 'check', part: 3, alt: { good: ['是。', '是，我叫{N}。'], r: { '是|是我叫{N}|是我是{N}|我叫{N}|我是{N}': { ok: 1, end: 'name' }, '你好': { say: ['hi1'] } } }, task: 'Answer him.', ask: [['wangq']], good: ['不是，我叫{N}。', '我不是王兰。', '不是。'], tiles: ['不是', '不是', '是', '是', '我', '你', '叫', '{N}', '王兰'],
      r: { '不是|不是我叫{N}|不是我是{N}|我不是王兰|不是我不是王兰|我叫{N}|我是{N}': { ok: 1, end: 'name' },
        '是|是我叫王兰|是我是王兰|我叫王兰|我是王兰': { end: 'wang', wang: 1, next: 1 }, '你好': { say: ['hi1', 'wangq'], asked: 1 } } }
  ],
  says: { hi1: 'Hello!', hi2: 'Hello, hello!', wang: 'Are you Wang Lan?', name: 'What’s your name?', called: 'What are you called?', hiwang: 'Hello, Wang Lan!', what: 'What?', whatname: 'What name?', yes1: 'Yes, I’m Li Ming.', yes2: 'Yes, I’m Li Ming! Hello!', yes3: 'Yes, I’m called Li Ming.', iam: 'I’m called Li Ming.', younot: 'You’re not Li Ming! I’m Li Ming!', tease1: 'No, I’m not Li Ming.', tease2: 'Yes, I’m Li Ming!', notme: 'No! I’m called Li Ming.', iamlm: 'I’m Li Ming!', wangq: 'You’re called Wang Lan, right?', end: 'Good! Hello, hello!', endwang: 'Good! Hello, Wang Lan!', lmq: 'Are you Li Ming?' },
  en: { '是我叫{N}': 'Yes, I’m called {N}', '是我是{N}': 'Yes, I’m {N}', '你是什么名字': 'You are what name?', '你是王兰吗': 'Are you Wang Lan?', '你是王兰': 'You’re Wang Lan', '你叫王兰': 'You’re called Wang Lan', '我是李明吗': 'Am I Li Ming?', '你是{N}吗': 'Are you {N}?', '你不是王兰': 'You’re not Wang Lan', '你不是王兰吗': 'Aren’t you Wang Lan?', '我是王兰吗': 'Am I Wang Lan?', '我叫什么': 'What am I called?', '我叫什么名字': 'What’s my name?', '我是': 'I am…', '我叫': 'I’m called…', '你叫': 'You’re called…', '你是': 'You are…', '我': 'I', '你': 'You', '不是你叫{N}': 'No, you’re called {N}', '你好': 'Hello', '不是': 'No', '什么': 'What?', '是': 'Yes', '你叫什么名字': 'What’s your name?', '你叫什么': 'What are you called?', '我叫{N}': 'I’m called {N}', '我是{N}': 'I’m {N}', '不是我叫{N}': 'No, I’m called {N}', '不是我是{N}': 'No, I’m {N}', '我不是王兰': 'I’m not Wang Lan', '不是我不是王兰': 'No, I’m not Wang Lan', '我不叫王兰': 'I’m not called Wang Lan', '是我是王兰': 'Yes, I’m Wang Lan', '我是王兰': 'I’m Wang Lan', '我叫王兰': 'I’m called Wang Lan', '是我叫王兰': 'Yes, I’m called Wang Lan', '你叫{N}': 'You’re called {N}', '你是{N}': 'You’re {N}', '我不是{N}': 'I’m not {N}', '你是李明吗': 'Are you Li Ming?', '你叫李明吗': 'Are you called Li Ming?', '你是李明': 'You’re Li Ming', '你叫李明': 'You’re called Li Ming', '我是李明': 'I’m Li Ming', '我叫李明': 'I’m called Li Ming', '你不是李明': 'You’re not Li Ming', '你不是李明吗': 'Aren’t you Li Ming?' },
  py: { '是吗': 'shì ma', '什么': 'shénme', '名字': 'míngzi', '李明': 'Lǐ Míng', '王兰': 'Wáng Lán', '不是': 'bú shì', '杰克': 'Jiékè', '马克': 'Mǎkè', '安娜': 'Ānnà', '汤姆': 'Tāngmǔ', '艾玛': 'Àimǎ', '丽莎': 'Lìshā', '你': 'nǐ', '我': 'wǒ', '好': 'hǎo', '叫': 'jiào', '是': 'shì', '不': 'bù', '吗': 'ma' },
  clips: {"q-jake": {"t": "你叫杰克，是吗？", "m": "0032232022033000023222000"}, "q-mark": {"t": "你叫马克，是吗？", "m": "0032232220232000022220000"}, "q-anna": {"t": "你叫安娜，是吗？", "m": "003223223222000023222000"}, "q-tom": {"t": "你叫汤姆，是吗？", "m": "0032332222220000023220000"}, "q-emma": {"t": "你叫艾玛，是吗？", "m": "0032332232220000022220000"}, "q-lisa": {"t": "你叫丽莎，是吗？", "m": "0032332220232000022220000"},"hi1": {"t": "你好！", "m": "033232000"}, "hi2": {"t": "你好，你好！", "m": "00332332000322222000"}, "wang": {"t": "你是王兰吗？", "m": "0033232332320220000"}, "name": {"t": "你叫什么名字？", "m": "003323322232200232000"}, "called": {"t": "你叫什么？", "m": "0032233022320000"}, "hiwang": {"t": "你好，王兰！", "m": "00332232002322220000"}, "what": {"t": "什么？", "m": "32330000"}, "whatname": {"t": "什么名字？", "m": "00232322200220000"}, "yes1": {"t": "是，我是李明。", "m": "0023300033032200220000"}, "yes2": {"t": "是，我是李明！你好！", "m": "0023300032032200200000022320000"}, "yes3": {"t": "是，我叫李明。", "m": "0023300032032220020000"}, "iam": {"t": "我叫李明。", "m": "00332322202220000"}, "younot": {"t": "你不是李明！我是李明！", "m": "023233232220220000002322322022000"}, "tease1": {"t": "不是，我不是李明。", "m": "0033233000330222320020000"}, "tease2": {"t": "是，我是李明！", "m": "0023300033032200220000"}, "notme": {"t": "不是！我叫李明。", "m": "00332330000023233220220000"}, "iamlm": {"t": "我是李明！", "m": "00332232202200000"}, "wangq": {"t": "你叫王兰，是吗？", "m": "0032332222322000023220000"}, "end": {"t": "好！你好，你好！", "m": "003330000233232000232222000"}, "endwang": {"t": "好！你好，王兰！", "m": "003330000233232000322320000"}, "n-jake": {"t": "好！你好，杰克！", "m": "0033200002332320000230330000"}, "n-mark": {"t": "好！你好，马克！", "m": "0033300002332330002200332000"}, "n-anna": {"t": "好！你好，安娜！", "m": "003330000233232000332320000"}, "n-tom": {"t": "好！你好，汤姆！", "m": "0033300002332320002322222000"}, "n-emma": {"t": "好！你好，艾玛！", "m": "003330000233232000332220000"}, "n-lisa": {"t": "好！你好，丽莎！", "m": "0033300002332320003302320000"}, "hi1-s": {"t": "你好！", "m": "03323220000"}, "hi2-s": {"t": "你好，你好！", "m": "0023322320000232220220000"}, "wang-s": {"t": "你是王兰吗？", "m": "002322323222200200000"}, "name-s": {"t": "你叫什么名字？", "m": "003303320223220002220000"}, "called-s": {"t": "你叫什么？", "m": "002322322222220000"}, "what-s": {"t": "什么？", "m": "02323320000"}, "whatname-s": {"t": "什么名字？", "m": "00233232222022220000"}, "wangq-s": {"t": "你叫王兰，是吗？", "m": "0033233233223200000232220000"}, "iam-s": {"t": "我叫李明。", "m": "0033223222202000000"}, "yes1-s": {"t": "是，我是李明。", "m": "0023330002320332202200000"}, "lmq-s": {"t": "你是李明吗？", "m": "002332322202003200000"}, "iamlm-s": {"t": "我是李明。", "m": "0033203322022000000"}, "tease1-s": {"t": "不是，我不是李明。", "m": "0033233200033022232200000000"}}
};
