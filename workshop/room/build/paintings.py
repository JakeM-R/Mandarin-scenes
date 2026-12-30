"""python3 paintings.py: the five paintings you can unlock. Writes /room/art-*.jpg, 900 square; frames show the middle of each."""
import numpy as np,pathlib
from PIL import Image,ImageDraw,ImageFilter
from scipy.ndimage import gaussian_filter as gf
OUT=pathlib.Path(__file__).resolve().parents[3]/'room';W=900;Y,X=np.mgrid[0:W,0:W].astype(np.float32);u,v=X/W,Y/W
rg=np.random.default_rng(11)
hx=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],np.float32)
def fbm(sx,sy,o=5,seed=1):
    r=np.random.default_rng(seed);a=np.zeros((W,W),np.float32)
    for k in range(o):n=gf(r.normal(size=(W,W)),(sy/2**k,sx/2**k),mode='wrap');a+=n/n.std()/1.8**k
    return a/a.std()
def line(seed,rough,amp,o=6):
    r=np.random.default_rng(seed);x=np.arange(W);a=np.zeros(W)
    for k in range(o):f=2**k*rough;a+=np.interp(x*f/W,np.arange(int(f)+3),r.normal(size=int(f)+3))/1.95**k
    return gf(a,1.2)*amp
def over(im,c,a):return im+(c-im)*a[...,None]
def grad(st):
    ys=[s[0] for s in st];return np.stack([np.interp(v[:,0],ys,[hx(s[1])[c] for s in st]) for c in range(3)],-1)[:,None,:].repeat(W,1).astype(np.float32)
def ridge(im,y,c,mist,fade,edge=1.4,tex=0,seed=3,strong=1):
    d=Y-y[None];a=np.clip(d/edge,0,1)*np.clip(1-(d-0)/fade,0,1)**1.15*strong;col=c
    if tex:n=fbm(16,60,4,seed);col=c[None,None]*(1+tex*n[...,None])
    return over(im,col,a)
def soft(d,w):return np.clip(.5+d/w,0,1)
def fin(im,name,g=.028):
    n=gf(rg.normal(size=(W,W)),.8);n/=n.std();im=im*(1+g*n[...,None])+fbm(90,90,3,77)[...,None]*2.2;v2=1-.16*np.clip(np.hypot(u-.5,v-.5)*1.7-.45,0,1);Image.fromarray((im*v2[...,None]).clip(0,255).astype(np.uint8)).save(OUT/f'art-{name}.jpg',quality=86);print(name)
def draw(fn,blur=.6):
    k=3;m=Image.new('L',(W*k,W*k));fn(ImageDraw.Draw(m),k);return np.asarray(m.resize((W,W),Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur)),np.float32)/255
def pine(d,k,x,y,h,seed):
    r=np.random.default_rng(seed);b=x+r.normal()*h*.08;d.line([(x*k,y*k),(b*k,(y-h)*k)],fill=255,width=max(2,int(h*.035*k)))
    for i in range(7):
        t=.32+i*.105;w=h*.36*(1.08-t)*(1+r.normal()*.15);yy=y-h*t;xx=x+(b-x)*t
        for s in(-1,1):
            for q in range(5):f=q/5;d.ellipse([(xx+s*w*f-h*.05)*k,(yy+f*h*.05-h*.018)*k,(xx+s*w*f+h*.06)*k,(yy+f*h*.05+h*.022)*k],fill=255)
# 1. mountains in mist
im=grad([(0,'#c9c3b2'),(.4,'#e4dccb'),(1,'#d3cbb8')]);
for i,(b,a,r,c,f,s) in enumerate([(300,34,4,'#b7bcb6',240,.75),(360,66,3,'#8f9d9c',300,.85),(470,58,4,'#647779',300,.95),(640,48,5,'#40565a',250,1)]):
    y=b-np.abs(line(20+i,r,a))*1.5-np.exp(-((np.arange(W)-[560,300,640,220][i])/[120,95,130,150][i])**2)*[90,125,170,120][i];im=ridge(im,y,hx(c),0,f,1.5,.05,30+i,s);m=np.clip(fbm(190,26,4,50+i)*.35+.3,0,1)*np.exp(-((Y-(b+95))/55)**2);im=over(im,hx('#e6dfcf'),m*.9)
