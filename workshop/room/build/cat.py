"""python3 cat.py: the cat, a 狸花猫 (Li Hua, China's native tabby), in three poses. Writes /room/cat.bin and /room/cat.json.
Shapes are blobs melted together (signed distances), then turned into a mesh. Metres. It faces +x, y is up, feet at y 0."""
import numpy as np,json,pathlib,math
from skimage.measure import marching_cubes
import fast_simplification as fs
OUT=pathlib.Path(__file__).resolve().parents[3]/'room'
V=lambda *a:np.array(a,float)
def ell(p,c,r,yaw=0,pit=0):
    q=p-V(*c)
    if yaw:c_,s=math.cos(yaw),math.sin(yaw);q=np.stack([q[...,0]*c_+q[...,2]*s,q[...,1],-q[...,0]*s+q[...,2]*c_],-1)
    if pit:c_,s=math.cos(pit),math.sin(pit);q=np.stack([q[...,0]*c_+q[...,1]*s,-q[...,0]*s+q[...,1]*c_,q[...,2]],-1)
    r=V(*r);k=np.linalg.norm(q/r,axis=-1);k2=np.linalg.norm(q/r**2,axis=-1);return k*(k-1)/np.maximum(k2,1e-9)
def cap(p,a,b,ra,rb):
    a,b=V(*a),V(*b);h=np.clip(((p-a)@(b-a))/((b-a)@(b-a)),0,1);return np.linalg.norm(p-a-h[...,None]*(b-a),axis=-1)-(ra+(rb-ra)*h)
def chain(p,pts,rs,k=.006):
    d=None
    for (a,b),(ra,rb) in zip(zip(pts,pts[1:]),zip(rs,rs[1:])):e=cap(p,a,b,ra,rb);d=e if d is None else np.minimum(d,e)
    return d
def su(k,*ds):
    d=ds[0]
    for e in ds[1:]:h=np.clip(.5+.5*(e-d)/k,0,1);d=e+(d-e)*h-k*h*(1-h)
    return d
def curve(pts,n=26):
    P=np.array(pts,float);t=np.linspace(0,len(P)-1,n);i=np.clip(t.astype(int),0,len(P)-2);f=(t-i)[:,None];g=lambda j:P[np.clip(j,0,len(P)-1)]
    a,b,c,d=g(i-1),g(i),g(i+1),g(i+2);return .5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3)
def ear(p,c,tip,z):
    a,b=V(*c),V(*tip);u=(b-a);L=np.linalg.norm(u);u/=L;q=p-a;h=np.clip(q@u,0,L);r=.021*(1-h/L)**.85+.0022;w=q-h[...,None]*u;front=V(1,0,z*.35);front/=np.linalg.norm(front);f=w@front;side=np.sqrt(np.maximum((w*w).sum(-1)-f*f,0));return np.sqrt((f*2.1)**2+side**2)*.62-r*.62
def head(p,c,s=1):
    q=(p-V(*c))/s
    return s*su(.012,ell(q,(0,0,0),(.047,.043,.05)),ell(q,(.012,-.012,.022),(.03,.024,.025)),ell(q,(.012,-.012,-.022),(.03,.024,.025)),ell(q,(.041,-.014,0),(.017,.0135,.019)),su(.006,ear(q,(-.004,.026,.028),(-.006,.069,.046),1),ear(q,(-.004,.026,-.028),(-.006,.069,-.046),-1)))
B,DK,LT,PK=V(186,146,94),V(74,54,40),V(236,216,182),V(196,140,122)
mix=lambda a,b,t:a+(b-a)*np.clip(t,0,1)[...,None]
st=lambda x,w=.35:np.clip((np.sin(x)-(1-w*2))/.35,0,1)
def cbody(s):                                     # s: along the spine, for the stripes
    def f(P,N):
        wob=np.sin(P[:,1]*60+P[:,2]*30)*.5;c=mix(np.tile(B,(len(P),1)),DK,st(s(P)*1.0+wob,.36)*np.clip((N[:,1]+.75)*1.3,.1,1)*.85);return mix(c,LT,np.clip(-N[:,1]*1.4-.15,0,1))
    return f
