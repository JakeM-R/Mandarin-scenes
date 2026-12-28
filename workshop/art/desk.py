"""Makes the Lesson 3 background from desk-bg.png: a/bg3.jpg (wall and window) and a/desk3.png (desk front and plant, drawn over her)."""
import cv2,pathlib,numpy as np
H=pathlib.Path(__file__).resolve().parent;OUT=H.parent.parent/'a';f32=np.float32
im=cv2.imread(str(H/'desk-bg.png')).astype(f32);h,w=im.shape[:2];rng=np.random.default_rng(3)
K=780/w                               # everything below is in desk-bg.png pixels until the final resize
HORIZON,DESK=965/K,1180/K             # where her eye level and the desk's back edge end up (965 and 1180 of 1688)
EDGE=882                              # back edge of the desk top in desk-bg.png
# ---- the plant, cut out, and the window behind it filled in
box=(826,724,115,166)
x,y,bw,bh=box
g=im[y:y+bh,x:x+bw].astype(np.uint8)
clean=im.copy()
# rows of the window run straight across, so take each row from the clear glass on the left; posts from just above the leaves
glass=np.r_[738:777,776:737:-1]       # clear glass, there and back, stopping short of the control tower
for r in range(715,EDGE+2):clean[r,826:878]=im[r,glass[:52]]
for r in range(715,EDGE+2):
    clean[r,876:914]=im[690:712,876:914].mean(0)*(im[r,722:734].mean()/im[690:712,722:734].mean())
    clean[r,914:941]=im[r,738:765]
clean[715:EDGE+2,826:914]+=rng.normal(0,1.0,(EDGE+2-715,88,1))
gg=im[y:y+bh,x:x+bw].copy()
# leaves traced by hand: the window post behind them is too close in colour to pick apart automatically
LEAVES=[
 [20.8,17.2,25,13,30,10,38,9,45,10,51,14,56,18,59.5,23,60,34,60,48,57,44,53,36,52.5,30,48,29,43,23,37,17.5,31,15.7,25,16.6],
 [81,7.7,74,9.5,68,13,64,18,62.5,26,62,40,66,40,66.5,29,69,26,73,19,79,12,82,9],
 [8.5,39.5,14,34,20,31,29,29.4,38,30,45,32.5,52,37,53,45,46,43,38,39.5,33,38.5,24,38,14,39.2],
 [8.8,71.5,10,64,13,57,18,51,25,46,30,41,34,38.5,40,39.5,48,42.5,54,46,54,49,47,48.7,41,53,33,56,25,61,16,66,11,71],
 [17.8,98,19,90,23,81,29,73,35,69,40,66.5,42,65,45,67.5,50,68.5,56,68,57,76,52,76,50.5,80,46,84.7,41,90,36.5,93.3,34.5,91.5,36,87,37,84.5,32,85.7,25,92,20,97.5],
 [73.5,34,76.5,30.5,81,27,88,25,94,22.7,100,24.5,105,29,108,35,109.8,39.5,103,37.5,96,35.4,90,34.2,86,35,84,38.2,79,38.5,75,36],
 [65,44,74,35.5,77,38.3,67,46],
 [65.5,44,70,42.5,80,41,85,45,91,45,97,48,103,53.5,107,60,109.8,69.3,105,66.7,99,63.7,95,62.7,88,59.2,82,55.7,77,52.7,74,53.5,67,48],
 [70,66,77,66.8,84,66.4,91,67.5,96,71.5,100,79,103,88,104.2,98,102,95.7,95,89.7,88,85.2,84,83.2,79.5,81.6,75,75.7],
 [53,34,66,34,67,50,52,50],
 [53,50,60,48,66,45,74,53,76,54,72,60,70.5,68,75,76,71,86,68,100,67.5,110,59.5,110,58.5,102,55,92,51.5,80,52,75,56,70,54,62,52.5,56]]
