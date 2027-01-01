"""python3 workshop/sizing/art_13_24.py: the pictures for Lessons 13 to 24 on the sizing page. Puts them in pics/a, with numbers-13-24.json for build.py.
People: the grey behind them is taken away, neatly enough to judge size. One flat picture each, no faces. NOT the finished cut-outs: those are made after Jake has set his sizes.
Places: nothing is cropped. Each is the whole painting at its own width. The ground (or the plain front of a counter) is stretched downwards so it reaches the bottom of a tall phone; everything above `keep` is untouched."""
import cv2,json,pathlib,numpy as np
H=pathlib.Path(__file__).resolve().parent;A=H.parent/'art';O=H/'pics/a';f32=np.float32;N={}
blur=lambda i,s:cv2.GaussianBlur(i,(0,0),s)
def save(n,im,q):cv2.imwrite(str(O/n),im,[cv2.IMWRITE_WEBP_QUALITY if n.endswith('webp') else cv2.IMWRITE_JPEG_QUALITY,q])
# ---------- people. s: how big the portrait is in the player's 390 x 455 box, and eye, where the eyes are in that box. Same scale as the same person's finished body (matched on the face),
# so 100% means the same as in their other lesson. ex, ey: the eyes in the portrait. top: the top of their head or umbrella. holes: where grey shows through that isn't joined to the outside
# keep: pale things that look like the grey (shirts)
P={'p13':dict(src='l13-waitress-day-off',s=.27,eye=163.5,ex=644,ey=463,top=43,holes=[(260,1480,360,1920),(950,1750,1020,1920),(615,1870,640,1920),(235,1900,250,1920)]),
 'p14':dict(src='l14-teahouse-owner-cage-simple',s=.305,eye=172.6,ex=760,ey=365,top=107,holes=[(1100,690,1230,800),(465,1510,497,1600)]),
 'p14p':dict(src='l14-teahouse-owner-pointing-simple',s=.305,eye=172.6,ex=760,ey=365,top=107,holes=[(1100,690,1230,800)]),
 'p15':dict(src='l15-ticket-clerk-simple',s=.30,eye=125,ex=760,ey=328,top=36,holes=[(470,1120,525,1385),(990,1120,1045,1385)]),
 'p16':dict(src='l16-cook-travelling-simple',s=.2575,eye=167,ex=638,ey=430,top=112,holes=[(262,1340,345,1920),(930,1340,1012,1920)]),
 'p18a':dict(src='l18-stranger-1',s=.28,eye=150,ex=640,ey=619,top=96,holes=[]),
 'p18b':dict(src='l18-stranger-2',s=.29,eye=140,ex=640,ey=533,top=60,holes=[(420,670,470,715),(612,1875,640,1920)]),
 'pln':dict(src='l19-liming-indoors',s=.3725,eye=123.3,ex=761,ey=323.6,top=32,holes=[(1010,1160,1070,1600),(440,1190,500,1600)]),
 'pnc':dict(src='l24-newcomer-simple',s=.26,eye=130,ex=631,ey=445,top=110,holes=[(240,1640,300,1920),(985,1640,1045,1920)])}
for n,q in P.items():
    I=cv2.imread(str(A/f"{q['src']}.webp"));h,w=I.shape[:2];p=I.astype(f32);S=blur(p,.8);g=np.median(S[:40].reshape(-1,3),0)
    near=np.abs(S-g).max(2)<15
    if q.get('glow'):near|=(S.min(2)>150)&(np.arange(w)[None]<260)&(S.max(2)-S.min(2)<75)       # a pink glow on the left of her background
    k,lab=cv2.connectedComponents(near.astype(np.uint8),connectivity=4);edge=set(lab[:3].ravel())|set(lab[:h-20,:3].ravel())|set(lab[:h-20,-3:].ravel())
    bg=near&np.isin(lab,[i for i in edge if i]);hole=np.zeros((h,w),bool)
    for a,b,c,d in q['holes']:hole[b:d,a:c]=1
    bg|=hole&(S.min(2)>150)&(S.max(2)-S.min(2)<16);bg=cv2.morphologyEx(bg.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3)))>0
    # the edge: how much of each pixel is line and how much is grey, and the grey taken out of its colour
    sure=cv2.erode((~bg).astype(np.uint8),np.ones((3,3)),iterations=3)>0;out=cv2.erode(bg.astype(np.uint8),np.ones((3,3)))>0
    local=blur(p*out[...,None],14)/np.maximum(blur(out.astype(f32),14),1e-3)[...,None];dark=np.minimum(cv2.erode(I,np.ones((7,7))).astype(f32),60)
    al=((local-p).sum(2)/np.maximum((local-dark).sum(2),30)).clip(0,1);a=np.where(sure,1,np.where(out|bg&(al<.12),0,al)).astype(f32);a[a<.07]=0
    c=np.where((~sure&(a>.02))[...,None],np.minimum((p-(1-a[...,None])*local)/np.maximum(a[...,None],.05),p),p).clip(0,255)
    z=900/w;small=cv2.resize(np.dstack([c*a[...,None],a*255]),None,fx=z,fy=z,interpolation=cv2.INTER_AREA);sa=small[...,3:]/255;small[...,:3]=small[...,:3]/np.maximum(sa,.004)*(sa>.004)
    save(n+'.webp',small.clip(0,255).astype(np.uint8),88);s=q['s']
    N[n]=dict(box=[round(195-q['ex']*s,1),round(q['eye']-q['ey']*s,1),round(w*s,1),round(h*s,1)],eye=q['eye'],head=round(q['eye']-(q['ey']-q['top'])*s,1));assert N[n]['box'][1]+h*s>455,n
