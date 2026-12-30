"""python3 paintings.py: the nine paintings you can unlock. Writes /room/art-*.jpg, 900 square; frames show the middle of each."""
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
# 6. an old bridge in spring, willow over it
im=grad([(0,'#cfd8c6'),(.4,'#e6e6d2'),(.6,'#c3cdb6'),(1,'#7f9a8a')]);WL=560
for i,(b,a,c,s) in enumerate(((395,46,'#b3c2b4',.8),(470,34,'#93a996',.8))):im=over(im,hx(c),np.clip((Y-(b-np.abs(line(110+i,3,a))*1.5)[None])/2,0,1)*(Y<WL)*s)
im=over(im,hx('#e9e8d6'),np.exp(-((Y-520)/40)**2)*np.clip(.6+fbm(180,24,4,61)*.3,0,1)*(Y<WL)*.85)
def bridge(d,k):
    cx,R=470,118;top=[(cx+t*300,WL-10-168*np.cos(t*np.pi/2)**1.25) for t in np.linspace(-1,1,80)]
    d.polygon([(x*k,y*k) for x,y in top]+[((cx+300)*k,WL*k),((cx-300)*k,WL*k)],fill=255);d.ellipse([(cx-R)*k,(WL-R)*k,(cx+R)*k,(WL+R)*k],fill=0)
def rail(d,k):
    cx=470;top=[(cx+t*300,WL-10-168*np.cos(t*np.pi/2)**1.25) for t in np.linspace(-1,1,80)]
    d.line([(x*k,(y-24)*k) for x,y in top[5:-5]],fill=255,width=int(5*k))
    for x,y in top[5:-4:5]:d.rectangle([(x-3)*k,(y-32)*k,(x+3)*k,(y+3)*k],fill=255)
bd=draw(bridge)*(Y<WL);rl=draw(rail);cour=np.clip(fbm(26,5,4,62)*.5,-1,1);im=over(im,hx('#77837a'),bd);im=over(im,hx('#a3ab9b'),bd*np.clip(.35+cour*.3,0,1));im=over(im,hx('#4c5953'),bd*np.clip(1-np.abs(np.hypot(X-470,Y-WL)-126)/9,0,1)*.7);im=over(im,hx('#5a6760'),rl)
def walker(d,k):
    x,y=432,392;d.polygon([((x+a)*k,(y+b)*k) for a,b in((-9,4),(-8,-26),(0,-36),(8,-26),(10,4))],fill=255);d.ellipse([(x-6)*k,(y-46)*k,(x+6)*k,(y-34)*k],fill=255);d.chord([(x-29)*k,(y-66)*k,(x+31)*k,(y-26)*k],180,360,fill=255);d.line([(x+1)*k,(y-62)*k,(x+3)*k,(y-18)*k],fill=255,width=int(2*k))
im=over(im,hx('#a5473d'),draw(walker))
# the water holds the picture upside down
rf=np.zeros_like(im);src=np.clip(2*WL-np.arange(W),0,W-1);rf=im[src];wob=np.clip(fbm(90,3,4,63),-2,2);rf=np.take_along_axis(rf,np.clip(X+wob*3*((Y-WL)/60+.4),0,W-1).astype(int)[...,None].repeat(3,2),1);rf=np.stack([gf(rf[...,c],(3,1.5)) for c in range(3)],-1)
im=over(im,rf*.86+hx('#7f9a8a')*.12,(Y>=WL)*np.clip(.92-(Y-WL)/560,0,1));im=over(im,hx('#eef0dd'),np.clip(fbm(130,2.6,4,64)*.6-.35,0,1)*(Y>WL)*.4)
def bank(d,k):d.polygon([(900*k,900*k),(560*k,900*k)]+[((560+340*t)*k,(900-300*np.sin(t*np.pi/2)**1.5+7*np.sin(t*23))*k) for t in np.linspace(0,1,50)],fill=255)
bkm=draw(bank,1.2);im=over(im,hx('#4a6350'),bkm);im=over(im,hx('#2f4339'),bkm*np.clip((Y-640)/260+fbm(40,14,4,65)*.12,0,1)*.85);im=over(im,hx('#5f7a55'),draw(lambda d,k:[d.line([(x*k,y*k),((x+l)*k,(y-h)*k)],fill=230,width=int(1.6*k)) for x,y,l,h in[(560+340*t+gr.normal()*3,905-300*np.sin(t*np.pi/2)**1.5+gr.uniform(0,16),gr.normal()*7,gr.uniform(9,24)) for gr in[np.random.default_rng(5)] for t in gr.uniform(.03,1,230)]],.5))
wr=np.random.default_rng(12);LV=[];TW=[]
for i in range(74):
    x=wr.uniform(470,930);y=wr.uniform(20,120)+(900-x)*.05;l=wr.uniform(150,430)*(.55+.6*(x-470)/460);px,py=x,y;am=wr.uniform(4,16);ph=wr.uniform(0,6)
    for q in range(int(l/9)):
        nx=x+np.sin(q*.13+ph)*am-q*.55;ny=y+q*9;TW.append((px,py,nx,ny));px,py=nx,ny
        for s in(-1,1):LV.append((nx,ny,nx+s*wr.uniform(3,8),ny+wr.uniform(9,17),wr.random()))
