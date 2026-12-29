"""The room, modelled in code. Metres; x right, y up, window wall at z=-1, back wall at z=3.4.
Flat faces ("quads") get a place in the light map. Curved parts carry their light in their corners."""
import numpy as np, math, random
r_=random.Random(7)
hx=lambda h:np.array([(h>>16)&255,(h>>8)&255,h&255])/255.
KIND=dict(o=0,wall=1,wood=2,floor=3,cloth=4)
Q=[];V=[];F=[];N=0        # quads: (p,eu,ev,n,col,kind,id,density,uvo); V: curved verts; F: curved tris
GRP='room';ID=0;GR={}     # movable groups are exported on their own
def nid():
    global ID;ID+=1;return ID
def rot(e):
    a,b,c=e;X=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]);Y=np.array([[math.cos(b),0,math.sin(b)],[0,1,0],[-math.sin(b),0,math.cos(b)]]);Z=np.array([[math.cos(c),-math.sin(c),0],[math.sin(c),math.cos(c),0],[0,0,1]]);return Y@X@Z
class At:
    """a local frame, so an object can be built round its own origin and then turned"""
    st=[(np.eye(3),np.zeros(3))]
    def __init__(s,p=(0,0,0),e=(0,0,0)): s.p,s.e=np.array(p,float),e
    def __enter__(s):
        R,t=At.st[-1];At.st.append((R@rot(s.e),R@s.p+t))
    def __exit__(s,*a): At.st.pop()
def W(p): R,t=At.st[-1];return np.asarray(p,float)@R.T+t
def D(p): return np.asarray(p,float)@At.st[-1][0].T
def quad(p,eu,ev,c,k='o',id=None,den=90,uvo=(0,0),of=None,only=False):
    """only: takes light but isn't drawn. of: (that quad's number, u0,v0,u1,v1), use a part of its light"""
    p,eu,ev=W(p),D(eu),D(ev);n=np.cross(eu,ev);n/=np.linalg.norm(n);Q.append(dict(p=p,eu=eu,ev=ev,n=n,c=hx(c),k=KIND[k],id=id or nid(),den=den,g=GRP,uvo=uvo,of=of,only=only))
def mesh(P,Nn,T,c,k='o',id=None,uv=None,two=False):
    global N
    P,Nn=W(P),D(Nn);Nn=Nn/np.maximum(np.linalg.norm(Nn,axis=1,keepdims=True),1e-9);id=id or nid();c=hx(c) if not hasattr(c,'shape') else c
    V.append(dict(two=two,P=P,N=Nn,c=np.broadcast_to(c,P.shape).copy(),k=KIND[k],id=id,g=GRP,uv=uv if uv is not None else np.zeros((len(P),2))));F.append(np.asarray(T,int)+N);N+=len(P)
