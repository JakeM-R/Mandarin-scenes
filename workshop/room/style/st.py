import cv2,numpy as np,json,sys
from v import view
W,H=1000,1500;I=lambda n:cv2.imread(n+'.png')
P=json.load(open('proj.json'));KN=json.load(open('kinds.json'));Y,X=np.mgrid[0:H,0:W].astype(np.float32)
B={n:I(n) for n in('alb','sun','lamp','nor','dep','id','kind')}
dn=lambda a:cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA)
F=lambda a:a.astype(np.float32)/255
kind=np.rint(B['kind'][...,2]/12).astype(int)-1;K=lambda *n:dn(np.isin(kind,[KN.index(x) for x in n]).astype(np.float32))
G=lambda a,s:cv2.GaussianBlur(a,(0,0),s);ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def noise(s,sd):
    r=np.random.default_rng(sd);n=r.standard_normal((max(2,int(H/s)),max(2,int(W/s)))).astype(np.float32);return cv2.resize(n,(W,H),interpolation=cv2.INTER_CUBIC)
fbm=lambda s,sd:sum(noise(s/2**i,sd+i)*.5**i for i in range(4))
glass=K('glass')[...,None];alb=F(dn(B['alb']));k5=np.ones((7,7),np.uint8);B['sun']=cv2.morphologyEx(B['sun'],cv2.MORPH_OPEN,k5);sunH=F(B['sun'][...,0]);lampH=F(B['lamp'][...,0]);sun=dn(sunH);lamp=dn(lampH);ab=K('bulb')
nor=F(dn(B['nor']))*2-1;ny=nor[...,1];nx=nor[...,2]
dep=(B['dep'][...,2].astype(np.float32)+B['dep'][...,1]/255.)/255*5;d1=dn(dep)
def ao(s): return np.clip(1-np.clip((d1-G(d1,s))*3.2,0,.5)*1.0,.45,1)
AO=np.minimum(ao(16),ao(40)*.5+.5);AO=np.where(glass[...,0]>.5,1,AO)
# outline masks at 2x, so lines have one even weight
def edges(w,rag=0):
    i=(B['id'][...,1].astype(int)*256+B['id'][...,0]);e=np.zeros(i.shape,np.uint8);e[:,1:]|=(i[:,1:]!=i[:,:-1]);e[1:]|=(i[1:]!=i[:-1])
    kk=kind;gl=(kk==KN.index('glass'));nn=F(B['nor']);dd=np.zeros(i.shape,np.float32);dd[:,1:]=np.abs(nn[:,1:]-nn[:,:-1]).max(2);dd[1:]=np.maximum(dd[1:],np.abs(nn[1:]-nn[:-1]).max(2));e|=(dd>.2)
    wl=(kk==KN.index('wall'));wd=np.zeros(i.shape,bool);wd[:,1:]=wl[:,1:]&wl[:,:-1];wd[1:]|=wl[1:]&wl[:-1];nw=dd<.2;e[wd&nw]=0
    e=cv2.dilate(e,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(w,w))).astype(np.float32)
    if rag:
        n1=cv2.resize(noise(26,5),(2*W,2*H));n2=cv2.resize(noise(26,6),(2*W,2*H));yy,xx=np.mgrid[0:2*H,0:2*W].astype(np.float32);e=cv2.remap(e,xx+n1*rag,yy+n2*rag,cv2.INTER_LINEAR)
    return np.clip(dn(e),0,1)
from PIL import Image,ImageDraw,ImageFont
SF='/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'
def page(im,ink):
    # characters written on the open notebook, warped to the page
    m=Image.new('L',(800,540));d=ImageDraw.Draw(m);f=ImageFont.truetype(SF,92,index=2);g=ImageFont.truetype(SF,40,index=2)
    for t,p,x,y in(('你好','nǐ hǎo',70,60),('我叫','wǒ jiào',70,290),('什么','shénme',470,60),('名字','míngzi',470,290)): d.text((x,y),t,font=f,fill=255);d.text((x+4,y+125),p,font=g,fill=255)
    pg=(K('pageL')+K('pageR')>.5).astype(np.uint8);ys,xs=np.where(pg);pts=np.stack([xs,ys],1);s_=pts.sum(1);q=pts@[1,-1];c=np.float32([pts[s_.argmin()],pts[q.argmax()],pts[s_.argmax()],pts[q.argmin()]])
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[800,0],[800,540],[0,540]]),c);t=F(cv2.warpPerspective(np.array(m),M,(W,H),flags=cv2.INTER_AREA))*pg
    return im*(1-t[...,None]*.85)+ink*t[...,None]*.85
