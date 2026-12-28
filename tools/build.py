"""Run before every push: lists every file in sw.js so the whole app is saved for offline use."""
import hashlib, json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
skip = {'sw.js', 'README.md', '.nojekyll'}
files = sorted(p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()
               and p.name not in skip and not p.name.startswith(('LICENSE', '.'))
               and p.relative_to(root).parts[0] not in {'.git', 'tools', 'workshop'})
tpl = (root / 'tools/sw.template.js').read_text()
h = hashlib.sha256(tpl.encode())
for f in files:
    h.update(f.encode()); h.update((root / f).read_bytes())
(root / 'sw.js').write_text(tpl.replace('__VERSION__', h.hexdigest()[:10]).replace('__FILES__', json.dumps(files)))
print(len(files), 'files', h.hexdigest()[:10])
