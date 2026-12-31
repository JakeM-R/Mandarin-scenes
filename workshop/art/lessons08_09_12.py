"""Lessons 8, 9 and 12: the teahouse and its owner, the noodle shop and its cook, the restaurant and its waitress, and all the food and drink.
Makes a/bg8, bg9, bg12 (.jpg), a/front8, front9, front12, a/to-*, ck-*, wt-* and a/i8-*, i9-*, i12-* (.png). Prints the numbers for `who`.
    python3 lessons08_09_12.py [places] [people] [things]      (all three if none is named)"""
import cv2,json,pathlib,sys,numpy as np
H=pathlib.Path(__file__).resolve().parent;OUT=H.parent.parent/'a';f32=np.float32;BACK=1180;CROSS=345
read=lambda n:cv2.imread(str(H/f'{n}.webp'));save=lambda n,i,*a:cv2.imwrite(str(OUT/n),np.clip(np.round(i),0,255).astype(np.uint8),*a)
blur=lambda i,s:cv2.GaussianBlur(i,(0,0),s);el=lambda v:cv2.getStructuringElement(2,(v,v))
# ---- places. k: size. cx: what goes to the middle of the screen. back, front: edges of the table top. deep: how tall the top ends up.
# calm: everything above this line may be stretched to make more ceiling. lean: the slant of the beam on the left, so it stays straight
PLACES={'8':dict(src='l8-teahouse',k=.95,cx=480,back=1098,front=1175,deep=73,calm=125,lean=.71),
        '9':dict(src='l9-noodle-shop',k=.95,cx=604,back=1052,front=1120,deep=65,calm=285),
        '12':dict(src='l12-restaurant',k=.9942,cx=600,back=1187,front=1213,deep=46,calm=1)}   # its table top is drawn very thin, so it's made deeper for things to stand on
