"""The stallholder, Lessons 7 and 11. Cut out and animated once, then lit twice: a/st-*.png by day, a/sn-*.png under the bulb at night.
From l7-stallholder.webp and l7-stallholder-faces.webp. Run from anywhere. The positions it prints are the same for both."""
import cv2,json,pathlib,numpy as np
H=pathlib.Path(__file__).resolve().parent;OUT=H.parent.parent/'a';f32=np.float32;W0,H0=780,910
P=cv2.imread(str(H/'l7-stallholder.webp'));h,w=P.shape[:2];p=P.astype(f32)
# ---- cut from her grey
m=np.zeros((h+2,w+2),np.uint8)
for sx in(3,w-4):
    for sy in range(3,1200,40):
        if m[sy+1,sx+1]==0:cv2.floodFill(P.copy(),m,(sx,sy),0,(5,)*3,(5,)*3,4|(255<<8)|cv2.FLOODFILL_MASK_ONLY)
bg=cv2.morphologyEx((m[1:-1,1:-1]>0).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3)))>0
# pockets of the same grey between her arms and her apron
grey=np.median(p[:60],(0,1));q=cv2.GaussianBlur(p,(0,0),.7);near=((np.abs(q-grey).max(2)<16)&(q.max(2)-q.min(2)<10)&~bg).astype(np.uint8);near[:560]=0;near[700:1330]=0;near[:,450:830]*=(np.arange(h)[:,None]<700).astype(np.uint8);near[560:700,520:760]=0
n,lab,st,_=cv2.connectedComponentsWithStats(near)
for i in range(1,n):
    if st[i][4]>(60 if st[i][1]>700 else 12):bg|=lab==i;print('pocket',st[i])
sure=cv2.erode((~bg).astype(np.uint8),np.ones((3,3)),iterations=3)>0;out=cv2.erode(bg.astype(np.uint8),np.ones((3,3)),iterations=2)>0
local=cv2.GaussianBlur(p*out[...,None],(0,0),14)/np.maximum(cv2.GaussianBlur(out.astype(f32),(0,0),14),1e-3)[...,None]
dark=np.minimum(cv2.erode(P,np.ones((7,7))).astype(f32),60);al=((local-p).sum(2)/np.maximum((local-dark).sum(2),30)).clip(0,1)
AL=np.where(sure,1,np.where(out,0,al)).astype(f32);AL[AL<.06]=0
C=np.where((~sure&(AL>.02))[...,None],np.minimum((p-(1-AL[...,None])*local)/np.maximum(AL[...,None],.05),p),p).clip(0,255)
# ---- her six faces, each laid over the portrait: lined up on hat, hair and clothes, never on the face itself
F=cv2.imread(str(H/'l7-stallholder-faces.webp'));xs=[(0,630),(638,1282),(1290,1920)];ys=[(0,652),(661,1280)]
cells=[F[c:d,a:b] for c,d in ys for a,b in xs];G=lambda i:cv2.GaussianBlur(cv2.cvtColor(np.clip(i,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY),(0,0),2)
keep=np.zeros((h,w),np.uint8);keep[90:1000,250:1010]=255;keep[290:690,470:812]=0;face=[]
top=[(56,309),(56,953-638),(56,1595-1290),(714-661,306),(710-661,950-638),(715-661,1598-1290)]
for i,c in enumerate(cells):
    s=.59;ty,cx=top[i];M=f32([[s,0,cx-632*s],[0,s,ty-104*s]]);cc,M=cv2.findTransformECC(G(P),G(c),M,cv2.MOTION_AFFINE,(3,400,1e-7),cv2.warpAffine(keep,M,c.shape[1::-1]),5)
    o=cv2.warpAffine(c,M,(w,h),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE).astype(f32)
    sk=(slice(320,370),slice(560,700));o+=np.median(p[sk],(0,1))-np.median(o[sk],(0,1));face.append(o);print('face',i,round(cc,4),'size',round(float(np.sqrt(abs(np.linalg.det(M[:,:2])))),4))
inner=np.zeros((h,w),np.uint8);cv2.ellipse(inner,(640,480),(150,185),0,0,360,255,-1);inner=cv2.GaussianBlur(inner.astype(f32)/255,(0,0),8)[...,None];C=C*(1-inner)+face[0]*inner
# ---- to size
S=.60;OX,OY=390-632*S,16;M=f32([[S,0,OX],[0,S,OY]]);sm=lambda i:cv2.warpAffine(cv2.GaussianBlur(i,(0,0),.6),M,(W0,H0),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
a=sm(AL).clip(0,1);a[:8]=0;a[a<.01]=0;body=np.where(a[...,None]>.004,sm(C*AL[...,None])/np.maximum(a,.004)[...,None],0).clip(0,255);face=[sm(f) for f in face]
yy,xx=np.mgrid[:H0,:W0].astype(f32)
def rim(dx,dy,s):q=cv2.warpAffine(a,f32([[1,0,dx],[0,1,dy]]),(W0,H0),borderMode=cv2.BORDER_REPLICATE);return cv2.GaussianBlur(np.clip(a-q,0,1),(0,0),s)
ss=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1))
def day():       # morning sun from the left, red awning overhead
    t=ss((xx-170)/420)[...,None];tint=(f32([.90,.98,1.03])*(1-t)+f32([.86,.88,.90])*t)*(1-.12*ss((yy-430)/430))[...,None]
    R=((rim(8,3,4)*.6+rim(3,1,1.3)*.4)*np.clip(1.15-(xx-150)/330,0,1)*a)[...,None]
    return lambda i:(i*tint+R*f32([110,185,235])*(.12+.45*i.mean(2,keepdims=True)/255)).clip(0,255)
