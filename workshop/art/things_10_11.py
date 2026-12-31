"""Things on the table. Lesson 10: a/i10-*.png. Lesson 11: a/i11-*.png. Run from anywhere.
Every picture in a set has the same height, with the thing standing at the bottom, because the player gives them all one height. So their sizes against each other are set here."""
import cv2,pathlib,numpy as np
H=pathlib.Path(__file__).resolve().parent;OUT=H.parent.parent/'a';f32=np.float32
def mask(im,tol):      # what's left once the grey around it has been poured away, with soft edges
    h,w=im.shape[:2];m=np.zeros((h+2,w+2),np.uint8)
    for x,y in [(x,y) for x in range(2,w,60) for y in(2,h-3)]+[(x,y) for y in range(2,h,60) for x in(2,w-3)]:
        if m[y+1,x+1]==0:cv2.floodFill(im.copy(),m,(x,y),0,(tol,)*3,(tol,)*3,4|(255<<8)|cv2.FLOODFILL_MASK_ONLY)
    bg=(m[1:-1,1:-1]>0).astype(np.uint8);n,l,s,_=cv2.connectedComponentsWithStats(1-bg);fg=np.zeros((h,w),np.uint8)
    for i in range(1,n):
        if s[i][4]>4000:fg[l==i]=1
    fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(5,5)));return fg
def cut(im,fg,line):   # the outline is dark, so along the edge what's left of the grey says how see-through it is
    p=im.astype(f32);sure=cv2.erode(fg,np.ones((3,3)),iterations=2)>0;out=cv2.dilate(fg,np.ones((3,3)),iterations=1)==0
    local=cv2.GaussianBlur(p*out[...,None],(0,0),12)/np.maximum(cv2.GaussianBlur(out.astype(f32),(0,0),12),1e-3)[...,None]
    a=((local-p).sum(2)/np.maximum((local-f32(line)).sum(2),30)).clip(0,1);a=np.where(sure,1,np.where(out,0,np.maximum(a,cv2.erode(fg,np.ones((3,3))))));c=np.where((~sure&(a>.02))[...,None],(p-(1-a[...,None])*local)/np.maximum(a[...,None],.08),p).clip(0,255);return c,a.astype(f32)
def stand(name,c,a,k,ht,light,shadow,steam=None,foot=9,wide=.96):
    ys,xs=np.where(a>.4);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;pad=14;w=round((x1-x0)*k)+2*pad;M=f32([[k,0,pad-x0*k],[0,k,ht-foot-y1*k]])
    s=max(.01,(1/k-1)*.42);sm=lambda i:cv2.warpAffine(cv2.GaussianBlur(i,(0,0),s),M,(w,ht),flags=cv2.INTER_CUBIC);A=sm(a).clip(0,1);A[A<.012]=0;C=sm(c*a[...,None])/np.maximum(A,.004)[...,None];C=light(C.clip(0,255),*np.mgrid[:ht,:w].astype(f32))
    z=np.zeros((ht,w),f32);cv2.ellipse(z,(w//2+4,ht-foot-3),(round((x1-x0)*k*.5*wide),6),0,0,360,1,-1);z=cv2.GaussianBlur(z,(0,0),3)*shadow
    if steam is not None:v=cv2.warpAffine(steam,f32([[k,0,pad-x0*k],[0,k*.62,ht-foot-(y1-y0)*k+5-y0*k*.62]]),(w,ht)).clip(0,1);C=np.where((A>.5)[...,None],C,255*np.ones_like(C)*f32([.99,1,1]));A=np.maximum(A,v)
    T=A+z*(1-A);O=np.where(T[...,None]>0,(C*A[...,None]+f32([22,26,44])*(z*(1-A))[...,None])/np.maximum(T,1e-3)[...,None],0);cv2.imwrite(str(OUT/f'{name}.png'),np.dstack([O,T*255]).round().clip(0,255).astype(np.uint8));print(name,(w,ht),'top of it',round((A>.3).any(1).argmax()))
if __name__=='__main__':
    # ---- 10: breakfast. 222 px is 74 on the phone
    F=cv2.imread(str(H/'l10-breakfast.webp'));st=F[600:800,800:1010].astype(f32);g=np.median(st[:20],(0,1));v=np.abs(st-g).max(2);v=np.clip((cv2.GaussianBlur(v,(0,0),1.6)-2.2)/9,0,1)*.9;v*=np.clip((200-np.arange(200))/30,0,1)[:,None]
    F2=F.copy();F2[600:794,800:1010]=np.median(F[600:620,800:1010],(0,1)).astype(np.uint8);steam=np.zeros(F.shape[:2],f32);steam[600:800,800:1010]=v
    sun=lambda c,y,x:(c*(f32([.88,.95,1.0])*(1-(x/x.max())[...,None])+f32([.88,.89,.90])*(x/x.max())[...,None]))
    fg=mask(F2,3)
    for n,(x0,y0,x1,y1),k in(('bigbun',(90,180,620,620),.441),('bun',(700,300,1090,610),.324),('eggs',(1180,230,1710,620),.465),('fruit',(80,790,620,1150),.465),('steamer',(660,610,1140,1180),.475),('plate',(1170,830,1720,1150),.465)):
        m=np.zeros_like(fg);m[y0:y1,x0:x1]=fg[y0:y1,x0:x1];c,a=cut(F2,m,(90,40,30) if n!='steamer' else (50,60,80));a[:y0]=0;stand('i10-'+n,c,a,k,222,sun,.42,steam if n=='steamer' else None)
    # ---- 11: clothes on short stands. The crossbar and the pole above each collar go, and the pole below is shortened
    P=cv2.imread(str(H/'l11-clothes.webp'));bulb=lambda c,y,x:c*(f32([.58,.80,.97])*(1-.30*np.clip((y-120)/330,0,1))[...,None])
    for n,(x0,x1),(p0,p1),(t,neck,hem) in(('small',(225,635),(414,446),(312,378,672)),('big',(690,1230),(945,976),(306,388,795)),('jumper',(1290,1700),(1477,1509),(326,366,746))):
        q=P[:,x0:x1].astype(f32);u,v_=p0-x0,p1-x0;gr=np.median(q[180:230],(0,1));q[:t]=gr;l=q[t:neck,u-6:u-1].mean(1);r=q[t:neck,v_+1:v_+6].mean(1);f=np.linspace(0,1,v_-u)[None,:,None];q[t:neck,u:v_]=l[:,None]*(1-f)+r[:,None]*f+np.random.default_rng(1).normal(0,1.5,(neck-t,v_-u,1))
        keep=hem+62;q=np.vstack([q[:keep],q[1006:1110]]).astype(np.uint8);fg=mask(cv2.GaussianBlur(q,(0,0),.8),4);c,a=cut(q,fg,(30,45,70));stand('i11-'+n,c,a,.738,462,bulb,.55,foot=12,wide=.42 if n=='big' else .52)
