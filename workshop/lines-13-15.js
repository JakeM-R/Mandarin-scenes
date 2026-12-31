// node workshop/lines-13-15.js: writes lessons-13-15-lines.json, every line to record for Lessons 13 to 15, from the lesson files.
const fs = require('fs'), path = require('path'), R = path.join(__dirname, '..'); global.window = global;
for (const i of ['08', '12', '13', '14', '15']) eval(fs.readFileSync(path.join(R, `lesson${i}.js`), 'utf8'));
const WHO = { 13: 'Waitress', 14: 'Teahouse owner', 15: 'Ticket clerk' }, FROM = { 13: '12', 14: '08' }, record = [], reuse = [];
for (const id of ['13', '14', '15']) { const L = LESSONS[id];
  for (const [name, { t }] of Object.entries(L.clips)) record.push({ lesson: id, name, who: WHO[id], text: t, speed: /-s$/.test(name) ? 'slow' : 'natural' });
  for (const name of L.uses || []) reuse.push({ lesson: id, name, who: WHO[id], from: FROM[id], text: LESSONS[FROM[id]].clips[name].t }); }
fs.writeFileSync(path.join(__dirname, 'lessons-13-15-lines.json'), JSON.stringify({ speeds: { slow: 0.86, natural: 1 }, record, reuse }, null, 1).replace(/\{\n\s+("lesson"[^}]*?)\n\s+\}/g, (m, a) => '{ ' + a.replace(/\n\s+/g, ' ') + ' }') + '\n');
console.log(record.length, 'to record:', Object.values(WHO).map(w => `${w} ${record.filter(x => x.who == w).length}`).join(', '), '| reused:', reuse.length);