def place(n,q):
    im=read(q['src']);k=q['k'];yy,xx=np.mgrid[:1688,:780].astype(f32);x=(xx-390)/k+q['cx'];d=yy-BACK
    y=np.where(d<0,q['back']+d/k,np.where(d<q['deep'],q['back']+d/q['deep']*(q['front']-q['back']),q['front']+(d-q['deep'])/k))
    t0=q['back']-BACK/k;c=q['calm'];u=np.clip((c-y)/(c-t0),0,1);was=y;y=np.where(y<c,c-c*(u*(c-t0)/c+(1-(c-t0)/c)*u*u),y);x=x+np.maximum(y-was,0)*q.get('lean',0)*np.clip((520-x)/160,0,1)      # one smooth curve from the real picture to the top
    B=cv2.remap(blur(im,.5/k),x.astype(f32),y.astype(f32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    save(f'bg{n}.jpg',B,[1,90]);A=np.zeros((1688,780),np.uint8);A[BACK+1:]=255;A[BACK]=150;save(f'front{n}.png',np.dstack([np.where(A[...,None]>0,B,0),A]))
# ---- people. Everything is in the portrait's own pixels until it's sized
# top, chin: the head, for size. e, m: middle and reach of the eye and mouth patches. tidy: loose hair is rubbed out here. pocket: gaps the grey shows through
PEOPLE={'to':dict(src='l8-teahouse-owner',cols=3,top=119,chin=676,eye=(640,416,205,86),mouth=(640,560,128,84),
            left=(.86,.95,1.0),right=(.74,.80,.86),rim=(60,140,215),rl=.8,rr=.25,fall=.16),
        'ck':dict(src='l9-cook',cols=3,top=125,chin=682,eye=(640,410,185,98),mouth=(640,566,120,84),
            left=(.84,.91,.97),right=(.76,.82,.89),rim=(80,140,200),rl=.6,rr=.35,fall=.16),
        'wt':dict(src='l12-waitress',cols=3,top=173,chin=710,eye=(640,452,200,86),mouth=(640,612,128,92),
            left=(.65,.75,.93),right=(.62,.73,.93),rim=(30,80,205),rl=.7,rr=.7,fall=.24,tidy=1)}
def panels(im):
    """the six faces, split on the white lines"""
    g=im.min(2);w=lambda ax,n:[i for i in range(8,n-8) if np.median(g.take(i,ax))>238];h,W=g.shape;out=[]
    def spans(l,n):
        e=[0]
        for a in l:
            if a-e[-1]>60:e+=[a,a]
            else:e[-1]=a
        e.append(n);return [(a+5,b-5) for a,b in zip(e[::2],e[1::2])]
    xs,ys=spans(w(1,W),W),spans(w(0,h),h);assert len(xs)==3 and len(ys)==2,(xs,ys)
    return [im[c:d,a:b] for c,d in ys for a,b in xs]
def matte(P,tidy=0):
    h,w=P.shape[:2];p=P.astype(f32);m=np.zeros((h+2,w+2),np.uint8);s=cv2.medianBlur(P,5)
    for x in [*range(3,w-3,40)]:
        if not m[4,x+1]:cv2.floodFill(s,m,(x,3),0,(3,)*3,(3,)*3,4|(255<<8)|cv2.FLOODFILL_MASK_ONLY)
    for x in(3,w-4):
        for y in range(3,int(h*.9),40):
            if not m[y+1,x+1]:cv2.floodFill(s,m,(x,y),0,(3,)*3,(3,)*3,4|(255<<8)|cv2.FLOODFILL_MASK_ONLY)
    bg=m[1:-1,1:-1]>0;g=np.median(p[:60],(0,1))
    near=((np.abs(blur(p,1)-g).max(2)<10)&~bg).astype(np.uint8);near[:int(h*.55),int(w*.33):int(w*.67)]=0;near[int(h*.35):,int(w*.27):int(w*.73)]=0    # gaps between arm and body only
    n,lab,st,_=cv2.connectedComponentsWithStats(near)
    for i in range(1,n):
        if st[i][4]>400:bg|=lab==i;print('  gap',st[i].tolist())
    if tidy:                                                   # loose strands by her ears, neck and bun: anything thinner than 13px outside the solid shape
        fg=(~bg).astype(np.uint8);solid=cv2.dilate(cv2.morphologyEx(fg,cv2.MORPH_OPEN,el(31)),el(3));fg[:int(h*.42)]&=solid[:int(h*.42)];n,lab,st,_=cv2.connectedComponentsWithStats(fg);bg=lab!=1+np.argmax(st[1:,4])
    f=(~bg).astype(np.uint8);sure=cv2.erode(f,np.ones((3,3)),iterations=3)>0;out=cv2.erode(1-f,np.ones((3,3)),iterations=2)>0
    clean=out&(np.abs(p-g).max(2)<14) if tidy else out
    local=blur(p*clean[...,None],14)/np.maximum(blur(clean.astype(f32),14),1e-3)[...,None];dark=np.minimum(cv2.erode(P,np.ones((7,7))).astype(f32),60)
    al=((local-p).sum(2)/np.maximum((local-dark).sum(2),30)).clip(0,1);A=np.where(sure,1,np.where(out,0,al)).astype(f32);A[A<.06]=0
    if tidy:A*=np.clip(blur((~bg).astype(f32),1.2)*1.6,0,1)
    C=np.where((~sure&(A>.02))[...,None],np.minimum((p-(1-A[...,None])*local)/np.maximum(A[...,None],.05),p),p).clip(0,255);return A,C
def person(k,q):
    P=read(q['src']);h,w=P.shape[:2];p=P.astype(f32);print(k);A,C=matte(P,q.get('tidy',0))
    # each face laid exactly over the portrait
    G=lambda i:blur(cv2.cvtColor(np.clip(i,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY),2);ex,ey,_,_=q['eye'];mx,my,_,_=q['mouth'];hh=q['chin']-q['top']
    keep=np.zeros((h,w),np.uint8);keep[max(20,q['top']-150):q['chin']+230,ex-420:ex+420]=255;keep[ey-90:my+110,ex-190:ex+190]=0;face=[]
    sift=cv2.SIFT_create(4000);kp,de=sift.detectAndCompute(G(P).astype(np.uint8),keep)
    for i,c in enumerate(panels(read(q['src']+'-faces'))):
        kc,dc=sift.detectAndCompute(G(c).astype(np.uint8),None);mt=[a for a,b in cv2.BFMatcher().knnMatch(de,dc,k=2) if a.distance<.75*b.distance]
        M,inl=cv2.estimateAffinePartial2D(f32([kp[a.queryIdx].pt for a in mt]),f32([kc[a.trainIdx].pt for a in mt]),ransacReprojThreshold=3);M=M.astype(f32)
        cc,M=cv2.findTransformECC(G(P),G(c),M,cv2.MOTION_AFFINE,(3,300,1e-7),cv2.warpAffine(keep,M,c.shape[1::-1]),5)
        o=cv2.warpAffine(c,M,(w,h),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE).astype(f32)
        print('  face',i,'fit',round(cc,4),'size',round(float(np.hypot(M[0,0],M[1,0])),4),'matches',int(inl.sum()));face.append(o)
    sk=np.zeros((h,w),bool);sk[my+20:my+60,ex+140:ex+170]=0;sk[ey-110:ey-86,ex-90:ex+90]=1          # forehead: every face is brought to the portrait's skin colour
    if k=='wt':sk[:]=0;sk[my-60:my-20,ex-130:ex-90]=1
    face=[o+np.median(p[sk],0)-np.median(o[sk],0) for o in face]
    z=np.zeros((h,w),np.uint8);cv2.ellipse(z,(ex,(ey+my)//2+10),(200,215),0,0,360,255,-1);z=np.minimum(blur(z.astype(f32)/255,10),cv2.erode((A>.99).astype(np.uint8),el(9)).astype(f32))[...,None];C=C*(1-z)+face[0]*z
    S=290/hh;OY=2*(230)-q['chin']*S;M=f32([[S,0,390-ex*S],[0,S,OY]]);X=lambda v:390+(v-ex)*S;Y=lambda v:OY+v*S
    sm=lambda i:cv2.warpAffine(blur(i,.75),M,(780,910),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    a=sm(A).clip(0,1);a[:4]=0;body=np.where(a[...,None]>.004,sm(C*A[...,None])/np.maximum(a,.004)[...,None],0).clip(0,255);face=[sm(f) for f in face]
    yy,xx=np.mgrid[:910,:780].astype(f32);t=np.clip((xx-210)/360,0,1);t=(t*t*(3-2*t))[...,None];tint=(f32(q['left'])*(1-t)+f32(q['right'])*t)*(1-q['fall']*np.clip((yy-420)/330,0,1))[...,None]
    rim=lambda dx,s:blur(np.clip(a-cv2.warpAffine(a,f32([[1,0,dx],[0,1,abs(dx)*.3]]),(780,910)),0,1),s)
    R=(((rim(9,4)*.7+rim(4,1.3)*.5)*q['rl']*np.clip(1.1-(xx-200)/300,0,1)+(rim(-9,4)*.7+rim(-4,1.3)*.5)*q['rr']*np.clip((xx-300)/200,0,1))*a)[...,None]
    light=lambda i:(i*tint+R*f32(q['rim'])*(.25+.6*i.mean(2,keepdims=True)/255)).clip(0,255)
    o=np.dstack([light(body),a*255]);o[a*255<.5]=(20,20,24,0);save(f'{k}-body.png',o);ev=lambda v:int(round(v/2))*2;box={}
    for part,todo in(('eye',(('eyes1',1),('eyes4',4),('eyes5',5))),('mouth',(('mouth2',2),('mouth3',3),('mouth4',4),('mouth5',5)))):
        cx,cy,rx,ry=q[part];bw,bh=ev(2*rx*S+12),ev(2*ry*S+12);x,y=ev(X(cx)-bw/2),ev(Y(cy)-bh/2);box[part]=[v/2 for v in(x,y,bw,bh)]
        for n,i in todo:
            d=np.abs(blur(face[i],1)-blur(face[0],1)).max(2);z=np.zeros((910,780),np.uint8);cv2.ellipse(z,(round(X(cx)),round(Y(cy))),(round(rx*S),round(ry*S)),0,0,360,1,-1)
            v=((d>8)*z).astype(np.uint8);v=cv2.dilate(cv2.morphologyEx(cv2.morphologyEx(v,cv2.MORPH_OPEN,np.ones((2,2))),cv2.MORPH_CLOSE,el(15)),el(7))
            e=np.zeros((910,780),f32);e[y+3:y+bh-3,x+3:x+bw-3]=1;v=np.clip(blur(v.astype(f32),1.5)*1.15,0,1)*blur(e,1.2)*a
            save(f'{k}-{n}.png',np.dstack([light(face[i]),v*255])[y:y+bh,x:x+bw])
    print('  who:',json.dumps(dict(under=16,lean=1.06,head=round((OY+(q['top'] if k!='wt' else 42)*S)/2),e=box['eye'],m=box['mouth'],cross=CROSS)))
# ---- drinks and food. box: where it is on its sheet, x0 y0 x1 y1, in pixels at 60% size. wide: how wide on the screen, in CSS pixels
# steam: where the steam starts looking. hole: inside a handle. glass: rim, top of the drink, how solid the drink is. The player shows every picture 74px tall, so all are drawn on a canvas that tall
SH=74;PX=4;FOOT=3
THINGS={'i8-tea':dict(src='l8-drinks',box=(112,218,322,374),steam=(125,84,262,232),hole=(280,277,304,325),wide=47),
        'i8-teacold':dict(src='l8-drinks',box=(444,218,654,374),hole=(612,277,636,325),wide=47),
        'i8-hotwater':dict(src='l8-drinks',box=(767,218,977,374),steam=(782,84,920,232),hole=(935,277,959,325),wide=47,like='i8-tea'),
        'i8-water':dict(src='l8-drinks',box=(128,470,274,705),wide=30,glass=(480,524,.92)),
        'i8-milk':dict(src='l8-drinks',box=(462,470,610,705),wide=30,glass=(480,518,1)),
        'i8-pot':dict(src='l8-drinks',box=(728,504,992,702),hole=(750,564,778,622),wide=70),
        'i9-noodles':dict(src='l9-food',box=(88,210,426,458),steam=(200,34,330,238),wide=64),
        'i9-empty':dict(src='l9-food',box=(526,200,898,458),wide=71),
        'i9-rice':dict(src='l9-food',box=(90,574,426,822),wide=60),
        'i9-steamer':dict(src='l9-food',box=(510,574,934,820),wide=92),
        'i12-dumplings':dict(src='l12-food',box=(34,234,474,456),steam=(190,58,344,262),floor=4.5,wide=76),
        'i12-buns':dict(src='l12-food',box=(508,246,918,460),steam=(610,84,826,262),floor=5,wide=70),
        'i12-eggs':dict(src='l12-food',box=(64,566,440,810),wide=60),
        'i12-plate':dict(src='l12-food',box=(494,580,928,804),wide=80),
        'i12-pot':dict(src='l12-drinks-menu',box=(76,156,472,434),hole=(388,238,440,352),wide=60),
        'i12-cup':dict(src='l12-drinks-menu',box=(590,246,856,434),steam=(650,70,772,262),hole=(790,312,828,372),wide=40),
        'i12-water':dict(src='l12-drinks-menu',box=(170,514,374,842),wide=27,glass=(534,592,.93)),
        'i12-menu':dict(src='l12-drinks-menu',box=(580,496,832,848),wide=46)}
def thing(n,q,sheets={}):
    if q['src'] not in sheets:sheets[q['src']]=read(q['src'])
    im=sheets[q['src']];p=im.astype(f32);z=lambda b:[round(v/.6) for v in b];x0,y0,x1,y1=z(q['box']);sy=z(q['steam'])[1]-20 if 'steam' in q else y0;t=y0-sy
    c=im[sy:y1,x0:x1];h,w=c.shape[:2];s=cv2.bilateralFilter(c,5,12,3);m=np.zeros((h+2,w+2),np.uint8);seeds=[(2,y) for y in range(t,h-2,12)]+[(w-3,y) for y in range(t,h-2,12)]+[(x,h-3) for x in range(2,w-2,12)]
    if 'hole' in q:
        a,b,d,e=z(q['hole']);g0=np.median(p[2:60,2:60],(0,1));seeds+=[(x-x0,y-sy) for x in range(a,d,8) for y in range(b,e,8) if np.abs(p[y,x]-g0).max()<16]
    for x,y in seeds:
        if not m[y+1,x+1]:cv2.floodFill(s,m,(x,y),0,(2,)*3,(2,)*3,4|(255<<8)|cv2.FLOODFILL_MASK_ONLY)
    fg=(m[1:-1,1:-1]==0).astype(np.uint8);fg[:t]=0;fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,el(5));k,lab,st,_=cv2.connectedComponentsWithStats(fg);fg=(lab==1+np.argmax(st[1:,4])).astype(np.uint8)
    bg=1-fg;out=cv2.erode(bg,el(5)).astype(f32);cf=c.astype(f32);local=(blur(cf*out[...,None],16)/np.maximum(blur(out,16),1e-3)[...,None]);fill=cv2.inRange(blur(out,16),0,.02)>0;local[fill]=np.median(cf[out>0],0)
    sure=cv2.erode(fg,el(5))>0;edge=(cv2.dilate(fg,el(3))>0)&~sure;dark=np.minimum(cv2.erode(c,np.ones((5,5))).astype(f32),70)
    al=((local-cf).sum(2)/np.maximum((local-dark).sum(2),40)).clip(0,1);A=np.where(sure,1,np.where(edge,np.maximum(al,blur(fg.astype(f32),.8)*(cv2.erode(fg,el(3))>0)),0)).astype(f32)
    if 'glass' in q:                                            # see-through: lines and shine stay, the rest lets the room show
        r,l,solid=q['glass'];y=(np.mgrid[:h,:w][0]+sy)*.6;need=np.where(y<l,.42,solid);near=np.clip(np.abs(cf-local).max(2)/80,0,1);A=A*np.maximum(need,near)
    C=np.where((A<.995)[...,None],(cf-(1-A[...,None])*local)/np.maximum(A[...,None],.05),cf).clip(0,255)
    if 'like' in q:                                             # the hot water cup is whiter than the tea cups: its china is brought to theirs, and the water left alone
        o=THINGS[q['like']];a=z(o['box']);cu=(slice(round(.62*(y1-y0)),round(.85*(y1-y0))),slice(round(.2*w),round(.6*w)));v=np.median(p[a[1]:a[3],a[0]:a[2]][cu],(0,1))/np.median(p[y0:y1,x0:x1][cu],(0,1))
        yy,xx=np.mgrid[:h,:w];wa=blur((((xx-w*.385)/(w*.325))**2+((yy-t-(265-218)/.6)/(20/.6))**2<1).astype(f32),2)[...,None];C=(C*(v*(1-wa)+wa)).clip(0,255)
    k=q['wide']*PX/np.ptp(np.where(fg.any(0))[0]);ys=np.where(fg.any(1))[0];xs=np.where(fg.any(0))[0];W=q['wide']*PX+8;HH=SH*PX;foot=HH-FOOT*PX
    M=f32([[k,0,4-xs[0]*k],[0,k,foot-ys[-1]*k]]);sm=lambda i,M=M:cv2.warpAffine(blur(i,max(.3,.42/k)),M,(W,HH),flags=cv2.INTER_CUBIC)
    a=sm(A).clip(0,1);col=np.where(a[...,None]>.01,sm(C*A[...,None])/np.maximum(a,.01)[...,None],0).clip(0,255)
    if q['src'].startswith('l12'):col*=f32([.80,.90,.98])       # lantern light
    if (ys[-1]-ys[0])*k>foot-2:print('  TOO TALL',n)
    # its shadow on the wood
    yy,xx=np.mgrid[:HH,:W].astype(f32);bot=np.where(fg[ys[-1]-int(14/k):].any(0))[0];bx=(bot.mean()-xs[0])*k+4;bw=np.ptp(bot)*k/2+5
    sh=(np.exp(-np.maximum(np.hypot((xx-bx)/bw,(yy-foot+3)/11)-.55,0)**2*7)*.5)*np.clip((HH-1-yy)/4,0,1);A2=a+sh*(1-a);col=np.where(A2[...,None]>.004,(col*a[...,None]+f32([10,14,26])*(sh*(1-a))[...,None])/np.maximum(A2,.004)[...,None],0)
    if 'steam' in q:                                            # drawn very faint, so it's picked out by how it differs from the grey, and made whiter and thicker
        a0,b0,a1,b1=[v-o for v,o in zip(z(q['steam']),(x0,sy,x0,sy))];b0=max(b0,0)
        d=blur(np.abs(cf-np.median(cf[:10],(0,1))).max(2),1.6);d=np.clip(d-q.get('floor',3.2),0,None);v=np.zeros((h,w),f32);v[b0:b1,a0:a1]=1;v=blur(v,5)*(1-cv2.dilate(fg,el(3)))
        d*=v;d/=max(np.percentile(d[d>.5],80),1);S=np.clip(blur(np.clip(d,0,1.2),2.2)*1.1,0,1);S=np.maximum(S,blur(S,7)*.75)
        top=np.where((S>.12).sum(1)>2)[0][0];room=(ys[0]*k+foot-ys[-1]*k)-3;ky=min(k*1.05,room/max(ys[0]-top,1));kx=min(k*1.25,ky*1.7);cx=(a0+a1)/2;N=f32([[kx,0,(cx-xs[0])*k+4-cx*kx],[0,ky,ys[0]*k+foot-ys[-1]*k+8-ys[0]*ky]])
        S=cv2.warpAffine(blur(S,.42/ky),N,(W,HH),flags=cv2.INTER_CUBIC).clip(0,1)*.86*(1-a);S*=np.clip((np.mgrid[:HH,:W][0])/6,0,1);T=A2+S*(1-A2);col=np.where(T[...,None]>.004,(col*(A2*(1-S))[...,None]+f32([246,250,255])*S[...,None])/np.maximum(A2*(1-S)+S,.004)[...,None],0);A2=A2*(1-S)+S
    save(n+'.png',np.dstack([col,A2*255]))
def things():
    for n,q in THINGS.items():thing(n,q)
if __name__=='__main__':
    want=sys.argv[1:] or['places','people','things']
    if 'places' in want:[place(n,q) for n,q in PLACES.items()]
    if 'people' in want:[person(k,q) for k,q in PEOPLE.items()]
    if 'things' in want:things()