def night():     # the bulb hangs above and in front of her: bright on the hat and face, blue dark below and at the sides
    d=np.sqrt(((xx-390)/330)**2+((yy-190)/430)**2);t=ss((d-.25)/1.15)[...,None];tint=f32([.60,.79,.95])*(1-t)+f32([.50,.42,.40])*t
    top_=(rim(0,7,4)*.6+rim(0,3,1.3)*.4)*a;side=(rim(6,1,3)+rim(-6,1,3))*.5*ss((yy-330)/200)*a
    return lambda i:(i*tint+top_[...,None]*f32([60,140,225])*(.2+.6*i.mean(2,keepdims=True)/255)+side[...,None]*f32([120,70,40])*.45).clip(0,255)
X=lambda v:OX+v*S;Y=lambda v:OY+v*S
E=(258,208,262,104);MO=(312,336,156,78)      # x, y, width, height in body.png pixels
def cut(n,i,b,c,r):
    x,y,bw,bh=b;d=np.abs(cv2.GaussianBlur(face[i],(0,0),1)-cv2.GaussianBlur(face[0],(0,0),1)).max(2);z=np.zeros((H0,W0),np.uint8);cv2.ellipse(z,(round(X(c[0])),round(Y(c[1]))),(round(r[0]*S),round(r[1]*S)),0,0,360,1,-1)
    k=lambda v:cv2.getStructuringElement(2,(v,v));q=((d>8)*z).astype(np.uint8);q=cv2.dilate(cv2.morphologyEx(cv2.morphologyEx(q,cv2.MORPH_OPEN,np.ones((2,2))),cv2.MORPH_CLOSE,k(17)),k(7))
    v=np.zeros((H0,W0),f32);v[y+3:y+bh-3,x+3:x+bw-3]=1;q=np.clip(cv2.GaussianBlur(q.astype(f32),(0,0),1.6)*1.15,0,1)*cv2.GaussianBlur(v,(0,0),1.2);return n,face[i],q,b
cuts=[cut(n,i,E,(636,424),(186,88)) for n,i in(('eyes1',1),('eyes4',4),('eyes5',5))]+[cut(n,i,MO,(645,597),(112,58)) for n,i in(('mouth2',2),('mouth3',3),('mouth4',4),('mouth5',5))]
for pre,light in(('st',day()),('sn',night())):
    o=np.dstack([light(body),a*255]).round().clip(0,255).astype(np.uint8);o[o[...,3]==0]=(20,20,24,0);cv2.imwrite(str(OUT/f'{pre}-body.png'),o)
    for n,f,q,(x,y,bw,bh) in cuts:cv2.imwrite(str(OUT/f'{pre}-{n}.png'),np.dstack([light(f),q*255]).round().clip(0,255).astype(np.uint8)[y:y+bh,x:x+bw])
print(json.dumps({'e':[v/2 for v in E],'m':[v/2 for v in MO],'head':round((a.max(1)>.5).argmax()/2)}))
