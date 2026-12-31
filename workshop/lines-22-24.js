// node workshop/lines-22-24.js: writes lessons-22-24-lines.json, every line to record for Lessons 22 to 24, from the lesson files.
const fs = require('fs'), path = require('path'), R = path.join(__dirname, '..'); global.window = global;
for (const i of ['01', '06', '10', '22', '23', '24']) eval(fs.readFileSync(path.join(R, `lesson${i}.js`), 'utf8'));
const WHO = { w: 'Wang Lan', l: 'Li Ming', nc: 'Newcomer' }, who = n => WHO[n.split('-')[0]] || WHO[n[0]], record = [], reuse = [], FROM = { l10: '10', w: '06' };
// sung lines. The words are ordinary ones, so say them with the model and then move each syllable to its note. Numbers are the major scale, 1 is do, - holds the note
const SUNG = { 'w-22-song': 'Sing the first two sentences, say 好听吗？. In tune, light, unhurried: 3 5 6 5 -, 3 5 6 1\u0307 -', 'w-22-songbad': 'The same tune. Starts right, slides flat from the third note, and the last note cracks. Say 好听吗？ happily', 'w-22-songbad2': 'Louder, faster and worse: 3 5, 3 5, 3 5 6 7 -, with the last note sharp and held too long', 'w-24-song': 'A slower tune, in tune, a little sad: 5 3, 5 3, 6 5 3 2 1 -', 'w-24-songbad': 'The same slow tune, flat all the way, and full of feeling' };
for (const id of ['22', '23', '24']) { const L = LESSONS[id];
  for (const [name, { t }] of Object.entries(L.clips)) record.push({ lesson: id, name, who: who(name), text: t, speed: /-s$/.test(name) ? 'slow' : /-f$/.test(name) ? 'fast' : 'natural', ...(SUNG[name] ? { sung: SUNG[name] } : {}) });
  for (const name of L.uses || []) { const f = FROM[name.split('-')[0]] || '01'; reuse.push({ lesson: id, name, from: f, who: f == '01' ? 'Li Ming' : who(name), text: LESSONS[f].clips[name].t }); } }
fs.writeFileSync(path.join(__dirname, 'lessons-22-24-lines.json'), JSON.stringify({ speeds: { slow: 0.86, natural: 1, fast: 1.55 }, record, reuse }, null, 1).replace(/\{\n\s+("lesson"[^}]*?)\n\s+\}/g, (m, a) => '{ ' + a.replace(/\n\s+/g, ' ') + ' }') + '\n');
console.log(record.length, 'to record:', Object.values(WHO).map(w => `${w} ${record.filter(x => x.who == w).length}`).join(', '), '| reused:', reuse.length);
