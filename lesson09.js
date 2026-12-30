// Lesson 09: The noodle shop. Same shape as lesson08.js, with the cook: about 42, very proud. He's back in Lesson 16.
// You came for dumplings and they've sold out, so you change your order. He pushes the chilli; you ask for less.
// The joke: his "not spicy" noodles are bright red all the same. Say 太辣了 and he's hurt. Say 好吃 and he's delighted.
// 'heat' remembers whether you gave in to the chilli: m (mild) or h (hot).
(window.LESSONS = window.LESSONS || {})['09'] = (() => {
  const D = ['', '一', '二', '三', '四', '五', '六', '七', '八', '九'], zh = n => (n > 19 ? D[Math.floor(n / 10)] : '') + (n > 9 ? '十' : '') + D[n % 10];
  const from = (list, f) => Object.fromEntries(list.flatMap(f)), en = {}, up = s => s[0].toUpperCase() + s.slice(1), add = (z, e) => (en[z] = en[z] || e, z), keys = list => list.map(x => add(...x)).join('|');
  const BILLS = [16, 23, 34], sum = Array.from({ length: 60 }, (x, i) => i + 1);
  const WANT = [['', ''], ['我要', 'I want '], ['要', 'I want '], ['我想吃', 'I’d like to eat '], ['想吃', 'I’d like to eat '], ['我想要', 'I’d like '], ['我要吃', 'I want to eat '], ['我吃', 'I’ll have ']];
  const food = (z, e, pre = [['', '']]) => pre.flatMap(([a, b]) => WANT.map(([w, x]) => [a + w + z, b + up(x + e)])), OK = [['', ''], ['好', 'OK. '], ['你好', 'Hello! ']];
  const SPICY = [['面条儿辣吗', 'Are the noodles spicy?'], ['辣吗', 'Is it spicy?'], ['好面条儿辣吗', 'OK. Are the noodles spicy?'], ['面条儿太辣吗', 'Are the noodles too spicy?'], ['面条儿很辣吗', 'Are the noodles very spicy?'], ['很辣吗', 'Is it very spicy?'], ['太辣吗', 'Is it too spicy?'], ['这个辣吗', 'Is this one spicy?']];
  const MILD = [['不要太辣', 'Not too spicy'], ['不要太辣的', 'Not one that’s too spicy'], ['我不要太辣的', 'I don’t want it too spicy'], ['我不要太辣', 'I don’t want it too spicy'], ['不要辣的', 'I don’t want it spicy'], ['我不要辣的', 'I don’t want it spicy'], ['不要辣', 'Not spicy'], ['我不要辣', 'I don’t want it spicy'], ['不要很辣的', 'I don’t want it very spicy'], ['不要很辣', 'Not very spicy'], ['我不要很辣的', 'I don’t want it very spicy'], ['不要', 'No, I don’t want that'], ['我不要', 'I don’t want that']];
  const mild = MILD.flatMap(([z, e]) => [[z, e], [z + '谢谢', e + ', thank you'], ['谢谢' + z, 'Thank you. ' + e], ['对不起' + z, 'Sorry. ' + e], ['对不起' + z + '谢谢', 'Sorry. ' + e + ', thank you'], ['不是' + z, 'No. ' + e], ...(/^不要/.test(z) && /辣/.test(z) && !/很/.test(z) ? [['请' + z, e + ', please']] : [])]).concat([['不是', 'No'], ['不是谢谢', 'No, thank you'], ['谢谢不是', 'Thank you, but no']]);
  const HOTTER = [['要', 'Yes, I do'], ['我要', 'I do'], ['是', 'Yes'], ['要辣的', 'I want it spicy'], ['我要辣的', 'I want it spicy'], ['是要辣的', 'Yes, I want it spicy'], ['是我要辣的', 'Yes, I want it spicy'], ['要太辣的', 'I want it too spicy'], ['我要太辣的', 'I want it too spicy'], ['要很辣的', 'I want it very spicy'], ['我要很辣的', 'I want it very spicy'], ['谢谢要', 'Thank you. Yes'], ['要谢谢', 'Yes, thank you'], ['要辣的谢谢', 'I want it spicy, thank you'], ['我要辣的谢谢', 'I want it spicy, thank you']];
  const TASTY = [['很好吃', 'It’s very good'], ['好吃', 'It’s good'], ['太好吃了', 'It’s so good'], ['面条儿很好吃', 'The noodles are very good'], ['面条儿好吃', 'The noodles are good'], ['面条儿太好吃了', 'The noodles are so good'], ['很好吃也很辣', 'It’s very good, and very spicy too'], ['好吃也很辣', 'It’s good, and very spicy too'], ['很辣也很好吃', 'It’s very spicy, and very good too'], ['很好吃有点儿辣', 'It’s very good. A bit spicy'], ['好吃有点儿辣', 'It’s good. A bit spicy'], ['有点儿辣很好吃', 'It’s a bit spicy. Very good'], ['很好吃也有点儿辣', 'It’s very good, and a bit spicy too'], ['好吃也有点儿辣', 'It’s good, and a bit spicy too'], ['很好吃太辣了', 'It’s very good! Too spicy!'], ['好吃太辣了', 'It’s good! Too spicy!'], ['太辣了很好吃', 'It’s too spicy! It’s very good']];
  const tasty = TASTY.flatMap(([z, e]) => [[z, e], [z + '谢谢', e + ', thank you'], ['谢谢' + z, 'Thank you. ' + e], ['对不起' + z, 'Sorry. ' + e]]);
  const OUCH = [['太辣了', 'It’s too spicy'], ['面条儿太辣了', 'The noodles are too spicy'], ['很辣', 'It’s very spicy'], ['面条儿很辣', 'The noodles are very spicy'], ['有点儿辣', 'It’s a bit spicy'], ['面条儿有点儿辣', 'The noodles are a bit spicy'], ['辣', 'Spicy'], ['太辣', 'Too spicy'], ['对不起太辣了', 'Sorry. It’s too spicy'], ['对不起很辣', 'Sorry. It’s very spicy'], ['对不起有点儿辣', 'Sorry. It’s a bit spicy']], BAD = [['不好吃', 'It’s not good'], ['面条儿不好吃', 'The noodles aren’t good'], ['对不起不好吃', 'Sorry. It’s not good']];
  // cold water, with the cold said straight away
  const DRINK = [['', ''], ['我想喝', 'I’d like to drink '], ['想喝', 'I’d like to drink '], ['我要', 'I want '], ['要', 'I want '], ['我想要', 'I’d like '], ['我要喝', 'I want to drink ']], drink = list => DRINK.flatMap(([w, x]) => list.map(([z, e]) => [w + z, up(x + e)]));
  const COLD = drink([['冷水', 'cold water'], ['一杯冷水', 'a cup of cold water'], ['一杯水要冷的', 'a cup of water, a cold one'], ['水要冷的', 'water, a cold one'], ['一杯冷的水', 'a cup of cold water'], ['冷的水', 'cold water']]), WATER = drink([['水', 'water'], ['一杯水', 'a cup of water']]), TEA = drink([['茶', 'tea'], ['一杯茶', 'a cup of tea'], ['热水', 'hot water'], ['一杯热水', 'a cup of hot water']]);
  const JUSTCOLD = [['不要热的要冷的', 'Not a hot one. I want a cold one'], ['我不要热的要冷的', 'I don’t want a hot one. I want a cold one'], ['不要热的我要冷的', 'Not a hot one. I want a cold one'], ['要冷的', 'I want a cold one'], ['我要冷的', 'I want a cold one'], ['我想要冷的', 'I’d like a cold one'], ['冷的', 'A cold one'], ['不要热的', 'Not a hot one'], ['我不要热的', 'I don’t want a hot one'], ['我要冷的不要热的', 'I want a cold one, not a hot one'], ['要冷的不要热的', 'A cold one, not a hot one'], ['不要', 'No, I don’t want that'], ['我不要', 'I don’t want that'], ['不要要冷的', 'No. I want a cold one'], ['不要热水', 'Not hot water'], ['我不要热水', 'I don’t want hot water']];
  const STOP = '对不起请再说一遍|请再说一遍|再说一遍|对不起再说一遍|请说慢一点儿|对不起请说慢一点儿|说慢一点儿|慢一点儿|请慢一点儿|请慢一点儿说|对不起请慢一点儿|对不起请慢一点儿说|请再说慢一点儿';
  const NOODLES = keys(food('面条儿', 'noodles', [['', ''], ['好', 'OK. '], ['对不起', 'Sorry. ']]));
  const turns = [
    { id: 'eat', part: 0, tray: [], task: 'You’ve been thinking about dumplings all morning. Order some.', ask: [['z-open']], good: ['我想吃饺子。', '你好！我要饺子。'], tiles: ['你好', '我', '想', '吃', '要', '饺子', '面条儿', '什么', '是'],
      r: { [keys(food('饺子', 'dumplings', [['', ''], ['你好', 'Hello! ']]))]: { ok: 1 }, [keys(food('面条儿', 'noodles', [['', ''], ['你好', 'Hello! ']]))]: { mood: 'happy', say: ['z-proud'], why: 'He’s delighted, but you came for dumplings.' }, '你好': { mood: 'happy' }, [add('我是饺子', 'I am a dumpling')]: { say: ['z-what'], mood: 'puzzled' } } },

    { id: 'sold', part: 0, task: 'Not what you hoped. Change your order.', tray: ['i9-steamer'], tiles: ['好', '对不起', '我', '要', '想', '吃', '面条儿', '饺子', '米饭', '辣', '吗'], v: {
        none: { ask: [['z-none']], good: ['好，我要面条儿。', '我想吃面条儿。', '面条儿辣吗？'] },
        gone: { ask: [['z-gone']], good: ['好，我要面条儿。', '我想吃面条儿。', '面条儿辣吗？'] },
        after: { later: 1, ask: [['z-noodq']], good: ['好，我要面条儿。', '要。'] } },
      r: { [NOODLES]: { ok: 1, say: ['z-good'] }, [add('要', 'Yes, I do') + '|' + add('好要', 'OK, yes')]: { v: { after: { ok: 1, say: ['z-good'] } }, say: ['z-noodq'], asked: 1, then: 'after', mood: 'happy' }, '好': { v: { after: { ok: 1, say: ['z-good'] } }, say: ['z-eat'], asked: 1, mood: 'happy' },
        [keys(SPICY.filter(([z]) => !/[很太这]/.test(z)))]: { ok: 1, knows: 1, say: ['z-bit'], then: 'after' },
        [keys(food('饺子', 'dumplings', [['', ''], ['好', 'OK. '], ['对不起', 'Sorry. ']]))]: { say: ['z-nodump', 'z-noodq'], asked: 1, then: 'after', mood: 'puzzled', why: 'You asked for dumplings again. They’ve sold out.' },
        [keys(food('米饭', 'rice', [['', ''], ['好', 'OK. ']]))]: { say: ['z-mine', 'z-noodq'], asked: 1, then: 'after', mood: 'puzzled', why: 'Just rice? He won’t hear of it.' }, [add('对不起', 'Sorry')]: { mood: 'happy' } } },

    // skipped if you've already asked
    { id: 'find', part: 1, tray: [], task: 'Before he starts cooking, find out if the noodles are spicy.', ask: [[]], good: ['面条儿辣吗？', '辣吗？'], tiles: ['面条儿', '辣', '吗', '很', '太', '是', '我', '好吃', '这个'],
      r: { [keys(SPICY)]: { ok: 1, say: ['z-bit'] }, [keys([['面条儿好吃吗', 'Are the noodles good?'], ['好吃吗', 'Is it good?']])]: { say: ['z-proud'], mood: 'happy' }, [keys([['面条儿很辣', 'The noodles are very spicy'], ['面条儿辣', 'The noodles are spicy'], ['面条儿太辣', 'The noodles are too spicy'], ['很辣', 'It’s very spicy'], ['我很辣', 'I’m very spicy']])]: { say: ['z-what'], mood: 'puzzled' } } },

    // give in to the chilli and it isn't marked wrong. He's thrilled, and you eat it
    { id: 'chilli', part: 1, tray: [], task: 'He loves chilli. You don’t. Turn it down, and be nice about it.', tiles: ['对不起', '谢谢', '请', '我', '要', '不要', '太', '很', '辣', '的', '是', '不是'], v: { ask: { ask: [['z-hotq']], good: ['不要太辣，谢谢。', '不要辣的，谢谢。', '不要太辣。'] }, push: { ask: [['z-hotq2']], good: ['不是，不要太辣。', '不要太辣，谢谢。', '不要辣的，谢谢。'] } },
      r: { [keys(mild)]: { ok: 1, set: { heat: 'm' }, say: ['z-mild'] }, [keys(HOTTER)]: { quiet: 1, set: { heat: 'h' }, say: ['z-veryhot'] }, [keys([['太辣', 'Too spicy'], ['很辣', 'Very spicy'], ['辣', 'Spicy'], ['辣的', 'A spicy one']])]: { say: ['z-what'], mood: 'puzzled' } } },

    { id: 'taste', part: 2, pick: 'heat', tray: ['i9-noodles'], task: 'Tell him what you think.', tiles: ['面条儿', '很', '很', '好吃', '也', '太', '辣', '了', '有点儿', '不', '不是', '谢谢', '对不起'], v: {
        m: { task: 'That’s his “not spicy”. It’s bright red, and it’s very good. Tell him what you think.', ask: [['z-serve']], good: ['很好吃！', '很好吃，也很辣。', '太辣了！'] },
        h: { task: 'You said yes to the chilli. Your eyes are watering, but it’s very good. Tell him what you think.', ask: [['z-serve']], good: ['很好吃！', '很好吃，也很辣。', '太辣了！'] },
        sad: { later: 1, task: 'Now you’ve hurt him. Cheer him up.', ask: [['z-notgood']], good: ['很好吃！', '很好吃，也很辣。', '太好吃了！'] } },
      r: { [keys(tasty)]: { ok: 1, say: ['z-proud'] }, [keys(OUCH)]: { v: { m: { ok: 1, say: ['z-hurt'], mood: 'puzzled', then: 'sad' }, h: { ok: 1, say: ['z-hurt'], mood: 'puzzled', then: 'sad' } }, say: ['z-notgood'], asked: 1, mood: 'puzzled', why: 'He knows. Tell him it’s good.' }, [keys(BAD)]: { say: ['z-notgood'], asked: 1, then: 'sad', mood: 'puzzled', why: 'Ouch. You do like it, though.' }, // 不是，很好吃 and 不是很好吃 look the same here. Once he's hurt, it can only be the kind one
        [add('不是很好吃', 'It’s not very good')]: { v: { sad: { ok: 1, say: ['z-proud'] } }, say: ['z-notgood'], asked: 1, then: 'sad', mood: 'puzzled', why: 'Ouch. You do like it, though.' }, '谢谢': { say: ['z-goodq'], asked: 1, mood: 'happy' }, '对不起': { say: ['z-notgood'], asked: 1, then: 'sad', mood: 'puzzled' } } },

    { id: 'water', part: 2, task: 'Your mouth is on fire. Get some cold water.', tiles: ['我', '想', '喝', '要', '不要', '一杯', '水', '茶', '热', '冷', '的', '的'], v: {
        what: { ask: [['z-drink']], good: ['我要一杯冷水。', '我想喝冷水。', '我想喝水。'] },
        temp: { later: 1, ask: [['z-hotw']], good: ['不要热的，要冷的。', '要冷的。', '不要。'] } },
      r: { [keys(COLD)]: { ok: 1, say: ['z-okcold'] }, [keys(WATER)]: { v: { what: { ok: 1, then: 'temp' }, temp: { say: ['z-hotw'], asked: 1 } } }, [keys(JUSTCOLD.filter(([z]) => !/^我?不要$/.test(z)))]: { v: { temp: { ok: 1, say: ['z-okcold'] } }, say: ['z-what'], mood: 'puzzled', why: 'A cold what? Say water too.' }, [keys(JUSTCOLD.filter(([z]) => /^我?不要$/.test(z)))]: { v: { temp: { ok: 1, say: ['z-okcold'] } }, say: ['z-what'], mood: 'puzzled' },
        [keys(TEA)]: { say: ['z-drink'], asked: 1, mood: 'happy', why: 'That’s hot too. You need something cold.' }, [keys([['要', 'Yes, I do'], ['要热的', 'I want a hot one'], ['我要热的', 'I want a hot one'], ['热的', 'A hot one'], ['我要', 'I do']])]: { say: ['z-hotw'], asked: 1, mood: 'happy', then: 'temp', why: 'Hot water, on that? Try again.' } } },

    { id: 'pay', part: 2, tray: ['i9-empty', 'i8-water'], keep: 'bill', once: 1, pay: 1, task: 'You finished the bowl. Pay him, or ask him to say it again.', tiles: ['对不起', '请', '再', '说', '一遍', '慢', '一点儿'],
      v: from(BILLS, b => [[`b${b}`, { ask: [[`z-b${b}`]], good: [`${zh(b)}块。`, '请再说一遍。', '请说慢一点儿。'] }], [`b${b}s`, { later: 1, ask: [[`z-b${b}-s`]], good: [`${zh(b)}块。`] }]]),
      r: { ...from(sum, n => [[add(`${zh(n)}块`, `${n} kuai`), { v: from(BILLS, b => ['', 's'].map(s => [`b${b}${s}`, n == b ? { ok: 1, say: ['z-thx'] } : { say: ['z-no', `z-b${b}-s`], asked: 1, mood: 'puzzled' }])) }]]), [STOP]: { v: from(BILLS, b => ['', 's'].map(s => [`b${b}${s}`, { ok: 1, then: `b${b}s` }])) }, '对不起': { mood: 'happy' } } }
  ];
  return {
    words: [['吃', 'chī', 'to eat', 1], ['面条儿', 'miàntiáor', 'noodles', 1], ['饺子', 'jiǎozi', 'dumplings', 1], ['好吃', 'hǎochī', 'good, tasty', 1], ['太', 'tài', 'too', 1], ['辣', 'là', 'spicy', 1], ['没有', 'méiyǒu', 'there isn’t, not have'], ['米饭', 'mǐfàn', 'rice'], ['菜', 'cài', 'food, a dish'], ['有点儿', 'yǒudiǎnr', 'a bit'], ['非常', 'fēicháng', 'extremely']],
    id: '09', title: 'The noodle shop',
    can: 'Order food, change your mind when it’s sold out, ask for it less spicy, and say it’s good.',
    icon: '<svg width="42" height="42" viewBox="0 0 48 48" fill="none" stroke="#ffd0a0" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path fill="#ffd0a0" fill-opacity=".24" d="M5 25h38c0 9-6 14-11 16H16C11 39 5 34 5 25z"/><path d="M27 25L40 5M33 25L45 9M13 25c0-6 5-6 5-11M20 25c0-5 4-5 4-9"/></svg>',
    bg: 'bg9.jpg', bgAlt: 'A small steamy noodle shop at lunchtime', dusk: 0,
    // under, lean, head, e, m, back and cross are the hotel owner's, to be replaced by the cook's from the pictures chat
    who: { img: 'ck-', alt: 'The cook, in a white cap and a dark blue apron', voice: 'z-', under: 16, lean: 1.06, head: 97, e: [156, 138, 80, 38], m: [168, 175, 56, 33], desk: 'front9.png', back: 1180 / 1688, cross: 345 },
    noise: 'kitchen',
    scene: { arrive: [], meet: [], cut: [[], [], [], [], []] },
    fin: ['z-bye', 'z-bye'],
    txt: { met: 'No dumplings, a burning mouth, and one very happy cook.', wrong: '', fix: '', silent: 'It was your turn to speak.', believes: '', still: '' },
    arrive: [['Lunchtime. You’ve heard this place has wonderful dumplings.', 3200], ['So has everyone else.', 2000], ['The cook looks at you as if you’re about to have the best meal of your life.', 3800]],
    parts: [
      { t: 'What would you like to eat?', beats: [
        { k: 'tap', c: 'z-eat-s', g: ['you', 'would like to', 'eat', 'what'], n: '吃 is eat, and 饺子 is dumplings. Tell him you’d like to eat dumplings.', line: ['我', '想', '吃', '饺子'], then: 'z-nod', served: ['i9-steamer'], tg: ['sorry', 'there aren’t any', 'dumplings'], tn: '没有 is the opposite of 有: there isn’t any.' },
        { k: 'fill', tray: ['i9-steamer'], c: 'z-have', g: ['there’s', 'noodles', 'also', 'there’s', 'rice'], n: '面条儿 is noodles. Say OK, you want noodles.', ok: ['好', '我', '要', '面条儿'], tiles: ['我', '面条儿', '饺子', '好', '是', '要'], then: 'z-good' },
        { k: 'ear', n: 'Has he got any?', o: ['Yes', 'No'], r: [['z-hasn', 0], ['z-non', 1], ['z-nodump', 1], ['z-hasn', 0]] } ] },
      { t: 'Is it spicy?', beats: [
        { k: 'tap', n: '辣 is spicy. Ask before you order: are the noodles spicy?', line: ['面条儿', '辣', '吗'], q: 1, then: 'z-bit', tg: ['a bit', 'spicy'], tn: '有点儿 is “a bit”. A proud cook’s “a bit” can mean a lot.' },
        { k: 'tap', c: 'z-hotq-s', g: ['want', 'spicy', 'one', '?'], n: '太 is too. Ask for it not too spicy.', line: ['不要', '太', '辣'], then: 'z-mild', tg: ['OK', 'not', 'spicy'] },
        { k: 'fill', c: 'z-hotq2', hide: 1, n: 'He’s pushing the chilli. Say not too spicy, thank you.', ok: ['不要', '太', '辣', '谢谢'], tiles: ['谢谢', '太', '要', '辣', '不要', '很'], then: 'z-mild' },
        { k: 'ear', n: 'How spicy does he say it is?', o: ['A bit', 'Extremely'], r: [['z-bit', 0], ['z-veryhot', 1], ['z-bit', 0], ['z-veryhot', 1]] } ] },
      { t: 'Is it good?', beats: [
        { k: 'tap', tray: ['i9-noodles'], c: 'z-goodq-s', g: ['tasty', '?'], n: '好吃 is good to eat. Tell him it’s very good.', line: ['很', '好吃'], then: 'z-proud', tg: ['I', '’s', 'food', 'extremely', 'tasty'] },
        { k: 'tap', tray: ['i9-noodles'], n: 'Now the truth. 太 and 了 go either side: it’s too spicy!', line: ['太', '辣', '了'], then: 'z-hurt', tm: 'puzzled', tn: 'Oh dear. He takes that personally.' },
        { k: 'fill', tray: ['i9-noodles'], c: 'z-notgood', hide: 1, m: 'puzzled', n: 'Be honest and kind. Say it’s very good, and very spicy too.', ok: ['很', '好吃', '也', '很', '辣'], tiles: ['辣', '很', '也', '好吃', '很', '不'], then: 'z-proud' },
        { k: 'ear', n: 'Is he pleased, or hurt?', o: ['Pleased', 'Hurt'], r: [['z-notgood', 1], ['z-proud', 0], ['z-hurt', 1], ['z-mine', 0]] } ] },
      { t: 'From memory', again: 1, beats: [
        { k: 'free', n: 'You’d like to eat dumplings. Say so.', ok: ['我想吃饺子', '想吃饺子', '我要吃饺子', '我要饺子', '我想要饺子'], tiles: ['吃', '饺子', '喝', '我', '想', '要'], then: 'z-nod' },
        { k: 'free', n: 'Ask if the noodles are spicy.', ok: ['面条儿辣吗', '面条儿很辣吗'], tiles: ['吗', '辣', '是', '面条儿', '很'], then: 'z-bit' },
        { k: 'free', n: 'You’re offered chilli. Ask for not too spicy.', ok: ['不要太辣', '不要太辣的', '我不要太辣的', '我不要太辣'], tiles: ['太', '要', '辣', '不要', '的', '我'], then: 'z-mild' },
        { k: 'free', n: 'How many people? Just you. Say one person.', ok: ['一个人'], tiles: ['人', '两', '一个', '一杯', '是'] },
        { k: 'free', n: 'Order a cup of hot tea and a cup of cold water.', ok: ['一杯热茶和一杯冷水', '一杯冷水和一杯热茶'], tiles: ['冷', '茶', '一杯', '和', '水', '热', '一杯'] },
        { k: 'free', n: 'Say it’s very good, and you’re very happy.', ok: ['很好吃我很高兴', '很好吃我也很高兴', '我很高兴很好吃'], tiles: ['高兴', '好吃', '很', '我', '辣', '很', '也'], then: 'z-proud' } ] },
      { t: 'At the counter', meet: 1, go: 'Sit down', intro: 'Now for real. Order lunch. You don’t like it hot, and he’s very proud of his chilli, so be kind.' }
    ],
    tone: { '吃': [1], '面条儿': [4, 2], '饺子': [3, 0], '好吃': [3, 1], '太': [4], '辣': [4], '没有': [2, 3], '米饭': [3, 4], '菜': [4], '有点儿': [2, 3], '非常': [1, 2], '不辣': [2, 4] },
    gl: { '吃': 'eat', '面条儿': 'noodles', '饺子': 'dumplings', '好吃': 'good to eat', '太': 'too', '辣': 'spicy', '没有': 'there isn’t', '米饭': 'rice', '菜': 'food', '有点儿': 'a bit', '非常': 'extremely', '了': 'the word that goes with 太' },
    why: { '面条儿是辣吗': 'There’s no 是 before 辣.', '面条儿是很辣吗': 'There’s no 是 before 辣.', '是面条儿辣吗': 'There’s no 是 here.', '太辣不要': '不要 goes first.', '太辣好吃': 'Those pull different ways. Try 很好吃.', '太好吃': 'Close. 太 needs 了 after it: 太好吃了.', '我吃想饺子': '想 comes before 吃.', '我想饺子': 'That’s “I miss dumplings.” Add 吃, to eat.', '水冷': '冷 comes before 水.', '一杯水冷': '冷 comes before 水.' },
    turns,
    says: { 'z-open': 'Hello! What would you like to eat?', 'z-eat': 'What would you like to eat?', 'z-nod': 'Sorry, there aren’t any dumplings.', 'z-have': 'There are noodles, and there’s rice too.', 'z-none': 'Sorry, no dumplings. There are noodles, and rice too.', 'z-gone': 'The dumplings are all gone! There are noodles, and rice too.', 'z-nodump': 'No, there are no dumplings!', 'z-hasn': 'There are noodles!', 'z-non': 'There aren’t any noodles.', 'z-noodq': 'Do you want noodles?', 'z-good': 'OK, noodles!', 'z-bit': 'A bit spicy.', 'z-hotq': 'Do you want it spicy?', 'z-hotq2': 'You want it extremely spicy, right?', 'z-mild': 'OK, not spicy!', 'z-veryhot': 'OK! Extremely spicy!', 'z-serve': 'Your noodles! Is it good?', 'z-goodq': 'Is it good?', 'z-proud': 'My food is extremely good!', 'z-mine': 'My noodles are extremely good!', 'z-hurt': 'Too spicy?', 'z-notgood': 'It’s not good?', 'z-drink': 'What would you like to drink? There’s tea, and water too.', 'z-hotw': 'Do you want it hot?', 'z-okcold': 'OK, cold water!', 'z-thx': 'Good, thank you!', 'z-no': 'No, no!', 'z-what': 'What?', 'z-bye': 'Thank you! Goodbye!', ...from(BILLS, b => [[`z-b${b}`, `${b} kuai, thank you!`]]) },
    en: { ...en, '好我要面条儿': 'OK. I want noodles', '你好我要饺子': 'Hello! I want dumplings', '一个人': 'One person', '一杯热茶和一杯冷水': 'A cup of hot tea and a cup of cold water', '一杯冷水和一杯热茶': 'A cup of cold water and a cup of hot tea', '很好吃我很高兴': 'It’s very good. I’m very happy', '很好吃我也很高兴': 'It’s very good, and I’m very happy too', '我很高兴很好吃': 'I’m very happy. It’s very good' },
    py: { '吃': 'chī', '面条儿': 'miàntiáor', '饺子': 'jiǎozi', '好吃': 'hǎochī', '太': 'tài', '辣': 'là', '没有': 'méiyǒu', '米饭': 'mǐfàn', '菜': 'cài', '有点儿': 'yǒudiǎnr', '非常': 'fēicháng', '不辣': 'bú là' },
    clips: Object.fromEntries(Object.entries({
      'z-open': '您好！您想吃什么？', 'z-eat': '您想吃什么？', 'z-eat-s': '您想吃什么？', 'z-nod': '对不起，没有饺子。', 'z-have': '有面条儿，也有米饭。', 'z-none': '对不起，没有饺子。有面条儿，也有米饭。', 'z-gone': '饺子没有了！有面条儿，也有米饭。', 'z-nodump': '没有，没有饺子！', 'z-hasn': '有面条儿！', 'z-non': '没有面条儿。', 'z-noodq': '要面条儿吗？', 'z-good': '好，面条儿！', 'z-bit': '有点儿辣。', 'z-hotq': '要辣的吗？', 'z-hotq-s': '要辣的吗？', 'z-hotq2': '要非常辣的，是吗？', 'z-mild': '好，不辣！', 'z-veryhot': '好！非常辣！', 'z-serve': '您的面条儿！好吃吗？', 'z-goodq': '好吃吗？', 'z-goodq-s': '好吃吗？', 'z-proud': '我的菜非常好吃！', 'z-mine': '我的面条儿非常好吃！', 'z-hurt': '太辣？', 'z-notgood': '不好吃吗？', 'z-drink': '您想喝什么？有茶，也有水。', 'z-hotw': '要热的吗？', 'z-okcold': '好，冷水！', 'z-thx': '好，谢谢！', 'z-no': '不是，不是！', 'z-what': '什么？', 'z-bye': '谢谢！再见！',
      ...from(BILLS, b => [[`z-b${b}`, `${zh(b)}块，谢谢！`], [`z-b${b}-s`, `${zh(b)}块，谢谢！`]])
    }).map(([k, t]) => [k, { t, m: '' }]))
  };
})();
