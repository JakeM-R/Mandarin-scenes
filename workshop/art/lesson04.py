"""Lesson 4's places, from l4-rank.jpg, l4-china.jpg and l4-hello.jpg (Grok, 30 December).
Makes a/bg4.jpg (taxi rank), a/bg4b.jpg (China Hotel), a/bg4c.jpg (Hello Hotel), 780 x 1688, and the front taxi for each hotel,
a/taxi4b.png and a/taxi4c.png: clear pictures the same size as the background, laid straight over it, behind the driver.
Coordinates are in the 720-wide originals. Needs Noto CJK fonts."""
import cv2,glob,pathlib,numpy as np
from PIL import Image,ImageDraw,ImageFont
D=pathlib.Path(__file__).resolve().parent;A=D.parent.parent/'a';f32=np.float32;S=3
font=lambda n:glob.glob(f'/usr/share/fonts/**/{n}',recursive=True)[0]
SANS,SERIF=font('NotoSansCJK-Bold.ttc'),font('NotoSerifCJK-Bold.ttc')
load=lambda n:cv2.resize(cv2.imread(str(D/n)),None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC).astype(f32)
def mask(im,pts,soft=0):
    m=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(m,[np.int32(f32(pts)*S)],255);m=m.astype(f32)/255
    return cv2.GaussianBlur(m,(0,0),soft) if soft else m
def mix(im,new,a):a=a[...,None];return im*(1-a)+new*a
def letters(im,s,quad,w,h,size,gap,col,fn,soft=.9,al=1):          # s written flat on a w x h board, then laid on quad
    L=Image.new('L',(w,h));d=ImageDraw.Draw(L);f=ImageFont.truetype(fn,size,index=2)
    for i,c in enumerate(s):d.text((w/2+(i-(len(s)-1)/2)*gap,h/2),c,font=f,fill=255,anchor='mm')
    T=cv2.getPerspectiveTransform(f32([(0,0),(w,0),(w,h),(0,h)]),f32(quad)*S)
    t=cv2.warpPerspective(np.array(L),T,(im.shape[1],im.shape[0]),flags=cv2.INTER_AREA).astype(f32)/255
    return mix(im,f32(col),cv2.GaussianBlur(t,(0,0),soft)*al)
