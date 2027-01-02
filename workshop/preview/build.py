"""python3 workshop/preview/build.py OUT 07 08 ...: a private preview of those lessons, as files to put in an artifact. The app's own files aren't changed.
Recordings go into one file, because an artifact takes 256 files at a time. OUT/files.json lists what to publish."""
import sys,re,json,base64,pathlib,shutil,subprocess
R=pathlib.Path(__file__).resolve().parents[2];O=pathlib.Path(sys.argv[1]);L=sys.argv[2:];shutil.rmtree(O,ignore_errors=True);O.mkdir(parents=True)
def put(p):(O/p).parent.mkdir(parents=True,exist_ok=True);shutil.copy(R/p,O/p)
page=(R/'lesson.html').read_text();code=page+''.join((R/f'lesson{l}.js').read_text() for l in L)+((R/'ride4.js').read_text() if '04' in L else '')
info=json.loads(subprocess.run(['node','-e',f"global.window=global;const r=require;r('{R}/countries.js');for(const l of {json.dumps(L)})r('{R}/lesson'+l+'.js');console.log(JSON.stringify({json.dumps(L)}.map(l=>{{const X=LESSONS[l];return [l,X.title||l,[...Object.keys(X.clips),...(X.uses||[]),X.noise,X.bed].filter(Boolean),Object.assign({{}},...(X.people?Object.values(X.people):[X.who||{{}}])).img]}})))"],capture_output=True,text=True,check=True).stdout)
snd=set()
for l,t,c,i in info:snd|=set(c)
# everything else the player might ask for: its own little sounds, and names
for f in (R/'a').glob('*.mp3'):
    if re.search(r"['\"`]"+re.escape(f.stem)+r"['\"`]",code) or re.search(r'(^|-)n-jake$|^hi2$|^end$',f.stem):snd.add(f.stem)
# countries, and travellers walking past, are named by pattern in the first lessons
if set(L)&{'01','02','03','06'}:snd|={f.stem for f in (R/'a').glob('*.mp3') if re.match(r'[ck]-[a-z]{2}(-s)?$|end|n-|name',f.stem)}
snd={x for x in snd if '{' not in x and not x.endswith('!')};miss=[s for s in snd if not (R/f'a/{s}.mp3').exists()];print('sounds',len(snd),'missing',miss)
pics=set(re.findall(r"[\w-]+\.(?:png|jpg|webp)",code))|{x+'.png' for x in re.findall(r"'((?:i\d+)-[a-z0-9]+)'",code)}
for b in {'','lm-',*re.findall(r"img: '([a-z]+-)'",code)}:pics|={f'{b}{x}.png' for x in('body','eyes1','eyes4','eyes5','mouth2','mouth3','mouth4','mouth5')}
if set(L)&{'01','02'}:pics|={f.name for f in (R/'a').glob('w-*.png')}
pics|={f'life{int(l)}.webp' for l in L}|({'w-coat.png','w-pack.png'} if '07' in L else set())|({'w-case.png'} if '05' in L else set())      # what moves in the background: life.js
if '23' in L:pics|={f.name for f in (R/'a').glob('walk23-*')}      # the walk to the door
for p in pics:
    if (R/'a'/p).exists():put('a/'+p)
for f in sorted(set(re.findall(r'src="?([\w/]+\.js)',page))|{p.name for p in R.glob('lesson??.js')}|{'countries.js','course.js','progress.js','rewards.js','notebook.js',*(['ride4.js'] if '04' in L else [])}):
    if (R/f).exists():put(f)
