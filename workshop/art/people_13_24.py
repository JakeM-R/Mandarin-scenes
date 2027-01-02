"""Everyone new in Lessons 13 to 24, cut out with moving faces: python3 people_13_24.py [names]. Prints the numbers for `who`, and saves them in people_13_24.json.
wd- waitress on her day off (13) · tc- teahouse owner outdoors (14), with tc-point · tk- ticket clerk (15) · ct- cook, travelling (16) · sa-, sb- strangers, no faces (18) · ln- Li Ming indoors (17, 19 to 21, 23) · nc- newcomer (24)
The size and place of each body are the ones on the sizing page (sizing/art_13_24.py), so Jake's sizes hold. Faces: the method of faces_simple.py."""
import cv2,json,sys,pathlib,numpy as np
import faces_simple as F
from faces_simple import blur,G,ell,k,panels,even,onto,OUT,H,f32,W0,H0,yy,xx
S_=H.parent/'sizing/art_13_24.py';ns={};exec(S_.read_text().split('\nfor n,q in P.items')[0].replace('__file__','"%s"'%S_),ns);P=ns['P']      # who is where: src, s, eye, ex, ey, holes
def cutout(q):
    """cut from the grey, as on the sizing page: alpha, and the colour with the grey taken out of the edges"""
    I=cv2.imread(str(H/f"{q['src']}.webp"));h,w=I.shape[:2];p=I.astype(f32);S=blur(p,.8);g=np.median(S[:40].reshape(-1,3),0)
    near=np.abs(S-g).max(2)<15
    if q.get('glow'):near|=(S.min(2)>150)&(np.arange(w)[None]<260)&(S.max(2)-S.min(2)<75)
    n,lab=cv2.connectedComponents(near.astype(np.uint8),connectivity=4);edge=set(lab[:3].ravel())|set(lab[:h-20,:3].ravel())|set(lab[:h-20,-3:].ravel())
    bg=near&np.isin(lab,[i for i in edge if i]);hole=np.zeros((h,w),bool)
    for a,b,c,d in q['holes']:hole[b:d,a:c]=1
    bg|=hole&(S.min(2)>150)&(S.max(2)-S.min(2)<16);bg=cv2.morphologyEx(bg.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3)))>0
    sure=cv2.erode((~bg).astype(np.uint8),np.ones((3,3)),iterations=3)>0;out=cv2.erode(bg.astype(np.uint8),np.ones((3,3)))>0
    local=blur(p*out[...,None],14)/np.maximum(blur(out.astype(f32),14),1e-3)[...,None];dark=np.minimum(cv2.erode(I,np.ones((7,7))).astype(f32),60)
    al=((local-p).sum(2)/np.maximum((local-dark).sum(2),30)).clip(0,1);a=np.where(sure,1,np.where(out|bg&(al<.12),0,al)).astype(f32);a[a<.07]=0
    for x0,y0,x1,y1 in q.get('wisps',()):                     # loose strands of hair by her ears and neck: anything thinner than a few pixels goes
        z=(slice(y0,y1),slice(x0,x1));o=cv2.morphologyEx((a>.35).astype(np.uint8),cv2.MORPH_OPEN,k(13))[z];a[z]*=np.clip(blur(cv2.dilate(o,k(3)).astype(f32),.8)*1.3,0,1)
    return I,a,np.where((~sure&(a>.02))[...,None],np.minimum((p-(1-a[...,None])*local)/np.maximum(a[...,None],.05),p),p).clip(0,255)
def body(q,wide=0):
    """the body at its size on the sizing page. wide: extra on each side of the usual 780, for a cage and a pointing hand"""
    I,A,C=cutout(q);S=2*q['s'];M=f32([[S,0,390-S*q['ex']+wide],[0,S,2*q['eye']-S*q['ey']]]);z=(W0+2*wide,H0);sm=lambda i:cv2.warpAffine(blur(i,.45/S*.5),M,z,flags=cv2.INTER_AREA if S<.5 else cv2.INTER_CUBIC)
    a=sm(A).clip(0,1);a[a<.01]=0;T=np.where(a[...,None]>.004,sm(C*A[...,None])/np.maximum(a,.004)[...,None],0).clip(0,255)
    flat=np.where((a>.99)[...,None],T,cv2.warpAffine(blur(I.astype(f32),.45/S*.5),M,z,flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE));return a,T,flat,S
