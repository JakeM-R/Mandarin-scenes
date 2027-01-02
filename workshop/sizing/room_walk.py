"""python3 workshop/sizing/room_walk.py: the start of Lesson 23, filmed in the menu's own room, as in Jake's recording of 2 January: across the room from the shut door, then up to it as it swings open. By day, like his recording.
Beyond the door is Lesson 6's corridor instead of the sky. It's a wall in the 3D room, so it moves as a real one would.
Saves workshop/art/l23-room-shut.png (the first view), l23-room-open.png (at the door, which art_13_24.py makes the lesson's picture from), l23-room-gap.png (what's seen through the doorway), and workshop/sizing/walk/: each step of the walk, its doorway (NNm.webp), and walk.json."""
import json,functools,http.server,threading,pathlib,io,base64,math
import cv2,numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parents[2];A=R/'workshop/art';O=R/'workshop/sizing/walk';O.mkdir(exist_ok=True)
for f in O.iterdir():f.unlink()
# the corridor: the wall with the lamp, and plain wall to fill the width. In pixels of the last view (1179 x 2556), which is how it was composed; the 3D wall is 3.4 m square, 718 px to the metre
f32=np.float32;C=cv2.imread(str(A/'l6-shut.jpg'));N=2441;z=1.17;rail=1415
yy,xx=np.meshgrid(np.arange(N,dtype=f32)+129,np.arange(N,dtype=f32)-631-136,indexing='ij');sx=xx/z;plain=262;sx=np.where(sx<0,-sx*.09+20,np.where(sx<plain,sx,plain+(sx-plain)*.09))
K=cv2.remap(C,sx.astype(f32),(1050+(yy-rail)/z).astype(f32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(f32)
K=cv2.GaussianBlur(K,(0,0),1.2)*(.96-.86*np.clip((yy-1750)/480,0,1)**1.3)[...,None];HALL='data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',K.clip(0,255).astype(np.uint8),[1,92])[1]).decode()
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=s.serve_forever,daemon=True).start()
page=(R/'index.html').read_text()
def swap(a,b):
    global page
    assert page.count(a)==1,(page.count(a),a);page=page.replace(a,b)
swap('const frame=n=>{requestAnimationFrame(frame);','''const pose=(p,y,q,h)=>{P.set(...p);cam.position.copy(P);cam.rotation.set(q,y,0,'YXZ');cam.updateMatrixWorld();parts.hinge.rotation.y=h;parts.hinge.updateMatrixWorld(true);lampOn();shoot()};
window.__walk={go(...a){this.a=a;pose(...a)},hall(u){return new Promise(r=>{const i=new Image();i.onload=()=>{const t=new T.Texture(i);t.encoding=dt.encoding;t.anisotropy=8;t.needsUpdate=true;this.t=t;beyond.material.map=t;r()};i.src=u})},
 flat(c){if(c==null){beyond.material.map=this.t;beyond.material.color.set(0xffffff)}else{beyond.material.map=null;beyond.material.color.set(c)}beyond.material.needsUpdate=true;pose(...this.a)},
 see(x,L){return L.map(([y,z])=>{const v=new T.Vector3(x,y,z).project(cam);return[(v.x+1)/2,(1-v.y)/2]})}};
const frame=n=>{requestAnimationFrame(frame);if(window.__walk.a){pose(...window.__walk.a);return}''')
home=[.58,1.5,1.72];door=[-.3,1.2,-.295];y0,p0=.936,-.024            # where his recording starts, worked out from where the door's light is in it
T=[i/40 for i in range(25)]+[.65+i*.05 for i in range(14)];X=-2.05     # seconds after the tap. X: Li Ming stands a step outside
img=lambda b:cv2.imdecode(np.frombuffer(b,np.uint8),1).astype(f32)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    def room(dpr):
        c=b.new_context(viewport=dict(width=393,height=852),device_scale_factor=dpr,has_touch=True,is_mobile=True);D=dict(name='Jake',country='au',finished=[],room=dict(time='Day',view='lanes',lamp=False));c.add_init_script(f"localStorage.scene={json.dumps(json.dumps(D))}")
        g=c.new_page();g.set_default_timeout(120000);g.route('**/index.html',lambda r:r.fulfill(body=page,content_type='text/html'));g.goto(f'http://127.0.0.1:{s.server_port}/index.html');g.wait_for_function('window.__room');g.wait_for_timeout(6000)
        g.add_style_tag(content='body>*:not(canvas):not(:has(canvas)){visibility:hidden!important}');g.evaluate('u=>__walk.hall(u)',HALL);return g
    def at(g,t):
        k=math.exp(-5.5*t) if t<9 else 0;m=lambda a,b:b+(a-b)*k;g.evaluate('a=>__walk.go(...a)',[[m(a,c) for a,c in zip(home,door)],m(y0,math.pi/2),m(p0,0),-1.9*(1-k)])
    def shot(g):g.evaluate('()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))');return img(g.screenshot())
    def gap(g):
        g.evaluate('__walk.flat(0xffffff)');w=shot(g);g.evaluate('__walk.flat(0)');k=shot(g);g.evaluate('__walk.flat(null)');return ((w-k).mean(2)/max((w-k).max(),1)*255).clip(0,255).astype(np.uint8)
    g=room(3);at(g,0);cv2.imwrite(str(A/'l23-room-shut.png'),shot(g));at(g,99);cv2.imwrite(str(A/'l23-room-open.png'),shot(g));cv2.imwrite(str(A/'l23-room-gap.png'),gap(g));g.context.close()
    g=room(2);ps=[[.6,.1],[.6,-.7],[1.8,-.7],[1.8,.1]];at(g,99);end=g.evaluate('a=>__walk.see(...a)',[X,ps]);steps=[]
    for i,t in enumerate(T):
        at(g,t);I=shot(g);m=gap(g);to=g.evaluate('a=>__walk.see(...a)',[X,ps]);M=cv2.getPerspectiveTransform(np.array(end,f32),np.array(to,f32));steps.append([round(t,3),[round(float(v),5) for v in M.ravel()]])
        cv2.imwrite(str(O/f'{i:02d}.webp'),I.astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,90 if i==0 else 80]);m=np.where(m>225,255,np.where(m<25,0,m)).astype(np.uint8);Image.fromarray(np.dstack([m*0]*3+[m])).save(O/f'{i:02d}m.webp',lossless=True,method=6)
    (O/'walk.json').write_text(json.dumps(steps));b.close()