def ground(im,vx,vy,seam,s=.5,dark=.93):                           # carry the ground on below seam: its lines all run to (vx,vy)
    h=im.shape[0];H=int(1700*S);o=np.zeros((H,im.shape[1],3),f32);o[:h]=im;yy,xx=np.mgrid[:H,:im.shape[1]].astype(f32);y0=seam
    while y0<1700:
        y1=min(1700,vy+(y0-14-vy)/s);p=cv2.remap(o,vx*S+(xx-vx*S)*s,vy*S+(yy-vy*S)*s,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        r=slice(int((y0-24)*S),int((y0-4)*S));m=lambda i:cv2.GaussianBlur(i[r].mean(0,keepdims=True),(0,0),25*S)   # same light either side of the join
        p=p*(m(o).mean(2,keepdims=True)/np.maximum(m(p).mean(2,keepdims=True),4)).clip(.3,1.3)*(dark**np.clip((yy/S-y0)/60,0,9))[...,None]
        a=np.clip((yy/S-(y0-14))/14,0,1)*(yy/S<y1);a=a*a*(3-2*a);o=mix(o,p,a);y0=y1
    return o
def save(im,cut,to):                                                # cut: how much comes off the top, so the far end of the street sits at one height
    o=im[int(cut*S):int((cut+1688*720/780)*S)];o=cv2.resize(o,(780,1688),interpolation=cv2.INTER_AREA)
    if to.endswith('png'):cv2.imwrite(str(A/to),o.clip(0,255).astype(np.uint8))
    else:cv2.imwrite(str(A/to),o.clip(0,255).astype(np.uint8),[1,90])
# ---- taxi rank
R=load('l4-rank.jpg')
R=mix(R,f32([112,150,186]),mask(R,[(543.5,622.8),(558.5,622.8),(559.8,628.6),(542.2,628.6)],1.5))
R=letters(R,'出租',[(541,620.5),(561,620.5),(561,630),(541,630)],200,95,80,86,(30,34,140),SANS,.8)
for x0,y0,x1,y1 in((486,618,500,624),(455,617,463,621)):R=mix(R,cv2.GaussianBlur(R,(0,0),4),mask(R,[(x0,y0),(x1,y0),(x1,y1),(x0,y1)],2))
R=mix(R,np.roll(R,-9*S,1),mask(R,[(575,694),(583,694),(583,702),(575,702)],1.5))       # grille badge
save(ground(R,398,622,1180),46,'bg4.jpg')
# ---- the front taxi, cut out
P=[(425,360),(440,325),(476,306),(520,225),(555,180),(605,156),(640,150),(735,144),(747,108),(760,93),(865,93),(884,108),(891,144),(1000,160),(1045,190),(1100,285),(1134,352),(1150,330),(1190,328),(1200,350),(1190,380),(1158,386),(1215,440),(1262,498),(1280,512),(1282,590),(1297,602),(1297,680),(1280,725),(1255,741),(1245,795),(1225,804),(1155,804),(1140,780),(1130,742),(680,742),(672,790),(655,804),(595,804),(575,780),(565,682),(520,644),(512,668),(460,670),(440,640),(432,560),(435,460),(425,400)]
P=[(415+x/6,605+y/6) for x,y in P];tm=mask(R,P,1.6)
def taxi(size,cx,by,dim,to,cut,warm=1.):                             # by: where its front wheels stand
    k=size;M=f32([[k,0,(cx-552*k)*S],[0,k,(by-739*k)*S]]);sz=(720*S,1700*S);W=lambda i:cv2.warpAffine(i,M,sz,flags=cv2.INTER_CUBIC)
    a=W(tm).clip(0,1);t=W(R);lum=t.max(2);glow=np.clip((lum-150)/60,0,1)[...,None];t=t*(dim+(1-dim)*glow)
    q=lambda x,y:(cx+(x-552)*k,by+(y-739)*k);z=np.zeros((1700*S,720*S,3),f32)
    sh=mask(z,[q(486,712),q(512,742),q(545,752),q(634,750),q(640,738),q(630,724),q(500,700)],4*k*S)*.8
    lt=np.zeros(z.shape[:2],f32);yy,xx=np.mgrid[:z.shape[0],:z.shape[1]].astype(f32)/S     # headlights on wet ground
    for x in(539,615):
        px,py=q(x,756);lt+=np.exp(-((xx-px)/(6*k))**2)*np.clip((yy-py+8*k)/(16*k),0,1)*np.exp(-np.clip(yy-py,0,None)/(42*k))*.42*warm
    al=1-(1-sh)*(1-lt.clip(0,1));c=(f32([30,14,10])*(sh*(1-lt))[...,None]+f32([96,168,240])*lt[...,None])/np.maximum(al,1e-3)[...,None]
    oa=a+al*(1-a);c=(t*a[...,None]+c*(al*(1-a))[...,None])/np.maximum(oa,1e-3)[...,None]
    o=np.dstack([c*oa[...,None],oa*255])                             # shrink with colour already weighted, or the edge goes grey
    o=o[int(cut*S):int((cut+1688*720/780)*S)];o=cv2.resize(o,(780,1688),interpolation=cv2.INTER_AREA);q=np.maximum(o[...,3:]/255,1e-3);o[...,:3]/=q
    o[o[...,3]<2]=0;cv2.imwrite(str(A/to),o.clip(0,255).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,9])