def save(n,T,a):o=np.dstack([T,a*255]).round().clip(0,255).astype(np.uint8);o[o[...,3]==0]=(20,20,24,0);cv2.imwrite(str(OUT/n),o,[cv2.IMWRITE_PNG_COMPRESSION,9])
# in body pixels. eyes: both, middle of the pupils. z: how big the face is beside the others. nose: never changes. lens: his glasses, which always come from the body
WHO={'wd':dict(p='p13',eyes=[(340,326),(434,326)],nose=(389,374,20,13),mouth=(390,410),z=1,brow=284),
     'tc':dict(p='p14',eyes=[(348,346),(431,342)],nose=(392,393,14,9),mouth=(393,427),z=.97,lens=[(346,350,33,31),(432.5,344.5,32,30.5)],wide=130,point='p14p',faces='l8-teahouse-owner-simple'),
     'tk':dict(p='p15',eyes=[(343,249),(440,248)],nose=(390,299,13,9),mouth=(390,338),z=1),
     'ct':dict(p='p16',eyes=[(347,332),(437,332)],nose=(389,384,14,8),mouth=(390,420),z=1),
     'ln':dict(p='pln',eyes=[(336,251),(441,247)],nose=(388,294,12,20),mouth=(388,350),z=1.15),
     'nc':dict(p='pnc',eyes=[(345,265),(433,261)],nose=(388,308,14,15),mouth=(390,345),z=.95)}