for f in (R/'fonts').glob('*.woff2'):put(f'fonts/{f.name}')
(O/'pack.js').write_text('// preview only: the recordings in one file\nwindow.PACK={\n'+',\n'.join(f'"{s}":"{base64.b64encode((R/f"a/{s}.mp3").read_bytes()).decode()}"' for s in sorted(snd) if (R/f'a/{s}.mp3').exists())+'\n};\n'+'''{const U={},g=u=>{const m=/(?:^|\\/)a\\/([^/]+)\\.mp3$/.exec(String(u));if(!m||!PACK[m[1]])return;return U[m[1]]||(U[m[1]]=URL.createObjectURL(new Blob([Uint8Array.from(atob(PACK[m[1]]),c=>c.charCodeAt(0))],{type:'audio/mpeg'})))};
const F=window.fetch;window.fetch=(u,...a)=>F(g(u)||u,...a);const D=Object.getOwnPropertyDescriptor(HTMLMediaElement.prototype,'src');Object.defineProperty(HTMLMediaElement.prototype,'src',{...D,set(v){D.set.call(this,g(v)||v)}})}
''')
page=page.replace('<head>','<head><script src="pack.js"></script>',1);page=re.sub(r'<link rel="(?:manifest|icon|apple-touch-icon)"[^>]*>','',page);page=page.replace('href="./"','href="index.html"').replace("'./?","'index.html?").replace("'./'","'index.html'")
js=re.findall(r'<script src="((?!pack)[\w/]+\.js)"></script>\n?',page);(O/'app.js').write_text('\n;'.join((R/f).read_text() for f in js));page=page.replace(f'<script src="{js[0]}"></script>','<script src="app.js"></script>',1)
for f in js:page=page.replace(f'<script src="{f}"></script>','')
for f in O.glob('*.js'):
    if f.name not in('pack.js','app.js','ride4.js') and f.name not in re.sub(r'<script src=[^>]*>','',page):f.unlink()
(O/'lesson.html').write_text(page)
rows=''.join(f'<button data-l="{l}"><img src="a/{re.search(r"bg: '([^']+)'",(R/f'lesson{l}.js').read_text())[1]}" style="object-position:50% {30 if int(l)>12 else 50}%" alt=""><span><b>Lesson {int(l)}</b>{t}</span></button>' for l,t,c,i in info)
(O/'index.html').write_text(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Lessons {int(L[0])} to {int(L[-1])} preview</title><meta name="claude:search" content="A private preview of new lessons in a Mandarin speaking app, with painted places, animated people and recorded voices. Tap a lesson to play it. Dark page, one picture for each lesson."><meta name="viewport" content="width=device-width,initial-scale=1"><style>
@font-face{{font-family:LB;src:url(fonts/libre-baskerville-latin-400-normal.woff2)}}@font-face{{font-family:Of;src:url(fonts/outfit-latin-400-normal.woff2)}}:root{{color-scheme:dark}}*{{box-sizing:border-box}}body{{margin:0;background:#141827;color:#f3e8dc;font:17px/1.4 Of,system-ui,sans-serif}}main{{max-width:560px;margin:auto;padding:32px 16px 60px}}h1{{font:400 32px/1.15 LB,Georgia,serif;margin:0}}p{{color:#bdb4c0;margin:8px 0 24px}}button{{display:block;position:relative;width:100%;height:170px;margin:0 0 10px;padding:0;border:0;border-radius:8px;overflow:hidden;color:#fff;font:inherit;text-align:left;cursor:pointer;background:#1c2136}}img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 58%}}span{{position:absolute;inset:auto 0 0;padding:44px 16px 14px;background:linear-gradient(#0000,#0b0e1acc 70%)}}b{{display:block;font:400 22px LB,Georgia,serif}}:focus-visible{{outline:3px solid #f0b483;outline-offset:2px}}
</style></head><body><main><h1>Lessons {int(L[0])} to {int(L[-1])}</h1><p>Not live yet. This doesn’t touch the app on your phone.</p>{rows}</main><script>document.querySelectorAll('button').forEach(b=>b.onclick=()=>{{const n=+b.dataset.l,f=[...Array(n-1)].map((_,i)=>String(i+1).padStart(2,'0'));let s={{}};try{{s=JSON.parse(localStorage.getItem('scene'))||{{}}}}catch(e){{}}try{{localStorage.setItem('scene',JSON.stringify({{name:'Jake',country:'au',call:'n-jake',hotel:'r245',...s,finished:f}}))}}catch(e){{}}location.href='lesson.html?l='+b.dataset.l}})</script></body></html>''')
fs=[str(p.relative_to(O)) for p in sorted(O.rglob('*')) if p.is_file()];json.dump([{'as':f,'path':str((O/f).resolve())} for f in fs],open(O.parent/(O.name+'-files.json'),'w'));print(len(fs),'files',round(sum((O/f).stat().st_size for f in fs)/1e6,1),'MB')