def ghosts(im,col,a=.75,w=2):
    # keepsakes still to earn: cat on the sill, bowl on the shelf, tag on the hook, clock on the wall
    l=np.zeros((H*2,W*2),np.uint8);D=lambda pts,cl=False:cv2.polylines(l,[np.int32(np.array(pts)*2)],cl,255,w*2-1,cv2.LINE_AA)
    a0,b0,t0=np.array(P['sill']);cx,cy=(a0[0]+b0[0])/2-10,a0[1]-2;q=.5
    def cr(p,n=14):
        p=np.array(p,float);p=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]);o=[]
        for i in range(1,len(p)-2):
            for t in np.linspace(0,1,n,endpoint=False): o.append(.5*(2*p[i]+(p[i+1]-p[i-1])*t+(2*p[i-1]-5*p[i]+4*p[i+1]-p[i+2])*t*t+(3*p[i]-p[i-1]-3*p[i+1]+p[i+2])*t**3))
        return np.array(o+[p[-2]])
    cat=[(-46,0),(-54,-40),(-34,-88),(-24,-104),(-32,-128),(-31,-158),(-14,-143),(6,-143),(22,-159),(24,-128),(16,-104),(34,-70),(42,-30),(40,0)]
    S_=1.05;D(cr(cat)*S_+[cx,cy]);D(cr([(40,-3),(74,-8),(92,-34),(84,-58)])*S_+[cx,cy]);D(np.array([(-46,0),(40,0)])*S_+[cx,cy])
    s=np.array(P['shelf'][2]);x,y=s[0],s[1]-2;D([(x-48+96*t,y-44) for t in(0,1)]);D(cr([(x-48,y-44),(x-38,y-14),(x-16,y),(x+16,y),(x+38,y-14),(x+48,y-44)]))
    x,y=P['hook'][1];D([(x-5,y),(x-13,y+42)]);D([(x-28,y+42),(x+2,y+45),(x+2,y+112),(x-28,y+108)],True);D([(x-13+5*np.cos(t),y+54+5*np.sin(t)) for t in np.linspace(0,6.3,14)],True)
    g=F(cv2.resize(l,(W,H),interpolation=cv2.INTER_AREA));dash=.45+.55*(np.sin((X+Y)*.42)>-.35);g=g*dash
    return im*(1-(g*a)[...,None])+col*(g*a)[...,None]
def redcard(im,flat=False):
    k=K('card');im=im*(1-k[...,None])+np.float32([.80,.90,.96])*k[...,None];gl=G(k,26)*1.5+G(k,9)*.5;gl=np.clip(gl*(1-k),0,1)
    r=np.float32([.16,.17,.86]);im=im*(1-gl[...,None]*.8)+r*gl[...,None]*.8
    e=np.clip(cv2.dilate(k,np.ones((9,9)))-cv2.erode(k,np.ones((5,5))),0,1)[...,None];return im*(1-e)+np.float32([.22,.20,.85])*e
def grade(a,warm,cool): return a
_b=np.argwhere(ab>.4).mean(0);LR=np.hypot(X-_b[1],(Y-_b[0]));WL=K('wall','fr','curt');
cW=np.float32([.62,.84,1.12]);cL=np.float32([.42,.74,1.10]);cS=np.float32([.80,.60,.56])
def pool(im,rs):
    for r in rs: m=(WL*(Y<1190)*ss(r+1.5,r-1.5,LR))[...,None];im=im*(1-m)+np.clip(im*np.float32([.86,1.12,1.34]),0,1)*m
    return im