def limb(d,k,P,w0,w1):
    P=np.array(P,float);t=np.linspace(0,1,120)[:,None];n=len(P)-1;from math import comb;C=sum(comb(n,i)*t**i*(1-t)**(n-i)*P[i] for i in range(n+1))
    for i,(x,y) in enumerate(C):w=(w0+(w1-w0)*(i/119)**.7)/2;d.ellipse([(x-w)*k,(y-w)*k,(x+w)*k,(y+w)*k],fill=255)
im=over(im,hx('#3b3a33'),draw(lambda d,k:[limb(d,k,*a) for a in(([(838,650),(806,500),(872,360),(815,180)],54,24),([(822,215),(800,90),(690,60),(520,54)],24,4),([(836,330),(850,220),(890,170),(930,120)],22,10),([(815,190),(812,110),(850,60),(880,10)],20,6),([(838,630),(815,645),(790,655)],40,6),([(838,630),(868,645),(892,650)],40,6))]))
im=over(im,hx('#5d7350'),draw(lambda d,k:[d.line([(a*k,b*k),(c*k,e*k)],fill=200,width=int(1.2*k)) for a,b,c,e in TW]))
for lo,hi,c in((0,.4,'#59774f'),(.4,.75,'#7f9a5e'),(.75,1,'#a9b974')):im=over(im,hx(c),draw(lambda d,k:[d.line([(a*k,b*k),(x*k,y*k)],fill=255,width=int(2.8*k)) for a,b,x,y,q in LV if lo<=q<hi],.5)*.92)
fin(im,'bridge')
# 7. geese going south
im=grad([(0,'#b98a5a'),(.3,'#dba765'),(.52,'#f0cd8c'),(.66,'#e0ad70'),(1,'#8a5a3c')]);r=np.hypot(X-600,Y-455);im=over(im,hx('#fbe6b4'),np.exp(-(r/210)**1.3)*.6);im=over(im,hx('#c9543a'),soft(92-r,2)*.95);im=over(im,hx('#ecc183'),np.clip(fbm(200,8,4,71)*.7-.2,0,1)*np.exp(-((Y-480)/46)**2)*.9);im=over(im,hx('#a8764e'),np.clip(fbm(210,16,5,72)*.5-.1,0,1)*np.exp(-((v-.14)/.12)**2)*.6)
for b,a,c in((575,30,'#b98357'),(612,20,'#935f42')):im=over(im,hx(c),np.clip((Y-(b-np.abs(line(int(b)+1,3,a))*1.6)[None])/2,0,1)*.9)
im=over(im,hx('#e2b377'),np.exp(-((Y-655)/34)**2)*np.clip(.55+fbm(190,16,4,73)*.35,0,1)*.8)
def geese(d,k):
    g=np.random.default_rng(8);P=[(250,250)]+[(250+i*41+g.normal()*4,250+i*13+g.normal()*4) for i in range(1,9)]+[(250+i*34+g.normal()*3,250-i*18+g.normal()*4) for i in range(1,5)]
    for x,y in P:
        s=g.uniform(.95,1.15);f=g.uniform(-13,9);q=lambda *a:[((x+c*s)*k,(y+e*s)*k) for c,e in a]
        d.polygon(q((-27,-2),(-15,-2),(-6,-4),(8,-3),(17,1),(7,4),(-6,3),(-15,0)),fill=255);d.polygon(q((-5,-2),(3,f-9),(17,f-17),(9,f-5),(7,0)),fill=255);d.polygon(q((-4,0),(-1,f*.4+8),(9,f*.4+18),(6,f*.4+7),(6,1)),fill=235)
im=over(im,hx('#3c2a26'),draw(geese,.5))
def grass(d,k):
    g=np.random.default_rng(15)
    for i in range(300):
        x=g.uniform(-20,920);h=g.uniform(90,230)*(.62+.5*abs(x-430)/470);l=26+g.normal()*16;b=912;pts=[(x+l*t*t,b-h*t) for t in np.linspace(0,1,7)];d.line([(a*k,c*k) for a,c in pts],fill=255,width=int(1.8*k))
        if i%2==0:
            for q in range(9):a,c=x+l+q*2.4,b-h-14+q*q*.55;d.ellipse([(a-3.4)*k,(c-5)*k,(a+3.4)*k,(c+6)*k],fill=255)
