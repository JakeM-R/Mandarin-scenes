"""python3 workshop/art/lesson04_seam.py, after lesson04.py: the China Hotel's added road below y 1194 was browner than the road above it, and showed as a strip."""
import numpy as np
from PIL import Image,ImageFilter
f='a/bg4b.jpg';im=np.asarray(Image.open(f).convert('RGB')).astype(np.float32);Y=1194
up=im[Y-34:Y-6].mean(0);lo=im[Y+6:Y+34].mean(0)
k=np.ones(121)/121;sm=lambda a:np.stack([np.convolve(np.pad(a[:,c],60,'edge'),k,'valid') for c in range(3)],1)
d=sm(up)-sm(lo);h=im.shape[0]-Y;fall=np.clip(1-np.arange(h)/420,0,1)[:,None,None]**1.2
im[Y:]+=d[None]*fall
for y in range(Y-7,Y+8):w=(y-(Y-8))/16;im[y]=im[Y-8]*(1-w)+im[Y+8]*w
Image.fromarray(im.clip(0,255).astype(np.uint8)).save(f,quality=88,subsampling=0)