def cel(vn):
    e=edges(3);v=view(vn,P['win'],'2c2336')
    s=dn((sunH>.06).astype(np.float32));l=dn((lampH>.17).astype(np.float32));l2=dn((lampH>.55).astype(np.float32))
    turn=(ny<-.3)|(nx>.72);turn=G(turn.astype(np.float32),.8)
    base=alb*cS*(1-.22*turn)[...,None]
    im=base*(1-l[...,None])+alb*(np.float32([.56,.72,.86]))*l[...,None]
    im=im*(1-l2[...,None]*.6)+alb*np.float32([.62,.88,1.08])*l2[...,None]*.6
    im=im*(1-s[...,None])+np.clip(alb*np.float32([.76,1.0,1.26])*1.08,0,1)*s[...,None]
    im=pool(im,(190,330));im=np.where(ab[...,None]>.5,np.float32([.78,.94,1]),im)
    im=page(im*(1-glass)+v*glass,np.float32([.26,.17,.16]));im=ghosts(im,np.float32([.82,.90,.95]));im=redcard(im)
    im=im*(1-e[...,None]*.93)+np.float32([.14,.10,.11])*e[...,None]*.93
    return im+(.006*noise(1.5,2))[...,None]
def wood():
    m=K('wood','o');k=K('wood');g=np.sin((Y*1.0+16*fbm(180,3)+X*.02)*.55)*.5+noise(2.4,8)*.2;g2=cv2.GaussianBlur(noise(3,9),(0,0),sigmaX=26,sigmaY=.9)*3
    return k*(g*.03+g2*.10)
def film(vn):
    v=view(vn,P['win'],None);v=G(v,1.0)*(1+.014*fbm(60,14))[...,None]
    e=edges(2);sF=np.clip(G(sun,2.4)*2.6,0,1);l=np.clip(lamp*1.25,0,1.3)
    tex=1+.014*fbm(190,21)+.012*fbm(22,24)+wood()
    a=alb*tex[...,None]
    amb=np.float32([.66,.50,.46])*(1+.16*np.clip(ny,0,1))[...,None]*(.82+.18*ss(1500,300,Y))[...,None]
    im=a*(amb*AO[...,None]+l[...,None]*np.float32([.36,.66,1.0])*.92+sF[...,None]*np.float32([.42,.66,.98])*.85)
    im=im+(a*np.float32([.30,.60,.98])*1.15)*(WL*np.exp(-(LR/330)**1.6)*(1-np.clip(lamp*2,0,.8)))[...,None]
    im+=(np.exp(-((X-P['win'][0][0]-360)**2/2/330**2+(Y-560)**2/2/420**2))*.05)[...,None]*np.float32([.75,.68,1.0])
    bl=ab[...,None];im=im*(1-bl)+np.float32([.72,.93,1.0])*bl;im+=(G(ab,14)*.9+G(ab,60)*2.2)[...,None]*np.float32([.28,.55,.85])*.8
    im=im/(1+im*.12)*1.08;im=im*(1-glass)+v*glass
    im=page(im,np.float32([.30,.20,.20]));im=ghosts(im,np.float32([.80,.88,.96]),.7);im=redcard(im)
    lc=im*.30+np.float32([.05,.03,.045]);im=im*(1-e[...,None]*.82)+lc*e[...,None]*.82
    return im*(1+.014*noise(1.7,2)+.010*noise(4,3))[...,None]
