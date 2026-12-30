"""Lesson 6: the corridor. Makes a/bg6.jpg (door open), a/bg6s.jpg (door shut) and a/front6.png (the door frame, drawn over Wang Lan).
From l6-open.jpg and l6-shut.jpg, which line up exactly. Then Wang Lan: a/wl-*.png, from wanglan.png and wanglan-faces.jpg. Needs Noto CJK fonts."""
import cv2,glob,json,pathlib,numpy as np
from PIL import Image,ImageDraw,ImageFont
H=pathlib.Path(__file__).resolve().parent;OUT=H.parent.parent/'a';f32=np.float32
K,CX,LINE=.647,590,1006                # size; the doorway's middle, which goes to the middle of the screen; the height that lands at 1180
fn=glob.glob('/usr/share/fonts/**/NotoSerifCJK-Bold.ttc',recursive=True)[0]
yy,xx=np.mgrid[:1688,:780].astype(f32);X=(xx-390)/K+CX;Y=(yy-1180)/K+LINE
def place(n):
    im=cv2.imread(str(H/n)).astype(f32)
    L=Image.new('L',(1152*2,2048*2));d=ImageDraw.Draw(L);f=ImageFont.truetype(fn,92,index=2)
    for i,c in enumerate('235'):d.text((953*2+(i-1)*62,731*2-6),c,font=f,fill=255,anchor='mm')
    a=cv2.GaussianBlur(cv2.resize(np.array(L),(1152,2048),interpolation=cv2.INTER_AREA).astype(f32)/255,(0,0),.6)[...,None]
    hi=cv2.warpAffine(a,f32([[1,0,1.2],[0,1,1.4]]),(1152,2048))[...,None];im=im*(1-hi*.45)+f32([120,190,240])*hi*.45;im=im*(1-a*.92)+f32([18,34,62])*a*.92     # cut into the brass
    o=cv2.remap(cv2.GaussianBlur(im,(0,0),.55),X,np.maximum(Y,0),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    top=cv2.GaussianBlur(im[:60].mean(0,keepdims=True),(0,0),70)[0];t=np.clip(-Y/500,0,1)[...,None];e=cv2.remap(np.repeat(top[None],3,0),X,np.ones_like(X),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    e=e*(1-.55*t)+np.random.default_rng(4).normal(0,1.2,(1688,780,1));w=np.clip((Y+2)/40,0,1)[...,None];return (e*(1-w)+o*w).clip(0,255)
O,Sh=place('l6-open.jpg'),place('l6-shut.jpg');t=np.clip((yy-1215)/60,0,1);t=(t*t*(3-2*t))[...,None];O=O*(1-t)+(O*.10+f32([22,13,11])*.85)*t        # dark below her waist, where she's cut off
cv2.imwrite(str(OUT/'bg6.jpg'),O.astype(np.uint8),[1,90]);cv2.imwrite(str(OUT/'bg6s.jpg'),Sh.astype(np.uint8),[1,90])
hole=np.clip((X-379)*K+.5,0,1)*np.clip((797-X)*K+.5,0,1)*np.clip((Y-385)*K+.5,0,1)*np.clip((1470-Y)*K+.5,0,1)
A=1-hole;A[(X<312)|(X>846)|(Y<318)|(Y>1478)]=0;cv2.imwrite(str(OUT/'front6.png'),np.dstack([np.where(A[...,None]>0,O,0),A*255]).round().astype(np.uint8))
# ---- cut from her grey
P=cv2.imread(str(H/'wanglan.png'));h,w=P.shape[:2];p=P.astype(f32);m=np.zeros((h+2,w+2),np.uint8)
for sx in(3,w-4):
    for sy in range(3,h-3,40):
        if m[sy+1,sx+1]==0:cv2.floodFill(P,m,(sx,sy),0,(6,)*3,(6,)*3,4|(255<<8)|cv2.FLOODFILL_MASK_ONLY)
bg=m[1:-1,1:-1]>0;bg=cv2.morphologyEx(bg.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3)))>0
# pockets of the same grey between her arms and her body, and between strands of hair. Her necklace is silver, so leave that alone
q=cv2.GaussianBlur(p,(0,0),.7);near=((np.abs(q-np.median(p[:60],(0,1))).max(2)<22)&(q.max(2)-q.min(2)<12)&~bg).astype(np.uint8);near[int(.38*h):int(.48*h),int(.40*w):int(.61*w)]=0;near[int(.18*h):int(.33*h),int(.36*w):int(.60*w)]=0
n,lab,st,_=cv2.connectedComponentsWithStats(near)
for i in range(1,n):
    if st[i][4]>60:bg|=lab==i;print('pocket',st[i])