yy=640-np.abs(line(23,5,48))*1.5-np.exp(-((np.arange(W)-220)/150)**2)*120
im=over(im,hx('#2c4044'),draw(lambda d,k:[pine(d,k,x,yy[x]+12,h,x) for x,h in((120,62),(168,84),(212,96),(262,74),(306,54),(690,60),(742,78),(790,56))])*.92)
im=over(im,hx('#dfd7c5'),np.clip((Y-690)/150,0,1)*.93);fin(im,'mist')
# 2. someone by a river at dusk
im=grad([(0,'#3f4a63'),(.22,'#7d7486'),(.4,'#c79a83'),(.5,'#e2b78e'),(.505,'#b98f80'),(.75,'#5b5f74'),(1,'#2f394f')])
cl=np.clip(fbm(170,20,5,8)*.5-.1,0,1)*np.exp(-((v-.24)/.13)**2);im=over(im,hx('#5d5a72'),cl*.6);im=over(im,hx('#f0c79c'),np.clip(fbm(210,9,4,9)*.5-.25,0,1)*np.exp(-((v-.4)/.06)**2)*.8)
for b,a,c,s in((430,22,'#8d7b88',.8),(446,14,'#665f76',.9)):im=ridge(im,b-np.abs(line(int(b),4,a))*1.6,hx(c),0,900,1.6,0,0,s*1.)if 0 else over(im,hx(c),np.clip((Y-(b-np.abs(line(int(b),4,a))*1.6)[None])/1.6,0,1)*(Y<456)*s)
w=np.clip(fbm(130,3.2,4,14)*.5,0,1)*(Y>456);im=over(im,hx('#e8bd95'),w*np.exp(-((u-.56)/.2)**2)*np.exp(-(v-.5)*3.4)*.75);im=over(im,hx('#38425a'),np.clip(-fbm(120,3.5,4,15)*.4,0,1)*(Y>456)*.45)
bk=745+line(41,3,16)+(X[0]/W-.2)*110;im=over(im,hx('#1c2333'),soft(Y-bk[None],2.5))
def man(d,k):
    x,y=330,772;p=lambda *a:[((x+q[0])*k,(y+q[1])*k) for q in a];d.polygon(p((-17,0),(-20,-46),(-14,-74),(-6,-90),(7,-90),(14,-73),(19,-44),(15,0)),fill=255);d.ellipse([(x-9)*k,(y-106)*k,(x+9)*k,(y-85)*k],fill=255);d.line(p((26,8),(20,-60)),fill=255,width=int(2.4*k))
def reeds(d,k):
    r=np.random.default_rng(4)
    for i in range(95):
        x=r.uniform(0,900) if i%4 else r.uniform(560,880);h=r.uniform(30,95);l=r.normal()*20+10;b=float(bk[int(min(899,x))])+18;d.line([(x*k,b*k),((x+l*.3)*k,(b-h*.6)*k),((x+l)*k,(b-h)*k)],fill=255,width=int(1.5*k));i%3 or d.ellipse([(x+l-2.5)*k,(b-h-13)*k,(x+l+2.5)*k,(b-h+5)*k],fill=255)
