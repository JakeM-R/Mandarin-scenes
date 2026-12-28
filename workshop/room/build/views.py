"""python3 views.py: paints the four views and four skies outside the window, in the sample's style"""
import views_lib as L,cairocffi as C,cv2,numpy as np,os
OUT=os.path.abspath('../../../room');L.W,L.H=1024,930;BOX=((0,0),(1024,930));real=L.V.sky
L.V.sky=lambda s,h:None
for n,f in L.VIEWS.items():
    v=L.V(BOX);f(v);a=np.frombuffer(v.S.get_data(),np.uint8).reshape(930,1024,4).copy();al=a[...,3:].astype(float)/255;a[...,:3]=np.clip(a[...,:3]/np.maximum(al,1e-3),0,255)
    from PIL import Image
    Image.fromarray(a[...,[2,1,0,3]]).quantize(96,method=2,dither=0).save(f'{OUT}/v-{n}.png')
T=dict(dusk=(['36406a','72709a','c98f98','f0ac86','f6c897'],'56597f','8b7391','e9a18d'),night=(['0f1730','1a2547','2b3862','44507c','626a94'],'1d2747','2c3860','4a5684'),rain=(['4a5568','5f6b7d','768292','8d98a4','a0a9b1'],'505b6d','667282','8d98a4'),dawn=(['86a4cc','b2c2da','ded0d6','f6d5c3','fde8cb'],'b9bfd6','d8c6d2','fde3cf'))
hx=L.hx
for n,(g_,a,b,l) in T.items():
    v=L.V(BOX);g=C.LinearGradient(0,0,0,.72*930)
    for o,f in zip((0,.4,.7,.9,1),g_):g.add_color_stop_rgb(o,*hx(f))
    v.c.set_source(g);v.c.paint()
    if n=='night':
        r=np.random.default_rng(3)
        for _ in range(90):x,y,k=r.random()*1024,r.random()**1.5*520,r.random();v.c.arc(x,y,.7+k*1.1,0,7);v.c.set_source_rgba(.94,.93,1,.35+.6*k);v.c.fill()
    for q in((.2,.16,.62,.075,1),(.86,.24,.5,.06,2),(.5,.33,.5,.04,3),(.1,.42,.42,.035,4),(.84,.46,.4,.03,5)):v.cloud(*q[:4],a if q[1]<.3 else b,l,q[4])
    im=cv2.GaussianBlur(v.arr(),(0,0),1.1);cv2.imwrite(f'{OUT}/s-{n}.jpg',(im*255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,88])
