"""The simpler stallholder (with her hat by day, without it at night), teahouse owner and cook: Lessons 7, 11, 8 and 9.
Makes a/st-*, sn-*, to-*, ck-* (.png). Run from anywhere: python3 faces_simple.py. Prints the numbers for `who`.
Same method as stallholder.py, with two differences: Jake's sizes are set against the finished bodies in sizing/pics/a, so those are
copied as they are and the faces are matched to them; and the small colour differences left over are smoothed away around each eye and mouth."""
import cv2,json,pathlib,shutil,numpy as np
H=pathlib.Path(__file__).resolve().parent;OUT=H.parent.parent/'a';DONE=H.parent/'sizing/pics/a';f32=np.float32;W0,H0=780,910
blur=lambda i,s:cv2.GaussianBlur(i,(0,0),s);G=lambda i,s=1.2:blur(cv2.cvtColor(np.clip(i,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY),s)
yy,xx=np.mgrid[:H0,:W0].astype(f32);ell=lambda x,y,rx,ry,n=2:(np.abs((xx-x)/rx)**n+np.abs((yy-y)/ry)**n<1).astype(f32)
k=lambda v:cv2.getStructuringElement(2,(v,v))
# gaps: where the portrait's grey shows between arm and apron, or through her hair (x0 y0 x1 y1, portrait pixels)
# at: how the portrait sits in body.png (size, right, down), measured from the finished bodies. light: what those bodies were multiplied by
# face: left out when lining up. eyes, blink, mouth: where a change is allowed (middle x y, reach x y); a blink leaves the eyebrows alone. nose: never changes
WHO={'st':dict(src='l7-stallholder-simple',at=(.6058,4.2,19.88),light=(1,1,1),gaps=[(290,1330,350,1535),(940,1330,1000,1560),(460,605,505,650)],face=(385,245,108,130),eyes=[(337,296,45,46),(434,284,46,46)],blink=[(333,312,33,28),(443,302,32,27),(344,286,14,6),(431,281,14,7)],mouth=(396,392,58,37),nose=(389,342,15,15)),
     'sn':dict(src='l11-stallholder-nohat',at=(.6058,4.2,19.88),light=None,gaps=[(290,1330,350,1535),(940,1330,1000,1560),(460,605,505,650)],face=(385,245,108,130),eyes=[(337,296,45,46),(434,284,46,46)],blink=[(333,312,33,28),(443,302,32,27),(344,286,14,6),(431,281,14,7)],mouth=(396,392,58,37),nose=(389,342,15,15)),
     'to':dict(src='l8-teahouse-owner-simple',at=(.5457,50.6,110.8),light=(.895,.970,1),face=(393,410,78,115),eyes=[(348,352,32,27),(440,347,32,27),(346,311,37,21),(437,303,38,19)],blink=[(348,352,32,27),(440,347,32,27)],mouth=(400,433,58,32),nose=(395,399,15,8),
               lens=[(348.5,351,33.5,31.5),(440,345.5,33.5,31)]),
     'ck':dict(src='l9-cook-simple',at=(.5061,63.9,121.9),light=(.909,.969,1),gaps=[(295,1372,350,1500),(925,1336,985,1500)],face=(394,395,73,115),eyes=[(344,322,48,42),(435,322,38,42)],blink=[(340,340,31,22),(436,338,29,22),(345,322,13,6),(430,321,14,6)],mouth=(391,428,56,37),nose=(391,390,14,8),line=(377,330,9,15),line5=(378,326,8,10))}
def panels(im):
    """the six faces, split on the white lines"""
    g=im.min(2);w=lambda ax,n:[i for i in range(8,n-8) if np.median(g.take(i,ax))>238];h,W=g.shape
    def spans(l,n):
        e=[0]
        for a in l:
            if a-e[-1]>60:e+=[a,a]
            else:e[-1]=a
        e.append(n);return [(a+5,b-5) for a,b in zip(e[::2],e[1::2])]
    xs,ys=spans(w(1,W),W),spans(w(0,h),h);assert len(xs)==3 and len(ys)==2,(xs,ys);return [im[c:d,a:b] for c,d in ys for a,b in xs]
def even(T,o):
    """brings o to T's colour, smoothly, going only by plain skin where the two already nearly agree"""
    d=T-o;w=cv2.erode((np.abs(blur(d,1)).max(2)<14).astype(np.uint8),k(7)).astype(f32);u=lambda i:blur(i,9)+.03*blur(i,28);return o+u(d*w[...,None])/np.maximum(u(w),1e-4)[...,None]
def onto(o,T,z,far=7):
    """how far to slide o so that what's under z (the nose, or the glasses) lands on T's"""
    A=G(T,.8).astype(f32);O=G(o,.8).astype(f32);x,y,w,h=cv2.boundingRect(z.astype(np.uint8));q=(slice(y,y+h),slice(x,x+w));zz=z[q]>0;A=A[q];O=O[y-9:y+h+9,x-9:x+w+9];inn=(slice(9,9+h),slice(9,9+w))
    def off(u,v):
        e=(cv2.warpAffine(O,f32([[1,0,u],[0,1,v]]),(w+18,h+18))[inn]-A)[zz];return float(np.abs(e-np.median(e)).sum())
    b=min((off(u,v),u,v) for u in range(-far,far+1) for v in range(-far,far+1))
    for st in(.5,.25):b=min((off(b[1]+i*st,b[2]+j*st),b[1]+i*st,b[2]+j*st) for i in(-1,0,1) for j in(-1,0,1))
    return b[1:]
def noline(i,q,at=None):
    """the cook's line between his eyebrows: covered with the skin beside it, paper grain and all"""
    x,y,rx,ry=at or q['line'];z=ell(x,y,rx,ry);d=(blur(i,4)-blur(i,.7)).sum(2)*z;m=cv2.dilate((d>9).astype(np.uint8)*z.astype(np.uint8),k(7));side=np.roll(i,(0,-13),(0,1))
    w=1-cv2.dilate(m,k(3)).astype(f32);w*=ell(x,y,rx+8,ry+8)*(np.abs(i-side).max(2)<20);f=side+blur((i-side)*w[...,None],5)/np.maximum(blur(w,5),.02)[...,None];m=blur(m.astype(f32),1)[...,None];return i*(1-m)+f*m
def matte(P,gaps,curls=0):
    """cut from her grey, as in stallholder.py, with its colour taken out of the edges"""
    h,w=P.shape[:2];p=P.astype(f32);m=np.zeros((h+2,w+2),np.uint8)
    for sx in(3,w-4):
        for sy in range(3,1200,40):
            if m[sy+1,sx+1]==0:cv2.floodFill(P.copy(),m,(sx,sy),0,(5,)*3,(5,)*3,4|(255<<8)|cv2.FLOODFILL_MASK_ONLY)
    bg=cv2.morphologyEx((m[1:-1,1:-1]>0).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3)))>0
    grey=np.median(p[:60],(0,1));q=blur(p,.7);near=((np.abs(q-grey).max(2)<16)&(q.max(2)-q.min(2)<10)&~bg).astype(np.uint8);z=np.zeros((h,w),np.uint8);z[300:570,330:400]=z[300:570,840:910]=curls   # where the grey shows through: her curls, and the boxes named in `gaps`
    for u0,v0,u1,v1 in gaps:z[v0:v1,u0:u1]=1
    near*=z
    n,lab,st,_=cv2.connectedComponentsWithStats(near)
    bg|=np.isin(lab,[i for i in range(1,n) if st[i][4]>12])
    sure=cv2.erode((~bg).astype(np.uint8),np.ones((3,3)),iterations=3)>0;out=cv2.erode(bg.astype(np.uint8),np.ones((3,3)),iterations=2)>0
    local=blur(p*out[...,None],14)/np.maximum(blur(out.astype(f32),14),1e-3)[...,None];dark=np.minimum(cv2.erode(P,np.ones((7,7))).astype(f32),60)
    al=((local-p).sum(2)/np.maximum((local-dark).sum(2),30)).clip(0,1);A=np.where(sure,1,np.where(out,0,al)).astype(f32);A[A<.06]=0
    return A,np.where((~sure&(A>.02))[...,None],np.minimum((p-(1-A[...,None])*local)/np.maximum(A[...,None],.05),p),p).clip(0,255)
