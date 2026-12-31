// Lesson 20: Family. The same table, later. Li Ming and the driver have gone to fight over the bill, so it's you and Wang Lan.
// Any true answer is right, "no" and nobody included, so three turns are read by code ('read') instead of matched against a list.
// Nobody is ever assumed to have anyone, and nobody is asked about unless the learner has named them.
// The catch: she says your family back to you, and usually gets one thing slightly wrong: the number, or an older brother for a younger one.
// Say 是 and she believes it. 'recap' is what she says (c4 is four people, s-didi a younger brother), 'fn' how many you said.
// Saved for Lesson 24: 'fam', only the people the learner named, and 'famask', the one she'll ask about. Nothing else is kept.
// 'r' on those turns only lists the example answers, for the checks. 'read' is asked first.
(window.LESSONS = window.LESSONS || {})['20'] = (() => {
  const en = {}, J = (...c) => c.reduce((a, b) => a.flatMap(([z, e]) => b.map(([y, f]) => [z + y, [e, f].filter(Boolean).join(' ')]))).map(([z, e]) => { en[z] = (e[0].toUpperCase() + e.slice(1)).replace(/\.$/, ''); return z; }).join('|');
  const from = (list, f) => Object.fromEntries(list.flatMap(f)), HUH = { say: ['w-what'], mood: 'puzzled' }, rnd = a => a[Math.floor(Math.random() * a.length)];
  // everyone there's a word for: Chinese, English, plural, and who's 他 or 她
  const WHO = { gege: ['哥哥', 'older brother', '他'], jiejie: ['姐姐', 'older sister', '她'], didi: ['弟弟', 'younger brother', '他'], meimei: ['妹妹', 'younger sister', '她'], haizi: ['孩子', 'child', '他'], baba: ['爸爸', 'dad', '他'], mama: ['妈妈', 'mum', '她'] }, FAM = Object.keys(WHO), PAIR = { gege: 'didi', didi: 'gege', jiejie: 'meimei', meimei: 'jiejie' }, SIBS = Object.keys(PAIR);
  const D = ['', '一', '二', '三', '四', '五', '六', '七', '八', '九'], WORDS = ['no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten'];
  const zh = n => (n > 19 ? D[Math.floor(n / 10)] : '') + (n > 9 ? '十' : '') + D[n % 10], people = n => (n == 2 ? '两' : zh(n)) + '口人', say = n => WORDS[n] || '' + n;
  // a number up to 99, or 0 if it isn't one
  const num = z => { if (z == '两') return 2; const m = z.match(/^(?:([二三四五六七八九])?(十))?([一二三四五六七八九])?$/); return m && z ? (m[2] ? (m[1] ? D.indexOf(m[1]) : 1) * 10 : 0) + (m[3] ? D.indexOf(m[3]) : 0) : 0; };
  const N = '([一二两三四五六七八九十]+)', TWO = { why: 'For two of something it’s 两: 两口人.', mood: 'puzzled' };
  // ---------- how many are in your family
  const count = k => { const m = k.match(new RegExp(`^(?:我家有|我家|有|我有)?${N}(口人|个人|口|人)$`)); if (!m) return; const n = num(m[1]); if (!n) return { why: 'That’s not a number yet.', mood: 'puzzled' }; if (n == 2 && m[1] == '二') return TWO;
    if (m[2] == '人') return { why: 'Families are counted in mouths. Put 口 before 人.', mood: 'puzzled' }; if (m[2] == '口') return { why: 'Nearly. Finish with 人.', mood: 'puzzled' };
    return { ok: 1, set: { fn: n, fam: [], famask: null }, say: [], e: n == 1 ? 'There’s one of us' : `There are ${say(n)} of us` }; };
  // ---------- who they are, in any order and any number. 没有 in front of somebody means they aren't there, so they aren't kept
  const NAMES = Object.fromEntries(FAM.map(f => [WHO[f][0], f])), ANY = Object.keys(NAMES).join('|');
  const list = (k, S) => { let t = k, m, no = 0, me = 0, has = [], out = [], last = '', any = 0;
    if (k == '没有' || k == '我没有') return { ok: 1, set: { fam: [], famask: null }, say: ['w-20-got'], e: 'I haven’t got any' };
    while (t) {
      if (m = t.match(/^(我家没有|我没有|也没有|没有)/)) { no = 1; last = 'v'; }
      else if (m = t.match(/^(我家有|我有|家有|也有|有)/)) { no = 0; last = 'v'; }
      else if (m = t.match(new RegExp(`^(?:(一个|两个|三个))?(${ANY})`))) { const f = NAMES[m[2]], c = { 一个: 1, 两个: 2, 三个: 3 }[m[1]] || 0; any = 1; (no ? out : has).push([f, c]); last = 'p'; }
      else if (last == 'p' && (m = t.match(/^和/))) last = 'and';
      else if (m = t.match(/^我/)) { me = 1; last = 'p'; }
      else return;
      t = t.slice(m[0].length); }
    if (last == 'and' || last == 'v') return { why: last == 'and' ? '和 needs somebody after it.' : 'That needs somebody after it.', mood: 'puzzled' };
    if (!any && !me) return;
    const fam = FAM.filter(f => has.some(h => h[0] == f)), kin = fam.filter(f => SIBS.includes(f) || f == 'haizi'), famask = fam.length ? rnd(kin.length ? kin : fam) : null;
    const nm = ([f, c]) => f == 'haizi' && c > 1 ? WORDS[c] + ' children' : c > 1 ? `${WORDS[c]} ${WHO[f][1]}s` : /baba|mama/.test(f) ? WHO[f][1] : (/^[aeiou]/.test(WHO[f][1]) ? 'an ' : 'a ') + WHO[f][1], join = a => a.length > 1 ? a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1] : a[0], a = [...has.map(nm), ...(me ? ['me'] : [])], b = out.map(nm);
    let e = [a.length ? (a.length == 1 && me ? 'just me' : join(a)) : '', b.length ? 'no ' + join(b).replace(/\b(a|an) /g, '').replace(/child$/, 'children') : ''].filter(Boolean).join(', and '); e = e[0].toUpperCase() + e.slice(1);
    return { ok: 1, set: { fam, famask }, say: ['w-20-got'], e }; };
  // ---------- how old they are
  const age = (k, l, S) => { if (/^(我)?不知道$/.test(k)) return { ok: 1, say: ['w-ok'], e: 'I don’t know' };
    const m = k.match(new RegExp(`^(他|她|我(?:的)?(?:${ANY}))?(是|有)?${N}(岁)?$`)); if (!m) return; const n = num(m[3]); if (!n) return { why: 'That’s not a number yet.', mood: 'puzzled' };
    if (m[2]) return { why: `No ${m[2]} with an age. Go straight to the number.`, mood: 'puzzled' }; if (!m[4]) return { why: 'Finish it with 岁, years old.', mood: 'puzzled' }; if (n == 2 && m[3] == '二') return { why: 'Two years old is 两岁.', mood: 'puzzled' };
    return { ok: 1, say: ['w-20-oh'], e: n == 1 ? 'One year old' : `${n < 11 ? say(n)[0].toUpperCase() + say(n).slice(1) : n} years old` }; };
  // ---------- she says it back. One time in four she's right
  const which = S => { const n = S.fn || 0, fam = S.fam || [], sibs = SIBS.filter(f => fam.includes(f) && !fam.includes(PAIR[f])), has = SIBS.filter(f => fam.includes(f)), can = c => c > 1 && c < 11, w = []; let key;
    if (Math.random() < .25) { if (can(n)) w.push('c' + n); if (has.length) w.push('s-' + rnd(has)); }
    if (!w.length) { const near = [n + 1, n - 1].filter(can); if (sibs.length) w.push('s-' + PAIR[rnd(sibs)]); w.push('c' + (near.length ? rnd(near) : 10)); }
    key = rnd(w); S.recap = key; S.recapok = 1; const c = key[0] == 'c', right = c ? key == 'c' + n : fam.includes(key.slice(2)), mine = c ? people(n) : WHO[PAIR[key.slice(2)]][0], hers = c ? people(+key.slice(1)) : WHO[key.slice(2)][0];
    return [key, { good: right ? ['是！'] : c ? [`不是，是${mine}。`, `不是${hers}，是${mine}。`, `我家有${mine}。`] : [`不是${hers}，是${mine}。`, `不是，我有${mine}。`] }]; };
  const recap = (k, l, S, vk) => { const c = vk[0] == 'c', n = S.fn, right = c ? vk == 'c' + n : (S.fam || []).includes(vk.slice(2)), yes = { ok: 1, set: { recapok: 1 }, say: ['w-20-iknow'] }, fixed = { ok: 1, set: { recapok: 1 }, say: ['w-20-sorry'] };
    if (/^(是|是是)$/.test(k)) return right ? { ...yes, e: 'Yes' } : { quiet: 1, set: { recapok: 0 }, say: ['w-20-iknow'], mood: 'happy', e: 'Yes' };
    if (k == '不是') return right ? { ...HUH, why: 'But that is what you told her.', e: 'No' } : { say: [c ? 'w-20-howmany' : 'w-20-whoq'], asked: 1, mood: 'puzzled', why: 'So what’s right? Say it again.', e: 'No' };
    if (c) { const m = k.match(new RegExp(`^(是|不是)?(?:${N}口人)??(是)?(我家有|有)?${N}口人$`)); if (!m) return; const a = num(m[5]), was = m[2] ? num(m[2]) : 0, her = +vk.slice(1); if (m[5] == '二') return TWO; if (m[2] && m[1] != '不是') return;
      const e = `${m[1] == '不是' ? was ? `Not ${say(was)}. ` : 'No. ' : ''}There ${a == 1 ? 'is one' : 'are ' + say(a)} of us`; if (m[1] == '不是' && !was && !m[3] && !m[4]) return { why: `That says it isn’t ${say(a)}. What is it?`, mood: 'puzzled' };
      if (a == n && was != n) return right ? { ...yes, e } : { ...fixed, e }; if (a == her) return { quiet: 1, set: { recapok: 0 }, say: ['w-20-iknow'], mood: 'happy', e }; return { ...HUH, why: `You told her ${say(n)}.`, e }; }
    // a brother or a sister. Denying hers is enough; naming yours is better
    const her = WHO[vk.slice(2)], me = WHO[PAIR[vk.slice(2)]], fam = S.fam || [], O = `(?:一个)?(${SIBS.map(s => WHO[s][0]).join('|')})`, m = k.match(new RegExp(`^(是|不是)?(?:${O}是)?(?:(我没有|没有|我不是|不是|我有|有|是)?${O})?(?:(我有|有|也有|是)${O})?$`)); if (k == '没有' || k == '我没有') return right ? { ...HUH, why: 'But you told her you have.', e: 'No, I haven’t' } : { ...fixed, e: 'No, I haven’t' }; if (!m || !(m[4] || m[6])) return;
    const neg = /没有|不是/.test(m[3] || '') || m[1] == '不是' && !m[3] && !m[2] && m[4], said = neg ? m[6] : m[6] || m[4], den = neg ? m[4] : m[2], nm = z => WHO[NAMES[z]][1], e = `${m[1] == '是' ? (m[3] ? 'Yes. ' : 'It’s this: ') : m[1] && !den ? 'No. ' : ''}${den ? `Not ${/^[aeiou]/.test(nm(den)) ? 'an' : 'a'} ${nm(den)}` : ''}${said ? `${den ? '. A' : 'A'}${/^[aeiou]/.test(nm(said)) ? 'n' : ''} ${nm(said)}` : ''}`;
    if (den && !said) return den == her[0] && !right ? { ...fixed, e } : { ...HUH, why: 'That’s not what you told her.', e };
    if (fam.includes(NAMES[said]) && !(den && fam.includes(NAMES[den]))) return right ? { ...yes, e } : { ...fixed, e }; if (said == her[0]) return { quiet: 1, set: { recapok: 0 }, say: ['w-20-iknow'], mood: 'happy', e }; return { ...HUH, why: 'That’s not what you told her.', e }; };
  const COUNTS = [2, 3, 4, 5, 6, 7, 8, 9, 10], NUMS = ['一', '两', '二', '三', '四', '五', '六', '七', '八', '九', '十'], EN = { baba: 'your dad', mama: 'your mum', haizi: 'your child' }, her = f => EN[f] || 'your ' + WHO[f][1];
  const ASK = { gege: '你哥哥多大？', jiejie: '你姐姐多大？', didi: '你弟弟多大？', meimei: '你妹妹多大？', haizi: '你的孩子多大？', baba: '你爸爸忙吗？', mama: '你妈妈忙吗？' };
  const BUSY = J([['', ''], ['他', 'He’s'], ['她', 'She’s'], ['我爸爸', 'My dad’s'], ['我妈妈', 'My mum’s'], ['爸爸', 'Dad’s'], ['妈妈', 'Mum’s']], [['很忙', 'very busy.'], ['不忙', 'not busy.'], ['忙', 'busy.'], ['真忙', 'really busy.'], ['太忙了', 'too busy.'], ['不很忙', 'not very busy.']]);
  return {
    words: [['爸爸', 'bàba', 'dad', 1], ['妈妈', 'māma', 'mum', 1], ['姐姐', 'jiějie', 'older sister', 1], ['弟弟', 'dìdi', 'younger brother', 1], ['家', 'jiā', 'home, family', 1], ['孩子', 'háizi', 'child', 1], ['口', 'kǒu', 'the counting word for family', 1], ['岁', 'suì', 'years old', 1], ['哥哥', 'gēge', 'older brother'], ['妹妹', 'mèimei', 'younger sister'], ['多', 'duō', 'how, as in how old']],
    id: '20', title: 'Family', uses: ['w-what', 'w-ok'],
    can: 'Say how many are in your family, who they are and how old. Any answer that’s true is right.',
    icon: '<svg width="42" height="42" viewBox="0 0 48 48" fill="none" stroke="#ffd0a0" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path fill="#ffd0a0" fill-opacity=".24" d="M6 22L24 7l18 15v19H6z"/><path d="M19 41V29h10v12"/></svg>',
    bg: 'bg19.jpg', bgAlt: 'A warm restaurant room at night, with a round lattice window and a table with a white cloth', dusk: 0,
    who: { she: 1, img: 'wl-', name: 'Wang Lan', alt: 'Wang Lan, in a blue cardigan', voice: 'w-', under: 16, lean: 1.06, head: 60, e: [151, 108, 85, 46], m: [166, 152, 56, 36], desk: 'front19.png', back: .585, cross: 345, edge: '62%' },
    noise: 'dinner',
    scene: { arrive: [], meet: [], cut: [[], [], [], [], []] },
    fin: ['w-20-fin', 'w-20-fin'],
    txt: { met: S => S.recapok ? 'She’s got it right, and she’ll remember.' : S.recap[0] == 'c' ? `Wang Lan thinks there ${+S.recap.slice(1) == 1 ? 'is' : 'are'} ${say(+S.recap.slice(1))} of you. You’d told her ${say(S.fn)}.` : `Wang Lan thinks you’ve got ${/^o/.test(WHO[S.recap.slice(2)][1]) ? 'an' : 'a'} ${WHO[S.recap.slice(2)][1]}. That’s not quite what you’d told her.`, wrong: '', fix: '', silent: 'It was your turn to speak.', believes: '', still: '' },
    arrive: [['The fish is all gone.', 2200], ['Li Ming and the driver both want to pay, and neither will give in.', 3300], ['That leaves you and Wang Lan.', 2400]],
    parts: [
      { t: 'How many of you?', beats: [
        { k: 'tap', c: 'w-20-howmany-s', g: ['you', 'home', 'have', 'how many', 'mouths', 'people'], n: '家 is home, and family too. Families are counted in 口, mouths to feed. Ask her back.', line: ['你', '家', '有', '几', '口', '人'], then: 'w-20-fiveus', tg: ['I', 'home', 'have', 'five', 'mouths', 'people'] },
        { k: 'fill', n: 'Now say it about her: there are five in her family.', ok: ['她', '家', '有', '五', '口', '人'], tiles: ['人', '家', '五', '口', '她', '有', '个'], then: 'w-20-list', tg: ['Dad', 'Mum', 'older brother', 'younger sister', 'and', 'me'] },
        { k: 'tap', n: '妈妈 is Mum, 爸爸 is Dad, and Chinese usually says Dad first. Say it.', line: ['爸爸', '和', '妈妈'] },
        { k: 'ear', n: 'How many does she think you are: up to four, or more?', o: ['Up to four', 'Five or more'], r: [['w-20-c3', 0], ['w-20-c6', 1], ['w-20-c4', 0], ['w-20-c10', 1]] } ] },
      { t: 'Older or younger?', beats: [
        { k: 'tap', c: 'w-20-sibs-s', g: ['I', 'have', 'one', 'older brother', 'and', 'one', 'younger sister'], n: 'She has 哥哥 and 妹妹. The other two are 姐姐, older sister, and 弟弟, younger brother. Say those.', line: ['姐姐', '和', '弟弟'], then: 'w-20-nosis', tn: 'There’s no word for just “brother” or “sister”. It’s always older or younger.' },
        { k: 'fill', n: 'Ask her if she has a younger brother.', ok: ['你', '有', '弟弟', '吗'], tiles: ['弟弟', '吗', '姐姐', '你', '有', '是'], then: 'w-20-nobro' },
        { k: 'ear', n: 'Is she asking about somebody older, or younger?', o: ['Older', 'Younger'], r: [['w-20-s-gege', 0], ['w-20-s-meimei', 1], ['w-20-s-jiejie', 0], ['w-20-s-didi', 1]] } ] },
      { t: 'How old?', beats: [
        { k: 'tap', c: 'w-20-sis20-s', g: ['I', 'younger sister', 'two', 'tens', 'years'], n: '岁 is years old, and there’s no 是 in it. Say she’s twenty.', line: ['她', '二', '十', '岁'], then: 'w-20-is20', tn: 'It’s like a time or a price: straight to the number.' },
        { k: 'tap', n: '孩子 is child, or children. Ask her if she has any.', line: ['你', '有', '孩子', '吗'], then: 'w-20-nokids' },
        { k: 'fill', n: 'There’s a little boy at the next table. Say this child’s five.', ok: ['这个', '孩子', '五', '岁'], tiles: ['岁', '五', '这个', '孩子', '是', '口'], then: 'w-20-kid5', tg: ['five', 'years', 'he', 'also', 'can', 'speak', 'Chinese'] },
        { k: 'ear', n: 'How old, or how many?', o: ['How old', 'How many'], r: [['w-20-a-didi', 0], ['w-20-howmany', 1], ['w-20-a-jiejie', 0], ['w-20-c5', 1]] } ] },
      { t: 'From memory', again: 1, beats: [
        { k: 'free', n: 'The phone’s ringing. Say hello, and politely ask who it is.', ok: ['喂请问你是谁', '喂请问是谁', '喂你好请问你是谁', '喂你是谁'], tiles: ['是', '喂', '谁', '请问', '你', '你好', '他'] },
        { k: 'free', n: 'Say you’ll ring her on Saturday at midday.', ok: ['我星期六中午给她打电话', '星期六中午我给她打电话', '星期六中午给她打电话'], tiles: ['给', '星期', '中午', '打电话', '她', '我', '六', '他', '晚上'] },
        { k: 'free', n: 'You know that man. Say he’s her boyfriend, and he’s really busy.', ok: ['他是她的男朋友他真忙', '他是她的男朋友真忙', '他是她男朋友他真忙', '他是她男朋友真忙'], tiles: ['忙', '真', '男朋友', '她', '的', '是', '他', '他', '谁'] },
        { k: 'free', n: 'You’re meeting them all tonight. Say see you at half past seven this evening.', ok: ['晚上七点半见', '今天晚上七点半见', '我们晚上七点半见', '我们今天晚上七点半见'], tiles: ['半', '晚上', '见', '七', '点', '今天', '我们', '中午'] },
        { k: 'free', n: 'It’s late. Say so, and ask them if they’re going home.', ok: ['太晚了你们回家吗', '很晚了你们回家吗'], tiles: ['家', '你们', '太', '回', '了', '吗', '晚', '很', '他们'] },
        { k: 'free', n: 'Say excuse me, and ask if there’s a bookshop here.', ok: ['请问这儿有书店吗', '请问书店在这儿吗', '这儿有书店吗'], tiles: ['书店', '这儿', '有', '请问', '吗', '在', '家'] },
        { k: 'free', n: 'Somebody’s left a jacket behind. Ask whose clothes these are.', ok: ['这是谁的衣服', '这件衣服是谁的', '这衣服是谁的', '这是谁的'], tiles: ['谁', '衣服', '的', '是', '这', '件', '他'] } ] },
      { t: 'You and yours', meet: 1, go: 'Pour the tea', intro: 'Say who you like, and leave out who you like. If there isn’t a word for someone yet, skip them. When she says it back, listen: her memory isn’t as good as she thinks.' }
    ],
    // 十一 keeps its first tone, which a bare 一 before 口 or 岁 would lose
    py: { '爸爸': 'bàba', '妈妈': 'māma', '姐姐': 'jiějie', '弟弟': 'dìdi', '家': 'jiā', '孩子': 'háizi', '口': 'kǒu', '岁': 'suì', '哥哥': 'gēge', '妹妹': 'mèimei', '多': 'duō', '多大': 'duō dà', '一口': 'yì kǒu', '一岁': 'yí suì', '十一': 'shí yī', '不太': 'bú tài' },
    tone: { '爸爸': [4, 0], '妈妈': [1, 0], '姐姐': [3, 0], '弟弟': [4, 0], '家': [1], '孩子': [2, 0], '口': [3], '岁': [4], '哥哥': [1, 0], '妹妹': [4, 0], '多': [1], '多大': [1, 4], '一口': [4, 3], '一岁': [2, 4], '十一': [2, 1], '不太': [2, 4] },
    gl: { '爸爸': 'Dad', '妈妈': 'Mum', '姐姐': 'older sister', '弟弟': 'younger brother', '家': 'home, or family', '孩子': 'child', '口': 'mouth, for counting a family', '岁': 'years old', '哥哥': 'older brother', '妹妹': 'younger sister', '多': 'how', '她': 'she', '人': 'person', '五': 'five', '有': 'have', '个': 'the counting word', '这个': 'this one' },
    why: { '你有孩子': 'That’s a statement. Make it a question.', '你妹妹是多大': 'No 是 with ages: 你妹妹多大.', '多大你妹妹': 'She comes first: 你妹妹多大.', '他是她的男朋友他是真忙': 'No 是 before 真忙: 他真忙.', '见晚上七点半': 'When comes first: 晚上七点半见.' },
    turns: [
      { id: 'howmany20', part: 0, eg: 1, task: 'Tell her, however many it is. Count yourself.', ask: [['w-20-howmany']], good: ['我家有四口人。', '四口人。'], read: count, many: ['十'], tiles: ['我', '家', '有', '口', '人', '个', ...NUMS], r: { '我家有四口人|四口人': { ok: 1 } } },

      { id: 'who20', part: 1, eg: 1, task: 'Tell her who. Anyone you like, or just 我.', ask: [['w-20-whoq']], good: ['爸爸，妈妈，姐姐，弟弟和我。', '我有一个姐姐。', '我。'], read: list, many: ['我', '一个', '个', '和', '有', '没有'], tiles: ['我', '家', '有', '没有', '爸爸', '妈妈', '哥哥', '姐姐', '弟弟', '妹妹', '孩子', '和', '一个', '两', '三', '个'], r: { '爸爸妈妈姐姐弟弟和我|我有一个姐姐|我': { ok: 1 } } },

      // about one person you named. Parents aren't asked their age. Skipped if you named nobody
      { id: 'one20', part: 2, eg: 1, only: 1, which: S => [S.famask], task: 'Answer her.', v: from(FAM, f => [[f, /baba|mama/.test(f) ? { task: `She’s asking about ${her(f)}. Answer her.`, ask: [['w-20-a-' + f]], good: ['很忙。', '不忙。'], tiles: [WHO[f][2], '我', WHO[f][0], '很', '忙', '不', '真', '太', '了'] } : { task: `She’s asking about ${her(f)}. Answer her.`, ask: [['w-20-a-' + f]], good: ['二十岁。', '我不知道。'], tiles: [...(f == 'haizi' ? ['他', '她'] : [WHO[f][2]]), '岁', '我', '不', '知道', ...NUMS] }]]), read: age, many: NUMS, tiles: ['岁'],
        r: { '二十岁|我不知道': { v: from([...SIBS, 'haizi'], f => [[f, { ok: 1 }]]), ...HUH }, [BUSY]: { v: from(['baba', 'mama'], f => [[f, { ok: 1, say: ['w-20-oh'] }]]), ...HUH } } },

      { id: 'kids20', part: 2, task: 'Your turn. Ask her if she has children.', ask: [[]], good: ['你呢？你有孩子吗？', '你有孩子吗？'], tiles: ['你', '呢', '你', '有', '孩子', '吗', '家', '几', '个', '没有', '是'],
        r: { [J([['', ''], ['你呢', 'And you?']], [['你有孩子吗', 'Do you have children?'], ['你有几个孩子', 'How many children do you have?'], ['你家有孩子吗', 'Are there children in your family?'], ['你有没有孩子', 'Do you have children or not?']])]: { ok: 1, say: ['w-20-have'] }, [J([['你呢', 'And you?'], ['有孩子吗', 'Any children?']])]: { mood: 'wait', why: 'About what? Ask if she has children.' } } },

      { id: 'sis20', part: 2, task: 'Ask how old her younger sister is.', ask: [[]], good: ['你妹妹多大？', '她多大？'], tiles: ['你', '的', '她', '妹妹', '姐姐', '多大', '了', '几', '岁', '是', '吗'],
        r: { [J([['你妹妹多大', 'How old is your younger sister?'], ['你的妹妹多大', 'How old is your younger sister?'], ['她多大', 'How old is she?'], ['妹妹多大', 'How old’s your sister?'], ['你妹妹多大了', 'How old is your younger sister now?'], ['你的妹妹多大了', 'How old is your younger sister now?'], ['她多大了', 'How old is she now?'], ['妹妹多大了', 'How old’s your sister now?']])]: { ok: 1, say: ['w-20-sisage'] }, [J([['你妹妹几岁', 'How old is your younger sister?'], ['她几岁', 'How old is she?'], ['你的妹妹几岁', 'How old is your younger sister?'], ['你妹妹几岁了', 'How old is your younger sister now?']])]: { ok: 1, say: ['w-20-sisage'] }, [J([['你多大', 'How old are you?'], ['你几岁', 'How old are you?']])]: { ...HUH, why: 'That’s her age. You were asking about her sister.' } } },

      { id: 'gossip20', part: 2, task: 'Well! Say something.', ask: [['w-20-twobf']], good: ['真的吗？', '她真忙！', '太忙了！'], tiles: ['真', '的', '吗', '她', '很', '太', '忙', '了', '两', '个', '是', '好', '他们', '认识'],
        r: { [J([['', ''], ['两个', 'Two!'], ['是吗', 'Really?'], ['真的吗', 'Really?!']], [['真的吗', 'Really?!'], ['她真忙', 'She’s really busy!'], ['她很忙', 'She’s very busy!'], ['太忙了', 'Too busy!'], ['她太忙了', 'She’s too busy!'], ['真忙', 'Really busy!'], ['真好', 'Really nice!'], ['太好了', 'That’s great!']]).split('|').filter(k => k != '真的吗真的吗').join('|') + '|' + J([['两个', 'Two!'], ['两个吗', 'Two?'], ['是吗', 'Really?'], ['真的', 'Really!'], ['好', 'Good!'], ['很好', 'Very good!'], ['他们认识吗', 'Do they know each other?'], ['真的吗他们认识吗', 'Really?! Do they know each other?'], ['两个他们认识吗', 'Two! Do they know each other?']])]: { ok: 1, say: ['w-20-busy'] } } },

      // she remembers it, more or less
      { id: 'recap20', part: 0, which, task: 'She’s showing off her memory. Answer her.', read: recap, v: { ...from(COUNTS, n => [['c' + n, { ask: [['w-20-c' + n]], good: ['是！'], tiles: ['是', '不是', '我', '家', '有', '口', '人', ...NUMS] }]]), ...from(SIBS, f => [['s-' + f, { ask: [['w-20-s-' + f]], good: ['是！'], tiles: ['是', '不是', '我', '有', '没有', '一个', '哥哥', '姐姐', '弟弟', '妹妹'] }]]) }, many: ['是', '口', '人', '十'], tiles: ['是', '不是'], r: { '是': { ok: 1 } } },

      { id: 'tea20', part: 0, task: 'Those two are still at the till. Answer her.', ask: [['w-20-tea']], good: ['好！谢谢！', '想！', '不想，谢谢。'], tiles: ['好', '我', '想', '喝', '茶', '不', '要', '热', '的', '水', '谢谢', '吧'],
        r: { [J([['', ''], ['好', 'OK.'], ['好谢谢', 'OK. Thank you.'], ['谢谢', 'Thank you.']], [['想', 'I would.'], ['我想喝茶', 'I’d like some tea.'], ['想喝茶', 'I’d like some tea.'], ['我想喝热茶', 'I’d like hot tea.'], ['我想喝', 'I’d like some.'], ['要', 'Yes, please.'], ['我要', 'I’ll have some.'], ['我要喝茶', 'I’ll have tea.'], ['我要热的', 'I’ll have a hot one.'], ['要热的', 'A hot one.'], ['喝茶吧', 'Let’s have tea.'], ['我想喝水', 'I’d like water.'], ['不想', 'No, I wouldn’t.'], ['我不想', 'No, I wouldn’t.'], ['不要', 'No.'], ['我不要', 'Not for me.'], ['我不想喝茶', 'I don’t want tea.'], ['不想喝茶', 'I don’t want tea.'], ['不想谢谢', 'No, thank you.'], ['我不想喝茶谢谢', 'I don’t want tea, thank you.'], ['不要谢谢', 'No, thank you.'], ['想谢谢', 'I would, thank you.'], ['要谢谢', 'Yes, thank you.'], ['我想喝茶谢谢', 'I’d like some tea, thank you.']]).split('|').filter(k => k.split('谢谢').length < 3).join('|') + '|' + J([['好', 'OK.'], ['好谢谢', 'OK. Thank you.'], ['谢谢', 'Thank you.'], ['好吧', 'All right, then.']])]: { ok: 1 } } }
    ],
    says: { 'w-20-howmany': 'How many are in your family?', 'w-20-fiveus': 'There are five of us.', 'w-20-list': 'Dad, Mum, my older brother, my younger sister and me.', 'w-20-sibs': 'I’ve got an older brother and a younger sister.', 'w-20-nosis': 'I haven’t got an older sister!', 'w-20-nobro': 'No! I’ve got an older brother.', 'w-20-sis20': 'My younger sister’s twenty.', 'w-20-is20': 'Yes, twenty!', 'w-20-nokids': 'No!', 'w-20-kid5': 'Five! And he can speak Chinese too!', 'w-20-whoq': 'Who’s in your family?', 'w-20-got': 'Right, I’ve got that!', 'w-20-oh': 'Really?', ...Object.fromEntries(FAM.map(f => ['w-20-a-' + f, /baba|mama/.test(f) ? `Is ${her(f)} busy?` : `How old is ${her(f)}?`])), 'w-20-have': 'No! I’ve got an older brother and a younger sister.', 'w-20-sisage': 'She’s twenty.', 'w-20-twobf': 'She’s got two boyfriends!', 'w-20-busy': 'Yes! She’s very busy in the evenings!', ...Object.fromEntries(COUNTS.map(n => ['w-20-c' + n, `There are ${say(n)} in your family, right?`])), ...Object.fromEntries(SIBS.map(f => ['w-20-s-' + f, `You’ve got ${/^o/.test(WHO[f][1]) ? 'an' : 'a'} ${WHO[f][1]}, right?`])), 'w-20-sorry': 'Sorry, sorry!', 'w-20-iknow': 'I know it all!', 'w-20-tea': 'Would you like some tea?', 'w-20-fin': 'OK! They’re so slow!' },
    en: Object.assign(en, { '你家有几口人': 'How many are in your family?', '她家有五口人': 'There are five in her family', '爸爸和妈妈': 'Dad and Mum', '姐姐和弟弟': 'Older sister and younger brother', '你有弟弟吗': 'Do you have a younger brother?', '她二十岁': 'She’s twenty', '你有孩子吗': 'Do you have children?', '这个孩子五岁': 'This child’s five', '我家有四口人': 'There are four of us', '四口人': 'Four of us', '爸爸妈妈姐姐弟弟和我': 'Dad, Mum, an older sister, a younger brother and me', '我有一个姐姐': 'I’ve got an older sister', '我': 'Just me', '二十岁': 'Twenty years old', '我不知道': 'I don’t know', '是': 'Yes',
      '喂请问你是谁': 'Hello? Excuse me, who is this?', '喂请问是谁': 'Hello? Who is it, please?', '喂你好请问你是谁': 'Hello? Hi, who is this, please?', '喂你是谁': 'Hello? Who are you?', '我星期六中午给她打电话': 'I’ll ring her on Saturday at midday', '星期六中午我给她打电话': 'On Saturday at midday I’ll ring her', '星期六中午给她打电话': 'Ring her on Saturday at midday', ...Object.fromEntries(['他是她的男朋友他真忙', '他是她的男朋友真忙', '他是她男朋友他真忙', '他是她男朋友真忙'].map(z => [z, 'He’s her boyfriend, and he’s really busy'])), '晚上七点半见': 'See you at half past seven this evening', '今天晚上七点半见': 'See you tonight at half past seven', '我们晚上七点半见': 'We’ll meet at half past seven this evening', '我们今天晚上七点半见': 'We’ll meet tonight at half past seven',
      '太晚了你们回家吗': 'It’s so late. Are you going home?', '很晚了你们回家吗': 'It’s very late. Are you going home?', '请问这儿有书店吗': 'Excuse me, is there a bookshop here?', '请问书店在这儿吗': 'Excuse me, is the bookshop here?', '这儿有书店吗': 'Is there a bookshop here?', '这是谁的衣服': 'Whose clothes are these?', '这件衣服是谁的': 'Whose is this jacket?', '这衣服是谁的': 'Whose are these clothes?', '这是谁的': 'Whose is this?' }),
    clips: Object.fromEntries(Object.entries({
      'w-20-howmany': '你家有几口人？', 'w-20-howmany-s': '你家有几口人？', 'w-20-fiveus': '我家有五口人。', 'w-20-list': '爸爸，妈妈，哥哥，妹妹和我。', 'w-20-sibs-s': '我有一个哥哥和一个妹妹。', 'w-20-nosis': '我没有姐姐！', 'w-20-nobro': '没有！我有哥哥。', 'w-20-sis20-s': '我妹妹二十岁。', 'w-20-is20': '是，二十岁！', 'w-20-nokids': '没有！', 'w-20-kid5': '五岁！他也会说中文！', 'w-20-whoq': '你家都有谁？', 'w-20-got': '好，我知道了！', 'w-20-oh': '是吗？',
      ...Object.fromEntries(FAM.map(f => ['w-20-a-' + f, ASK[f]])), 'w-20-have': '没有！我有一个哥哥和一个妹妹。', 'w-20-sisage': '她二十岁。', 'w-20-twobf': '她有两个男朋友！', 'w-20-busy': '是！她晚上很忙！', ...Object.fromEntries(COUNTS.map(n => ['w-20-c' + n, `你家有${people(n)}，是吗？`])), ...Object.fromEntries(SIBS.map(f => ['w-20-s-' + f, `你有${WHO[f][0]}，是吗？`])), 'w-20-sorry': '对不起，对不起！', 'w-20-iknow': '我都知道！', 'w-20-tea': '你想喝茶吗？', 'w-20-fin': '好！他们太慢了！'
    }).map(([k, t]) => [k, { t, m: '' }]))
  };
})();