P['p13']['wisps']=[(380,380,478,830),(806,380,920,830),(470,640,548,726),(740,640,812,726)];P['pnc']['holes']+=[(390,690,455,790),(795,690,865,790)]      # the grey between her hair and her collar
def person(n,w):
    print(n);q=P[w['p']];z=w['z'];wide=w.get('wide',0);a,T,flat,S=body(q);N2={}
    if wide:
        b=body(q,wide);save(f'{n}-body.png',b[1],b[0]);c=body(P[w['point']],wide);f=slice(200,480),slice(wide+270,wide+510);print('  pointing, face differs by',round(float(np.abs(b[1][f]-c[1][f]).mean()),2));save(f'{n}-point.png',c[1],c[0]);N2['box']=[-wide/2,0,390+wide,455]
    else:save(f'{n}-body.png',T,a)
    E,(mx,my)=w['eyes'],w['mouth'];eyes=[(x,y-17*z,47*z,46*z) for x,y in E];blink=[(x,y+2*z,36*z,27*z) for x,y in E];face=((E[0][0]+E[1][0])/2,(E[0][1]+my)/2,82*z,120*z)
    keep=np.zeros((H0,W0),np.uint8);keep[30:600,90:690]=255;keep[ell(*face)>0]=0;sift=cv2.SIFT_create(6000);kp,de=sift.detectAndCompute(G(flat,.8),keep);fc=[]
    for i,c in enumerate(panels(cv2.imread(str(H/f"{w.get('faces',q['src'])}-faces.webp")))):
        kc,dc=sift.detectAndCompute(G(c,.8),None);mt=[u for u,v in cv2.BFMatcher().knnMatch(de,dc,k=2) if u.distance<.78*v.distance]
        N,_=cv2.estimateAffinePartial2D(f32([kp[u.queryIdx].pt for u in mt]),f32([kc[u.trainIdx].pt for u in mt]),ransacReprojThreshold=3);N=N.astype(f32);on=lambda v:cv2.warpAffine(v,N,c.shape[1::-1])
        try:cc,N=cv2.findTransformECC(G(flat),G(c),N,cv2.MOTION_AFFINE,(3,400,1e-7),on(keep),5)
        except cv2.error:cc=0
        lay=lambda N:cv2.warpAffine(c,N,(W0,H0),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE).astype(f32);o=lay(N)
        nz=ell(*w['nose']);sl=lambda N,uv:N@np.vstack([f32([[1,0,-uv[0]],[0,1,-uv[1]]]),[0,0,1]]).astype(f32);uv=onto(o,flat,nz);print('  face',i,'fit',round(cc,4),'size',round(1/float(np.sqrt(np.linalg.det(N[:,:2])))/S,3),'nose moved by',uv);N1=sl(N,uv);o=e=lay(N1)
        if 'lens' in w:
            g=((sum(ell(x,y,rx+7,ry+7)-ell(x,y,rx-5,ry-5) for x,y,rx,ry in w['lens'])>0)&(yy>330)).astype(np.uint8)*255;N=sl(N,onto(lay(N),flat,g))
            for s in(2,.8):cg,N=cv2.findTransformECC(G(flat,s),G(c,s),N,cv2.MOTION_AFFINE,(3,400,1e-6),on(g),3)
            e=lay(N);print('    glasses',round(cg,4))
        sk=ell(w['nose'][0],w['nose'][1]-4,45*z,14*z)>0;fc.append([v+np.median(T[sk],0)-np.median(v[sk],0) for v in(e,o)])
    nose=ell(*w['nose']);ez,bz=[np.max([ell(*v,4) for v in L],0)*(1-nose) for L in(eyes,blink)];mz=ell(mx,my,58*z,w.get('tall',40)*z,3)*(1-nose);fr=np.zeros((H0,W0),f32);box={}
    # a mouth may not reach the line of the jaw, which sits a little differently in each drawing: inside is the skin joined to the nose, holes filled, less a margin
    lum=blur(T,.6).min(2);m=np.zeros((H0+2,W0+2),np.uint8);sk=((lum>np.median(lum[ell(w['nose'][0]-30*z,w['nose'][1]+6,8,8)>0])*.62)&(a>.9)).astype(np.uint8);cv2.floodFill(sk,m,(int(w['nose'][0]-30*z),int(w['nose'][1]+6)),2);sk=(sk==2).astype(np.uint8);cs,_=cv2.findContours(sk,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);inn=np.zeros_like(sk);cv2.drawContours(inn,cs,-1,1,-1);inn=cv2.erode(inn,k(13)).astype(f32);print('  inside the jaw',int((mz*inn).sum()),'of',int(mz.sum()));mz*=inn
    if 'brow' in w:ez*=(yy>w['brow'])&~((xx<328)&(yy<294))      # her fringe and clip stay still
    if 'lens' in w:fr=np.clip(sum(ell(x,y,rx+2,ry+2)-ell(x,y,rx-4.5,ry-5.5) for x,y,rx,ry in w['lens']),0,1);fr=np.maximum(fr,((xx>379)&(xx<402)&(yy>330)))
    for part,u0,todo in(('eyes',ez,(1,4,5)),('mouth',mz,(2,3,4,5))):
        cut=[]
        for i in todo:
            f=even(T,fc[i][part=='mouth']);d=np.abs(blur(f,1)-blur(T,1)).max(2);u=bz if (part,i)==('eyes',1) else u0;v=((d>9)*u).astype(np.uint8)
            v=cv2.dilate(cv2.morphologyEx(cv2.morphologyEx(v,cv2.MORPH_OPEN,np.ones((2,2))),cv2.MORPH_CLOSE,k(17)),k(7)).astype(f32)*cv2.erode(u,k(3))
            if part=='eyes':v*=1-fr
            cut.append((i,f,np.clip(blur(v,1.3)*1.1,0,1)*(a>.99)))
        on=np.max([v for _,_,v in cut],0)>.004;ys,xs=np.where(on.any(1))[0],np.where(on.any(0))[0];x,y=[int(v[0])//2*2-4 for v in(xs,ys)];W,h=[(int(v[-1])-u)//2*2+6 for v,u in((xs,x),(ys,y))];box[part]=[v/2 for v in(x,y,W,h)]
        for i,f,v in cut:cv2.imwrite(str(OUT/f'{n}-{part}{i}.png'),np.dstack([f,v*255]).round().clip(0,255).astype(np.uint8)[y:y+h,x:x+W])
    return dict(head=round((a.max(1)>.5).argmax()/2),e=box['eyes'],m=box['mouth'],cross=round(q['eye'],1),**N2)
if __name__=='__main__':
    J=H/'people_13_24.json';R=json.loads(J.read_text()) if J.exists() else {};todo=sys.argv[1:] or [*WHO,'sa','sb']
    for n in todo:
        if n in WHO:R[n]=person(n,WHO[n])
        else:q=P[{'sa':'p18a','sb':'p18b'}[n]];a,T,_,_=body(q);save(f'{n}-body.png',T,a);R[n]=dict(head=round((a.max(1)>.5).argmax()/2),cross=q['eye'])
        print('  who:',json.dumps(R[n]))
    J.write_text(json.dumps(R,indent=1))
