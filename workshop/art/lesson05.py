"""Lesson 5: the hotel lobby and its owner. Makes a/bg5.jpg, a/front5.png (the counter, drawn over her) and a/ho-*.png.
From l5-lobby.jpg, hotel-owner.png and hotel-owner-faces.jpg."""
import cv2,json,pathlib,numpy as np
H=pathlib.Path(__file__).resolve().parent;OUT=H.parent.parent/'a';f32=np.float32
# ---- lobby: narrowed so a phone shows the lamp and the bell; more ceiling, whose lines all run to one point
im=cv2.imread(str(H/'l5-lobby.jpg')).astype(f32);K=620/1152;EDGE=1220;UP=round(1180/K-EDGE);L=80/K;W,HH=round(780/K),round(1688/K)
yy,xx=np.mgrid[:HH,:W].astype(f32);x,y=xx-L,yy-UP;up=y<14
g=lambda a,b:cv2.remap(im,a.astype(f32),b.astype(f32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
q=g(np.where(up,621+(x-621)*.5,x),np.where(up,1003+(y-1003)*.5,y));p=g(x,y);a=np.clip(y/14,0,1)[...,None]
q*=p[UP+20:UP+60].mean((0,1))/np.maximum(q[UP-60:UP-20].mean((0,1)),1);full=p*a+q*(1-a)
B=cv2.resize(full,(780,1688),interpolation=cv2.INTER_AREA).clip(0,255).astype(np.uint8);cv2.imwrite(str(OUT/'bg5.jpg'),B,[1,90])
A=np.zeros((1688,780),np.uint8);A[1181:]=255;A[1180]=150;cv2.imwrite(str(OUT/'front5.png'),np.dstack([np.where(A[...,None]>0,B,0),A]))
# ---- the owner, cut from her grey
P=cv2.imread(str(H/'hotel-owner.png'));h,w=P.shape[:2];p=P.astype(f32);m=np.zeros((h+2,w+2),np.uint8)
for sx in(3,w-4):
    for sy in range(3,h-3,40):
        if m[sy+1,sx+1]==0:cv2.floodFill(P,m,(sx,sy),0,(6,)*3,(6,)*3,4|(255<<8)|cv2.FLOODFILL_MASK_ONLY)
bg=m[1:-1,1:-1]>0;bg=cv2.morphologyEx(bg.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3)))>0
sure=cv2.erode((~bg).astype(np.uint8),np.ones((3,3)),iterations=3)>0;out=cv2.erode(bg.astype(np.uint8),np.ones((3,3)),iterations=2)>0
local=cv2.GaussianBlur(p*out[...,None],(0,0),14)/np.maximum(cv2.GaussianBlur(out.astype(f32),(0,0),14),1e-3)[...,None]
dark=np.minimum(cv2.erode(P,np.ones((7,7))).astype(f32),60);al=((local-p).sum(2)/np.maximum((local-dark).sum(2),30)).clip(0,1)
AL=np.where(sure,1,np.where(out,0,al)).astype(f32);AL[AL<.06]=0
C=np.where((~sure&(AL>.02))[...,None],np.minimum((p-(1-AL[...,None])*local)/np.maximum(AL[...,None],.05),p),p).clip(0,255)
# ---- her six faces, each laid exactly over the portrait
F=cv2.imread(str(H/'hotel-owner-faces.jpg'));xs=[(0,633),(639,1282),(1289,1919)];ys=[(0,653),(660,1279)]
cells=[F[c:d,a:b] for c,d in ys for a,b in xs];G=lambda i:cv2.GaussianBlur(cv2.cvtColor(np.clip(i,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY),(0,0),2)
keep=np.zeros((h,w),np.uint8);keep[70:900,200:820]=255;keep[270:525,370:650]=0;face=[]
warp=lambda c,M:cv2.warpAffine(c,M,(w,h),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE).astype(f32)
for i,c in enumerate(cells):
    s=.687;M=f32([[s,0,(302 if i%3!=1 else 311)-504*s+(5 if i%3==2 else 0)],[0,s,57-86*s-(3 if i>2 else 0)]]);cc,M=cv2.findTransformECC(G(P),G(c),M,cv2.MOTION_AFFINE,(3,300,1e-7),cv2.warpAffine(keep,M,c.shape[1::-1]),5);o=warp(c,M)
    sk=(slice(255,290),slice(470,560));o+=np.median(p[sk],(0,1))-np.median(o[sk],(0,1));face.append(o);print('face',i,round(cc,4))
inner=np.zeros((h,w),np.uint8);cv2.ellipse(inner,(510,400),(128,128),0,0,360,255,-1);inner=cv2.GaussianBlur(inner.astype(f32)/255,(0,0),8)[...,None]
C=C*(1-inner)+face[0]*inner
# ---- to size: small behind her big counter, which crosses her 345px down
S=.51;M=f32([[S,0,390-504*S],[0,S,690-1057*S]]);sm=lambda i:cv2.warpAffine(cv2.GaussianBlur(i,(0,0),.75),M,(780,910),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
a=sm(AL).clip(0,1);a[:8]=0;body=np.where(a[...,None]>.004,sm(C*AL[...,None])/np.maximum(a,.004)[...,None],0).clip(0,255);face=[sm(f) for f in face]
yy,xx=np.mgrid[:910,:780].astype(f32);t=np.clip((xx-210)/360,0,1);t=t*t*(3-2*t)
tint=(f32([.58,.75,.96])*(1-t[...,None])+f32([.68,.66,.70])*t[...,None])*(1-.16*np.clip((yy-450)/300,0,1))[...,None]       # lamp on the left
def rim(dx,dy,s):q=cv2.warpAffine(a,f32([[1,0,dx],[0,1,dy]]),(780,910));return cv2.GaussianBlur(np.clip(a-q,0,1),(0,0),s)
R=((rim(10,3,4)*.8+rim(4,1,1.3)*.5)*np.clip(1-(xx-200)/260,0,1)*a)[...,None];light=lambda i:(i*tint+R*f32([40,112,205])*(.30+.75*i.mean(2,keepdims=True)/255)).clip(0,255)
o=np.dstack([light(body),a*255]).round().astype(np.uint8);o[o[...,3]==0]=(20,20,24,0);cv2.imwrite(str(OUT/'ho-body.png'),o)
X=lambda v:390+(v-504)*S;Y=lambda v:690+(v-1057)*S
E=(312,276,160,76);MO=(336,350,112,66)
def cut(n,i,b,c,r):
    x,y,bw,bh=b;d=np.abs(cv2.GaussianBlur(face[i],(0,0),1)-cv2.GaussianBlur(face[0],(0,0),1)).max(2);z=np.zeros((910,780),np.uint8);cv2.ellipse(z,(round(X(c[0])),round(Y(c[1]))),(round(r[0]*S),round(r[1]*S)),0,0,360,1,-1)
    k=lambda v:cv2.getStructuringElement(2,(v,v));q=((d>8)*z).astype(np.uint8);q=cv2.dilate(cv2.morphologyEx(cv2.morphologyEx(q,cv2.MORPH_OPEN,np.ones((2,2))),cv2.MORPH_CLOSE,k(15)),k(7))
    v=np.zeros((910,780),f32);v[y+3:y+bh-3,x+3:x+bw-3]=1;q=np.clip(cv2.GaussianBlur(q.astype(f32),(0,0),1.5)*1.15,0,1)*cv2.GaussianBlur(v,(0,0),1.2)
    cv2.imwrite(str(OUT/f'ho-{n}.png'),np.dstack([light(face[i]),q*255]).round().clip(0,255).astype(np.uint8)[y:y+bh,x:x+bw])
for n,i in(('eyes1',1),('eyes4',4),('eyes5',5)):cut(n,i,E,(512,342),(142,68))
for n,i in(('mouth2',2),('mouth3',3),('mouth4',4),('mouth5',5)):cut(n,i,MO,(516,466),(92,56))
print(json.dumps({'e':[v/2 for v in E],'m':[v/2 for v in MO]}))
