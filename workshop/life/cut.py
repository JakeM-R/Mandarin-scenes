"""python3 workshop/life/cut.py: cuts out what sways from the painted places and fills the wall behind it.
Writes one sheet of pieces for each lesson, a/life<N>.webp, and where each piece goes, art.json. The places themselves aren't changed.
Each piece is [x, y, w, h in the picture, x, y in the sheet]. 'under' is the filled-in background, drawn first."""
import json,pathlib,cv2,numpy as np
from PIL import Image
H=pathlib.Path(__file__).parent;R=H.parents[1];OUT={}
im=lambda n:cv2.imread(str(R/f'a/bg{n}.jpg')).astype(np.uint8)
def shape(s,*parts):
    m=np.zeros(s[:2],np.uint8)
    for p in parts:
        if p[0]=='e':cv2.ellipse(m,(int(p[1]),int(p[2])),(int(p[3]),int(p[4])),0,0,360,255,-1,cv2.LINE_AA)
        else:cv2.fillPoly(m,[np.array(p[1],np.int32)],255,cv2.LINE_AA)
    return m
box=lambda a,b,c,d:('p',[(a,b),(c,b),(c,d),(a,d)])
grow=lambda m,n:cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*n+1,2*n+1)))
def snap(img,m,loose=5,tight=4,it=4):
    """pull a rough outline onto the painted one"""
    g=np.full(m.shape,cv2.GC_BGD,np.uint8);b=m>127;g[grow(m,loose)>127]=cv2.GC_PR_BGD;g[b]=cv2.GC_PR_FGD;g[cv2.erode(m,np.ones((2*tight+1,)*2,np.uint8))>127]=cv2.GC_FGD
    ys,xs=np.where(b);y0,y1,x0,x1=max(0,ys.min()-40),ys.max()+40,max(0,xs.min()-40),xs.max()+40
    c=g[y0:y1,x0:x1].copy();cv2.grabCut(img[y0:y1,x0:x1],c,None,np.zeros((1,65)),np.zeros((1,65)),it,cv2.GC_INIT_WITH_MASK)
    o=np.zeros_like(m);o[y0:y1,x0:x1]=np.where((c==1)|(c==3),255,0);return cv2.morphologyEx(o,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
soft=lambda m,s=.8:cv2.GaussianBlur(m,(0,0),s)
def fill(img,m,r=6):
    return cv2.inpaint(img,(m>8).astype(np.uint8),r,cv2.INPAINT_TELEA)
def sheet(n,pieces):
    """pieces: name -> (rgb picture, alpha)"""
    cut=[]
    for k,(p,a) in pieces.items():
        ys,xs=np.where(a>3);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;cut.append((k,x0,y0,np.dstack([p[y0:y1,x0:x1],a[y0:y1,x0:x1]])))
    cut.sort(key=lambda c:-c[3].shape[0]);W=max(800,max(c[3].shape[1] for c in cut)+4);x=y=2;row=0;pos={}
    for k,_,_,c in cut:
        h,w=c.shape[:2]
        if x+w+2>W:x=2;y+=row+4;row=0
        pos[k]=(x,y);x+=w+4;row=max(row,h)
    s=np.zeros((y+row+2,W,4),np.uint8)
    for k,X,Y,c in cut:
        a,b=pos[k];s[b:b+c.shape[0],a:a+c.shape[1]]=c;OUT.setdefault(n,{})[k]=[int(X),int(Y),c.shape[1],c.shape[0],a,b]
    Image.fromarray(cv2.cvtColor(s,cv2.COLOR_BGRA2RGBA)).save(H/f'a/life{n}.webp',quality=93,method=6,exact=True);print(n,s.shape,(H/f'a/life{n}.webp').stat().st_size//1024,'KB')
def under(img,m,n=4,r=6):
    g=grow(m,n);return fill(img,g,r),soft(grow(m,n+1),1.2)

# 5: the curtain only ever billows out over its own edge, so nothing behind it shows
i=im(5);c=shape(i.shape,('p',[(562,892),(635,892),(633,960),(629,991),(625,1020),(619,1046),(609,1078),(598,1101),(588,1116),(577,1132),(566,1128),(563,1000)]))
sheet(5,{'curtain':(i,soft(c,.7))})
# 8: the hanging leaves, and only the leaves: no wall or window frame may come with them
i=im(8);z=shape(i.shape,('p',[(118,18),(185,8),(200,50),(235,70),(248,180),(246,196),(232,230),(231,408),(200,408),(197,262),(148,190),(140,80)]),('p',[(174,226),(198,226),(198,263),(174,263)]))
b,g,r=[i[...,k].astype(int) for k in range(3)];lum=i.astype(int).sum(2)
leaf=((g>r*.93)&(g-b>g*.2)&(g>18)&(z>127)).astype(np.uint8)*255
# one leaf has turned yellow
yel=np.zeros_like(leaf);yel[232:262,174:197]=255;leaf[(yel>0)&(g>r*.8)&(g-b>52)]=255
k,lab,st,_=cv2.connectedComponentsWithStats(leaf);core=np.zeros_like(leaf)
for q in range(1,k):
    if st[q,4]>(12 if st[q,1]<170 else 5):core[lab==q]=255
core=cv2.morphologyEx(core,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
# their dark outline: up to 2 px round them, where it's darker than the wall behind
wall=cv2.medianBlur(i,31).astype(int).sum(2);edge=np.where((grow(core,2)>0)&(lum<wall-45),255,0).astype(np.uint8);body=cv2.bitwise_or(core,edge)
# the stems, traced by eye and then matched to the painted line
hat=cv2.morphologyEx(cv2.cvtColor(i,cv2.COLOR_BGR2GRAY),cv2.MORPH_BLACKHAT,np.ones((7,7),np.uint8));near=np.zeros_like(leaf)
for l in([(170,165),(167,190),(171,202),(176,220),(180,235)],[(203,208),(210,225),(208,243),(210,258),(208,278),(208,293),(210,315),(210,340),(211,353),(214,365),(220,385),(227,391)],[(220,385),(217,395),(214,405)]):cv2.polylines(near,[np.array(l,np.int32)],False,255,7)
stem=np.where((hat>16)&(near>0),255,0).astype(np.uint8);pale=shape(i.shape,('p',[(166,190),(204,194),(212,214),(225,218),(225,408),(204,408),(204,264),(192,246),(166,222)]));bits=np.where((hat>13)&(pale>0)&(grow(core,8)>0),255,0).astype(np.uint8);body=cv2.bitwise_or(body,cv2.bitwise_or(stem,bits))
# colour at the very edge comes from the leaf, not from what's behind it
col=fill(i,np.where((grow(body,3)>0)&(body==0),255,0).astype(np.uint8),2);m=grow(body,2);u=fill(i,m,5)
far=grow(m,3);t=i.astype(np.float32).copy();y0,y1=266,470
for x in range(184,246):
    ok=np.where(far[y0:y1,x]==0)[0]
    if len(ok)>6:
        for c in range(3):t[y0:y1,x,c]=np.interp(np.arange(y1-y0),ok,cv2.medianBlur(t[y0:y1,x,c][ok].astype(np.uint8).reshape(-1,1),9).ravel())
t[y0:y1]=cv2.GaussianBlur(t[y0:y1],(0,0),sigmaX=.01,sigmaY=5)
w=np.clip((np.arange(i.shape[0])-262)/8,0,1)[:,None,None];u=(u*(1-w)+np.where(m[...,None]>0,t,i)*w).astype(np.uint8)
# the plaster is filled from plaster only, so the window frame can't bleed into it
pl=shape(i.shape,('p',[(140,155),(160,168),(208,206),(228,216),(228,430),(204,430),(204,263),(150,220),(140,212)]));only_pl=cv2.erode(pl,np.ones((3,3),np.uint8));
f=cv2.inpaint(i[140:440,130:240],np.where((only_pl[140:440,130:240]<200)|(m[140:440,130:240]>0),255,0).astype(np.uint8),9,cv2.INPAINT_TELEA)
k=np.zeros(i.shape[:2],np.float32);k[pl>127]=1;k=cv2.GaussianBlur(k,(0,0),.8)[140:440,130:240,None];on=(m[140:440,130:240,None]>0);v0=u[140:440,130:240];u[140:440,130:240]=np.where(on,v0*(1-k)+f*k,v0).astype(np.uint8)
sheet(8,{'under':(u,soft(m,.7)),'vine':(col,soft(body,.65))})
# 9: two lamps on their cords
i=im(9);L={}
for k,x,p in(('a',239.5,(178,301)),('b',628.5,(567,691))):
    m=shape(i.shape,('p',[(x-9,208),(x+9,208),(x+17,216),(x+19,236),(x+38,247),(x+55,270),(x+62,294),(x+52,305),(x+30,312),(x,314),(x-30,312),(x-52,305),(x-62,294),(x-55,270),(x-38,247),(x-19,236),(x-17,216)]))
    L[k]=cv2.bitwise_or(snap(i,m,4,5),shape(i.shape,box(int(x-2.5),0,int(x+3.5),212)))
u,a=under(i,cv2.bitwise_or(L['a'],L['b']),4);sheet(9,{'under':(u,a),'a':(i,soft(L['a'])),'b':(i,soft(L['b']))})
# 11: the bulb, its glow, and two rails of clothes
i=im(11);bulb=cv2.bitwise_or(snap(i,shape(i.shape,('e',403,350,17,20),box(393,302,413,336)),3,4),shape(i.shape,box(401,64,405,306)));glow=shape(i.shape,('e',403,348,120,120))
sky=fill(i,shape(i.shape,('e',403,348,52,52),box(396,256,410,306)),4);sky=np.where(shape(i.shape,('e',403,348,75,75))[...,None]>127,cv2.GaussianBlur(sky,(0,0),9),sky)
rope=fill(i,grow(shape(i.shape,box(401,64,405,262)),3),4);below=(np.arange(i.shape[0])>=256)[:,None,None];ub=np.where(below,sky,rope)
um=cv2.bitwise_or(grow(shape(i.shape,box(401,64,405,306)),4),shape(i.shape,('e',403,348,56,56)));um[250:262]=np.minimum(um[250:262],grow(shape(i.shape,box(401,64,405,306)),4)[250:262])
def rail(poly,posts):
    m=snap(i,shape(i.shape,('p',poly)),4,5);m[shape(i.shape,('p',poly))==0]&=grow(shape(i.shape,('p',poly)),4)[shape(i.shape,('p',poly))==0]
    m[906:]=0
    for a,b in posts:m[:, a:b]=0
    return m
ra=rail([(12,905),(11,720),(18,690),(26,668),(38,670),(41,690),(52,668),(62,665),(68,682),(80,668),(92,668),(98,690),(108,668),(120,668),(127,690),(135,668),(148,674),(156,695),(161,668),(180,666),(188,700),(194,760),(198,830),(196,905)],[(0,10),(198,215)])
rb=rail([(588,905),(580,810),(585,770),(597,700),(603,668),(612,664),(624,671),(632,690),(640,668),(648,672),(656,690),(664,664),(672,666),(680,690),(690,662),(700,672),(708,690),(718,666),(728,670),(738,686),(748,668),(757,672),(766,690),(773,720),(776,800),(774,905)],[(777,780)])
cl=cv2.bitwise_or(ra,rb);uc=fill(i,grow(cl,3),6);uall=np.where(np.arange(i.shape[0])[:,None,None]>600,uc,ub)
# the glow is kept as light to add, so it can move with the bulb over a dark sky
gl=np.clip(i.astype(int)-ub.astype(int),0,255).astype(np.uint8);gl=cv2.GaussianBlur(np.where(grow(bulb,2)[...,None]>0,cv2.inpaint(gl,(grow(bulb,2)>0).astype(np.uint8),5,cv2.INPAINT_TELEA),gl),(0,0),2);fall=shape(i.shape,('e',403,348,54,54));fall=cv2.GaussianBlur(cv2.erode(fall,np.ones((13,13),np.uint8)),(0,0),5)
# added light has to be see-through where it's dark, or it blacks out an empty canvas
def add(g):
    m=g.max(2);return np.clip(g/np.maximum(m,1)[...,None]*255,0,255).astype(np.uint8),m.astype(np.uint8)
sheet(11,{'under':(ub,soft(um,1.5)),'underc':(uc,cv2.bitwise_and(soft(grow(cl,4),1),np.where(np.arange(i.shape[0])[:,None]<906,255,0).astype(np.uint8)+np.zeros_like(cl))),'glow':add(gl*(fall[...,None]/255)),'bulb':(i,soft(bulb)),'ra':(i,np.where(np.arange(i.shape[0])[:,None]<906,soft(ra),0).astype(np.uint8)),'rb':(i,np.where(np.arange(i.shape[0])[:,None]<906,soft(rb),0).astype(np.uint8))})
# 12: lanterns, front to back. A lantern half hidden behind another is painted in where it was hidden
i=im(12);S=i.shape;D=[('l1',77,-2,78,73,(43,57,92,122),(65,120,72,168),None),('l2',172,107,69,60,(153,150,192,211),(168,209,177,250),(171,0,44)),('l3',252,196,57,48,(236,236,269,284),(249,282,256,316),(252,18,144)),('l4',313,259,45,40,(297,294,325,333),(308,331,314,359),(311,102,218)),('l5',361,310,37,34,(345,338,369,374),(354,372,359,397),(357,207,275)),
 ('r2',768,101,71,60,(747,152,790,208),(763,206,772,247),None),('r3',735,203,57,46,(718,240,751,285),(732,283,740,315),None),('r4',712,266,49,40,(696,304,726,342),(707,340,715,370),None)]
M={};P={}
for k,x,y,a,b,t,q,c in D:
    ps=[('e',x,y,a,b),box(*t),box(*q)]
    if c:ps.append(box(int(x-a*.28),int(y-b-4),int(x+a*.28),int(y-b+8)))
    m=shape(S,*ps);sn=snap(i,m,3,4)
    # what's hidden stays the drawn shape; what shows follows the paint
    front=np.zeros_like(m)
    for j in M:front=cv2.bitwise_or(front,M[j])
    m=np.where(grow(front,3)>0,m,cv2.bitwise_or(sn,shape(S,box(*q))));
    if c:m=cv2.bitwise_or(m,shape(S,box(c[0]-1,c[1],c[0]+2,c[2])))
    f=grow(front,3);f[m==0]=0;col=fill(i,f,5) if f.any() else i;M[k]=m;P[k]=(col,soft(m))
al=np.zeros(S[:2],np.uint8)
for m in M.values():al=cv2.bitwise_or(al,m)
# the lanterns behind r4 stay still, so the fill keeps clear of them
u,a=under(i,al,4);sheet(12,{'under':(u,a),**P})
(H/'art.json').write_text(json.dumps(OUT))
import shutil
for n in OUT:shutil.copy(H/f'a/life{n}.webp',R/f'a/life{n}.webp')
# a look at each fill, and each piece put back
for n in(8,9,11,12):
    s=np.array(Image.open(H/f'a/life{n}.webp'));b=cv2.cvtColor(im(n),cv2.COLOR_BGR2RGB).astype(float);o=[b.copy()]
    for k,(x,y,w,h,a,c) in OUT[n].items():
        p=s[c:c+h,a:a+w].astype(float);al=p[...,3:]/255
        if k.startswith('under'):b[y:y+h,x:x+w]=b[y:y+h,x:x+w]*(1-al)+p[...,:3]*al
    o.append(b.copy())
    for k in sorted([k for k in OUT[n] if not k.startswith('under')],reverse=True):
        x,y,w,h,a,c=OUT[n][k];p=s[c:c+h,a:a+w].astype(float);al=p[...,3:]/255;t=b[y:y+h,x:x+w];b[y:y+h,x:x+w]=np.minimum(255,t+p[...,:3]*al) if k=='glow' else t*(1-al)+p[...,:3]*al
    o.append(b);Image.fromarray(np.hstack(o).clip(0,255).astype(np.uint8)[:920]).save(f'/tmp/v/k{n}.png')
