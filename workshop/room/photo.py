"""python3 workshop/room/photo.py: makes room/photo.jpg, the framed photo chapter 4 leaves in the room, from the lessons' own pictures: Li Ming and Wang Lan in the hall where you landed."""
import sys,pathlib,base64
H=pathlib.Path(__file__).resolve();sys.path.insert(0,str(H.parents[1]/'test'));import play
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page();g.goto(f'http://127.0.0.1:{play.PORT}/index.html')
    d=g.evaluate("""async()=>{const load=s=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=no;i.src='a/'+s});await document.fonts.load('68px WenKai','再见！');const [b,l,w]=await Promise.all(['bg.jpg','body.png','wl-body.png'].map(load)),c=document.createElement('canvas'),W=c.width=600,H=c.height=780,x=c.getContext('2d');
x.fillStyle='#f3ead8';x.fillRect(0,0,W,H);x.save();x.beginPath();x.rect(34,34,W-68,H-150);x.clip();x.drawImage(b,0,b.height*.06,b.width,b.width*630/532,34,34,532,630);x.drawImage(w,262,246,380,380*w.height/w.width);x.drawImage(l,-46,210,440,440*l.height/l.width);x.fillStyle='rgba(214,120,80,.10)';x.fillRect(0,0,W,H);x.restore();x.fillStyle='#2f4a7a';x.font='68px WenKai,serif';x.textAlign='center';x.fillText('再见！',W/2,H-40);return c.toDataURL('image/jpeg',.88)}""")
    (H.parents[2]/'room/photo.jpg').write_bytes(base64.b64decode(d.split(',')[1]));b.close()
