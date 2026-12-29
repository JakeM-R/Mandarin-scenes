"""python3 make.py [samples]: bakes the light and writes room/mesh.bin, room/light.jpg, room/detail.jpg, room/room.json"""
import sys,json,subprocess,numpy as np,cv2,os
import scene as s
SP=int(sys.argv[1]) if len(sys.argv)>1 else 96
OUT=os.path.abspath('../../../room');os.makedirs(OUT,exist_ok=True);AW=1536
SUN=np.array([-5.15,1.95,-4.15]);SUN/=np.linalg.norm(SUN);LAMP=(-.5+s.X,1.079,-.74)
# ---- place every flat face in the light map
for q in s.Q:
    q['L']=(np.linalg.norm(q['eu']),np.linalg.norm(q['ev']));q['w'],q['h']=[max(2,int(np.ceil(l*q['den'])))+1 for l in q['L']]
    q['w']=min(q['w'],AW-8)
OWN=[q for q in s.Q if not q['of']]
order=sorted((i for i,q in enumerate(s.Q) if not q['of']),key=lambda i:-min(s.Q[i]['h'],s.Q[i]['w']));x=y=4;row=0
for i in order:
    q=s.Q[i];q['sw']=q['h']>q['w'];w,h=(q['h'],q['w']) if q['sw'] else (q['w'],q['h'])
    if x+w+4>AW:x=4;y+=row+4;row=0
    q['x'],q['y']=x,y;x+=w+4;row=max(row,h)
AH=int(np.ceil((y+row+4)/16)*16);print('light map',AW,AH)
pts=[]
for q in OWN:
    u,v=np.meshgrid(np.arange(q['w'])/(q['w']-1),np.arange(q['h'])/(q['h']-1));u=np.clip(u,.004,.996);v=np.clip(v,.004,.996);p=q['p']+u[...,None]*q['eu']+v[...,None]*q['ev']
    pts.append(np.concatenate([p,np.broadcast_to(q['n'],p.shape)],-1).reshape(-1,6))
nT=sum(map(len,pts))
P=np.concatenate([v['P'] for v in s.V]);Nn=np.concatenate([v['N'] for v in s.V]);C=np.concatenate([v['c'] for v in s.V]);K=np.concatenate([np.full(len(v['P']),v['k']) for v in s.V]);I=np.concatenate([np.full(len(v['P']),v['id']) for v in s.V]);UV=np.concatenate([v['uv'] for v in s.V]);G=np.concatenate([[v['g']]*len(v['P']) for v in s.V])
tri=np.concatenate(s.F)
# leaves and cloth are seen from both sides: light them from the side that faces the room's middle
two=np.concatenate([np.full(len(v['P']),v['two']) for v in s.V]);allp=np.concatenate(pts+[np.concatenate([P,Nn],1),np.concatenate([P[two],-Nn[two]],1)]).astype(np.float32)
ghost=lambda g:g.startswith('k0')
lum=lambda c:(np.asarray(c)@[.3,.59,.11])**1.6*.92
T=[]
for q in s.Q:
    if ghost(q['g']) or q['only']:continue
    a,b,c,d=q['p'],q['p']+q['eu'],q['p']+q['eu']+q['ev'],q['p']+q['ev'];l=lum(q['c']);T+=[(*a,*b,*c,l),(*a,*c,*d,l)]
keep=~np.array([ghost(G[t[0]]) for t in tri]);tk=tri[keep];T=np.concatenate([np.array(T),np.concatenate([P[tk[:,0]],P[tk[:,1]],P[tk[:,2]],lum(C[tk[:,0]])[:,None]],1)]).astype(np.float32)
f=open('/tmp/b.in','wb');f.write(np.array([*SUN,*LAMP,.082],np.float32).tobytes());f.write(np.int32(len(T)).tobytes());f.write(T.tobytes());f.write(np.int32(len(allp)).tobytes());f.write(allp.tobytes());f.close()
if not os.environ.get('REUSE'):subprocess.run(['/tmp/bake','/tmp/b.in','/tmp/b.out',str(SP)],check=True);
o=np.fromfile('/tmp/b.out',np.float32).reshape(-1,4)
print('raw medians',np.median(o,0),'95%',np.percentile(o,95,0))
def tone(o):
    ao,sk,su,la=o.T;la=la*la/(la+.045);sk=sk/(sk+.05);A=ao**.8*(.60+.62*sk);return np.stack([A,np.minimum(su*1.15,1.4),1.5*la/(la+1.0)],1)