# ---- China Hotel
C=load('l4-china.jpg');inner=[(80+x/7,480+y/7) for x,y in((380,168),(905,326),(788,546),(276,424))]
m=np.zeros(C.shape[:2],np.uint8);cv2.fillPoly(m,[np.int32(f32([(80+x/7,480+y/7) for x,y in((372,235),(835,345),(775,485),(318,385))])*S)],255)
dark=((C.max(2)<70)&(m>0)).astype(np.uint8)*255;dark=cv2.dilate(dark,np.ones((9,9),np.uint8))&m
q=cv2.inpaint(C.clip(0,255).astype(np.uint8),dark,9,cv2.INPAINT_TELEA).astype(f32);C=mix(C,cv2.GaussianBlur(q,(0,0),3),cv2.GaussianBlur(dark.astype(f32)/255,(0,0),1.5))
C=letters(C,'中国饭店',inner,560,262,128,132,(96,170,226),SERIF,.9,.95)
save(ground(C,370,690,1200),92,'bg4b.jpg');taxi(1.22,533,872,.82,'taxi4b.png',92,.8)
# ---- Hello Hotel
G=load('l4-hello.jpg');# its bottom strip is plain: keep that, take off the generator mark, and carry the paving lines straight on
H=int(1700*S);G=np.vstack([G,np.repeat(G[-1:],H-G.shape[0],0)]);yy,xx=np.mgrid[:H,:G.shape[1]].astype(f32)/S
q=cv2.GaussianBlur(np.repeat(G[int(1180*S):int(1232*S)].mean(0,keepdims=True),3,0),(0,0),60)[1:2];n=cv2.GaussianBlur(np.random.default_rng(2).normal(0,1.6,G.shape[:2]),(0,0),1.5)[...,None]*2
G=mix(G,q+n,np.clip((yy-1205)/30,0,1))
z=np.zeros(G.shape[:2],np.uint8);cv2.polylines(z,[np.int32(f32([(-2,949.7),(35,954),(110,964.5),(262,979),(400,991.5),(500,999),(566,1003)])*S)],False,255,int(4.5*S))   # a stray second line just above the strip
for a,b in(((170,970),(156,985)),((339,985),(327,995))):cv2.line(z,tuple(int(v*S) for v in a),tuple(int(v*S) for v in b),255,5*S)
t=cv2.inpaint(G.clip(0,255).astype(np.uint8),z,9,cv2.INPAINT_TELEA).astype(f32);G=mix(G,t+n,cv2.GaussianBlur(z.astype(f32)/255,(0,0),1.5))
flat=(yy>975.5+xx*.049)*(xx<656+(yy-1008)*.63);flat=cv2.GaussianBlur(flat.astype(f32),(0,0),1.5);G=mix(G,G*f32([1.02,.93,.8]),flat)         # as blue as the slabs above it
L=np.zeros((H,G.shape[1]),np.uint8);ln=lambda a,b,w:cv2.line(L,tuple(int(v*S*16) for v in a),tuple(int(v*S*16) for v in b),255,int(round(w*S)),cv2.LINE_AA,4)
ln((302,920),(-10,1429),1.4);ln((35.5,954.5),(7,974.5),1.);ln((406,970),(402,997.5),1.2);ln((571,966),(586,1004.5),1.1);ln((654,1006),(728,1123.5),1.3);ln((656.5,1006),(730.5,1123.5),1.0)      # the long joint and the kerb's inner edge
cv2.polylines(L,[np.int32(f32([(0,975),(240,987.5),(400,997.5),(585,1005),(720,1011)])*S)],False,255,int(1.2*S),cv2.LINE_AA);ln((0,1062),(711,1098),1.4);ln((0,1187),(720,1226),1.5);ln((478,1000),(484,1086.5),1.3);ln((366,1080.5),(352,1206),1.4);ln((628,1094),(690,1224.5),1.4)
G=mix(G,f32([38,20,14]),cv2.GaussianBlur(L.astype(f32)/255,(0,0),.9)*.88)
G=G[:,::-1].copy();G=letters(G,'你好饭店',[(425,393),(634,264),(634,343),(425,448)],900,215,165,212,(30,24,46),SANS,1.)     # mirrored, so the road is on the left and the nearest lane runs away from you
save(G,65,'bg4c.jpg')
# ---- the taxi there, worked out unmirrored, then flipped. a/taxi4c.png: beside you, only its front half in the picture.
# a/taxi4c-away.png: the whole of it from behind, for driving off. Its side is narrowed so it lines up with the kerb
B=cv2.imread(str(D/'l4-taxi-back.jpg')).astype(f32);b8=B.clip(0,255).astype(np.uint8)
br=(B.min(2)>105).astype(np.uint8);br[270:330,440:576]=(B[270:330,440:576].max(2)>120);_,lab=cv2.connectedComponents(br,connectivity=4);bm=(lab!=lab[5,5]).astype(np.uint8)
_,lab,st,_=cv2.connectedComponentsWithStats(bm);bm=(lab==1+st[1:,4].argmax()).astype(np.uint8);bm=cv2.erode(bm,np.ones((5,5),np.uint8))
z=np.zeros(bm.shape,np.uint8);z[519:541,663:689]=255;B=cv2.inpaint(b8,z,5,cv2.INPAINT_TELEA).astype(f32)
Lt=Image.new('L',(1024,1024));d=ImageDraw.Draw(Lt);ft=ImageFont.truetype(SANS,35,index=2)
for i,c in enumerate('出租'):d.text((1023-509+(i-.5)*46,304),c,font=ft,fill=255,anchor='mm')
Lt=Lt.transpose(Image.FLIP_LEFT_RIGHT)
B=mix(B,f32([34,40,150]),cv2.GaussianBlur(np.array(Lt).astype(f32)/255,(0,0),.8))
SIDE,CX,BY,K=.4,565,808,.312                                       # how much the side is narrowed; where the near wheel stands; size
yy,xx=np.mgrid[:1700*S,:720*S].astype(f32)/S;u=(xx-CX)/K;v=(yy-BY)/K+757;u=np.where(u<0,u/SIDE,u)+430-14
t=cv2.remap(cv2.GaussianBlur(B,(0,0),.7),u,v,cv2.INTER_LINEAR);a=cv2.remap(cv2.GaussianBlur(bm.astype(f32),(0,0),1),u,v,cv2.INTER_LINEAR,borderValue=0)
lit=np.clip((t.max(2)-165)/50,0,1)[...,None];t=t*(f32([.98,.86,.8])*(1-lit)+f32([.9,.94,.97])*lit)
P2=lambda x,y:(CX+(x-416)*K*(SIDE if x<416 else 1),BY+(y-757)*K)
sh=mask(t,[P2(165,672),P2(395,768),P2(470,775),P2(830,770),P2(860,735),P2(800,690),P2(300,650)],3.2*S)*.85
rl=np.zeros(a.shape,f32)
for x in(505,835):
    px,py=P2(x,775);rl+=np.exp(-((xx-px)/7)**2)*np.clip((yy-py+4)/12,0,1)*np.exp(-np.clip(yy-py,0,None)/38)*(.62+.2*np.sin(yy*1.9+np.sin(yy*.7)*2))