im=over(im,hx('#141a28'),np.maximum(draw(man),draw(reeds)*.9));im=over(im,hx('#d79c74'),draw(lambda d,k:d.line([(349*k,770*k),(351*k,728*k),(346*k,700*k),(340*k,688*k)],fill=200,width=int(2.2*k)))*.75);fin(im,'river')
# 3. moonlight on water
im=grad([(0,'#141d36'),(.3,'#243252'),(.5,'#4a5c7c'),(.54,'#33456a'),(1,'#0e1730')]);mx,my=520,235;r=np.hypot(X-mx,Y-my)
im=over(im,hx('#b9c4d2'),np.exp(-(r/190)**1.3)*.42);cl=np.clip(fbm(190,22,5,21)*.5,0,1);im=over(im,hx('#8593ad'),cl*np.exp(-((v-.27)/.12)**2)*np.exp(-(r/330)**2)*.7);im=over(im,hx('#f3ebd4'),soft(52-r,2)*(1-.12*np.clip(fbm(18,18,3,5),0,1)));im=over(im,hx('#33415f'),np.clip(fbm(150,9,4,22)*.7-.35,0,1)*np.exp(-((Y-258)/22)**2)*.85)
im=over(im,hx('#1a2543'),np.clip((Y-(470-np.abs(line(61,4,24))*1.7)[None])/1.6,0,1)*(Y<492));w=np.clip(fbm(46,2.6,4,24)*.75-.1,0,1)*(Y>492);sp=26+(Y-492)*.24;im=over(im,hx('#efe6cf'),w*np.exp(-((X-mx)/sp)**2)*.95);im=over(im,hx('#6d7f9e'),np.clip(fbm(130,3,4,25)*.5,0,1)*(Y>492)*.32)
def boat(d,k):
    x,y=300,640;p=lambda *a:[((x+q[0])*k,(y+q[1])*k) for q in a];d.polygon(p((-92,-12),(-60,8),(58,8),(98,-16),(60,-4),(-58,-3)),fill=255);d.chord([(x-44)*k,(y-42)*k,(x+30)*k,(y+34)*k],180,360,fill=255);d.line(p((62,-2),(76,-64)),fill=255,width=int(2*k))
bm=draw(boat);im=over(im,hx('#0b1224'),bm);im=over(im,hx('#0b1224'),gf(np.roll(bm[::-1],2*640+14-W,0),(5,3))*(Y>650)*.6);lr=np.hypot(X-376,Y-578);im=over(im,hx('#ffc37c'),np.exp(-(lr/26)**1.4)*.6);im=over(im,hx('#ffe3b0'),soft(6-lr,2));im=over(im,hx('#f0a860'),np.clip(fbm(22,2.6,3,27)*.8,0,1)*np.exp(-((X-376)/11)**2)*np.clip((Y-650)/20,0,1)*np.exp(-(Y-650)/80)*.9);fin(im,'moon')
# 4. plum blossom in snow
im=grad([(0,'#8d9bab'),(.55,'#b9bfc4'),(1,'#d9d6d0')]);im=over(im,hx('#77879a'),np.clip(fbm(150,110,4,31)*.3,0,1)*.6)
for b,c,s in((610,'#93a1af',.7),(690,'#7b8b9b',.75)):im=ridge(im,b-np.abs(line(int(b),3,46))*1.5,hx(c),0,230,2,0,0,s)
im=over(im,hx('#e6e4df'),soft(Y-(800+line(71,3,14))[None],30));B=[];fl=[]
def br(x,y,a,L,w,dp,r):
    n=int(L/13);
    for i in range(n):
        a+=r.normal()*.13;x2,y2=x+np.cos(a)*13,y+np.sin(a)*13;B.append((x,y,x2,y2,w*(1-i/n*.6)));x,y=x2,y2
        if dp<3 and i>1 and r.random()<.21-.04*dp:br(x,y,a+r.choice((-1,1))*r.uniform(.5,1.1),L*r.uniform(.35,.62),w*.52,dp+1,r)
        if dp>0 and r.random()<.17:fl.append((x+r.normal()*5,y+r.normal()*5,r.uniform(6,11.5),r.random()))
