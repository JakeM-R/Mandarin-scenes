// node workshop/lines-4-6.js: writes lessons-4-6-lines.json, every line to record for Lessons 4 to 6, from the lesson files.
const fs = require('fs'), path = require('path'), R = path.join(__dirname, '..'); global.window = global;
for (const i of ['01', '02', '03', '04', '05', '06']) eval(fs.readFileSync(path.join(R, `lesson${i}.js`), 'utf8'));
const WHO = { t: 'Driver', h: 'Hotel owner', w: 'Wang Lan' }, record = [], reuse = [];
for (const id of ['04', '05', '06']) { const L = LESSONS[id];
  for (const [name, { t }] of Object.entries(L.clips)) record.push({ lesson: id, name, who: WHO[name[0]], text: t, speed: /-s$/.test(name) ? 'slow' : /-f$/.test(name) ? 'fast' : 'natural' });
  for (const name of L.uses || []) reuse.push({ lesson: id, name, who: WHO[name[0]], text: LESSONS['03'].clips[name].t }); }
fs.writeFileSync(path.join(__dirname, 'lessons-4-6-lines.json'), JSON.stringify({ speeds: { slow: 0.86, natural: 1, fast: 1.55 }, record, reuse }, null, 1).replace(/\{\n\s+("lesson"[^}]*?)\n\s+\}/g, (m, a) => '{ ' + a.replace(/\n\s+/g, ' ') + ' }') + '\n');
const n = w => record.filter(x => x.who == w).length; console.log(record.length, 'to record:', Object.values(WHO).map(w => `${w} ${n(w)}`).join(', '), '| reused:', reuse.length);
