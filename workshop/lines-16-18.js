// node workshop/lines-16-18.js: writes lessons-16-18-lines.json, every line to record for Lessons 16 to 18, from the lesson files.
const fs = require('fs'), path = require('path'), R = path.join(__dirname, '..'); global.window = global;
for (const i of ['01', '09', '10', '16', '17', '18']) eval(fs.readFileSync(path.join(R, `lesson${i}.js`), 'utf8'));
const WHO = { z: 'Cook', l: 'Li Ming', sa: 'First stranger', sb: 'Second stranger' }, who = n => WHO[n.split('-')[0]] || WHO[n[0]], record = [], reuse = [], FROM = { l10: '10', z: '09' };
for (const id of ['16', '17', '18']) { const L = LESSONS[id];
  for (const [name, { t }] of Object.entries(L.clips)) record.push({ lesson: id, name, who: who(name), text: t, speed: /-s$/.test(name) ? 'slow' : /-f$/.test(name) ? 'fast' : 'natural', ...(id == '17' && who(name) == 'Li Ming' || id == '18' && who(name) == 'Li Ming' && !/found|fin|arrived/.test(name) ? { phone: true } : {}) });
  for (const name of L.uses || []) { const f = FROM[name.split('-')[0]] || '01'; reuse.push({ lesson: id, name, from: f, who: who(name) || 'Li Ming', text: LESSONS[f].clips[name].t }); } }
fs.writeFileSync(path.join(__dirname, 'lessons-16-18-lines.json'), JSON.stringify({ speeds: { slow: 0.86, natural: 1, fast: 1.55 }, record, reuse }, null, 1).replace(/\{\n\s+("lesson"[^}]*?)\n\s+\}/g, (m, a) => '{ ' + a.replace(/\n\s+/g, ' ') + ' }') + '\n');
console.log(record.length, 'to record:', Object.values(WHO).map(w => `${w} ${record.filter(x => x.who == w).length}`).join(', '), '| reused:', reuse.length);