im=over(im,hx('#4a2f27'),np.maximum(draw(grass),soft(Y-868,40)));fin(im,'geese')
# 8. a lotus after rain
im=grad([(0,'#3d5f5c'),(.5,'#2c4c4d'),(1,'#16302f')]);im=over(im,hx('#8fb0a2'),np.clip(fbm(130,5,4,81)*.5-.1,0,1)*.4);im=over(im,hx('#c4d3c0'),np.exp(-((v-.03)/.2)**2)*.45)
def leaf(im,x,y,a,b,t,c,sd,al=1):
    dx,dy=X-x,Y-y;ct,st=np.cos(t),np.sin(t);p,q=(dx*ct+dy*st)/a,(-dx*st+dy*ct)/b;th=np.arctan2(q,p);rd=np.hypot(p,q)/(1+.035*np.sin(th*7+sd)+.025*np.sin(th*12+sd*2));m=soft((1-rd)*b,2.4)
    im=over(im,hx('#0e2322'),gf(np.where(Y<12,0,np.roll(m,12,0)),7)*.5*al);im=over(im,hx(c),m*al);im=over(im,hx('#b7cfa9'),m*np.clip(.55-q*.6-rd*.35,0,1)*.42*al);im=over(im,hx('#173833'),m*np.clip(q*.55,0,1)*.5*al)
    ve=np.exp(-(np.abs(np.mod(th*13/(2*np.pi)+sd,1)-.5)*rd*b/5.2)**2)*(rd>.06);im=over(im,hx('#a9c69c'),m*ve*.33*al);return over(im,hx('#cfdcb8'),m*np.exp(-((rd-.985)/.018)**2)*.5*al)
for a in((120,180,120,40,.05,'#4c7566',1,.6),(700,130,150,44,-.04,'#47705f',2.2,.55),(400,235,110,32,.03,'#426b5d',3.1,.6),(820,335,170,62,-.06,'#3f6d58',4,.85),(90,420,190,78,.07,'#3f6f57',5.3,.95),(700,610,215,98,-.05,'#3c6c50',6.1,1),(180,745,240,118,.05,'#36654a',7.7,1),(720,870,230,110,.02,'#2f5a43',8.5,1)):im=leaf(im,*a[:7],al=a[7])
im=over(im,hx('#6f8f62'),draw(lambda d,k:d.line([(x*k,y*k) for x,y in((452,700),(446,620),(455,540),(462,440))],fill=255,width=int(9*k))));im=over(im,hx('#5b7d55'),draw(lambda d,k:d.line([(x*k,y*k) for x,y in((560,560),(574,470),(590,372))],fill=255,width=int(6*k))))
def petal(im,x,y,L,wd,t,c0,c1):
    dx,dy=X-x,Y-y;q=(dx*np.sin(t)-dy*np.cos(t))/L;p=(dx*np.cos(t)+dy*np.sin(t));w_=wd*np.sin(np.clip(q,0,1)**.8*np.pi)**.8+.01;m=soft(w_-np.abs(p),2)*(q>0)*(q<1);col=hx(c0)+(hx(c1)-hx(c0))*np.clip(q,0,1)[...,None]**1.6;im=im+(col-im)*m[...,None]
    im=over(im,hx('#a8505f'),m*np.clip(1-(w_-np.abs(p))/3.2,0,1)*.6);return over(im,hx('#c46f7c'),m*np.exp(-(np.mod(p/(w_+1)*3.5+.5,1)-.5)**2/.012)*.16)
cx,cy=463,452
for t,L,w in((-1.35,150,36),(1.35,150,36),(-.98,172,42),(.98,172,42),(-.6,186,44),(.6,186,44),(-.22,194,44),(.22,194,44)):im=petal(im,cx,cy,L,w,t,'#f6e3d8','#dc8291')
im=over(im,hx('#e3b659'),draw(lambda d,k:d.ellipse([(cx-30)*k,(cy-64)*k,(cx+30)*k,(cy-30)*k],fill=255)))
for t,L,w in((-1.12,122,38),(1.12,122,38),(-.72,136,42),(.72,136,42),(-.3,128,42),(.32,128,42),(0,112,42)):im=petal(im,cx,cy+6,L,w,t,'#fbeee4','#eaa3ab')
for t,L,w in((-.2,96,20),(.2,96,20),(0,104,22)):im=petal(im,590,378,L,w,t,'#f0c9c4','#cf6f80')
g=np.random.default_rng(6);dr=[(g.uniform(20,880),g.uniform(330,880),g.uniform(2,5.5)) for _ in range(60)];im=over(im,hx('#dcebdc'),draw(lambda d,k:[d.ellipse([(x-s)*k,(y-s*.7)*k,(x+s)*k,(y+s*.7)*k],fill=170) for x,y,s in dr if not(300<x<640 and y<500)]));fin(im,'lotus')
# 9. one light in the snow
im=grad([(0,'#59708f'),(.45,'#93a5bb'),(.7,'#c3cbd6'),(1,'#dfe2e6')])
for i,(b,a,c,pk) in enumerate(((330,60,'#8fa1b8',(300,150,170)),(450,50,'#a8b6c7',(690,170,130)))):
    y=b-np.abs(line(130+i,4,a))*1.5-np.exp(-((np.arange(W)-pk[0])/pk[1])**2)*pk[2];im=ridge(im,y,hx(c),0,420,2,0,0,.95);im=over(im,hx('#e9edf2'),np.clip((Y-y[None])/2,0,1)*np.exp(-(Y-y[None]).clip(0)/46)*np.clip(.45+fbm(16,34,4,132+i)*.5,0,1)*.8)
