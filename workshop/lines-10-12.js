// node workshop/lines-10-12.js: writes lessons-10-12-lines.json, every line to record for Lessons 10 to 12, from the lesson files.
const fs = require('fs'), path = require('path'), R = path.join(__dirname, '..'); global.window = global;
const get = f => fs.existsSync(path.join(R, f)) ? fs.readFileSync(path.join(R, f), 'utf8') : require('child_process').execSync('git show origin/lessons-7-9-writing:' + f, { cwd: R }).toString();
for (const i of ['01', '07', '10', '11', '12']) eval(get(`lesson${i}.js`));
const WHO = { l: 'Li Ming', s: 'Stallholder', x: 'Waitress' }, record = [], reuse = [];
for (const id of ['10', '11', '12']) { const L = LESSONS[id];
  for (const [name, { t }] of Object.entries(L.clips)) record.push({ lesson: id, name, who: WHO[name[0]], text: t, speed: /-s$/.test(name) ? 'slow' : 'natural' });
  for (const name of L.uses || []) reuse.push({ lesson: id, name, who: id == '10' ? 'Li Ming' : 'Stallholder', text: LESSONS[id == '10' ? '01' : '07'].clips[name].t }); }
fs.writeFileSync(path.join(__dirname, 'lessons-10-12-lines.json'), JSON.stringify({ speeds: { slow: 0.86, natural: 1 }, record, reuse }, null, 1).replace(/\{\n\s+("lesson"[^}]*?)\n\s+\}/g, (m, a) => '{ ' + a.replace(/\n\s+/g, ' ') + ' }') + '\n');
console.log(record.length, 'to record:', Object.values(WHO).map(w => `${w} ${record.filter(x => x.who == w).length}`).join(', '), '| reused:', reuse.length);
