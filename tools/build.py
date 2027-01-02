"""Run before every push: lists every file in sw.js so the whole app is saved for offline use."""
import hashlib, json, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
skip = {'sw.js', 'README.md', '.nojekyll'}
files = sorted(p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()
               and p.name not in skip and not p.name.startswith(('LICENSE', '.'))
               and p.relative_to(root).parts[0] not in {'.git', 'tools', 'workshop'})
# recordings and pictures that only lessons after COURSE.live use stay on the website: phones don't save them yet
live = int(re.search(r'live: (\d+)', (root / 'course.js').read_text())[1])
js = {f: (root / f).read_text() for f in files if f.endswith(('.js', '.html'))}
later = ''.join(t for f, t in js.items() if re.fullmatch(r'lesson\d\d\.js', f) and int(f[6:8]) > live)
now = ''.join(t for f, t in js.items() if t not in later)
used = lambda name, text: re.search(r'(?<![\w-])' + re.escape(name) + r'(?![\w-])', text)
wait = [f for f in files if f.startswith('a/') and used(pathlib.Path(f).stem, later) and not used(pathlib.Path(f).stem, now)]
# people are named by how their pictures start (img: 'wd-'), and the walk to the door in Lesson 23 by number
people = set(re.findall(r"img: '([a-z]+-)'", later)) - set(re.findall(r"img: '([a-z]+-)'", now))
wait += [f for f in files if f not in wait and (re.match(r'a/(' + '|'.join(map(re.escape, people or {'!'})) + r')(body|point|eyes\d|mouth\d)\.png$', f) or live < 23 and f.startswith('a/walk23-'))]
files = [f for f in files if f not in wait]
tpl = (root / 'tools/sw.template.js').read_text()
h = hashlib.sha256(tpl.encode())
for f in files:
    h.update(f.encode()); h.update((root / f).read_bytes())
(root / 'sw.js').write_text(tpl.replace('__VERSION__', h.hexdigest()[:10]).replace('__FILES__', json.dumps(files)))
print(len(files), 'files', h.hexdigest()[:10], round(sum((root / f).stat().st_size for f in files) / 1e6, 1), 'MB;', len(wait), 'left for lessons after', live)