r=np.random.default_rng(29);br(-20,800,-.5,900,24,0,r)
bm=draw(lambda d,k:[d.line([(a*k,b*k),(c*k,e*k)],fill=255,width=max(2,int(w*k))) or d.ellipse([(c-w/2)*k,(e-w/2)*k,(c+w/2)*k,(e+w/2)*k],fill=255) for a,b,c,e,w in B]);im=over(im,hx('#33302f'),bm);im=over(im,hx('#6a5f58'),bm*np.clip(fbm(5,5,3,6)*.5,0,1)*.6);sn=np.clip(bm-np.roll(bm,5,0),0,1);im=over(im,hx('#f3f2ee'),gf(sn,.8)*.95)
for c,off,sc in(('#8f2f38',0,1),('#c2505a',-1.5,.78)):im=over(im,hx(c),draw(lambda d,k:[d.ellipse([(x+off+np.cos(t+q*6)*s*.62-s*.52*sc)*k,(y+off+np.sin(t+q*6)*s*.62-s*.52*sc)*k,(x+off+np.cos(t+q*6)*s*.62+s*.52*sc)*k,(y+off+np.sin(t+q*6)*s*.62+s*.52*sc)*k],fill=255) for x,y,s,q in fl for t in np.arange(5)*1.2566]))
im=over(im,hx('#f2d9a8'),draw(lambda d,k:[d.ellipse([(x-2)*k,(y-2)*k,(x+2)*k,(y+2)*k],fill=255) for x,y,s,q in fl]));q=np.random.default_rng(3);im=over(im,hx('#f7f6f2'),draw(lambda d,k:[d.ellipse([(x-z)*k,(y-z)*k,(x+z)*k,(y+z)*k],fill=int(130+z*40)) for x,y,z in zip(q.uniform(0,900,330),q.uniform(0,900,330),q.uniform(.8,2.9,330))],.9));fin(im,'plum')
# 5. a gate in the trees, one light on
im=grad([(0,'#22334a'),(.35,'#3f5767'),(.62,'#7a8a86'),(1,'#1d2a33')])
for i,(b,c,s) in enumerate(((380,'#5c7580',.6),(450,'#41596a',.75))):im=ridge(im,b-np.abs(line(90+i,4,46))*1.6-60,hx(c),0,320,2,0,0,s)
def trees(seed,n,y0,h0):return lambda d,k:[pine(d,k,x,y0+rr.normal()*10,h0*rr.uniform(.75,1.25),int(x)+seed+99) for rr in[np.random.default_rng(seed)] for x in rr.uniform(-20,920,n)]
im=over(im,hx('#35505a'),draw(trees(3,30,585,170),2)*.7);im=over(im,hx('#9fb0ab'),np.exp(-((v-.62)/.09)**2)*np.clip(.55+fbm(180,40,4,33)*.3,0,1)*.75);t2=draw(trees(8,17,700,290),1.1)*(1-np.exp(-((u-.5)/.17)**2));im=over(im,hx('#1f343d'),t2*.93);im=over(im,hx('#16232b'),soft(Y-(692+line(95,3,10))[None],14))
pa=np.abs(X-(452+np.sin((Y-690)/60)*26))/(14+(Y-690)*.52);im=over(im,hx('#8c8f83'),np.clip(1.25-pa,0,1)*(Y>690)*np.clip(.72+fbm(26,7,4,36)*.14,0,1)*.75)
cx,cy=452,646;top=584+np.abs(np.sin((X[0]-cx)/34))*3
wl=(np.abs(X-cx)<232)*soft(Y-top[None],2)*(Y<706);hole=soft(50-np.hypot(X-cx,Y-cy),2)*(Y<704);im=over(im,hx('#8b9793'),wl*(.80+.06*np.clip(fbm(24,12,4,38),-2,2)));im=over(im,hx('#39484c'),wl*np.clip((np.abs(X-cx)-60)/330,0,1)*.9)
im=over(im,hx('#e9b06c'),hole*.96);im=over(im,hx('#8a5a44'),hole*np.clip((Y-664)/44,0,1)*.7);im=over(im,hx('#141b22'),draw(lambda d,k:[d.line([((cx+a)*k,704*k),((cx+a+b*.5)*k,(704-h*.6)*k),((cx+a+b)*k,(704-h)*k)],fill=255,width=int(1.7*k)) for a,b,h in((-30,6,66),(-24,-8,50),(-19,12,44),(27,-7,38))])*hole*.8)
im=over(im,hx('#2b3338'),np.clip(soft(4.5-np.abs(np.hypot(X-cx,Y-cy)-52),1.5)*(Y<704),0,1));cap_=draw(lambda d,k:[d.polygon([((cx-244)*k,590*k),((cx-236)*k,574*k),((cx+236)*k,574*k),((cx+244)*k,590*k)],fill=255)]+[d.ellipse([(cx-243+q*13.5-5)*k,584*k,(cx-243+q*13.5+5)*k,596*k],fill=255) for q in range(37)]);im=over(im,hx('#161e25'),cap_)
g2=np.hypot(X-cx,Y-cy);im=over(im,hx('#f2a75c'),np.exp(-(np.maximum(g2-50,0)/46)**1.2)*.34*(g2>50));im=over(im,hx('#e79a57'),np.exp(-((X-cx)/58)**2)*np.exp(-((Y-722)/40)**2)*(Y>700)*.5);fin(im,'gate')