def flat(vn):
    v=view(vn,P['win'],None);s=dn((sunH>.06).astype(np.float32));l=dn((lampH>.24).astype(np.float32))
    a=alb.copy();mu=a.mean(2,keepdims=True);a=np.clip(mu+(a-mu)*1.25,0,1)
    turn=G(((ny<-.3)|(nx>.6)).astype(np.float32),.7)[...,None]
    im=a*np.float32([.84,.70,.68])*(1-.2*turn);im=im*(1-l[...,None])+a*np.float32([.68,.88,1.04])*l[...,None];im=im*(1-s[...,None])+np.clip(a*np.float32([.82,1.06,1.3]),0,1)*s[...,None]
    im=pool(im,(170,280,410));im=im*(AO*.5+.5)[...,None];im=np.where(ab[...,None]>.5,np.float32([.78,.94,1]),im);im=im*(1-glass)+v*glass
    im=page(im,np.float32([.32,.20,.18]));im=ghosts(im,np.float32([.86,.92,.97]),.85,3);im=redcard(im)
    gr=noise(1.4,31)*.022+noise(3,32)*.014;return im*(1+gr[...,None])
def wash(vn):
    v=view(vn,P['win'],None);v=1-(1-v)*.78;e=edges(4,1.1)*np.clip(.8+.35*noise(22,41),.25,1.1)
    s=dn((sunH>.06).astype(np.float32));l=np.clip(G(lamp,3)*1.5,0,1)
    a=alb*(1-.25*(1-l))[...,None]*np.float32([.95,.86,.86]);a=a*(1-s[...,None])+np.clip(a*np.float32([.9,1.2,1.42]),0,1)*s[...,None];a=a*(AO*.6+.4)[...,None];mu=a.mean(2,keepdims=True);a=np.clip(mu+(a-mu)*1.35,0,1)**.62;a=np.clip(a+(WL*(Y<1190)*np.exp(-(LR/330)**1.6))[...,None]*np.float32([-.12,.03,.14]),0,1);a=a*(1-glass)+v*glass
    n1,n2=fbm(70,51)*1.6,fbm(70,55)*1.6;a=cv2.remap(a,X+n1,Y+n2,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    blo=fbm(120,61);den=np.clip(.86+.055*blo+.03*fbm(16,66),.6,1);eg=np.abs(a-G(a,7)).mean(2);den=np.clip(den+G(eg,1)*1.4,0,1)
    pa=np.float32([.86,.92,.95])*(1+.018*noise(2,71)+.014*noise(6,72))[...,None];vg=ss(2,46,np.minimum(np.minimum(X,W-X),np.minimum(Y,H-Y))+9*fbm(70,81));den*=vg
    im=pa*(1-den[...,None]*(1-a));im=np.where(ab[...,None]>.5,pa,im)
    im=page(im,np.float32([.25,.17,.16]));im=ghosts(im,np.float32([.45,.35,.36]),.6);im=redcard(im)
    e=e*np.clip(vg*1.4,0,1);return im*(1-e[...,None]*.88)+np.float32([.17,.13,.13])*e[...,None]*.88
S=dict(cel=cel,film=film,flat=flat,wash=wash)
def man(im,soft):
    b=cv2.imread('/home/claude/r4/body.png',-1).astype(np.float32)/255;sc=1.02;w,h=int(b.shape[1]*sc),int(b.shape[0]*sc);b=cv2.resize(b,(w,h),interpolation=cv2.INTER_AREA);x0,y0=640-w//2,H-h+int(60*sc)
    a=np.zeros((H,W,4),np.float32);sx0,sx1=max(0,x0),min(W,x0+w);sy1=min(H,y0+h);a[y0:sy1,sx0:sx1]=b[:sy1-y0,sx0-x0:sx1-x0]
    c=a[...,:3];return im*(1-a[...,3:])+c*a[...,3:]
if __name__=='__main__':
    sv=lambda n,im:cv2.imwrite(n+'.jpg',(np.clip(im,0,1)*255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,92])
    a=[]
    for n,f in S.items(): im=np.clip(f('lanes'),0,1);sv('s-'+n,im);m=man(im,0);sv('m-'+n,m);a+=[im] if n in('flat','wash') else [];a.append(m)
    c=[]
    for q in('suburbia','city','farmland'): im=film(q);sv('v-'+q,im);c.append(im)
    z=lambda L:(np.clip(np.hstack([cv2.resize(o,(330,495),interpolation=3) for o in L]),0,1)*255).astype(np.uint8)
    cv2.imwrite('t.png',z(a));cv2.imwrite('t2.png',z(c))