im=over(im,hx('#6e8097'),draw(trees(21,26,590,120),1.8)*.55);im=over(im,hx('#d3dae3'),np.exp(-((Y-590)/46)**2)*np.clip(.65+fbm(180,30,4,134)*.3,0,1)*.8)
sg=640+line(141,3,16)-np.exp(-((X[0]-240)/190)**2)*34;im=over(im,hx('#dde3ea'),soft(Y-sg[None],3));im=over(im,hx('#a9b8cb'),soft(Y-sg[None],3)*np.clip(fbm(200,26,4,142)*.45,0,1)*.55)
def tall(d,k):
    for x,y,h,s in((190,672,330,5),(100,694,240,9),(708,684,270,14),(806,706,370,22),(268,668,180,31)):
        g=np.random.default_rng(s);d.rectangle([(x-h*.018)*k,(y-h*.2)*k,(x+h*.018)*k,y*k],fill=255);N=8
        for i in range(N):
            t=i/N;yb=y-h*.1-h*.86*t;yt=yb-h*(.24-.09*t);w=h*.235*(1-t)**.85+h*.022;P=[(x,yt)]
            for q in np.linspace(1,-1,9):P.append((x+w*q,yb+h*.028*abs(q)**2+(g.uniform(.4,1)*h*.024 if int(round((q+1)*4))%2 else 0)))
            d.polygon([(a*k,b*k) for a,b in P],fill=255)
tl=draw(tall);im=over(im,hx('#34465a'),tl*.96);im=over(im,hx('#7e92a8'),tl*np.clip(fbm(9,5,4,143)*.4,0,1)*.6);im=over(im,hx('#eef1f4'),gf(np.clip(tl-np.roll(tl,7,0),0,1),1)*.95);im=over(im,hx('#dfe6ed'),tl*np.clip(fbm(12,4,4,144)*.7-.45,0,1)*.8)
hut=lambda pts:draw(lambda d,k:d.polygon([(a*k,b*k) for a,b in pts],fill=255),.7)
im=over(im,hx('#4b4344'),hut(((402,672),(402,598),(556,598),(556,672))));im=over(im,hx('#2f2c33'),hut(((374,604),(420,546),(540,546),(586,604))));im=over(im,hx('#f1f3f5'),hut(((372,598),(420,536),(540,536),(588,598),(560,592),(480,596),(400,592))))
wn=hut(((452,616),(506,616),(506,652),(452,652)));gl=np.hypot((X-479)/1.25,Y-634);im=over(im,hx('#ffb866'),np.exp(-(gl/62)**1.3)*.55);im=over(im,hx('#ffd58c'),wn);im=over(im,hx('#5b3f33'),draw(lambda d,k:[d.line([(a*k,616*k),(a*k,652*k)],fill=255,width=int(2*k)) for a in(465,479,493)]+[d.line([(452*k,634*k),(506*k,634*k)],fill=255,width=int(2*k))]))
im=over(im,hx('#f6b46c'),np.exp(-((X-479-(Y-672)*.12)/(34+(Y-672).clip(0)*.4))**2)*np.exp(-(Y-672).clip(0)/70)*(Y>670)*.55)
fp=[(479+(i/17)**1.5*-170+(6 if i%2 else -6)*(1+i/17),682+(i/17)**1.35*215,2+i*.32) for i in range(18)];im=over(im,hx('#8ea0b6'),draw(lambda d,k:[d.ellipse([(x-s*1.5)*k,(y-s*.8)*k,(x+s*1.5)*k,(y+s*.8)*k],fill=255) for x,y,s in fp],.8)*.9)
q=np.random.default_rng(33);im=over(im,hx('#fbfbfa'),draw(lambda d,k:[d.ellipse([(x-z)*k,(y-z)*k,(x+z)*k,(y+z)*k],fill=int(130+z*36)) for x,y,z in zip(q.uniform(0,900,360),q.uniform(0,900,360),q.uniform(.8,3.1,360))],.9));fin(im,'snow')