def box(w,h,d,x,y,z,c,k='o',r=.003,e=(0,0,0),den=90,seg=None,skip='',cc={}):
    """a box with softened edges: six flat faces, rounded strips between them"""
    id=nid();r=min(r,w/2.2,h/2.2,d/2.2);seg=seg or (5 if r>.012 else 1);a,b,g=w/2,h/2,d/2;ar,br,gr=a-r,b-r,g-r
    with At((x,y,z),e):
        along=0 if w>=max(h,d) else 1 if h>=d else 2
        for nm,ax,s in(('r',0,1),('l',0,-1),('t',1,1),('b',1,-1),('f',2,1),('k',2,-1)):
            if nm in skip: continue
            u,v=[i for i in range(3) if i!=ax];E=[ar,br,gr];H=[a,b,g]
            if u!=along and v==along:u,v=v,u
            eu=np.zeros(3);ev=np.zeros(3);eu[u]=2*E[u];ev[v]=2*E[v];p=np.zeros(3);p[ax]=s*H[ax];p[u]=-E[u];p[v]=-E[v]
            if np.cross(eu,ev)[ax]*s<0: p[v]=E[v];ev=-ev
            quad(p,eu,ev,cc.get(nm,c),k,id,den,(x*3.1+y*1.7+ax*.37,z*2.3+y*.9+(s>0)*.21))
        if r<=.0005:return
        P=[];M=[];T=[]
        for ax in range(3):              # twelve edges
            u,v=[i for i in range(3) if i!=ax];E=[ar,br,gr]
            for su in(1,-1):
                for sv in(1,-1):
                    b0=len(P);n_=max(2,int(E[ax]*2/.12)+1)
                    for i in range(seg+1):
                        t=i/seg*math.pi/2;n=np.zeros(3);n[u]=su*math.cos(t);n[v]=sv*math.sin(t)
                        for j in range(n_):
                            q=np.zeros(3);q[ax]=E[ax]*(2*j/(n_-1)-1);q[u]=su*E[u];q[v]=sv*E[v];P.append(q+n*r);M.append(n)
                    for i in range(seg):
                        for j in range(n_-1):
                            o=b0+i*n_+j;T+=[(o,o+1,o+n_),(o+1,o+n_+1,o+n_)]
        for sx in(1,-1):
            for sy in(1,-1):
                for sz in(1,-1):
                    b0=len(P);S=np.array([sx,sy,sz])
                    for i in range(seg+1):
                        for j in range(seg+1):
                            t,f=i/seg*math.pi/2,j/seg*math.pi/2;n=np.array([math.cos(t)*math.cos(f),math.sin(t),math.cos(t)*math.sin(f)])*S;P.append(np.array([ar,br,gr])*S+n*r);M.append(n)
                    for i in range(seg):
                        for j in range(seg): o=b0+i*(seg+1)+j;T+=[(o,o+1,o+seg+1),(o+1,o+seg+2,o+seg+1)]
        P=np.array(P);uv=P[:,[0,2]] if along==0 else P[:,[1,0]] if along==1 else P[:,[2,0]]
        mesh(P,np.array(M),T,c,k,id,uv)
def lathe(pts,c,x=0,y=0,z=0,n=36,k='o',id=None,e=(0,0,0),sx=1,sz=1):
    """a turned shape. A repeated point makes a crisp edge"""
    id=id or nid();pts=np.array(pts,float);P=[];M=[];T=[]
    for (r0,y0),(r1,y1) in zip(pts,pts[1:]):
        L=math.hypot(r1-r0,y1-y0)
        if L<1e-6: continue
        nr,ny=(y1-y0)/L,-(r1-r0)/L;m=max(1,int(L/.05));b=len(P)
        for i in range(m+1):
            for j in range(n+1):
                a=2*math.pi*j/n;R=r0+(r1-r0)*i/m;P.append((R*math.cos(a)*sx,y0+(y1-y0)*i/m,R*math.sin(a)*sz));M.append((nr*math.cos(a)/sx,ny,nr*math.sin(a)/sz))
        for i in range(m):
            for j in range(n):o=b+i*(n+1)+j;T+=[(o,o+n+1,o+1),(o+1,o+n+1,o+n+2)]
    with At((x,y,z),e): mesh(np.array(P),np.array(M),T,c,k,id)
def cyl(r0,r1,h,x,y,z,c,k='o',n=24,e=(0,0,0),id=None): lathe([(0,-h/2),(r0,-h/2),(r0,-h/2),(r1,h/2),(r1,h/2),(0,h/2)],c,x,y,z,n,k,id,e)
def ball(r,c,x,y,z,n=26,sy=1,k='o',id=None,sx=1,sz=1):
    P=[];T=[];m=n//2
    for i in range(m+1):
        for j in range(n+1):t,f=math.pi*i/m,2*math.pi*j/n;P.append((math.sin(t)*math.cos(f),math.cos(t),math.sin(t)*math.sin(f)))
    for i in range(m):
        for j in range(n):o=i*(n+1)+j;T+=[(o,o+1,o+n+1),(o+1,o+n+2,o+n+1)]
    P=np.array(P);S=np.array([sx,sy,sz])
    with At((x,y,z)): mesh(P*r*S,P/S,T,c,k,id)
