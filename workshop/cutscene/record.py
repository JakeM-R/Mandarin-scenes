"""python3 record.py OUTFOLDER workshop/cutscene/ride.mp3: records the three routes as films, to look at. python3 record.py OUTFOLDER - route 1.5 3 saves single frames. After ride.mp3, add a route to film just that one, or the word sound to redo only the sound."""
import sys,base64,threading,http.server,functools,subprocess,pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parents[2];OUT=sys.argv[1]
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=str(ROOT)));threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page();g.on('pageerror',lambda e:print('error',e));g.goto(f'http://127.0.0.1:{srv.server_port}/workshop/cutscene/index.html#r');g.evaluate('()=>window.all.then(()=>1)')
    get=lambda t,r:base64.b64decode(g.evaluate("([t,r])=>{frame(t,r);return document.getElementById('c').toDataURL('image/jpeg',.93)}",[t,r]).split(',')[1])
    if len(sys.argv)>4:
        for i,t in enumerate(sys.argv[4:]):open(f'{OUT}/t{i}.jpg','wb').write(get(float(t),sys.argv[3]))
    else:
        for r,name in(('hello','1-to-big-hotel'),('back','2-big-to-little-hotel'),('china','3-to-little-hotel')):
            if sys.argv[3:] and sys.argv[3] in('hello','back','china') and sys.argv[3]!=r:continue
            L=g.evaluate('r=>long(r)',r);S=L-(5 if r=='hello' else 6);B=0 if r=='china' else 4;W=S-B>1;A=str(ROOT/'workshop/cutscene')+'/cs-'        # B: bridge ends. S: pulling up starts
            fx=[f"[1:a]volume={0.55 if B else 0},atrim=0:{max(B,1)+.6},afade=t=in:d=0.8,afade=t=out:st={max(B,1)-.3}:d=0.8[r]",f"[2:a]adelay={int(B*1000)}:all=1,volume={1 if W else 0},afade=t=out:st={S-.2}:d=1.2[w]",f"[3:a]adelay={int(S*1000)}:all=1[s]","[r][w][s]amix=inputs=3:duration=longest:normalize=0,volume=1.5[a]"]
            au=['-stream_loop','-1','-i',sys.argv[2],'-i',A+'slow.mp3','-i',A+f"stop-{'big' if r=='hello' else 'little'}.mp3",'-filter_complex',';'.join(fx),'-map','0:v','-map','[a]','-t',str(L),'-c:a','aac','-movflags','+faststart']
            if 'sound' in sys.argv:subprocess.run(['mv',f'{OUT}/{name}.mp4','/tmp/v.mp4']);print(name,subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/v.mp4',*au,'-c:v','copy',f'{OUT}/{name}.mp4']).returncode);continue
            f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-',*au,'-c:v','libx264','-crf','20','-pix_fmt','yuv420p',f'{OUT}/{name}.mp4'],stdin=subprocess.PIPE)
            for i in range(round(L*30)):f.stdin.write(get(i/30,r))
            f.stdin.close();print(name,L,f.wait())
    b.close()
