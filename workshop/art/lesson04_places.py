"""Makes a/bg4.jpg (taxi rank), a/bg4b.jpg (outside the hotel) and a/bg4c.jpg (outside the wrong one), 780 x 1688, from the -soft.png pictures.
In all three, the far end of the street is 610 of 1688 down, so one set of positions suits the driver in any of them."""
import cv2,pathlib,numpy as np
H=pathlib.Path(__file__).resolve().parent;OUT=H.parent.parent/'a';f32=np.float32;UP=301
load=lambda n:cv2.resize(cv2.imread(str(H/n)),(780,1387),interpolation=cv2.INTER_AREA).astype(f32)
# ---- rank: more canopy and sky. Its lines all run to one point, so the picture blown up twice about that point carries straight on
t=load('taxi-rank-soft.png');K=780/720;vx,vy=276*K,285*K;s=.5
yy,xx=np.mgrid[-UP:40,:780].astype(f32);big=cv2.imread(str(H/'taxi-rank-soft.png')).astype(f32);r=big.shape[1]/780
ext=cv2.remap(big,(vx+(xx-vx)*s)*r,(vy+(yy-vy)*s)*r,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
full=np.vstack([np.zeros((UP,780,3),f32),t]);w=np.clip((40-yy)/40,0,1)[...,None];w=w*w*(3-2*w);w[:UP]=1
full[:UP+40]=ext*w+full[:UP+40]*(1-w)
fade=np.ones((1688,1,1),f32);fade[:UP]=(.72+.28*np.arange(UP)/UP)[:,None,None];full=full*fade
cv2.imwrite(str(OUT/'bg4.jpg'),full.clip(0,255).astype(np.uint8),[1,88])
# ---- hotels: more wet ground at the bottom, which the answer panel covers anyway
for n,to in(('hotel','bg4b'),('wrong-hotel','bg4c')):
    h=load(n+'-soft.png');m=h[-UP:][::-1];d=np.linspace(1,.45,UP)[:,None,None].astype(f32);m=cv2.GaussianBlur(m,(0,0),2.5)*d+f32([30,18,14])*(1-d)
    cv2.imwrite(str(OUT/(to+'.jpg')),np.vstack([h,m]).clip(0,255).astype(np.uint8),[1,88])