def chead(c,s=1):
    def f(P,N):
        q=(P-V(*c))/s;x,y,z=q.T;C=np.tile(B,(len(P),1))
        C=mix(C,DK,st(z*230,.32)*np.clip((y-.012)*60,0,1)*np.clip((x+.01)*50,0,1)*(y<.036)*.9)      # the M on its forehead
        C=mix(C,DK,st(y*230+abs(z)*60+1,.3)*np.clip((abs(z)-.03)*90,0,1)*(y<.02)*(x>-.02)*.85);C=mix(C,DK,st(x*170,.34)*(x<-.012)*(y>-.01)*(y<.04)*.8)
        C=mix(C,LT,np.clip(1.25-np.hypot((x-.052)/.022,(y+.021)/.017,z/.03),0,.5)*2);C=mix(C,LT,np.clip((-.022-y)*60,0,1))
        C=mix(C,PK,np.clip((y-.034)*90,0,1)*(N[:,0]>.45)*.75);C=mix(C,DK,np.clip((y-.064)*160,0,1)*.8);return C
    return f
def ctail(pts):
    P0=np.array(pts);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P0,axis=0),axis=1))]
    def f(P,N):
        i=np.argmin(((P[:,None]-P0[None])**2).sum(-1),1);s=L[i]/L[-1];return mix(mix(np.tile(B,(len(P),1)),DK,st(L[i]*165,.42)),DK,(s-.86)*12)
    return f
parts=[]
def make(name,fn,lo,hi,col,tris,g=.0032):
    ax=[np.arange(a,b+g,g) for a,b in zip(lo,hi)];p=np.stack(np.meshgrid(*ax,indexing='ij'),-1);d=fn(p).astype(np.float32);d=np.maximum(d,(p[...,1]*-1-.0)) if lo[1]==-.004 else d
    v,t,_,_=marching_cubes(d,0,spacing=(g,)*3);v+=np.array(lo);t=t[:,::-1]
    if len(t)>tris:v,t=fs.simplify(v.astype(np.float32),t.astype(np.int32),target_count=tris)
    e=.0016;N=np.stack([fn(v+e*np.eye(3)[i])-fn(v-e*np.eye(3)[i]) for i in range(3)],-1);N/=np.maximum(np.linalg.norm(N,axis=1),1e-9)[:,None]
    fl=(np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]])*N[t].mean(1)).sum(-1);
    if np.median(fl)<0:t=t[:,::-1]
    C=(col(v,N)*(1 if 'eye' in name or 'pup' in name else (.80+.24*(N[:,1:2]*.5+.5)-.16*np.clip(1-v[:,1:2]/.05,0,1)))).clip(0,255);parts.append((name,v,N,C,t));print(name,len(v),len(t),v.min(0).round(3),v.max(0).round(3))
flat=lambda c:lambda P,N:np.tile(V(*c),(len(P),1))
def eyes(pre,c,s=1,shut=False):
    for i,z in enumerate((1,-1)):
        e=(c[0]+.0372*s,c[1]+.0045*s,c[2]+z*.0208*s)
        if shut:make(f'{pre}eye{i}',lambda p:cap(p,(e[0]+.0085-.002*(z<0)*0,e[1]-.004,e[2]-z*.0075),(e[0]+.0035,e[1]-.002,e[2]+z*.0095),.0021,.0014),(e[0]-.02,e[1]-.02,e[2]-.02),(e[0]+.02,e[1]+.02,e[2]+.02),flat((46,34,28)),120,.0009)
        else:
            make(f'{pre}eye{i}',lambda p:ell(p,e,(.0075*s,.0103*s,.0118*s),-z*.42),(e[0]-.016,e[1]-.016,e[2]-.016),(e[0]+.016,e[1]+.016,e[2]+.016),flat((206,196,92)),260,.0011)
            q=(e[0]+.0052*s,e[1],e[2]+z*.0016);make(f'{pre}pup{i}',lambda p:ell(p,q,(.0026*s,.0086*s,.0058*s),-z*.42),(q[0]-.012,q[1]-.012,q[2]-.012),(q[0]+.012,q[1]+.012,q[2]+.012),flat((24,20,22)),120,.0009)
    n=(c[0]+.0552*s,c[1]-.0068*s,c[2]);make(f'{pre}nose',lambda p:ell(p,n,(.0034*s,.0034*s,.0052*s)),(n[0]-.009,n[1]-.009,n[2]-.009),(n[0]+.009,n[1]+.009,n[2]+.009),flat((150,86,76)),100,.0009)
