import cv2,numpy as np
im=cv2.imread('wayout-bg.png');H,W=im.shape[:2]
# more ceiling above, so the horizon sits at his eye level; more floor below
UP=288;DN=77
top=im[:26].astype(np.float32).mean(0);top=cv2.GaussianBlur(top[None],(0,0),60)[0]
ext=np.zeros((UP,W,3),np.float32)
for y in range(UP):ext[y]=top*(.90+.10*y/UP)
rng=np.random.default_rng(1);ext+=rng.normal(0,.7,ext.shape)
ext=np.clip(ext,0,255).astype(np.uint8)
ln=np.array(top.mean(0)*.62)
full=np.vstack([ext,im]);S=8
def seg(a,b,c=ln,t=1):
    o=full.copy();cv2.line(o,(int(a[0]*S),int(a[1]*S)),(int(b[0]*S),int(b[1]*S)),tuple(map(float,c)),t,cv2.LINE_AA,3);full[:UP]=o[:UP]
seg((238,UP),(238-UP*369/528,0));seg((937,UP),(937+UP*145/528,0))
for y in(UP-50,UP-185):seg((0,y),(W,y))
# soften the join
b=cv2.GaussianBlur(full,(0,0),5);w=np.exp(-((np.arange(full.shape[0])-UP)/7.)**2)[:,None,None]
full=(full*(1-w)+b*w).astype(np.uint8)
bot=np.repeat(cv2.GaussianBlur(full[-12:].mean(0)[None].astype(np.float32),(0,0),40),DN,0);bot+=rng.normal(0,.7,bot.shape)
full=np.vstack([full,np.clip(bot,0,255).astype(np.uint8)])
# glass: grow from a point inside each pane until the dark outline
m=np.zeros((H+2,W+2),np.uint8);g=cv2.bilateralFilter(im,7,14,5)
seeds=[(12,150),(12,300),(12,520),(12,700),(150,230),(150,400),(150,600),(150,720),(240,270),(240,420),(240,620),(240,720),(325,380),(325,480),(325,650),(325,740),(422,480),(422,560),(422,680),(462,500),(462,580),(462,690),(484,530),(484,610),(484,700)]
for s in seeds:cv2.floodFill(g.copy(),m,s,0,(3,)*3,(3,)*3,4|cv2.FLOODFILL_MASK_ONLY|(255<<8))
gl=m[1:-1,1:-1];gl[:,520:]=0;gl=cv2.morphologyEx(gl,cv2.MORPH_CLOSE,np.ones((9,9)));gl=cv2.dilate(gl,np.ones((3,3)))
print('glass %.3f'%(gl>0).mean())
gl=np.vstack([np.zeros((UP,W),np.uint8),gl,np.zeros((DN,W),np.uint8)])
h=round(full.shape[0]*780/W);print(full.shape,h)
o=cv2.resize(full,(780,1688),interpolation=cv2.INTER_AREA);A=255-cv2.resize(gl,(780,1688),interpolation=cv2.INTER_AREA)
D='/home/claude/mandarin-scenes/a/'
cv2.imwrite(D+'bg2.jpg',o,[1,88])
# only the window wall needs to sit in front of a plane
fr=np.dstack([o,A])[:960,:440];fr[:,430:,3]=fr[:,430:,3]//1
cv2.imwrite('/tmp/f2.png',fr);cv2.imwrite(D+'frames2.png',fr)
v=o.copy();v[A<128]=(0,0,255);cv2.imwrite('/tmp/bgcheck.jpg',np.hstack([o,v]))