TN=tone(o);kk=0
for q in OWN:kk+=q['w']*q['h']
G_=np.concatenate([G,G[two]]);mk=np.array([str(g).startswith('pic') for g in G_]);TN[kk:][mk,0]=.72+.28*TN[kk:][mk,0]
enc=lambda t:np.sqrt(np.clip(t/1.5,0,1))
def smooth(e,it=14):
    """vertex light: share it between neighbours, so speckle doesn't fan out along the triangles. Real shadow edges stay"""
    import scipy.sparse as sp
    key=np.concatenate([(P*2000).round(),(Nn*3).round(),I[:,None]],1);_,w=np.unique(key,axis=0,return_inverse=True);w=w.ravel();m=w.max()+1
    cnt=np.bincount(w,minlength=m)[:,None];v=np.stack([np.bincount(w,e[:,c],m) for c in range(3)],1)/cnt
    a=w[np.concatenate([tri[:,[0,1]],tri[:,[1,2]],tri[:,[2,0]]])];a=np.unique(np.sort(a[a[:,0]!=a[:,1]],1),axis=0);a=np.concatenate([a,a[:,::-1]])
    for _ in range(it):
        k=np.exp(-((v[a[:,0]]-v[a[:,1]])**2).sum(1)/.16**2);s_=np.stack([np.bincount(a[:,0],k*v[a[:,1],c],m) for c in range(3)],1);t=np.bincount(a[:,0],k,m)[:,None];v=(v+s_)/(1+t)
    return v[w]