rl=rl*(xx>553+(yy-803)*.788+4);al=1-(1-sh)*(1-rl.clip(0,1));c=(f32([30,14,10])*(sh*(1-rl))[...,None]+f32([52,62,214])*rl[...,None])/np.maximum(al,1e-3)[...,None]
def flip(t,a,c,al,to):
    oa=a+al*(1-a);c=t*a[...,None]+c*(al*(1-a))[...,None];o=np.dstack([c,oa*255])[int(65*S):int((65+1688*720/780)*S),::-1]
    o=cv2.resize(o,(780,1688),interpolation=cv2.INTER_AREA);o[...,:3]/=np.maximum(o[...,3:]/255,1e-3);o[o[...,3]<2]=0;cv2.imwrite(str(A/to),o.clip(0,255).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,9])
flip(t,a,c,al,'taxi4c-away.png')
# beside you: the car's side is flat, so four points on it (both wheels on the ground, both ends of the line under the windows) place it.
# Metres: your eyes 1.55 up, the car's side 1.24 to the right, front wheel ZF ahead, wheels 2.6 apart. 620 = how wide the view is
ZF,EY,OFF,FO=4.9,1.55,1.24,620;VX,VY=445,655
at=lambda z,h:(VX+FO*OFF/z,VY+FO*(EY-h)/z)
M=cv2.getPerspectiveTransform(f32([at(ZF,0),at(ZF-2.6,0),at(ZF-2.6,.9),at(ZF,.9)]),f32([(207,685),(393,757),(393,491),(207,474)]))
w=M[2,0]*xx+M[2,1]*yy+M[2,2];w=np.where(np.abs(w)<1e-6,1e-6,w);u=((M[0,0]*xx+M[0,1]*yy+M[0,2])/w).astype(f32);v=((M[1,0]*xx+M[1,1]*yy+M[1,2])/w).astype(f32)
ok=(w*(M[2,0]*at(ZF,0)[0]+M[2,1]*at(ZF,0)[1]+M[2,2])>0)
t=cv2.remap(B,u,v,cv2.INTER_CUBIC);a=cv2.remap(cv2.GaussianBlur(bm.astype(f32),(0,0),.8),u,v,cv2.INTER_LINEAR,borderValue=0)*ok
lit=np.clip((t.max(2)-165)/50,0,1)[...,None];t=t*(f32([.98,.86,.8])*(1-lit)+f32([.9,.94,.97])*lit)
sh=mask(t,[at(ZF+.95,0),at(1.5,0),(900,1200),(900,at(ZF+.95,0)[1])],4*S)*.85
flip(t,a,np.zeros_like(t)+f32([30,14,10]),sh,'taxi4c.png')