pm=np.zeros((bh*8,bw*8),np.uint8)
for q in LEAVES:cv2.fillPoly(pm,[np.round((f32(q).reshape(-1,2))*8).astype(np.int32)],1)
pm=cv2.resize(pm.astype(f32),(bw,bh),interpolation=cv2.INTER_AREA)
# one leaf was painted with sky showing through it
fold=np.zeros((bh,bw),np.uint8);cv2.fillPoly(fold,[np.int32([[93,32],[101,30],[106,35],[99,34]])],1);k=cv2.GaussianBlur(fold.astype(f32),(0,0),.6)[...,None];gg=gg*(1-k)+f32([42,52,48])*k
pot=np.zeros((bh*4,bw*4),np.uint8);cv2.rectangle(pot,(134,431),(367,620),1,-1);cv2.rectangle(pot,(156,600),(345,647),1,-1)
for cx in(156,345):cv2.circle(pot,(cx,625),22,1,-1)
PA=np.maximum(pm,cv2.resize(pot.astype(f32),(bw,bh),interpolation=cv2.INTER_AREA))
cv2.imwrite('/tmp/plant-check.png',cv2.resize(np.hstack([g,(gg*PA[...,None]+f32([180,60,180])*(1-PA[...,None])),clean[y:y+bh,x:x+bw]]).astype(np.uint8),None,fx=4,fy=4))
# ---- wall and window: taller, so her eye level is about halfway down and the desk is at her waist
def stretch(a,y0,y1,add):             # wood grain, posts and dusk sky all run upright here, so making them longer doesn't show
    mid=cv2.resize(a[y0:y1],(a.shape[1],y1-y0+add),interpolation=cv2.INTER_CUBIC);return np.vstack([a[:y0],mid,a[y1:]])
low=round(DESK-HORIZON)-(EDGE-775)    # extra wall below the horizon
L,Rr=clean[:EDGE,:583],clean[:EDGE,583:]
L=stretch(L,570,EDGE-14,low);Rr=stretch(Rr,846,EDGE-3,low)
wall=np.hstack([L,Rr])
UPW=150;wall=np.hstack([stretch(wall[:,:583],140,215,UPW),stretch(wall[:,583:],160,258,UPW)])
UP=round(HORIZON)-775-UPW             # the rest is ceiling
top=cv2.GaussianBlur(wall[:26].mean(0)[None],(0,0),60)[0]
yy=np.arange(UP)[:,None,None]/UP;ext=top[None]*(.86+.14*yy)
full=np.vstack([ext,wall]);ln=top.mean(0)*.60;o=full.astype(np.uint8).copy()
def seg(a,b):cv2.line(o,(round(a[0]*8),round(a[1]*8)),(round(b[0]*8),round(b[1]*8)),tuple(map(float,ln)),1,cv2.LINE_AA,3)
for (xa,ya),(xb,yb) in(((104,130),(42,0)),((350,130),(337,0)),((568,130),(604,0)),((715,130),(777,0)),((873,130),(951,0))):
    k=(xb-xa)/(yb-ya);seg((xb,UP),(xb-k*UP,0))
for yl in(UP-68,UP-205):seg((0,yl),(w,yl))
full[:UP]=o[:UP]+rng.normal(0,.7,(UP,w,1))
b=cv2.GaussianBlur(full,(0,0),5);k=np.exp(-((np.arange(len(full))-UP)/6.)**2)[:,None,None];full=full*(1-k)+b*k
top_y=len(full);print('desk edge',top_y,round(DESK))
# ---- the desk, as its own layer
rows=round(1688/K)-top_y+4;front=im[EDGE-2:EDGE-2+rows].copy()
# take the plant's pot off the desk top, then put the plant where a phone can see it
front[:14,850:926]=front[:14,770:846];SX=-148
A=np.ones(front.shape[:2],f32);A[0]=.15;A[1]=.7
H1=len(full)+rows-2;canv=np.zeros((H1,w,3),f32);al=np.zeros((H1,w),f32)
canv[top_y-2:top_y-2+rows]=front;al[top_y-2:top_y-2+rows]=A
py=top_y-EDGE+y;px=x+SX;sh=np.zeros((H1,w),f32)
cv2.ellipse(sh,(px+72,top_y+5),(44,4),0,0,360,1,-1);sh=cv2.GaussianBlur(sh,(0,0),3);sh[:top_y]=0;canv*=(1-.55*sh)[...,None]
R=slice(py,py+bh),slice(px,px+bw);a0=al[R];a1=PA+a0*(1-PA)
canv[R]=(gg*PA[...,None]+canv[R]*(a0*(1-PA))[...,None])/np.maximum(a1,1e-3)[...,None];al[R]=a1
base=np.vstack([full,np.repeat(front[-1:],H1-top_y,0)]);base[top_y-2:top_y-2+rows]=front   # the desk is in the background too, so nothing shows if a layer is late
sz=(780,1688);z=lambda a:cv2.resize(a,sz,interpolation=cv2.INTER_AREA)
B=z(base);cv2.imwrite(str(OUT/'bg3.jpg'),B.clip(0,255).astype(np.uint8),[1,88])
P=z(canv*al[...,None]);A=z(al);D=np.dstack([P/np.maximum(A,.004)[...,None],A*255]).clip(0,255).round().astype(np.uint8);D[D[...,3]==0]=0
cv2.imwrite(str(OUT/'desk3.png'),D)
q=B*(1-A[...,None])+P;cv2.imwrite('/tmp/desk-check.png',np.hstack([B,q]).clip(0,255).astype(np.uint8));print(H1*K)
