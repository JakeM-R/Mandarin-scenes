"""Lessons 7, 10 and 11: the places. Makes a/bg7.jpg, bg10.jpg, bg11.jpg, and the tables drawn over the person: a/front7.png, front10.png, front11.png.
Then Li Ming in early light: a/lm-*.png, from the pictures he already has. Run from anywhere."""
import cv2,pathlib,numpy as np
H=pathlib.Path(__file__).resolve().parent;OUT=H.parent.parent/'a';f32=np.float32;W,HH,BACK=780,1688,1180
yy,xx=np.mgrid[:HH,:W].astype(f32);ss=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1))
def back_edge(im,lo,hi,x0,x1):       # the row where the table top starts, from the strongest change in the middle of the picture
    g=cv2.GaussianBlur(im,(0,0),1.2)[:,x0:x1].mean(1);d=np.abs(g[lo+3:hi+3]-g[lo-3:hi-3]).sum(1);return lo+int(d.argmax())
def place(n,src,lo,hi,x0,x1,top):
    im=cv2.imread(str(H/src));h,w=im.shape[:2];B=back_edge(im,lo,hi,x0,x1);K=W/w;X=xx/K+(1/K-1)/2;Y=(yy-BACK)/K+B;p=im.astype(f32)
    o=cv2.remap(cv2.GaussianBlur(p,(0,0),.5),X,np.clip(Y,0,h-1),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    row=cv2.GaussianBlur(p[2:26].mean(0,keepdims=True),(0,0),top[0])[0];e=cv2.remap(np.repeat(row[None],3,0),X,np.ones_like(X),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    t=np.clip(-Y/(B*.5),0,1)[...,None];e=e*(1-t)+(e*top[1]+f32(top[2]))*t;e+=cv2.GaussianBlur(np.random.default_rng(n).normal(0,1,(HH,W,1)).astype(f32),(0,0),.7)[...,None]*2.2
    q=np.clip(Y/30,0,1)[...,None];o=(e*(1-q)+o*q).clip(0,255);print(n,'back edge',B,'of',h,'picture starts at',round(BACK-B*K));cv2.imwrite(str(OUT/f'bg{n}.jpg'),o.round().astype(np.uint8),[1,90]);return im,o,B,X,Y
def front(n,o,A):cv2.imwrite(str(OUT/f'front{n}.png'),np.dstack([np.where(A[...,None]>0,o,0),A*255]).round().clip(0,255).astype(np.uint8))
line=lambda Y,B:np.clip((Y-B)*.72+1.6,0,1)      # keeps the dark line along the back edge
# ---- 7: the market by day. The crates, fruit and leaves stand higher than the table, so they go over her too
im,o,B,X,Y=place(7,'l7-market.webp',1120,1230,430,650,(22,.72,(2,2,6)))
gc=np.full(im.shape[:2],cv2.GC_BGD,np.uint8);gc[B-2:]=cv2.GC_FGD
def poly(pts,v):cv2.fillPoly(gc,[np.int32(pts)],v)
poly([(0,985),(110,985),(240,1035),(330,1085),(395,1135),(395,B),(0,B)],cv2.GC_PR_BGD);poly([(690,B),(685,1130),(740,1080),(800,1050),(900,1045),(960,985),(1088,985),(1088,B)],cv2.GC_PR_BGD)
poly([(0,1120),(60,1085),(200,1070),(290,1085),(350,1135),(376,1165),(376,B),(0,B)],cv2.GC_PR_FGD);poly([(702,B),(706,1160),(740,1125),(800,1088),(930,1075),(1088,1110),(1088,B)],cv2.GC_PR_FGD)
poly([(0,1180),(20,1150),(80,1110),(200,1095),(280,1110),(340,1150),(350,B),(0,B)],cv2.GC_FGD);poly([(730,B),(735,1150),(790,1118),(920,1108),(1088,1140),(1088,B)],cv2.GC_FGD)
cv2.grabCut(im,gc,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK);g=((gc==1)|(gc==3)).astype(np.uint8);g[B:]=1
n_,lab,st,_=cv2.connectedComponentsWithStats(g);g=(lab==lab[B+50,500]).astype(np.uint8);inv=1-g;n_,lab,st,_=cv2.connectedComponentsWithStats(inv)
for i in range(1,n_):
    if st[i][4]<60:g[lab==i]=1
g=cv2.morphologyEx(g,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(3,3)))
for x0,y0,x1,y1 in((805,1071,807,1086),(860,1061,865,1075),(915,1061,920,1075),(983,1070,987,1085),(733,1112,734,1123),(768,1096,774,1106),(1072,1106,1073,1122)):cv2.line(g,(x0,y0),(x1,y1),1,5)    # pear stems
b_,g_,r_=[cv2.GaussianBlur(im,(0,0),.8)[...,i].astype(int) for i in range(3)];leaf=((2*g_-r_-b_>np.where(np.arange(im.shape[1])<500,30,13))&(g_>r_-9)).astype(np.uint8);z=np.zeros_like(leaf);z[993:1150,:250]=1;z[990:1130,948:]=1;leaf*=z
leaf=cv2.morphologyEx(leaf,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(7,7)));n_,lab,st,_=cv2.connectedComponentsWithStats(leaf)
for i in range(1,n_):
    if st[i][4]>60:g[cv2.dilate((lab==i).astype(np.uint8),np.ones((3,3)))>0]=1
cv2.polylines(g,[np.int32([(1014,1022),(1031,1041),(1062,1058)]),np.int32([(1033,1040),(1032,1015)]),np.int32([(1031,1041),(1000,1052)])],False,1,3)
n_,lab,st,_=cv2.connectedComponentsWithStats(1-g)
for i in range(1,n_):
    if st[i][4]<130:g[lab==i]=1
g[1060:B,:130]=1
A=np.clip(cv2.remap(cv2.GaussianBlur(g.astype(f32),(0,0),1.1),X,np.clip(Y,0,im.shape[0]-1),cv2.INTER_LINEAR)*1.5-.25,0,1);front(7,o,np.where(Y>B+4,1,A))
# ---- 10: breakfast in the early sun
im,o,B,X,Y=place(10,'l10-breakfast-stall.webp',1020,1090,100,520,(60,.80,(18,4,0)));front(10,o,line(Y,B))
# ---- 11: the same market at night. The clothes rails are behind the table
im,o,B,X,Y=place(11,'l11-night-market.webp',1310,1360,330,820,(22,.62,(2,1,4)));front(11,o,line(Y,B))
# ---- Li Ming, relit: his own pictures have the airport's evening light baked in
y9,x9=np.mgrid[:910,:780].astype(f32);t=ss((x9-120)/430)[...,None];gain=f32([1.12,1.17,1.16])*(1-t)+f32([1.20,1.20,1.20])*t
def early(i,x,y):
    h,w=i.shape[:2];g=gain[y:y+h,x:x+w];p=i[...,:3].astype(f32);o=p*g;lum=p.mean(2,keepdims=True)/255;return np.dstack([(o+f32([10,14,18])*lum*(1-t[y:y+h,x:x+w])).clip(0,255),i[...,3:]]).round().astype(np.uint8)
for n,x,y in(('body',0,0),('eyes1',276,143),('eyes4',276,143),('eyes5',276,143),('mouth2',334,321),('mouth3',334,321),('mouth4',334,321),('mouth5',334,321)):cv2.imwrite(str(OUT/f'lm-{n}.png'),early(cv2.imread(str(OUT/f'{n}.png'),-1),x,y))