# ---- sitting, looking at you
H=(.052,.272,0)
def sit(p):
    a=su(.03,ell(p,(-.032,.078,0),(.082,.08,.076)),cap(p,(-.022,.1,0),(.034,.205,0),.062,.043),cap(p,(.03,.2,0),(.046,.252,0),.04,.032));
    for z in(-1,1):a=su(.016,a,ell(p,(.008,.05,z*.054),(.058,.05,.03)),cap(p,(.005,.014,z*.062),(.066,.012,z*.058),.016,.0135));a=su(.012,a,cap(p,(.044,.17,z*.026),(.07,.018,z*.024),.022,.0135),ell(p,(.082,.012,z*.024),(.022,.013,.0155)))
    return a
def cs(P,N):C=cbody(lambda P:P[:,1]*95-P[:,0]*45)(P,N);return mix(mix(C,LT,np.clip((P[:,0]-.045)*40,0,1)*np.clip((.07-abs(P[:,2]))*40,0,1)*(P[:,1]>.1)*.8),LT,np.clip((.022-P[:,1])*70,0,1)*(P[:,0]>.03))
make('s-body',sit,(-.14,-.004,-.11),(.13,.3,.11),cs,5200)
make('s-head',lambda p:head(p,H),(-.02,.2,-.08),(.13,.37,.08),chead(H),3600,.0026);eyes('s-',H)
TS=curve([(-.1,.022,0),(-.135,.02,.045),(-.09,.018,.1),(-.01,.017,.115),(.06,.016,.1),(.1,.015,.07)])
make('s-tail',lambda p:chain(p,TS,np.r_[np.linspace(.017,.0145,20),np.linspace(.0145,.009,6)]),(-.17,-.004,-.03),(.13,.05,.145),ctail(TS),1500)
# ---- tucked up like a loaf
HL=(.152,.158,0)
def loaf(p):
    a=su(.035,ell(p,(-.01,.074,0),(.135,.076,.079)),ell(p,(.085,.082,0),(.075,.068,.062)),cap(p,(.1,.1,0),(.138,.145,0),.045,.034))
    for z in(-1,1):a=su(.014,a,ell(p,(-.065,.058,z*.05),(.062,.056,.036)),ell(p,(.135,.016,z*.026),(.03,.0155,.018)),cap(p,(-.02,.013,z*.072),(.022,.012,z*.07),.0135,.0125))
    return a