E=enc(TN);nv0=kk;E[nv0:nv0+len(P)]=smooth(E[nv0:nv0+len(P)])
_t=np.zeros((len(P),3));_t[:]=E[nv0:nv0+len(P)];_t[two]=E[nv0+len(P):];E[nv0+len(P):]=smooth(_t)[two]
M=np.zeros((AH,AW,3),np.float32);k=0
for q in OWN:
    n=q['w']*q['h'];a=E[k:k+n].reshape(q['h'],q['w'],3);k+=n
    if min(a.shape[:2])>5:
        a=a.astype(np.float32);R_=min(26,min(a.shape[:2])//3)
        g=cv2.copyMakeBorder(a,R_,R_,R_,R_,cv2.BORDER_REFLECT_101)
        for sc,sg in((.10,3),(.07,12),(.05,16),(.04,16)):g=cv2.bilateralFilter(g,-1,sc,min(sg,R_/1.5+.5))
        a=cv2.GaussianBlur(g[R_:-R_,R_:-R_].copy(),(0,0),.9,borderType=cv2.BORDER_REPLICATE)
    elif max(a.shape[:2])>12:a=cv2.GaussianBlur(a.astype(np.float32),(0,0),sigmaX=5 if a.shape[1]>a.shape[0] else .01,sigmaY=.01 if a.shape[1]>a.shape[0] else 5,borderType=cv2.BORDER_REPLICATE)
    if min(a.shape[:2])>24:
        sg=min(7,min(a.shape[:2])/14);f=cv2.GaussianBlur(a.astype(np.float32),(0,0),sg,borderType=cv2.BORDER_REPLICATE);f2=cv2.GaussianBlur(a.astype(np.float32),(0,0),min(sg,2.5),borderType=cv2.BORDER_REPLICATE)
        # shade near an object stays put; open wall is smoothed most
        t=np.clip(np.abs(f2-f).max(-1)/.03,0,1);t=cv2.GaussianBlur(cv2.dilate(t,np.ones((2*int(sg)+1,)*2)),(0,0),sg,borderType=cv2.BORDER_REPLICATE)[...,None];t=t*t*(3-2*t);m_=f*(1-t)+f2*t;a=a.copy();a[...,0]=m_[...,0];a[...,2]=m_[...,2]
    if q['sw']:a=a.transpose(1,0,2)
    h,w=a.shape[:2];M[q['y']-2:q['y']+h+2,q['x']-2:q['x']+w+2]=cv2.copyMakeBorder(a,2,2,2,2,cv2.BORDER_REPLICATE)
# a little noise before rounding, and light compression: otherwise slow changes across a wall turn into steps and squares
cv2.imwrite(OUT+'/light.jpg',np.clip(M[...,::-1]*255+np.random.default_rng(1).random(M.shape),0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,97,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,0x111111])
# ---- one list of corners, group by group
rows=dict(p=[],n=[],c=[],lm=[],l=[],uv=[]);idx=[];grp={}
groups=list(dict.fromkeys([q['g'] for q in s.Q]+list(G)));nv=0;ni=0
Ev=E[nT:nT+len(P)].copy();Ev[two]=np.maximum(Ev[two],E[nT+len(P):])
for g in groups:
    st=ni
    for q in s.Q:
        if q['g']!=g or q['only']:continue
        B,(u0,v0,u1,v1)=(s.Q[q['of'][0]],q['of'][1:]) if q['of'] else (q,(0,0,1,1))
        for a,b in((0,0),(1,0),(1,1),(0,1)):
            rows['p'].append(q['p']+a*q['eu']+b*q['ev']);rows['n'].append([*q['n'],0]);rows['c'].append([*q['c'],q['k']/255]);u,v=(u0+a*(u1-u0))*(B['w']-1)+.5,(v0+b*(v1-v0))*(B['h']-1)+.5
            if B['sw']:u,v=v,u
            rows['lm'].append([(B['x']+u)/AW,(B['y']+v)/AH]);rows['l'].append([0,0,0,q['id']/255]);rows['uv'].append([a*q['L'][0]+q['uvo'][0],b*q['L'][1]+q['uvo'][1]])
        idx+=[nv,nv+1,nv+2,nv,nv+2,nv+3];nv+=4;ni+=6
    m=np.where(G==g)[0]
    if len(m):
        mp=np.full(len(G),-1);mp[m]=np.arange(len(m))+nv;t=mp[tri[G[tri[:,0]]==g]]
        rows['p']+=list(P[m]);rows['n']+=list(np.c_[Nn[m],np.zeros(len(m))]);rows['c']+=list(np.c_[C[m],K[m]/255]);rows['lm']+=[[0,0]]*len(m);rows['l']+=list(np.c_[Ev[m],I[m]/255]);rows['uv']+=list(UV[m]);idx+=list(t.reshape(-1));nv+=len(m);ni+=t.size
    grp[g]=[st,ni-st]
A={k:np.array(v,float) for k,v in rows.items()}
b=b''.join([(np.c_[A['p'],np.zeros(nv)]*8000).round().astype('<i2').tobytes(),(A['n']*127).round().astype('i1').tobytes(),(A['c']*255).round().astype('u1').tobytes(),(A['lm']*65535).round().astype('<u2').tobytes(),(np.clip(A['l'],0,1)*255).round().astype('u1').tobytes(),(A['uv']*2000).round().clip(-32767,32767).astype('<i2').tobytes(),np.array(idx,'<u2').tobytes()])
open(OUT+'/mesh.bin','wb').write(b);json.dump(dict(n=nv,i=ni,g=grp),open(OUT+'/room.json','w'),separators=(',',':'));print(nv,'corners',ni//3,'triangles',len(b)//1024,'KB',grp.keys())
# ---- surface detail, tiles every 1.5 m: plaster, wood grain, floorboards
D=1024;rng=np.random.default_rng(4);fy,fx=np.meshgrid(np.fft.fftfreq(D),np.fft.fftfreq(D),indexing='ij')
def nz(sx,sy):n=np.fft.ifft2(np.fft.fft2(rng.standard_normal((D,D)))*np.exp(-2*np.pi**2*((fx*sx)**2+(fy*sy)**2))).real;return n/n.std()
pl=nz(3,3)*.45+nz(1.1,1.1)*.8
wd=nz(60,1.6)*.75+nz(120,5)*.7+nz(16,.9)*.3+nz(200,30)*.4
yy,xx=np.mgrid[0:D,0:D];fl=np.zeros((D,D));B=8;bh=D//B;q=np.random.default_rng(9)
for r in range(B):
    cut=np.sort(q.choice([0,1,2,3],2,replace=False))*256+int(q.integers(0,200));band=slice(r*bh,(r+1)*bh);seg=((xx[band]-cut[0])%D)<((cut[1]-cut[0])%D)
    fl[band]=np.where(seg,q.normal(0,1.1),q.normal(0,1.1))+np.roll(wd,r*311,1)[band]*.75
    gap=(yy[band]-r*bh<3)|(np.abs((xx[band]-cut[0]+D/2)%D-D/2)<2)|(np.abs((xx[band]-cut[1]+D/2)%D-D/2)<2);fl[band]=np.where(gap,-7,fl[band])
cv2.imwrite(OUT+'/detail.jpg',np.clip(np.stack([fl*14+128,wd*26+128,pl*26+128],-1),0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,88,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,0x111111])
