"""Cuts out the driver and his faces for Lesson 4. Writes a/dr-*.png. Run from anywhere."""
import cv2,json,pathlib,numpy as np
H=pathlib.Path(__file__).resolve().parent;OUT=H.parent.parent/'a';W0,H0=780,910;f32=np.float32
S=.92;OX,OY=390-411*S,30-72*S          # portrait -> body.png: hair top at y 30, head centred
P=cv2.imread(str(H/'driver.jpg'));F=cv2.imread(str(H/'driver-faces.jpg'))
def place(im):
    return cv2.warpAffine(cv2.GaussianBlur(im,(0,0),.35),f32([[S,0,OX],[0,S,OY]]),(W0,H0),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
# ---- 1. clear background. Every outline is near black, so the grey left in an edge pixel says how see-through it is
p=P.astype(f32);bgc=np.median(p[:40].reshape(-1,3),0);q=cv2.GaussianBlur(p,(0,0),.8)
soft=(np.abs(q-bgc).max(2)<26).astype(np.uint8);n,lab,st,_=cv2.connectedComponentsWithStats(soft,connectivity=4)
bg=np.zeros(soft.shape,bool)
for i in range(1,n):
    x,y,w,h,a=st[i]
    if a>1500 and(x==0 or y==0 or x+w==soft.shape[1]):bg|=lab==i
fg=cv2.erode((~bg).astype(np.uint8),np.ones((3,3)),iterations=3)>0;clear=cv2.erode(bg.astype(np.uint8),np.ones((3,3)),iterations=2)>0
dark=np.minimum(cv2.erode(P,np.ones((7,7))).astype(f32),55)
al=((bgc-p).sum(2)/np.maximum((bgc-dark).sum(2),30)).clip(0,1)
A=np.where(fg,1,np.where(clear,0,al)).astype(f32);A[A<.08]=0
band=~fg&~clear&(A>.02);C=np.where(band[...,None],np.minimum((p-(1-A[...,None])*bgc)/np.maximum(A[...,None],.05),p),p).clip(0,255);C=np.where((A<=.02)[...,None],dark,C)
pm=place(C*A[...,None]);A=place(A).clip(0,1);body=np.where(A[...,None]>.004,pm/np.maximum(A,.004)[...,None],0).clip(0,255);opaque=place(p)
# ---- 2. line the six faces up with the portrait
xs=[(0,411),(418,830),(837,1248)];ys=[(0,411),(418,830)];cells=[F[a:b,c:d] for a,b in ys for c,d in xs]
g=lambda i:cv2.GaussianBlur(cv2.cvtColor(np.clip(i,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY),(0,0),1.6)
keep=np.zeros((H0,W0),np.uint8);keep[20:560,150:630]=255;keep[130:335,275:505]=0
def line_up(c,to,m):
    return cv2.findTransformECC(g(to),g(c),m,cv2.MOTION_AFFINE,(3,400,1e-7),keep,5)
warp=lambda c,m:cv2.warpAffine(c,m,(W0,H0),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE).astype(f32)
k=168/(265*S)                          # sheet pixels for each body.png pixel, roughly
m0=f32([[k,0,201-390*k],[0,k,24-30*k]]);face=[]
for i,c in enumerate(cells):
    c0=warp(c,m0);cc,m=line_up(c0,opaque,np.eye(2,3,dtype=f32))
    full3=np.vstack([m0,[0,0,1]])@np.vstack([m,[0,0,1]]);o=warp(c,f32(full3[:2]))
    o=cv2.bilateralFilter(o,7,16,3);o=o+.45*(o-cv2.GaussianBlur(o,(0,0),1.6))          # the sheet is smaller than the portrait, so sharpen its lines to match
    low=cv2.GaussianBlur(opaque,(0,0),1);sk=np.zeros((H0,W0),bool);sk[85:125,300:460]=True
    face.append(o+np.median(opaque[sk],0)-np.median(o[sk],0));print('face',i,'match',round(cc,4),'shift',m[:,2].round(1),'scale',m[0,0].round(3))
calm=face[0]
# puzzled came out as grumpy: push one eyebrow down and the other up
yg,xg=np.mgrid[:H0,:W0].astype(f32);bump=lambda cx,cy:np.exp(-(((xg-cx)/46)**4+((yg-cy)/17)**4))
dy=7*bump(336,160)-8*bump(437,153);face[5]=cv2.remap(face[5],xg,yg-dy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
# ---- 3. night light: warm from the terminal or the lantern on the left, cool from the street on the right
yy,xx=np.mgrid[:H0,:W0].astype(f32);t=np.clip((xx-190)/400,0,1);t=t*t*(3-2*t)
tint=f32([.62,.78,.98])*(1-t[...,None])+f32([.80,.72,.70])*t[...,None];tint=tint*(1-.22*np.clip((yy-420)/420,0,1))[...,None]
def rim(dx,dy,s):
    q=cv2.warpAffine(A,f32([[1,0,dx],[0,1,dy]]),(W0,H0),borderMode=cv2.BORDER_REPLICATE);return cv2.GaussianBlur(np.clip(A-q,0,1),(0,0),s)
R=((rim(14,7,5)*.8+rim(5,3,1.6)*.5)*np.clip(1-(xx-60)/420,0,1)*A)[...,None];R2=((rim(-9,3,4)*.7)*np.clip((xx-400)/300,0,1)*A)[...,None]
def light(im):
    o=im*tint;lum=im.mean(2,keepdims=True)/255
    return (o+R*f32([45,125,225])*(.34+.75*lum)+R2*f32([150,105,70])*(.25+.5*lum)).clip(0,255)
full=np.dstack([light(body),A*255]).round().clip(0,255).astype(np.uint8);full[full[...,3]==0]=(20,20,24,0);cv2.imwrite(str(OUT/'dr-body.png'),full)
# ---- 4. the small pictures: whole soft patches, because his skin is flat enough for the edge to vanish
E=(270,126,250,110);M=(300,232,190,116)                # x, y, width, height in body.png pixels
def cut(name,i,box,poly):
    x,y,w,h=box;z=np.zeros((H0,W0),np.uint8);cv2.fillPoly(z,[np.int32(poly)],255);z=cv2.GaussianBlur(z.astype(f32)/255,(0,0),3.2)
    zz=np.zeros_like(z);zz[y+2:y+h-2,x+2:x+w-2]=1;a=z*cv2.GaussianBlur(zz,(0,0),1)
    # settle the skin colour to the portrait's around the patch edge
    ring=(a>.05)&(a<.9);d=np.median((opaque-face[i])[ring],0);im=face[i]+d
    o=np.dstack([light(im),a*255]).round().clip(0,255).astype(np.uint8)[y:y+h,x:x+w];o[o[...,3]==0]=(90,120,170,0)
    cv2.imwrite(str(OUT/f'dr-{name}.png'),o)
EY=json.loads((H/'driver-patch.json').read_text())['eyes'];MO=json.loads((H/'driver-patch.json').read_text())['mouth']
for nm,i in(('eyes1',1),('eyes4',4),('eyes5',5)):cut(nm,i,E,EY)
for nm,i in(('mouth2',2),('mouth3',3),('mouth4',4),('mouth5',5)):cut(nm,i,M,MO)
print(json.dumps({'e':[v/2 for v in E],'m':[v/2 for v in M]}))
