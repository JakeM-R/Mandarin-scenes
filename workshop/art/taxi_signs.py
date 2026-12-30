"""Makes taxi-rank-fixed.png and hotel-fixed.png: the same 出租 sign on both taxis, a real 中国饭店 sign, no badges or generator mark. Needs Noto Sans CJK."""
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
import pathlib;D=pathlib.Path(__file__).resolve().parent;U=str(D)+'/';S=3
up=lambda p:cv2.resize(cv2.imread(p),None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
R=up(U+'taxi-rank.jpg').astype(np.float32);H=up(U+'hotel-street.jpg').astype(np.float32)
FN='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
import glob;FN=(glob.glob('/usr/share/fonts/**/NotoSansCJK-Bold.ttc',recursive=True) or glob.glob('/usr/share/fonts/**/NotoSerifCJK-Bold.ttc',recursive=True))[0]
def inp(im,m,r=9):
    q=cv2.inpaint(im.clip(0,255).astype(np.uint8),m,r,cv2.INPAINT_TELEA).astype(np.float32)
    a=cv2.GaussianBlur((m>0).astype(np.float32),(0,0),2)[...,None];n=np.random.default_rng(1).normal(0,2.2,m.shape)[...,None];n=cv2.GaussianBlur(n,(0,0),1)[...,None]*2
    return im*(1-a)+(q+n)*a
def ell(im,x,y,rx,ry):
    m=np.zeros(im.shape[:2],np.uint8);cv2.ellipse(m,(int(x*S),int(y*S)),(int(rx*S),int(ry*S)),0,0,360,255,-1);return m
def box(im,a,b,c,d):
    m=np.zeros(im.shape[:2],np.uint8);m[int(b*S):int(d*S),int(a*S):int(c*S)]=255;return m
def text(im,s,cx,cy,size,gap,col,soft,idx=2):
    f=ImageFont.truetype(FN,int(size*S),index=idx);L=Image.new('L',(im.shape[1],im.shape[0]));d=ImageDraw.Draw(L)
    for i,c in enumerate(s):d.text(((cx+(i-(len(s)-1)/2)*gap)*S,cy*S),c,font=f,fill=255,anchor='mm')
    a=cv2.GaussianBlur(np.array(L).astype(np.float32)/255,(0,0),soft)[...,None];return im*(1-a)+np.float32(col)*a
def slats(im,x0,y0,x1,y1,dx):                      # cover the grille badge with the bars beside it
    a=cv2.GaussianBlur(box(im,x0,y0,x1,y1).astype(np.float32)/255,(0,0),3)[...,None];return im*(1-a)+np.roll(im,int(dx*S),1)*a
# --- rank: clean sign with real characters, no badges
R=inp(R,box(R,534,446,577,461),6)
R=text(R,'出租',555.5,453.3,14.5,20,(38,52,196),1.1)
for x0,y0,x1,y1 in((431,365,452,376),(376,345,395,353),(702,353,719,362)):
    a=cv2.GaussianBlur(box(R,x0,y0,x1,y1).astype(np.float32)/255,(0,0),4)[...,None];R=R*(1-a)+cv2.GaussianBlur(R,(0,0),7)*a
R=inp(R,ell(R,437.5,601,8.5,22));R=slats(R,620,658,647,682,-29)
# --- the hotel's taxi gets that same sign, its glow and its shine on the roof
k=.869;tx,ty=531-487*k,638.5-494*k
M=np.float32([[k,0,tx*S],[0,k,ty*S]]);W=lambda a,b=cv2.BORDER_REPLICATE:cv2.warpAffine(a,M,(H.shape[1],H.shape[0]),flags=cv2.INTER_AREA,borderMode=b)
sil=np.zeros(R.shape[:2],np.uint8)
cv2.fillPoly(sil,[np.int32(np.float32([[526,461],[528,450],[529.5,445],[533,441.5],[540,440],[560,439.4],[572,441],[577,444],[580,450],[581,461],[585,463],[587.5,467],[586,469],[560,469],[530,469],[523,467.5],[520,464],[521,460.5],[524,459]])*S)],255)
sA=W(cv2.GaussianBlur(sil.astype(np.float32)/255,(0,0),1.3),cv2.BORDER_CONSTANT)[...,None]
cx,cy=555*k+tx,453*k+ty
yy,xx=np.mgrid[:H.shape[0],:H.shape[1]].astype(np.float32);g=np.exp(-(((xx/S-cx)/30)**2+((yy/S-cy)/19)**2))[...,None]
H=H+g*np.float32([28,95,120])*.62                    # glow in the air
sh=np.zeros(R.shape[:2],np.uint8);cv2.fillPoly(sh,[np.int32(np.float32([[531,470],[579,470],[577,478],[573,482],[540,482],[534,478]])*S)],255)
shA=W(cv2.GaussianBlur(sh.astype(np.float32)/255,(0,0),3),cv2.BORDER_CONSTANT)[...,None]*.6
H=H*(1-shA)+np.float32([120,205,250])*shA
H=H*(1-sA)+W(R)*sA
H=inp(H,ell(H,487.5,742,8.5,21));H=slats(H,651,798,675,822,-26)
# --- the hotel's own sign, and stray marks
m=box(H,38,422,109,443);H=inp(H,m,7);H=text(H,'中国饭店',74.5,432.5,15,18.5,(66,98,176),1.6)
H=inp(H,box(H,137,490,150,499))
for im in('R','H'):
    q=globals()[im];q=inp(q,box(q,648,1242,714,1273),12);cv2.imwrite(U+{'R':'taxi-rank-fixed.png','H':'hotel-fixed.png'}[im],cv2.resize(q.clip(0,255).astype(np.uint8),(1440,2560),interpolation=cv2.INTER_AREA))