# ---------- places. keep: the painting above this row isn't touched. tall: how high the finished picture is, in widths
def grow(I,keep,tall,end=None,vp=None):
    """vp: where the lines on the ground meet. The ground below keep goes on down towards you, every line staying straight. end: the plain front of a counter, from keep to end, gets taller"""
    h,w=I.shape[:2];e=end or h;need=tall*w-h;n=int(round(e-keep+need));t=np.linspace(0,1,n);s=1-.7*t**.7 if vp else np.ones(n);c=np.cumsum(s);y=keep+(e-keep)*c/c[-1]
    rows=np.concatenate([np.arange(keep),y,np.arange(e,h)]).astype(f32);mx,my=np.meshgrid(np.arange(w,dtype=f32),rows)
    if vp:q=((rows-vp[1])/np.maximum(np.arange(len(rows))-vp[1],1)).astype(f32);q[:keep]=1;mx=vp[0]+(mx-vp[0])*q[:,None]
    if vp and vp[0]<0:                                                              # floorboards running in from the left: where there's no painting to go on from, the next boards along
        X,Y=np.meshgrid(np.arange(w),np.arange(len(rows)));below=(Y-vp[1])*(0-vp[0])>(keep-vp[1])*(X-vp[0]);mx[below&(Y>=keep)]-=min(0,mx[below].min())
    return cv2.remap(I,mx.astype(f32),my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),rows
def place(n,src,keep,tall,end=None,back=None,vp=None,**k):
    I=cv2.imread(str(A/f'{src}.webp'));h,w=I.shape[:2];J,rows=grow(I,keep,tall,end,vp);save(n+'.jpg',J,86);H1=J.shape[0]
    N[n]=dict(ar=round(w/H1,5),part=round(h/H1,5),back=round(back/H1,5),**k);assert back<=keep;return I,J
# back: where the ground meets the sky (their eyes go there), or the back edge of the counter
place('w13','l13-street',1480,2.25,back=1040,vp=(503,1088));place('w18','l18-street-night',1480,2.25,back=1040,vp=(503,1088))
place('w14','l14-hospital-street',1560,2.25,back=1235,vp=(610,1240));place('w16','l16-platform',1480,2.25,back=1120,vp=(539,1114));place('w22','l22-cinema',1560,2.25,back=1300,vp=(576,1235))
place('w17','l17-library',1620,2.5,back=900)       # back: the top of the laptop, where the bubble points
# Lesson 23: the door of the menu's own room (room_door.py), with Lesson 6's hotel corridor beyond it. Two parts of Jake's painting: the wall with the lamp, and plain wall to fill the width
I=cv2.imread(str(A/'l23-room-open.png'));C=cv2.imread(str(A/'l6-shut.jpg'));X0,X1,Y0,Y1=136,1047,335,2545;z=1.17;rail=1415
yy,xx=np.meshgrid(np.arange(Y0,Y1,dtype=f32),np.arange(X0,X1,dtype=f32),indexing='ij');sx=(xx-X0)/z;plain=262;sx=np.where(sx<plain,sx,plain+(sx-plain)*.09)
K=cv2.remap(C,sx.astype(f32),(1050+(yy-rail)/z).astype(f32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(f32)
K=blur(K,1.2)*np.clip(1-.5*np.exp(-np.minimum(xx-X0,X1-xx)/26),0,1)[...,None]*(.96-.86*np.clip((yy-1750)/480,0,1)**1.3)[...,None];I[Y0:Y1,X0:X1]=K.clip(0,255)
h,w=I.shape[:2]
def longer(I):return grow(I,2200,2.45,2500)[0]
J=longer(I);save('w23.jpg',J,86);save('w23s.jpg',longer(cv2.imread(str(A/'l23-room-shut.png'))),86);m=np.full((h,w),255,np.uint8);m[Y0:Y1,X0:X1]=0;save('wf23.webp',np.dstack([J,longer(np.dstack([m]*3))[...,0]]),88)
N['w23']=dict(ar=round(w/J.shape[0],5),part=1,back=round(1500/J.shape[0],5))          # back: level with his chest, which stays put as he grows
I,J=place('w15','l15-ticket-window-close',1480,2.25,1900,back=1245)
# the clerk sits inside the window: everything but the opening goes in front of her, and so do the things on the counter
m=np.full(J.shape[:2],255,np.uint8);cv2.fillPoly(m,[np.array([(170,590),(1000,590),(1000,1245),(170,1245)])],0);ON=[[(206,1043),(410,1044),(417,1229),(212,1226)],[(280,1166),(320,1166),(318,1228),(423,1243),(423,1252),(242,1250),(242,1240),(280,1238)],[(806,1170),(814,1154),(893,1152),(901,1190),(901,1238),(884,1247),(804,1247)],[(914,1202),(968,1200),(984,1238),(984,1247),(914,1247)]]
for s in ON:cv2.fillPoly(m,[np.array(s)],255)
save('wf15.webp',np.dstack([J,blur(m,1)]),88)
I,J=place('w19','l19-dinner-table',1240,2.25,1900,back=1118)
m=np.zeros(J.shape[:2],np.uint8);m[1118:]=255;save('wf19.webp',np.dstack([J,m]),88)
(O/'numbers-13-24.json').write_text(json.dumps(N,indent=1));print(json.dumps(N))