def night(a):
    """stallholder.py's night light without the bright rim on her hat: the bulb hangs above and in front of her"""
    t=np.clip((np.sqrt(((xx-390)/330)**2+((yy-190)/430)**2)-.25)/1.15,0,1);t=(t*t*(3-2*t))[...,None];tint=f32([.60,.79,.95])*(1-t)+f32([.50,.42,.40])*t
    rim=lambda dx,dy,s:blur(np.clip(a-cv2.warpAffine(a,f32([[1,0,dx],[0,1,dy]]),(W0,H0),borderMode=cv2.BORDER_REPLICATE),0,1),s)
    side=(rim(6,1,3)+rim(-6,1,3))*.5*np.clip((yy-330)/200,0,1)**2*(3-2*np.clip((yy-330)/200,0,1))*a;return lambda i:(i*tint+side[...,None]*f32([120,70,40])*.45).clip(0,255)
def person(n,q):
    print(n);P=cv2.imread(str(H/f"{q['src']}.webp"));S,x0,y0=q['at'];M=f32([[S,0,x0],[0,S,y0]]);sm=lambda i:cv2.warpAffine(blur(i,.6),M,(W0,H0),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    A,C=matte(P,q.get('gaps',()),n=='sn');an=sm(A).clip(0,1);an[an<.01]=0;cut=np.where(an[...,None]>.004,sm(C*A[...,None])/np.maximum(an,.004)[...,None],0).clip(0,255)
    if q['light']:                                             # the body is finished: only its light has to be taken off, to compare with the faces
        B=cv2.imread(str(DONE/f'{n}-body.png'),-1);a=B[...,3].astype(f32)/255;tint=f32(q['light']);light=lambda i:(i*tint).clip(0,255);T=B[...,:3].astype(f32)/tint
        # a thin line of the portrait's grey was left round the edge and in the gaps by the arms: only that is changed, so the size and place stay the same
        rim=cv2.dilate((an<.995).astype(np.uint8),k(3))>0;o=B.copy();o[...,:3][rim]=light(cut)[rim].round();a=np.where(rim,np.minimum(a,an),a);o[...,3]=(a*255).round();o[o[...,3]==0]=(20,20,24,0)
        if 'line' in q:T2=noline(T,q);o[...,:3]=np.where((np.abs(T2-T).max(2)>.3)[...,None],light(T2).round(),o[...,:3]).astype(np.uint8);T=T2
        cv2.imwrite(str(OUT/f'{n}-body.png'),o);e=(o[...,3]>127),(B[...,3]>127);print('  edge: solid pixels lost',int((e[1]&~e[0]).sum()),'gained',int((e[0]&~e[1]).sum()))
        flat=np.where((a>.99)[...,None],T,sm(P.astype(f32)))
    else:
        a=an;T=cut;light=night(a)
        o=np.dstack([light(T),a*255]).round().clip(0,255).astype(np.uint8);o[o[...,3]==0]=(20,20,24,0);cv2.imwrite(str(OUT/f'{n}-body.png'),o);flat=np.where((a>.99)[...,None],T,sm(P.astype(f32)))
    # ---- each face laid over the body: lined up on hat, hair and clothes, never on the face itself
    keep=np.zeros((H0,W0),np.uint8);keep[60:570,90:690]=255;keep[ell(*q['face'])>0]=0;sift=cv2.SIFT_create(5000);kp,de=sift.detectAndCompute(G(flat,.8),keep);face=[]
    for i,c in enumerate(panels(cv2.imread(str(H/f"{q['src']}-faces.webp")))):
        kc,dc=sift.detectAndCompute(G(c,.8),None);mt=[u for u,v in cv2.BFMatcher().knnMatch(de,dc,k=2) if u.distance<.75*v.distance]
        N,_=cv2.estimateAffinePartial2D(f32([kp[u.queryIdx].pt for u in mt]),f32([kc[u.trainIdx].pt for u in mt]),ransacReprojThreshold=3);N=N.astype(f32);on=lambda z:cv2.warpAffine(z,N,c.shape[1::-1])
        cc,N=cv2.findTransformECC(G(flat),G(c),N,cv2.MOTION_AFFINE,(3,400,1e-7),on(keep),5);lay=lambda N:cv2.warpAffine(c,N,(W0,H0),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE).astype(f32);o=lay(N);e=o
        print('  face',i,'fit',round(cc,4),'size',round(1/float(np.sqrt(np.linalg.det(N[:,:2])))/S,3))
        nz=ell(*q['nose']);sl=lambda N,uv:N@np.vstack([f32([[1,0,-uv[0]],[0,1,-uv[1]]]),[0,0,1]]).astype(f32);uv=onto(o,flat,nz);print('    nose moved by',uv);N1=sl(N,uv);o=e=lay(N1)       # her head sits a pixel or two differently in each drawing: the nose brings it back
        if 'lens' in q:                                        # his eyes are lined up on his glasses, so the glasses never move
            z=((sum(ell(x,y,rx+7,ry+7)-ell(x,y,rx-5,ry-5) for x,y,rx,ry in q['lens'])>0)&(yy>333)).astype(np.uint8)*255;N=sl(N,onto(lay(N),flat,z))
            for s in(2,.8):cg,N=cv2.findTransformECC(G(flat,s),G(c,s),N,cv2.MOTION_AFFINE,(3,400,1e-6),on(z),3)
            e=lay(N);print('    glasses',round(cg,4))
        sk=ell(q['nose'][0],q['nose'][1]-4,45,14)>0;face.append([v+np.median(T[sk],0)-np.median(v[sk],0) for v in(e,o)])
    # ---- eyes and mouths: only what differs from the body, with soft edges
    ez=np.max([ell(*v,4) for v in q['eyes']],0);mz=ell(*q['mouth'],3);box={}
    bz=np.max([ell(*v,2.6) for v in q['blink']],0);nose=ell(*q['nose']);ez*=1-nose;mz*=1-nose;bz*=1-nose
    fr=np.zeros((H0,W0),f32)
    if 'lens' in q:
        fr=np.clip(sum(ell(x,y,rx+2,ry+2)-ell(x,y,rx-4.5,ry-5.5) for x,y,rx,ry in q['lens']),0,1);fr=np.maximum(fr,((xx>381)&(xx<408)&(yy>330)))
    for part,z,todo in(('eyes',ez,(1,4,5)),('mouth',mz,(2,3,4,5))):
        cut=[]
        for i in todo:
            f=face[i][part=='mouth'];f=noline(f,q,q['line5'] if i==5 else None) if 'line' in q else f;f=even(T,f);d=np.abs(blur(f,1)-blur(T,1)).max(2)
            u=bz if (part,i)==('eyes',1) else z;v=((d>9)*u).astype(np.uint8);v=cv2.dilate(cv2.morphologyEx(cv2.morphologyEx(v,cv2.MORPH_OPEN,np.ones((2,2))),cv2.MORPH_CLOSE,k(17)),k(7)).astype(f32)*cv2.erode(u,k(3))
            if part=='eyes':v*=1-fr
            cut.append((i,f,np.clip(blur(v,1.3)*1.1,0,1)*(a>.99)))
        on=np.max([v for _,_,v in cut],0)>.004;ys,xs=np.where(on.any(1))[0],np.where(on.any(0))[0];x,y=[int(v[0])//2*2-4 for v in(xs,ys)];w,h=[(int(v[-1])-u)//2*2+6 for v,u in((xs,x),(ys,y))];box[part]=[v/2 for v in(x,y,w,h)]
        for i,f,v in cut:cv2.imwrite(str(OUT/f'{n}-{part}{i}.png'),np.dstack([light(f),v*255]).round().clip(0,255).astype(np.uint8)[y:y+h,x:x+w])
    print('  who:',json.dumps(dict(head=round((a.max(1)>.5).argmax()/2),e=box['eyes'],m=box['mouth'])));return a
if __name__=='__main__':
    for n,q in WHO.items():person(n,q)
