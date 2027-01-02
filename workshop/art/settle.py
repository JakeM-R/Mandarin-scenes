"""python3 workshop/art/settle.py: makes the food, drinks and clothes in Lessons 8 to 12 look as if they're really there (Jake, 31 December).
- Counters: the painted top is a thin strip seen almost edge on. It's made about as deep as Lesson 7's, so a plate drawn from above has something to lie on. The back edge stays where Jake put it.
- Things: from things/ (cut out by lessons08_09_12.py and things_10_11.py). Flattened a little to match the counter, with a shadow where they touch, one falling away from the light, and a faint reflection. The room's light is a CSS filter: `light` in each lesson's `view`.
- Clothes: hung from the rails behind her instead of standing on the counter.
- The waitress: no lower teeth, and none at all when she's talking."""
import cv2,pathlib,numpy as np
H=pathlib.Path(__file__).resolve().parent;OUT=H.parent.parent/'a';SRC=H.parent/'sizing/pics/a';f32=np.float32;blur=lambda i,s:cv2.GaussianBlur(i,(0,0),s)
save=lambda n,i,*a:cv2.imwrite(str(OUT/n),np.clip(np.round(i),0,255).astype(np.uint8),*a)
DEEP=125
# back edge, front edge of the top, in the picture's own pixels
def counters():
    grain=cv2.imread(str(SRC/'w11.jpg')).astype(f32)[912:990];grain=grain/blur(grain,9);grain=cv2.resize(grain,(780,DEEP),interpolation=cv2.INTER_CUBIC)
    for n,back,front in((8,787,842),(9,754,803),(10,758,825),(12,851,867)):
        im=cv2.imread(str(SRC/f'w{n}.jpg')).astype(f32);h=len(im);top=im[back+2:front-1]
        # nearer boards look wider, so the stretch grows towards you
        u=np.linspace(0,1,DEEP);y=(u**.88)*(len(top)-1);T=cv2.remap(blur(top,.01) if n!=12 else cv2.blur(top,(1,5)),np.tile(np.arange(780,dtype=f32),(DEEP,1)),np.tile(y[:,None].astype(f32),(1,780)),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        if n==12:T=blur(T,3)*grain**1.3*np.linspace(.82,1.18,DEEP)[:,None,None]
        elif len(top)<60:T=T*(1+(grain-1)*.5)
        out=np.vstack([im[:back+2],T,im[front-1:]])[:h];save(f'bg{n}.jpg',out,[1,91])
        A=np.zeros((h,780),np.uint8);A[back+1:]=255;A[back]=150;save(f'front{n}.png',np.dstack([np.where(A[...,None]>0,out,0),A]));b=out[-8:].mean((0,1));print(n,'fill #%02x%02x%02x'%tuple(int(round(v)) for v in b[::-1]))
FLAT=dict(fish=.9,duck=.84,greens=.84,soup=.95,plate=.74,dumplings=.8,fruit=.86,eggs=.86,buns=.86,noodles=.92,empty=.92,rice=.93,steamer=.84)
SIZE={'i10-bigbun':.84}
UP,DOWN,PAD=74,24,9          # CSS pixels above the foot line, below it, and at each side
def nolid():
    """Lesson 9's empty steamer without the lid that leaned against it. What the lid hid is the other side of the same steamer, turned over."""
    P=cv2.imread(str(H/'l9-food.webp')).astype(f32);u=1600/660;cx=(357.5+534)/2*u;h,w=P.shape[:2]
    M=cv2.warpAffine(P,f32([[-1,0,2*cx],[0,1,0]]),(w,h));xx=np.arange(w,dtype=f32)[None,:,None];m=np.clip((xx-cx)/3+.5,0,1)      # from the middle, because the lid's shadow falls across the front too
    Q=P*(1-m)+M*m
    x0,y0,x1,y1=[round(v*u) for v in(340,392,552,574)];q=Q[y0:y1,x0:x1];g=np.median(np.vstack([q[:12].reshape(-1,3),q[-8:].reshape(-1,3)]),0);fg=(np.abs(blur(q,1)-g).max(2)>14).astype(np.uint8);ff=np.zeros((fg.shape[0]+2,fg.shape[1]+2),np.uint8);bg=fg.copy();cv2.floodFill(bg,ff,(2,2),2);fg=(bg!=2).astype(np.uint8);n,lab,st,_=cv2.connectedComponentsWithStats(fg);fg=(lab==1+np.argmax(st[1:,4])).astype(np.uint8);fg=cv2.erode(fg,np.ones((3,3)))
    A=blur(fg.astype(f32),1.1);ys,xs=np.where(fg);k=272/(xs.max()-xs.min());W,Hh=300,296;T=f32([[k,0,14-xs.min()*k],[0,k,284-ys.max()*k]]);B=cv2.warpAffine(np.dstack([q*A[...,None],A]),T,(W,Hh),flags=cv2.INTER_AREA);al=B[...,3].clip(0,1);return np.dstack([B[...,:3]/np.maximum(al,.01)[...,None],al*255])
# how far round the base goes, as a share of its width, for things whose sides go straight down. The rest are measured at the foot
BASE={'i10-steamer':1,'i9-steamer':1}
PAPER={'i10-bun':1.17,'i10-bigbun':1.10}
def things(only='*'):
    for f in sorted((H/'things').glob(only+'.png')):
        n=f.stem;s=3 if n[:3]=='i10' else 4;I=nolid() if n=='i9-steamer' else cv2.imread(str(f),-1).astype(f32);a=I[...,3]/255;c=I[...,:3];h,w=a.shape
        solid=a>.85;ys=np.where(solid.sum(1)>6)[0];foot=ys.max()+1;yy=np.arange(h)[:,None]
        # take the old shadow off: dark, see-through, and near the foot
        old=(a<.8)&(c.max(2)<85)&(yy>foot-.22*(foot-ys.min()));sh=cv2.dilate(solid.astype(np.uint8),np.ones((3,3)))>0;a=np.where(old&~sh,0,a);a[foot+2:]=0
        if s==3:e=cv2.erode(a,np.ones((3,3)));a=np.where(yy>ys.min(),np.minimum(a,blur(e,.7)*1.15),a).clip(0,1)      # Lesson 10's have a pale fringe
        if n=='i12-menu':c=(c*f32([.70,.92,1.22])).clip(0,255)      # a warmer red, to hold its own in front of her apron
        k=SIZE.get(n,1);fl=FLAT.get(n.split('-')[1],.96);pm=np.dstack([c*a[...,None],a]);W=round(w*k)+2*PAD*s;Hh=(UP+DOWN)*s;F=(UP-3)*s
        M=f32([[k,0,PAD*s],[0,k*fl,F-foot*k*fl]]);P=cv2.warpAffine(pm,M,(W,Hh),flags=cv2.INTER_AREA if k*fl<1 else 1);A=P[...,3].clip(0,1)
        xs=np.where((P[...,3]>.85)[F-round(7*s):F].any(0))[0];x0,x1=(xs.min(),xs.max());wide=np.where((A>.85).any(0))[0];cx=(x0+x1)/2;rb=(x1-x0)/2;rw=(wide.max()-wide.min())/2;mx=(wide.max()+wide.min())/2
        def el(cx,cy,rx,ry,b):z=np.zeros((Hh,W),f32);cv2.ellipse(z,(round(cx*8),round(cy*8)),(round(rx*8),round(ry*8)),0,0,360,1,-1,cv2.LINE_AA,3);return blur(z,b)
        # the shadow follows the round base, so nothing hovers at the sides
        if n in BASE:
            rb=rw;cx=mx;low=np.array([np.where(A[:,round(mx+q*rw)]>.6)[0].max() for q in(-.94,.94)]).mean();ry=max(2*s,(F-1-low)/(1-np.sqrt(1-.94**2)))
        else:ry=max(1.8*s,rb*.27)
        paper=np.zeros((Hh,W,4),f32);dy=0
        if n in PAPER:      # a square of paper under a steamed bun
            hw=rw*PAPER[n];d=hw*.37;yc=F-1-ry*.9;pts=np.array([(mx-hw*.90,yc-d*.92),(mx+hw*.93,yc-d*1.0),(mx+hw*1.03,yc+d*.84),(mx-hw*.97,yc+d*1.0)]);pp=np.round(pts*8).astype(np.int32)
            z=np.zeros((Hh,W),f32);cv2.fillPoly(z,[pp],1,cv2.LINE_AA,3);z=blur(z,.45);ln=np.zeros((Hh,W),f32);cv2.polylines(ln,[pp],True,1,max(1,round(s*.3)),cv2.LINE_AA,3);yy2,xx2=np.mgrid[:Hh,:W].astype(f32)
            col=f32([196,219,238])*(1-.05*np.clip((xx2-mx)/hw,-1,1)-.03*np.clip((yy2-yc)/d,-1,1))[...,None];col=col*(1-.5*ln[...,None])+f32([70,100,125])*.5*ln[...,None];paper=np.dstack([col*z[...,None],z])
        if n=='i12-menu':       # a thin card standing up: its shadow runs along its bottom edge and away to the right
            bx=np.array([(x,np.where(A[:,x]>.6)[0].max()) for x in range(int(wide.min())+2,int(wide.max())-1)]);z=np.zeros((Hh,W),f32);cv2.polylines(z,[np.round(bx*8).astype(np.int32)],False,1,round(1.6*s),cv2.LINE_AA,3);tight=blur(z,.7*s);x0m,x1m=bx[0],bx[int(len(bx)*.93)];z=np.zeros((Hh,W),f32);cv2.fillPoly(z,[np.round(np.array([x0m,x1m,x1m+[8*s,-1.5*s],x0m+[8*s,-3.5*s]],float)*8).astype(np.int32)],1,cv2.LINE_AA,3);cast=blur(z,1.5*s)
        else:tight=el(cx+.4*s,F-1-ry+.9*s,rb*1.02,ry,.65*s);cast=el(cx+rb*.16,F-1-ry+1.6*s,rb*1.10,ry*1.12,2*s)
        S=1-(1-(.8 if n=='i12-menu' else .6)*tight)*(1-(.5 if n=='i12-menu' else .30)*cast)
        # reflection: the thing upside down below its foot, fading fast
        R=np.zeros_like(P);d=Hh-F;R[F:]=P[F-1:F-1-d:-1];fade=np.zeros((Hh,1),f32);fade[F:,0]=np.linspace(.16 if n not in PAPER else 0,0,d);R=blur(R,1.1*s)*fade[...,None]
        low=np.dstack([R[...,:3]+f32([14,20,36])*(S*(1-R[...,3]))[...,None],R[...,3]+S*(1-R[...,3])])
        if n in PAPER:
            z=paper[...,3:];sh=el(mx+1.2*s,F+1.2*s-1-ry*.2,rw*PAPER[n]*.98,rw*.42,1.3*s)*.32*(1-z[...,0]);low=np.dstack([paper[...,:3]*(1-S[...,None]*.62)+f32([14,20,36])*sh[...,None],z[...,0]+sh])
        glass='water' in n and 'hot' not in n;O=P+low*(1-P[...,3:]);al=O[...,3].clip(0,1);save(n+'.png',np.dstack([O[...,:3]/np.maximum(al,1e-3)[...,None],al*255]))
        print(n,(W,Hh),end='  ')
    print()
def clothes():
    import things_10_11 as t
    P=cv2.imread(str(H/'l11-clothes.webp'));W,Hh=440,470;RAIL=16
    for n,(x0,x1),(p0,p1),(top,neck,hem),k in(('small',(225,635),(414,446),(312,378,672),.80),('big',(690,1230),(945,976),(306,388,795),.80),('jumper',(1290,1700),(1477,1509),(326,366,746),.84)):
        q=P[:,x0:x1].astype(f32);u,v=p0-x0,p1-x0;gr=np.median(q[180:230],(0,1));q[:top]=gr;l=q[top:neck,u-6:u-1].mean(1);r=q[top:neck,v+1:v+6].mean(1);f=np.linspace(0,1,v-u)[None,:,None];q[top:neck,u:v]=l[:,None]*(1-f)+r[:,None]*f
        q[hem+2:]=gr;fg=t.mask(cv2.GaussianBlur(q,(0,0),.8).astype(np.uint8),4);c,a=t.cut(q.astype(np.uint8),fg,(30,45,70));a[hem+2:]=0
        # nothing of the pole below the hem: the hem runs straight across it
        e=lambda x:np.where(a[:hem+2,x]>.5)[0].max();L_,R_=e(u-16),e(v+16)
        for x in range(u-15,v+16):y=round(L_+(R_-L_)*(x-u+16)/(v-u+32));c[y-1:y+1,x]=(45,75,110);a[y+1:,x]=0
        ys,xs=np.where(a>.4);cx=(xs.min()+xs.max())/2;y0=ys.min();neckY=RAIL+34;M=f32([[k,0,W/2-cx*k],[0,k,neckY-y0*k]])
        A=cv2.warpAffine(a,M,(W,Hh),flags=cv2.INTER_AREA).clip(0,1);C=cv2.warpAffine(c.astype(f32)*a[...,None],M,(W,Hh),flags=cv2.INTER_AREA)
        yy,xx=np.mgrid[:Hh,:W].astype(f32);lit=f32([.50,.70,.86])*(1-.34*np.clip((yy-90)/330,0,1))[...,None]*(1+(.10 if n!='jumper' else -.10)*(xx/W-.5)*2)[...,None];C=C*lit
        # the hanger's hook over the rail, and its shoulders inside the collar
        hk=np.zeros((Hh,W),f32);m=W//2;q8=lambda *p:[tuple(round(z*8) for z in b) for b in p]
        cv2.ellipse(hk,*q8((m,RAIL+1)),tuple(q8((9,9))[0]),0,-200,40,1,5,cv2.LINE_AA,3);cv2.polylines(hk,[np.array(q8((m+7,RAIL+7),(m,RAIL+15),(m,neckY+14)),np.int32)],False,1,5,cv2.LINE_AA,3)
        cv2.polylines(hk,[np.array(q8((m-34,neckY+24),(m,neckY+10),(m+34,neckY+24)),np.int32)],False,1,8,cv2.LINE_AA,3);hc=f32([40,48,62]);front=(yy<neckY+30)&(yy>neckY-2)&(A>.5);hk=np.where(front,hk*0,hk)
        C=C+hc*(hk*(1-A))[...,None];A=A+hk*(1-A);z=blur(np.roll(np.roll(A,9,0),10 if n!='jumper' else -10,1),9)*.55
        O=C+f32([30,18,14])*(z*(1-A))[...,None];al=A+z*(1-A);save(f'i11-{n}.png',np.dstack([O/np.maximum(al,1e-3)[...,None],al*255]));print('i11-'+n,'width',round((xs.max()-xs.min())*k),'bottom',round(neckY+(hem-y0)*k))
# traced by hand on the picture shown 5.725 times its size: the edge of her tongue, and the inside of the lip line round her lower teeth
TRACE={3:((75.5,58),858.7,[(1172,322),(1168,350),(1174,385),(1192,410),(1218,427),(1250,435),(1290,437),(1330,434),(1368,420),(1398,395),(1414,360),(1412,325)],[(1122,322),(1124,345),(1133,377),(1153,412),(1180,441),(1213,461),(1250,470),(1290,472),(1330,467),(1367,451),(1402,426),(1433,386),(1449,345),(1449,322)]),
       4:((75,57),1717.3,[(2008,318),(2008,345),(2016,374),(2040,398),(2080,413),(2140,419),(2200,415),(2240,403),(2268,379),(2280,345),(2280,316)],[(1966,318),(1973,342),(1988,373),(2013,407),(2048,432),(2098,448),(2145,452),(2195,448),(2242,432),(2278,406),(2308,366),(2320,335),(2320,314)])}
def mouths():
    """The tongue is stretched to meet the lower lip, as it already does in her half open mouth. Nothing new is drawn. waitress-teeth/ has the pictures as they were."""
    for m,((cx,cy),off,ton,out) in TRACE.items():
        I=cv2.imread(str(H/f'waitress-teeth/wt-mouth{m}.png'),-1).astype(f32);h,w=I.shape[:2];U=6;B=cv2.resize(I,None,fx=U,fy=U,interpolation=cv2.INTER_CUBIC)
        def polar(p):
            p=np.array([((x-off)/5.725-cx,y/5.725-cy) for x,y in p]);t=np.degrees(np.arctan2(p[:,1],p[:,0]));t=np.where(t<-90,t+360,t);o=np.argsort(t);return t[o],np.hypot(*p.T)[o]
        yy,xx=np.mgrid[:h*U,:w*U].astype(f32);dx,dy=xx/U-cx,yy/U-cy;r=np.hypot(dx,dy);t=np.degrees(np.arctan2(dy,dx));t=np.where(t<-90,t+360,t)
        (ta,ra),(tb,rb)=polar(ton),polar(out);Rt,Ro=np.interp(t,ta,ra)-.7,np.interp(t,tb,rb)-.25;lo,hi=max(ta[0],tb[0]),min(ta[-1],tb[-1]);e=np.clip(np.minimum(t-lo+9,hi+9-t)/9,0,1);e=e*e*(3-2*e)
        k=1+(Rt/Ro-1)*e;inside=r<=Ro;k=np.where(inside&(e>0),k,1).astype(f32);O=cv2.remap(B,(cx+dx*k)*U,(cy+dy*k)*U,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        dark=np.median(B[int((cy-9)*U):int((cy-6)*U),int((cx-(26 if m==3 else 31))*U):int((cx-(24 if m==3 else 29))*U)].reshape(-1,4),0)
        # one smooth line where the tongue meets the lip; and for talking, the upper teeth go the dark of the mouth beside them
        tt=np.linspace(lo-4,hi+4,400);rs=np.interp(tt,tb,rb);rs=np.convolve(np.pad(rs,45,'edge'),np.hanning(91)/np.hanning(91).sum(),'valid');pts=np.stack([(cx+rs*np.cos(np.radians(tt)))*U,(cy+rs*np.sin(np.radians(tt)))*U],1);L=np.zeros(r.shape,f32);cv2.polylines(L,[np.round(pts*8).astype(np.int32)],False,1,9,cv2.LINE_AA,3);L=blur(L,1.6)[...,None]
        if m==3:
            g=O[...,1];x0,x1=40*U,110*U;pale=((g>74)&(O[...,2]-g<92)).astype(np.uint8);n,lab,st,_=cv2.connectedComponentsWithStats(pale);j=lab[int(46*U),int(cx*U)];z=blur(cv2.dilate((lab==j).astype(np.uint8),np.ones((9,9))).astype(f32),1.5)[...,None]*(j>0);O=O*(1-z)+dark*z
        O=O*(1-L)+dark*.92*L;P=cv2.resize(O,(w,h),interpolation=cv2.INTER_AREA);P[...,3]=I[...,3];save(f'wt-mouth{m}.png',P)
if __name__=='__main__':counters();things();clothes();mouths()
