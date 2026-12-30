// node workshop/lines-7-9.js: writes lessons-7-9-lines.json, every line to record for Lessons 7 to 9, from the lesson files.
const fs = require('fs'), path = require('path'), R = path.join(__dirname, '..'); global.window = global;
for (const i of ['07', '08', '09']) eval(fs.readFileSync(path.join(R, `lesson${i}.js`), 'utf8'));
const WHO = { s: 'Stallholder', o: 'Teahouse owner', z: 'Cook' }, record = [];
for (const id of ['07', '08', '09']) for (const [name, { t }] of Object.entries(LESSONS[id].clips)) record.push({ lesson: id, name, who: WHO[name[0]], text: t, speed: /-s$/.test(name) ? 'slow' : 'natural' });
fs.writeFileSync(path.join(__dirname, 'lessons-7-9-lines.json'), JSON.stringify({ speeds: { slow: 0.86, natural: 1 }, record, reuse: [] }, null, 1).replace(/\{\n\s+("lesson"[^}]*?)\n\s+\}/g, (m, a) => '{ ' + a.replace(/\n\s+/g, ' ') + ' }') + '\n');
console.log(record.length, 'to record:', Object.values(WHO).map(w => `${w} ${record.filter(x => x.who == w).length}`).join(', '));