sure=cv2.erode((~bg).astype(np.uint8),np.ones((3,3)),iterations=3)>0;out=cv2.erode(bg.astype(np.uint8),np.ones((3,3)),iterations=2)>0
local=cv2.GaussianBlur(p*out[...,None],(0,0),14)/np.maximum(cv2.GaussianBlur(out.astype(f32),(0,0),14),1e-3)[...,None]
dark=np.minimum(cv2.erode(P,np.ones((7,7))).astype(f32),60);al=((local-p).sum(2)/np.maximum((local-dark).sum(2),30)).clip(0,1)
AL=np.where(sure,1,np.where(out,0,al)).astype(f32);AL[AL<.06]=0
C=np.where((~sure&(AL>.02))[...,None],np.minimum((p-(1-AL[...,None])*local)/np.maximum(AL[...,None],.05),p),p).clip(0,255)
# ---- her six faces, each laid exactly over the portrait
F=cv2.imread(str(H/'wanglan-faces.jpg'));xs=[(0,630),(641,1280),(1291,1919)];ys=[(0,665),(678,1279)];Q=w/1280
cells=[F[c:d,a:b] for c,d in ys for a,b in xs];G=lambda i:cv2.GaussianBlur(cv2.cvtColor(np.clip(i,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY),(0,0),2)
keep=np.zeros((h,w),np.uint8);keep[int(90*Q):int(1000*Q),int(300*Q):int(980*Q)]=255;keep[int(330*Q):int(670*Q),int(470*Q):int(800*Q)]=0;face=[]
warp=lambda c,M:cv2.warpAffine(c,M,(w,h),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE).astype(f32)
for i,c in enumerate(cells):
    s=.573/Q;M=f32([[s,0,(308,314,310)[i%3]-640*Q*s],[0,s,(57 if i<3 else 61)-107*Q*s]]);cc,M=cv2.findTransformECC(G(P),G(c),M,cv2.MOTION_AFFINE,(3,300,1e-7),cv2.warpAffine(keep,M,c.shape[1::-1]),5);o=warp(c,M)
    sk=(slice(int(300*Q),int(345*Q)),slice(int(650*Q),int(710*Q)));o+=np.median(p[sk],(0,1))-np.median(o[sk],(0,1));face.append(o);print('face',i,round(cc,4))
inner=np.zeros((h,w),np.uint8);cv2.ellipse(inner,(int(628*Q),int(490*Q)),(int(150*Q),int(170*Q)),0,0,360,255,-1);inner=cv2.GaussianBlur(inner.astype(f32)/255,(0,0),8)[...,None]
C=C*(1-inner)+face[0]*inner
# ---- to size, standing in the doorway
S=.46/Q;OY=72;M=f32([[S,0,390-640*Q*S],[0,S,OY]]);sm=lambda i:cv2.warpAffine(cv2.GaussianBlur(i,(0,0),.75),M,(780,910),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
a=sm(AL).clip(0,1);a[:8]=0;body=np.where(a[...,None]>.004,sm(C*AL[...,None])/np.maximum(a,.004)[...,None],0).clip(0,255);face=[sm(f) for f in face]
yy,xx=np.mgrid[:910,:780].astype(f32);t=np.clip((xx-210)/360,0,1);t=t*t*(3-2*t)
tint=(f32([.70,.83,.95])*(1-t[...,None])+f32([.66,.75,.85])*t[...,None])*(1-.22*np.clip((yy-420)/420,0,1))[...,None]       # the wall lamp on the left, and the lit room behind her
def rim(dx,dy,s):q=cv2.warpAffine(a,f32([[1,0,dx],[0,1,dy]]),(780,910));return cv2.GaussianBlur(np.clip(a-q,0,1),(0,0),s)
R=(((rim(9,3,4)*.7+rim(4,1,1.3)*.5)*np.clip(1.1-(xx-200)/300,.0,1)+(rim(-8,3,4)*.5+rim(-4,1,1.3)*.4)*np.clip((xx-380)/160,0,1))*a)[...,None];light=lambda i:(i*tint+R*f32([40,112,205])*(.30+.75*i.mean(2,keepdims=True)/255)).clip(0,255)
o=np.dstack([light(body),a*255]).round().astype(np.uint8);o[o[...,3]==0]=(20,20,24,0);cv2.imwrite(str(OUT/'wl-body.png'),o)
X=lambda v:390+(v-640)*Q*S;Y=lambda v:OY+v*Q*S;S2=Q*S
E=(302,216,170,92);MO=(332,304,112,72)
def cut(n,i,b,c,r):
    x,y,bw,bh=b;d=np.abs(cv2.GaussianBlur(face[i],(0,0),1)-cv2.GaussianBlur(face[0],(0,0),1)).max(2);z=np.zeros((910,780),np.uint8);cv2.ellipse(z,(round(X(c[0])),round(Y(c[1]))),(round(r[0]*S2),round(r[1]*S2)),0,0,360,1,-1)
    k=lambda v:cv2.getStructuringElement(2,(v,v));q=((d>8)*z).astype(np.uint8);q=cv2.dilate(cv2.morphologyEx(cv2.morphologyEx(q,cv2.MORPH_OPEN,np.ones((2,2))),cv2.MORPH_CLOSE,k(15)),k(7))
    v=np.zeros((910,780),f32);v[y+3:y+bh-3,x+3:x+bw-3]=1;q=np.clip(cv2.GaussianBlur(q.astype(f32),(0,0),1.5)*1.15,0,1)*cv2.GaussianBlur(v,(0,0),1.2)
    cv2.imwrite(str(OUT/f'wl-{n}.png'),np.dstack([light(face[i]),q*255]).round().clip(0,255).astype(np.uint8)[y:y+bh,x:x+bw])
for n,i in(('eyes1',1),('eyes4',4),('eyes5',5)):cut(n,i,E,(618,425),(165,85))
for n,i in(('mouth2',2),('mouth3',3),('mouth4',4),('mouth5',5)):cut(n,i,MO,(642,600),(100,66))
print(json.dumps({'e':[v/2 for v in E],'m':[v/2 for v in MO]}))
