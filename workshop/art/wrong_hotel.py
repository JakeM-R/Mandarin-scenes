"""Makes wrong-hotel-fixed.png and a/bg4c.jpg: the roof sign from taxi-rank-fixed.png on this taxi, and 你好饭店 over the door."""
import cv2,glob,pathlib,numpy as np
from PIL import Image,ImageDraw,ImageFont
D=pathlib.Path(__file__).resolve().parent;f32=np.float32;k=1440/941    # drawn at 1440 wide; k turns wrong-hotel.png pixels into those
o=cv2.resize(cv2.imread(str(D/'wrong-hotel.png')),(1440,2560),interpolation=cv2.INTER_CUBIC).astype(f32);R=cv2.imread(str(D/'taxi-rank-fixed.png')).astype(f32)
# door badge
m=np.zeros(o.shape[:2],np.uint8);cv2.ellipse(m,(int(757*k),int(944*k)),(int(10*k),int(26*k)),0,0,360,255,-1)
q=cv2.inpaint(o.clip(0,255).astype(np.uint8),m,9,cv2.INPAINT_TELEA).astype(f32);a=cv2.GaussianBlur(m.astype(f32)/255,(0,0),2)[...,None];o=o*(1-a)+q*a
# roof sign: outline is in 720-wide taxi rank pixels, centred on 553.5, standing on 469
SIL=[(526,461),(528,450),(529.5,445),(533,441.5),(540,440),(560,439.4),(572,441),(577,444),(580,450),(581,461),(585,463),(587.5,467),(586,469),(560,469),(530,469),(523,467.5),(520,464),(521,460.5),(524,459)]
z=np.zeros(R.shape[:2],np.uint8);cv2.fillPoly(z,[np.int32(f32(SIL)*2)],255);s=1.02;cx,by=863*k,782.5*k
M=f32([[s,0,cx-553.5*2*s],[0,s,by-469*2*s]]);W=lambda i:cv2.warpAffine(i,M,(1440,2560),flags=cv2.INTER_CUBIC)
a=W(cv2.GaussianBlur(z.astype(f32)/255,(0,0),1)).clip(0,1)[...,None];o=o*(1-a)+W(R)*a
# the hotel's name, leaning with the wall
fn=(glob.glob('/usr/share/fonts/**/NotoSansCJK-Bold.ttc',recursive=True)+glob.glob('/usr/share/fonts/**/NotoSerifCJK-Bold.ttc',recursive=True))[0]
w,h=700,200;L=Image.new('L',(w,h));d=ImageDraw.Draw(L);ft=ImageFont.truetype(fn,128,index=2)
for i,c in enumerate('你好饭店'):d.text((w/2+(i-1.5)*150,h/2),c,font=ft,fill=255,anchor='mm')
T=cv2.getPerspectiveTransform(f32([(0,0),(w,0),(w,h),(0,h)]),f32([(84,444),(295,501),(295,558),(84,512)])*k)
t=cv2.GaussianBlur(cv2.warpPerspective(np.array(L),T,(1440,2560),flags=cv2.INTER_AREA).astype(f32)/255,(0,0),.8)[...,None];o=o*(1-t)+f32([26,34,92])*t
o=o.clip(0,255).astype(np.uint8);cv2.imwrite(str(D/'wrong-hotel-fixed.png'),o)
UP=301;p=cv2.resize(o,(780,1387),interpolation=cv2.INTER_AREA).astype(f32);dd=np.linspace(1,.45,UP)[:,None,None].astype(f32);m=cv2.GaussianBlur(p[-UP:][::-1],(0,0),2.5)*dd+f32([30,18,14])*(1-dd)
cv2.imwrite(str(D.parent.parent/'a/bg4c.jpg'),np.vstack([p,m]).clip(0,255).astype(np.uint8),[1,88])
