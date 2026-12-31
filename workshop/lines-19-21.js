// node workshop/lines-19-21.js: writes lessons-19-21-lines.json, every line to record for Lessons 19 to 21, from the lesson files.
const fs = require('fs'), path = require('path'), R = path.join(__dirname, '..'); global.window = global;
for (const i of ['01', '02', '04', '06', '19', '20', '21']) eval(fs.readFileSync(path.join(R, `lesson${i}.js`), 'utf8'));
const WHO = { w: 'Wang Lan', t: 'Driver', l: 'Li Ming' }, who = n => /^w-/.test(n) ? WHO.w : /^t-/.test(n) ? WHO.t : WHO.l, record = [], reuse = [], from = n => ['01', '02', '04', '06', '19', '20', '21'].find(i => LESSONS[i].clips[n]);
for (const id of ['19', '20', '21']) { const L = LESSONS[id];
  for (const [name, { t }] of Object.entries(L.clips)) record.push({ lesson: id, name, who: who(name), text: t, speed: /-s$/.test(name) ? 'slow' : /-f$/.test(name) ? 'fast' : 'natural' });
  for (const name of L.uses || []) { const f = from(name); reuse.push({ lesson: id, name, from: f, who: who(name), text: LESSONS[f].clips[name].t }); } }
fs.writeFileSync(path.join(__dirname, 'lessons-19-21-lines.json'), JSON.stringify({ speeds: { slow: 0.86, natural: 1, fast: 1.55 }, record, reuse }, null, 1).replace(/\{\n\s+("lesson"[^}]*?)\n\s+\}/g, (m, a) => '{ ' + a.replace(/\n\s+/g, ' ') + ' }') + '\n');
console.log(record.length, 'to record:', Object.values(WHO).map(w => `${w} ${record.filter(x => x.who == w).length}`).join(', '), '| reused:', reuse.length);
