"""python3 places_13_24.py: the places for Lessons 13 to 23 and the dishes for 19, as the app uses them. Whole pictures, made by sizing/art_13_24.py at Jake's framing; this names them and adds
the three closer views of Lesson 18 and the four dishes. Needs room_walk.py and art_13_24.py to have run. The walk to the door (23) is copied from sizing/walk."""
import cv2,pathlib,shutil,numpy as np
import settle
H=pathlib.Path(__file__).resolve().parent;OUT=H.parent.parent/'a';SRC=H.parent/'sizing/pics/a';f32=np.float32;blur=lambda i,s:cv2.GaussianBlur(i,(0,0),s)
for n in 13,14,15,16,17,18,19,22,23:
    shutil.copy(SRC/f'w{n}.jpg',OUT/f'bg{n}.jpg')
    if (SRC/f'wf{n}.webp').exists():shutil.copy(SRC/f'wf{n}.webp',OUT/f'front{n}.webp')
for f in sorted((H.parent/'sizing/walk').glob('*.webp')):shutil.copy(f,OUT/f'walk23-{f.name}')
# Lesson 18, closer. From the painting, so it's as sharp as it can be; left and top of each view, and how many times closer
I=cv2.imread(str(H/'l18-street-night.webp'));h,w=I.shape[:2]
for n,(l,t,z) in dict(super=(.46,.33,2.95),shop=(.66,.36,2.95),hosp=(.20,.27,2.9)).items():
    cw=w/z;ch=cw*2.25;x,y=min(l*w,w-cw),t*h;c=I[round(y):round(y+ch),round(x):round(x+cw)];print(n,c.shape)
    c=cv2.resize(c,(900,2025),interpolation=cv2.INTER_LANCZOS4).astype(f32);c=c+.55*(c-blur(c,2.2));cv2.imwrite(str(OUT/f'bg18-{n}.jpg'),c.clip(0,255).astype(np.uint8),[1,84])
# the dishes: white china on pale grey, so they're cut along their drawn outline. The painted steam is left behind
S=cv2.imread(str(H/'l19-sharing-dishes.webp'));u=1/.6
for n,(x0,y0,x1,y1),W in(('fish',(8,195,402,372),330),('duck',(403,185,732,376),300),('greens',(742,190,1056,376),290),('soup',(36,460,408,722),268)):
    c=S[round(y0*u):round(y1*u),round(x0*u):round(x1*u)].astype(f32);b=blur(c,.8);g=np.median(np.vstack([b[:6].reshape(-1,3),b[-6:].reshape(-1,3)]),0);near=(np.abs(b-g).max(2)<17)&(b.min(2)>170)|((np.arange(c.shape[1])[None]<95)&(b.min(2)>168))      # a pink glow on the left
    k,lab=cv2.connectedComponents(near.astype(np.uint8),connectivity=4);e=set(lab[0])|set(lab[-1])|set(lab[:,0])|set(lab[:,-1]);fg=(~(near&np.isin(lab,[i for i in e if i]))).astype(np.uint8)
    fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((7,7)));k,lab,st,_=cv2.connectedComponentsWithStats(fg);fg=(lab==1+np.argmax(st[1:,4])).astype(np.uint8);cs,_=cv2.findContours(fg,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);fg=cv2.drawContours(np.zeros_like(fg),cs,-1,1,-1);fg=cv2.erode(fg,np.ones((3,3)))
    a=blur(fg.astype(f32),.9);xs=np.where(fg.any(0))[0];ys=np.where(fg.any(1))[0];z=W/(xs.max()-xs.min());w2,h2=W+24,296;M=f32([[z,0,12-xs.min()*z],[0,z,284-ys.max()*z]]);B=cv2.warpAffine(np.dstack([c*a[...,None],a]),M,(w2,h2),flags=cv2.INTER_AREA);al=B[...,3].clip(0,1)
    cv2.imwrite(str(H/f'things/i19-{n}.png'),np.dstack([B[...,:3]/np.maximum(al,.01)[...,None],al*255]).clip(0,255).astype(np.uint8))
settle.things('i19-*')