def cl(P,N):C=cbody(lambda P:P[:,0]*105+abs(P[:,2])*30)(P,N);return mix(C,LT,np.clip((P[:,0]-.105)*30,0,1)*np.clip((.12-P[:,1])*30,0,1)*.85)
make('l-body',loaf,(-.17,-.004,-.11),(.2,.2,.11),cl,5200)
make('l-head',lambda p:head(p,HL),(.08,.09,-.08),(.23,.26,.08),chead(HL),3600,.0026);eyes('l-',HL)
TL=curve([(-.135,.024,0),(-.165,.02,.045),(-.12,.018,.095),(-.04,.016,.108),(.04,.015,.1),(.09,.014,.085)])
make('l-tail',lambda p:chain(p,TL,np.r_[np.linspace(.017,.0145,20),np.linspace(.0145,.009,6)]),(-.2,-.004,-.03),(.12,.05,.14),ctail(TL),1500)
# ---- curled up asleep
A=np.linspace(math.radians(200),math.radians(-75),22);R=.088;AR=np.stack([R*np.cos(A)*1.12,.052+.012*np.sin(np.linspace(0,3.1,22)),R*np.sin(A)],-1);RR=np.interp(np.linspace(0,1,22),[0,.2,.6,.85,1],[.05,.066,.062,.05,.036])
HC=(.052,.055,.03)
def curl(p):return su(.02,chain(p,AR,RR),ell(p,(-.055,.052,-.075),(.068,.056,.05)),cap(p,(-.02,.02,-.01),(.03,.016,.05),.018,.014),ell(p,(.0,.03,0),(.08,.03,.075)))
def cc(P,N):a=np.arctan2(P[:,2],P[:,0]/1.12);return cbody(lambda P:a*8.5+np.hypot(P[:,0],P[:,2])*30)(P,N)
make('c-body',curl,(-.2,-.004,-.18),(.2,.16,.18),cc,5600)
yaw=math.radians(58);cy,sy=math.cos(yaw),math.sin(yaw);HP=(.082,.083,.088)
def turn(p):q=p-V(*HP);q=np.stack([q[...,0]*cy+q[...,2]*sy,q[...,1],-q[...,0]*sy+q[...,2]*cy],-1);c_,s=math.cos(-.3),math.sin(-.3);return np.stack([q[...,0]*c_+q[...,1]*s,-q[...,0]*s+q[...,1]*c_,q[...,2]],-1)
k0=len(parts);make('c-head',lambda p:head(p,(0,0,0)),(-.07,-.07,-.08),(.08,.1,.08),chead((0,0,0)),3400,.0026);eyes('c-',(0,0,0),1,True)
def back(v,pt):
    c_,s=math.cos(-.3),math.sin(-.3);q=np.stack([v[:,0]*c_-v[:,1]*s,v[:,0]*s+v[:,1]*c_,v[:,2]],-1);q=np.stack([q[:,0]*cy-q[:,2]*sy,q[:,1],q[:,0]*sy+q[:,2]*cy],-1);return q+V(*HP) if pt else q
for i in range(k0,len(parts)):n,v,N,C,t=parts[i];parts[i]=(n,back(v,1),back(N,0),C,t)
TC=curve([(-.1,.03,-.115),(-.02,.022,-.165),(.09,.02,-.135),(.158,.02,-.05),(.168,.02,.04),(.15,.022,.105)])
make('c-tail',lambda p:chain(p,TC,np.r_[np.linspace(.019,.016,20),np.linspace(.016,.01,6)]),(-.14,-.004,-.2),(.2,.06,.15),ctail(TC),1500)
buf=bytearray();meta={}
pos=[];nor=[];col=[];ix=[]
b=0;o=0
for n,v,N,C,t in parts:
    pos.append(np.c_[np.round(v*8000),np.zeros(len(v))].astype('<i2'));nor.append(np.c_[np.round(N*127),np.zeros(len(v))].astype('i1'));col.append(np.c_[C,np.full(len(v),4)].round().astype('u1'));ix.append((t+b).astype('<u2'));meta[n]=[o,t.size];b+=len(v);o+=t.size
assert b<65536
for a in(pos,nor,col,ix):buf+=np.concatenate(a).tobytes()
(OUT/'cat.bin').write_bytes(buf);(OUT/'cat.json').write_text(json.dumps({'n':b,'i':o,'g':meta,'neck':{'s':[.044,.245,0],'l':[.13,.135,0]},'tail':{'s':[-.1,.022,0],'l':[-.135,.024,0]},'eye':{'s':[H[0]+.0372,H[1]+.0045],'l':[HL[0]+.0372,HL[1]+.0045]}},separators=(',',':')));print(b,o//3,len(buf)//1024,'KB')