def sheet(fn,nu,nv,c,k='o',id=None,uv=1):
    """a surface from a function of (u,v) in 0..1"""
    U,Vv=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv),indexing='ij');P=np.array([[fn(u,v) for v in Vv[0]] for u in U[:,0]],float)
    du=np.gradient(P,axis=0);dv=np.gradient(P,axis=1);M=np.cross(du,dv);T=[]
    for i in range(nu-1):
        for j in range(nv-1):o=i*nv+j;T+=[(o,o+nv,o+1),(o+1,o+nv,o+nv+1)]
    mesh(P.reshape(-1,3),M.reshape(-1,3),T,c,k,id,np.stack([U,Vv],-1).reshape(-1,2)*uv,True)
def leaves(x,y,z,n,s,cs=(0x5b7f58,0x47694c),w=.026,bend=(.5,1.4),seed=3,tilt=.5):
    q=random.Random(seed)
    for i in range(n):
        L=(.16+q.random()*.15)*s;b=(bend[0]+q.random()*(bend[1]-bend[0]))*3.2/s;tl=(q.random()-.3)*tilt;id=nid()
        with At((x,y,z),(0,i*2.4,0)):
            with At((0,0,0),(tl,0,0)):
                sheet(lambda u,v:((2*v-1)*w*s*.5*4*u*(1-u)*(1.15-.5*u)*1.25,L*u,(L*u)**2*b+abs(2*v-1)*.006*s*math.sin(u*3.1)),9,3,cs[0] if i%3 else cs[1],'o',id)
