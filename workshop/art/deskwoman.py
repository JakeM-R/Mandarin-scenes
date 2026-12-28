"""Cuts out the desk woman and her faces for Lesson 3. Writes a/dw-*.png. Run from anywhere."""
import cv2,json,pathlib,numpy as np
H=pathlib.Path(__file__).resolve().parent;OUT=H.parent.parent/'a';W0,H0=780,910
S=.70;OX,OY=390-505*S,30-45*S        # portrait -> body.png: hair top at y 30, head centred
P=cv2.imread(str(H/'deskwoman.png'));F=cv2.imread(str(H/'deskwoman-faces.png'))
f32=np.float32
def place(im,inter=cv2.INTER_AREA):   # shrink properly, then shift onto the 780 x 910 canvas
    r=cv2.resize(im,None,fx=S,fy=S,interpolation=inter)
    return cv2.warpAffine(r,f32([[1,0,OX],[0,1,OY]]),(W0,H0),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)

# ---- 1. clear background, at full size
p=P.astype(f32);h,w=p.shape[:2]
bgcol=cv2.GaussianBlur(p[:40].reshape(-1,3).mean(0)[None,None],(1,1),0)[0,0]
q=cv2.GaussianBlur(p,(0,0),.7);near=np.abs(q-bgcol).max(2)
soft=(near<34)
n,lab,st,_=cv2.connectedComponentsWithStats(soft.astype(np.uint8),connectivity=4)
bg=np.zeros((h,w),bool);holes=[]
edge=set(lab[0])|set(lab[:,0])|set(lab[:,-1]);edge.discard(0)
for i in range(1,n):
    x,y,ww,hh,a=st[i]
    if i in edge and a>2000:bg|=lab==i
    elif a>5:
        m=lab==i;c=np.median(p[m],0);holes.append((x,y,ww,hh,a,c.round().tolist()))
        # enclosed pockets of the same grey: beside the arms and between hair strands. Skin, shirt and pearls are warmer
        if c.max()-c.min()<13 and abs(c.mean()-bgcol.mean())<30 and not(430<x<620 and y>640):bg|=m
# slivers of grey caught between the bun, its loose strand and the collar: nothing there is truly light
sl=np.zeros_like(bg);sl[440:530,588:665]=True;sl&=(p.mean(2)>80)&(p.max(2)-p.min(2)<16)
print('background',bgcol.round(),'pockets',[q for q in holes])
fgsure=cv2.erode((~(bg|sl)).astype(np.uint8),np.ones((3,3)),iterations=3)>0
bgsure=cv2.erode(bg.astype(np.uint8),np.ones((3,3)),iterations=2)>0
band=~fgsure&~bgsure
# every outline is near black, so along the edge the grey left in a pixel says how see-through it is
local=cv2.inpaint(P,(~bgsure).astype(np.uint8)*255,5,cv2.INPAINT_TELEA).astype(f32) if False else cv2.GaussianBlur(p*bgsure[...,None],(0,0),14)/np.maximum(cv2.GaussianBlur(bgsure.astype(f32),(0,0),14),1e-3)[...,None]
dark=cv2.erode(P,np.ones((7,7))).astype(f32);dark=np.minimum(dark,60)
al=((local-p).sum(2)/np.maximum((local-dark).sum(2),30)).clip(0,1)
A=np.where(fgsure,1,np.where(bgsure,0,al)).astype(f32);A=np.where(A<.06,0,A)
C=np.where((band&(A>.02))[...,None],np.minimum((p-(1-A[...,None])*local)/np.maximum(A[...,None],.05),p),p).clip(0,255)
C=np.where((A<=.02)[...,None],dark,C)
pm=place(C*A[...,None]);A=place(A).clip(0,1);body=np.where(A[...,None]>.004,pm/np.maximum(A,.004)[...,None],0).clip(0,255)
opaque=place(p)                       # same picture with its grey still on, for lining up