# ------------------------------------------------ colours, from the chosen sample
WALL,WD,DK,FR,FLOOR=0xdac8b8,0xa87b55,0x3a3a40,0x3a4147,0x86563c
X=.75;Z0=-1.;Z1=3.4;L_=-1.8;R_=1.8
w0,w1,y0,y1=-.72+X,.62+X,.98,2.2
HT=2.72
def build():
    global GRP
    wid=nid()
    wall=lambda p,eu,ev,den=70:quad(p,eu,ev,WALL,'wall',wid,den,(p[0]*.7+p[2],p[1]))
    # window wall in four pieces round the hole, door wall in three
    quad((L_,0,Z0),(R_-L_,0,0),(0,HT,0),WALL,'wall',wid,130,only=True);nw=len(Q)-1
    for a,b,c,d in((L_,w0,0,HT),(w1,R_,0,HT),(w0,w1,0,y0),(w0,w1,y1,HT)): quad((a,c,Z0),(b-a,0,0),(0,d-c,0),WALL,'wall',wid,150,(a,c),of=(nw,(a-L_)/(R_-L_),c/HT,(b-L_)/(R_-L_),d/HT))
    D0,D1,DH=-.72,.13,2.08                      # doorway in the left wall
    quad((L_,0,Z1),(0,0,Z0-Z1),(0,HT,0),WALL,'wall',wid,80,only=True);nd=len(Q)-1;zu=lambda z:(Z1-z)/(Z1-Z0)
    for a,b,c in((D0,Z0,0),(Z1,D1,0),(D1,D0,DH)): quad((L_,c,a),(0,0,b-a),(0,HT-c,0),WALL,'wall',wid,70,(a,c),of=(nd,zu(a),c/HT,zu(b),1))
    wall((R_,0,Z0),(0,0,Z1-Z0),(0,HT,0),100);wall((R_,0,Z1),(L_-R_,0,0),(0,HT,0))
    quad((L_,HT,Z0),(R_-L_,0,0),(0,0,Z1-Z0),0xe2d6ca,'wall',nid(),45)
    quad((L_,0,Z1),(R_-L_,0,0),(0,0,Z0-Z1),FLOOR,'floor',nid(),90)
    # thickness of the wall at the window and door
    for x,s in((w0,1),(w1,-1)):box(.03,y1-y0,.148,x,(y0+y1)/2,Z0-.077,FR,r=.002,den=120)
    box(w1-w0+.03,.03,.148,(w0+w1)/2,y1,Z0-.077,FR,r=.002)
    box(w1-w0+.16,.026,.2,(w0+w1)/2,y0,Z0+.02,WD,'wood',den=200)
    box(.022,y1-y0,.03,-.05+X,(y0+y1)/2,Z0-.08,FR,r=.002,den=140)
    for x in(w0-.014,w1+.014):box(.03,y1-y0+.05,.02,x,(y0+y1)/2,Z0+.008,FR,r=.002)
    box(w1-w0+.06,.03,.02,-.05+X,y1+.012,Z0+.008,FR,r=.002)
    # plain roller blind
    box(w1-w0+.02,.1,.012,-.05+X,y1-.03,Z0+.035,0xe2cfbb,'cloth',den=150);box(w1-w0+.02,.018,.02,-.05+X,y1-.085,Z0+.035,0xb9a48f,r=.004);box(w1-w0+.06,.05,.05,-.05+X,y1+.035,Z0+.035,0xdac5b0,r=.014)
    # desk
    box(1.72,.03,.72,.93,.768,-.62,WD,'wood',r=.005,den=300);box(.62,.1,.6,.5+X,.69,-.6,0xd8cdc2,r=.004);box(.16,.012,.01,.5+X,.733,-.294,0x8d8278)
    for z in(-.92,-.32):
        for x in(.11,1.74):box(.028,.74,.028,x,.37,z,DK)
    # globe lamp (its bulb is drawn by the page, so it can switch off)
    lathe([(0,0),(.075,0),(.075,.01),(.068,.016),(.011,.018),(.008,.026),(.008,.2),(.034,.206),(.036,.222),(0,.222)],0x3a3d44,-.5+X,.784,-.74)
    # notebook cover; its pages are drawn by the page
    with At((-.1+X,.784,-.47),(0,.1,0)):box(.43,.012,.29,0,.006,0,0x37485c)
    cyl(.005,.005,.16,.17+X,.79,-.42,0x7c3a35,n=10,e=(math.pi/2,.5,0))
    # speaker
    with At((.6+X,.784,-.74),(0,-.3,0)):
        box(.34,.15,.13,0,.08,0,0xe4dbd0,r=.034,seg=7);box(.3,.11,.01,0,.08,.064,0x6f7f86,r=.004);box(.012,.012,.003,-.12,.045,.071,0xf4e7c6,r=.001)
        cyl(.034,.034,.018,.1,.163,0,0x3a3d44,n=36)
    # sill: plant
    lathe([(0,0),(.05,0),(.057,.012),(.057,.112),(.05,.115),(.05,.1),(0,.1)],0xe2dad0,.47+X,.993,Z0+.02);leaves(.47+X,1.09,Z0+.02,15,1)
    # right wall: shelf of books, rail of hooks
    box(.2,.025,1.0,1.7,1.66,-.42,WD,'wood',den=200)
    bk=[0x7c3a35,0x37505a,0xc09a66,0x4e5a45,0x2e3a50,0xb9806a,0xd2c3ac,0x5a4560]
    def books(n,seed,x,y,z,u=(0,0,1),d=.14,face=(1,0,0)):
        q=random.Random(seed);t0=0
        for i in range(n):
            t=.026+q.random()*.02;h=.17+q.random()*.06;c=bk[i%4] if seed==1 else q.choice(bk);p=np.array([x,y+h/2,z])+np.array(u)*(t0+t/2);t0+=t+.002
            box(*((d,h,t) if u[2] else (t,h,d)),*p,c,r=.003)
        return t0
    books(4,1,1.7,1.673,-.87)
    box(.02,.05,.62,1.79,1.3,-.2,WD,'wood')
    for z in(-.42,-.2,.02):
        with At((1.76,1.29,z),(0,0,math.pi/2)):cyl(.007,.007,.05,0,0,0,0xb08d4c,n=12)
        ball(.011,0xb08d4c,1.735,1.292,z,12)
    # chair, pushed back from the desk
    with At((-.42,0,-.28),(0,1.9,0)):
        box(.42,.035,.42,0,.45,0,WD,'wood',r=.012);box(.4,.17,.025,0,.76,.2,WD,'wood',r=.01)
        for x in(-.17,.17):
            for z in(-.17,.18):box(.026,.44 if z<0 else .84,.026,x,.22 if z<0 else .42,z,DK,r=.004)
    # left of the window: tall plant and a print
    lathe([(0,0),(.13,0),(.17,.3),(.15,.3),(.14,.26),(0,.26)],0xb9a797,-.68,0,-.76);leaves(-.68,.26,-.76,17,3.0,(0x56795a,0x3f5f4a),.034,(.15,.5),9,.4)
    def frame(x,y,z,w,h,e,c):
        with At((x,y,z),e):
            for a in(-1,1):box(.02,h+.04,.022,a*(w/2+.01),0,.011,DK,r=.002);box(w,.02,.022,0,a*(h/2+.01),.011,DK,r=.002)
    frame(-1.2,1.62,Z0,.42,.56,(0,0,0),0);frame(L_,1.6,1.62,.72,.5,(0,math.pi/2,0),0);frame(R_,1.62,2.35,.5,.66,(0,-math.pi/2,0),0)
    # door casing, and beyond it a dark step
    for z in(D0-.035,D1+.035):box(.03,DH+.07,.07,L_+.012,(DH+.07)/2,z,0xb79b83,r=.003)
    box(.03,.07,D1-D0+.14,L_+.012,DH+.035,(D0+D1)/2,0xb79b83)
    for z,s in((D0,1),(D1,-1)):quad((L_,0,z) if s>0 else (L_-.14,0,z),(-.14 if s>0 else .14,0,0),(0,DH,0),0xb79b83,'o',nid())
    quad((L_,DH,D0),(-.14,0,0),(0,0,D1-D0),0xb79b83,'o',nid());box(.16,.016,D1-D0,L_-.065,.008,(D0+D1)/2,WD,'wood',r=.003)
    # hooks and coat by the door
    box(.02,.06,.5,L_+.012,1.7,.52,WD,'wood')
    for z in(.36,.52,.68):
        with At((L_+.04,1.69,z),(0,0,math.pi/2)):cyl(.007,.007,.05,0,0,0,0xb08d4c,n=12)
    CO=0x46546f;cz=.55
    def body(u,v):
        a=(v-.5)*2;y=1.665-.05*abs(a)**1.4-u*.9*(1-.03*a*a);w=.085+.10*min(1,u*7)**.6+.035*u
        fold=.012*math.sin(a*8.5)*min(1,u*2.2)*(1-abs(a)**4)
        return(L_+.03+(.075+.02*u)*math.sqrt(max(0,1-a*a))+fold,y,cz+a*w)
    sheet(body,30,41,CO,'cloth',uv=1.2)
    for sg in(-1,1):
        def arm(u,v,sg=sg):
            t=v*2*math.pi;rr=.05-.014*u;return(L_+.066+.034*math.cos(t)*(1-.15*u)+.012*u,1.612-u*.60+.010*math.sin(t),cz+sg*(.150+.055*min(1,u*2.4)**.7)+rr*math.sin(t))
        sheet(arm,18,15,CO,'cloth',uv=.9)
    for sg in(-1,1):   # collar, then the opening down the front
        sheet(lambda u,v,sg=sg:(L_+.116+.008*math.sin(v*3.1)-.035*(1-u),1.672-u*.17-v*.028*(1-u),cz+sg*(.012+v*.066*(1-u*.85))),9,6,0x3b4862,'cloth')
    box(.004,.66,.004,L_+.128,1.17,cz+.006,0x2b3449,r=.0005)
    for k in range(4):
        with At((L_+.132,1.43-k*.15,cz+.03),(0,0,math.pi/2)):cyl(.009,.009,.005,0,0,0,0x2b3449,n=12)
    # low cabinet with records, a plant and a dish
    box(.4,.52,1.2,L_+.2,.32,1.62,0xcbb39b,'wood',den=80);
    for z in(1.32,1.92):box(.012,.48,.585,L_+.406,.32,z,0xd8c6b2,r=.003);box(.01,.012,.1,L_+.417,.5,z,DK)
    for z in(1.1,2.14):
        for x in(.05,.35):box(.03,.06,.03,L_+x,.03,z,DK)
    u=0
    for i in range(9):t=.012+r_.random()*.008;box(.3,.3,t,L_+.2,.735,1.075+u,bk[(i*5)%8],r=.0015,e=(.04,0,0));u+=t+.004
    lathe([(0,0),(.075,0),(.09,.13),(.08,.13),(.075,.11),(0,.11)],0x7f8f8a,L_+.2,.58,2.05);leaves(L_+.2,.69,2.05,20,1.15,(0x6b8a5e,0x4d6f50),.05,(1.2,2.4),21,.9)
    lathe([(0,0),(.05,0),(.1,.03),(.095,.033),(.045,.008),(0,.008)],0xd9d0c4,L_+.2,.58,1.76)
    # bed along the right wall
    box(.96,.2,2.0,1.3,.2,2.36,WD,'wood',r=.012,den=70);box(.96,.62,.05,1.3,.4,3.36,WD,'wood',r=.012,den=80);box(.9,.18,1.92,1.3,.38,2.35,0xe3dacd,'cloth',r=.05,seg=5)
    f=lambda u,v:(.79+u*1.005,(.512+.014*math.sin(u*7+v*4)+.01*math.sin(v*11+u*3) if .06<u else .512-.33*(1-u/.06)),1.36+v*1.3+.03*math.sin(u*5))
    sheet(f,44,40,0x6f7fa0,'cloth',uv=1.2);sheet(lambda u,v:(.78+u*1.015,.546+.01*math.sin(u*9) if u>.05 else .546-.22*(1-u/.05),2.52+v*.24+.02*math.sin(u*6)),44,10,0x9aa6bf,'cloth')
    ball(.3,0xece4d9,1.3,.56,3.02,34,.34,'cloth',sx=1.12,sz=.66);ball(.2,0xc98a6a,1.42,.62,2.84,30,.42,'cloth',sx=1.05,sz=.8)
    # kitchenette
    box(1.5,.86,.58,-1.04,.46,3.1,0xc9c2b8,r=.003,den=60);box(1.52,.035,.62,-1.04,.905,3.09,WD,'wood',den=90)
    for x in(-1.535,-1.04,-.545):box(.485,.8,.012,x,.47,2.805,0xd8d0c5,r=.003,den=60);box(.1,.012,.012,x,.82,2.795,DK)
    box(1.5,.44,.012,-1.04,1.145,3.392,0xbfc9c4,r=.001,den=70)
    lathe([(0,0),(.085,0),(.09,.02),(.075,.13),(.06,.15),(.012,.155),(.012,.175),(0,.175)],0x5a6a70,-1.5,.923,3.1)
    with At((-1.5,.923,3.1)):sheet(lambda u,v:(-.012+.1*math.cos(math.pi*u)+(.008*math.cos(v*6.3)),.11+.1*math.sin(math.pi*u)+.008*math.sin(v*6.3),.008*math.cos(v*6.3)),14,7,DK)
    box(.42,.004,.36,-.75,.925,3.1,0x33363c,r=.001);box(1.5,.025,.2,-1.04,1.62,3.3,WD,'wood',den=90)
    for i,c in enumerate((0xd9d0c4,0x6d8790,0xb97a5c,0xd9d0c4)):lathe([(0,0),(.034,0),(.04,.085),(.036,.085),(.032,.008),(0,.008)],c,-1.66+i*.12,1.633,3.3,24)
    books(8,5,-.75,1.633,3.3,(1,0,0),.15)
    # paper lantern-style ceiling light, off
    cyl(.004,.004,.42,-.35,HT-.21,1.25,DK,n=8);
    LP_=[(.045,HT-.6-.185)]+[((.21-.0035*(k%2))*math.sin(math.pi*(.075+.85*k/36)),HT-.6-.187*math.cos(math.pi*(.075+.85*k/36))) for k in range(37)]+[(.045,HT-.6+.185)]
    lathe(LP_,0xf2e9db,-.35,0,1.25,48);lathe([(.044,0),(.052,0),(.052,.012),(.044,.012)],DK,-.35,HT-.6-.192,1.25,30)
    # rug
    P=[];T=[];C=[]
    rid=nid();RG=[(0,0x9c6a58),(.34,0x9c6a58),(.34,0x7a4a48),(.56,0x7a4a48),(.56,0xc49a7c),(.63,0xc49a7c),(.63,0x6a3e42),(1.02,0x6a3e42)]
    RG=[(a+(b-a)*k/9,c) for (a,c),(b,_) in zip(RG[::2],RG[1::2]) for k in range(10)]
    for rr,c in RG:
        for j in range(65):a=2*math.pi*j/64;P.append((-.42+rr*math.cos(a),.008,1.5+rr*math.sin(a)));C.append(hx(c))
    for i in range(len(RG)-1):
        if i%10==9:continue
        for j in range(64):o=i*65+j;T+=[(o,o+1,o+65),(o+1,o+66,o+65)]
    mesh(np.array(P),np.tile((0,1.,0),(len(P),1)),T,np.array(C),'cloth',rid,np.array(P)[:,[0,2]])
    # split air conditioner over the bed, its pipe boxed in to the outside wall
    box(.2,.29,.86,1.7,2.33,1.05,0xece8e1,r=.045,seg=6);box(.012,.03,.74,1.602,2.212,1.05,0x4a4d52,r=.004);box(.055,.006,.72,1.585,2.203,1.05,0xe3ded6,r=.002,e=(0,0,.5));box(.004,.012,.05,1.5985,2.27,1.38,0x7fa58c,r=.001)
    box(.055,.07,1.63,1.772,2.38,-.19,0xe4ddd3,r=.008)
    # thermos flask, rice cooker, lidded cup
    lathe([(0,0),(.066,0),(.068,.01),(.068,.235),(.06,.262),(.036,.285),(.034,.30),(.034,.30),(.04,.302),(.04,.335),(.03,.345),(0,.345)],0xa8453b,-1.2,.923,3.2,30);lathe([(.069,.0),(.0705,.0),(.0705,.02),(.069,.02)],0xcfc8bd,-1.2,.93,3.2,30);lathe([(.069,.0),(.0705,.0),(.0705,.02),(.069,.02)],0xcfc8bd,-1.2,1.135,3.2,30)
    with At((-1.2,.923,3.2),(0,-.5,0)):sheet(lambda u,v:(.066+.055*math.sin(math.pi*u)+.006*math.cos(v*6.3),.06+.17*u,.009*math.sin(v*6.3)),14,7,0xcfc8bd)
    lathe([(0,0),(.12,0),(.135,.02),(.14,.13),(.14,.15),(.125,.185),(.06,.205),(0,.207)],0xe9e4dc,-.42,.923,3.12,36);lathe([(.1405,.142),(.143,.142),(.143,.15),(.1405,.15)],0x8d8a86,-.42,.923,3.12,36);box(.075,.07,.012,-.42,1.0,2.977,0x4a4f58,r=.003);box(.05,.014,.035,-.42,1.132,3.12,0x8d8a86,r=.006)
    # house slippers at the door
    for x,z,c,e in((-1.50,.33,0x5b6f8c,.12),(-1.49,.45,0x5b6f8c,-.05),(-1.52,.66,0xa8584a,.2),(-1.50,.78,0xa8584a,.02)):
        with At((x,.0,z),(0,e,0)):
            lathe([(0,0),(.05,0),(.052,.012),(.047,.02),(0,.021)],0xd8cbb8,0,0,0,26,sx=2.45)
            sheet(lambda u,v:(.012+u*.1,.018+(.052-.018*u)*math.sin(v*math.pi)**.75,(v-.5)*(.1-.028*u*u)),8,13,c,'cloth')
    # suitcase, half unpacked
    with At((.3,0,3.06),(0,.12,0)):
        box(.62,.16,.4,0,.08,0,0x8a5a44,r=.02);box(.62,.4,.05,0,.34,.24,0x8a5a44,r=.02,e=(.22,0,0));box(.26,.06,.3,-.14,.19,0,0x44506c,'cloth',r=.02);box(.24,.05,.28,.15,.185,0,0xcabfb2,'cloth',r=.02)
    # the door itself: built shut, hinged at its near-window edge
    GRP='door'
    with At((L_-.02,0,D0)):
        dz=D1-D0;box(.045,DH-.022,dz-.008,-.022,DH/2+.008,dz/2,0x5f7a72,r=.003,den=110)
        for y,h in((.56,.78),(1.5,.86)):box(.006,h,dz-.24,.003,y,dz/2,0x6b877e,r=.002,den=110)
        with At((.045,1.0,dz-.08),(math.pi/2,0,0)):cyl(.01,.01,.12,0,0,0,0xb08d4c,n=12)
        with At((.02,1.0,dz-.03),(0,0,math.pi/2)):cyl(.01,.01,.05,0,0,0,0xb08d4c,n=12)
    # things with something drawn on them; the page supplies the drawing
    PAPER=0xffffff
    def face(p,eu,ev,n=8,bow=0):
        p,eu,ev=map(lambda a:np.array(a,float),(p,eu,ev));nn=np.cross(eu,ev);nn/=np.linalg.norm(nn);id=nid()
        sheet(lambda u,v:p+eu*u+ev*v+nn*bow*math.sin(u*math.pi),n,n,PAPER,'o',id)
    GRP='note'
    with At((-.1+X,.784,-.47),(0,.1,0)):
        for s in(-1,1):
            id=nid();sheet(lambda u,v:((u-.5)*.2+s*.102,.015+.0128*math.sin(min(1,(u if s>0 else 1-u)*1.15)*math.pi),.135-v*.27),16,6,0xffffff,'o',id)
            V[-1]['uv'][:,0]=V[-1]['uv'][:,0]*.5+(0 if s<0 else .5)
    GRP='card'
    with At((.33+X,.847,-.47),(-.24,-.12,0)):box(.19,.12,.004,0,0,-.0021,0xf4ecdc,r=.0005);face((-.095,-.06,.0004),(.19,0,0),(0,.12,0))
    GRP='fu'                                     # red paper on the door; it swings with the door
    q_=.15*2**.5;zc=(D0+D1)/2;face((L_-.012,1.5-q_,zc),(0,q_,-q_),(0,q_,q_),4)
    GRP='cal';face((.10,1.3,Z1-.008),(-.34,0,0),(0,.5,0),5)
    GRP='pic1';face((-1.41,1.34,Z0+.008),(.42,0,0),(0,.56,0),6)
    GRP='pic2';face((L_+.008,1.35,1.98),(0,0,-.72),(0,.5,0),6)
    GRP='pic3';face((R_-.008,1.29,2.1),(0,0,.5),(0,.66,0),6)
    GRP='tagface';face((1.7305,1.1,-.237),(0,0,.074),(0,.13,0),4)
    GRP='k01'
    box(.004,.13,.074,1.733,1.165,-.2,0xb5493f,r=.0015);cyl(.0022,.0022,.07,1.733,1.262,-.2,0xe8dcc8,n=6)
    GRP='k02';face((1.5,1.27,Z0+.006),(.155,.012,0),(-.0085,.11,0),6);ball(.006,0xb5493f,1.572,1.375,Z0+.01,10)
    GRP='k03'                                    # folded map
    id=nid();sheet(lambda u,v:(1.37+u*.2+v*.012,.786+.011*abs(((u*4)%2)-1),-.37-v*.13),41,5,0xffffff,'o',id)
    GRP='room'
build()