# ---- 2. line the six faces up
xs=[(3,413),(421,814),(822,1227)];ys=[(3,634),(643,1274)]
cells=[F[a:b,c:d] for a,b in ys for c,d in xs]
g=lambda i:cv2.GaussianBlur(cv2.cvtColor(np.clip(i,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY),(0,0),1.2)
keep=np.zeros((H0,W0),np.uint8);keep[20:470,175:605]=255;keep[160:385,262:510]=0
def line_up(c,to,start=None):
    best=None
    for dx in((0,) if start is not None else(-14,-7,0,7,14)):
        m=start.copy() if start is not None else f32([[.992,0,390-.992*205+dx],[0,.992,6]])
        try:cc,m=cv2.findTransformECC(g(c),g(to),m,cv2.MOTION_AFFINE,(3,400,1e-7),keep,5)
        except cv2.error:continue
        if best is None or cc>best[0]:best=(cc,m)
    return best
warp=lambda c,m:cv2.warpAffine(c,m,(W0,H0),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(f32)
_,m0=line_up(cells[0],opaque);calm=warp(cells[0],m0)
skin=np.zeros((H0,W0),bool);skin[255:285,330:450]=True;skin&=np.abs(calm-np.median(calm[skin],0)).max(2)<14
calm+=np.median(body[skin],0)-np.median(calm[skin],0)
face=[calm]
for i in range(1,6):
    cc,_m=line_up(cells[i],opaque);cc,m=line_up(cells[i],calm,_m);o=warp(cells[i],m);o+=np.median(calm[skin],0)-np.median(o[skin],0);face.append(o);print('face',i,round(cc,4))
# the sheet's lines are a touch heavier than the shrunk portrait's, so her calm face comes from the sheet too
inner=np.zeros((H0,W0),np.uint8);cv2.ellipse(inner,(383,262),(104,116),0,0,360,255,-1)
inner=cv2.GaussianBlur(inner.astype(f32)/255,(0,0),5)[...,None]
body=body*(1-inner)+calm*inner

# ---- 3. evening light, as Li Ming has: warm from the lamp on her left as you see her, cool towards the window
yy,xx=np.mgrid[:H0,:W0].astype(f32);t=np.clip((xx-150)/460,0,1);t=t*t*(3-2*t)
warm,cool=f32([.66,.80,.97]),f32([.80,.735,.72])   # BGR
tint=warm*(1-t[...,None])+cool*t[...,None]
tint=tint*(1-.20*np.clip((yy-420)/420,0,1))[...,None]
solid=np.where((yy>640)&(xx>140)&(xx<650),1,A).astype(f32) # the gaps beside her arms get no glow
def rim(dx,dy,s):
    q=cv2.warpAffine(solid,f32([[1,0,dx],[0,1,dy]]),(W0,H0));return cv2.GaussianBlur(np.clip(solid-q,0,1),(0,0),s)
R=(rim(13,7,5)*.8+rim(5,3,1.6)*.5)*np.clip(1-(xx-170)/330,0,1)
R=(R*A)[...,None]
def light(im):
    o=im*tint;lum=(im.mean(2,keepdims=True)/255)
    return (o+R*f32([40,112,205])*(.30+.75*lum)).clip(0,255)
full=np.dstack([light(body),A*255]).round().clip(0,255).astype(np.uint8)
# clean colour under fully clear pixels, so nothing pale can bleed in when the phone scales it
full[full[...,3]==0]=(20,20,24,0);cv2.imwrite(str(OUT/'dw-body.png'),full)

# ---- 4. the small pictures
base=light(body)
E=(276,150,232,122);M=(312,284,156,88)               # x, y, width, height in body.png pixels
def cut(name,i,box,limit):
    x,y,bw,bh=box;d=np.abs(cv2.GaussianBlur(face[i],(0,0),1)-cv2.GaussianBlur(calm,(0,0),1)).max(2)
    m=(d>9).astype(np.uint8);z=np.zeros_like(m)
    cv2.ellipse(z,limit[:2],limit[2:],0,0,360,1,-1)
    if i==5 and name[0]=='e':z[:]=0;z[168:262,284:502]=1;z[xx<343-(yy-168)*.93]=0            # brows drop, so leave her fringe alone
    m=cv2.morphologyEx(m*z,cv2.MORPH_OPEN,np.ones((2,2)));m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(19,19)))
    m=cv2.dilate(m,cv2.getStructuringElement(2,(9,9)))
    m[222:285,370:412]=0                                                # her nose never changes
    a=cv2.GaussianBlur(m.astype(f32),(0,0),1.8)
    b=np.zeros_like(a);b[y+3:y+bh-3,x+3:x+bw-3]=1;a=np.clip(a*1.15,0,1)*cv2.GaussianBlur(b,(0,0),1.2);a[:y+1]=0
    o=np.dstack([light(face[i]),a*255]).round().clip(0,255).astype(np.uint8)[y:y+bh,x:x+bw]
    print(name,'covers',(a[y:y+bh,x:x+bw]>.5).mean().round(2),'edge',a[y:y+bh,[x,x+bw-1]].max().round(3),a[[y,y+bh-1],x:x+bw].max().round(3));cv2.imwrite(str(OUT/f'dw-{name}.png'),o)
eyes=(391,207,106,62);mo=(396,310,58,40)   # centre and reach: stops short of the jaw and ears
cut('eyes1',1,E,eyes);cut('eyes4',4,E,eyes);cut('eyes5',5,E,eyes)
cut('mouth2',2,M,mo);cut('mouth3',3,M,mo);cut('mouth4',4,M,mo);cut('mouth5',5,M,mo)
print(json.dumps({'e':[v/2 for v in E],'m':[v/2 for v in M]}))
