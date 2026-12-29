"""Makes wrong-hotel-fixed.png and a/bg4c.jpg: the taxi from hotel-fixed.png in place of the painted one, and 你好饭店 on the sign."""
import cv2,glob,pathlib,numpy as np
from PIL import Image,ImageDraw,ImageFont
D=pathlib.Path(__file__).resolve().parent;f32=np.float32;S=2       # drawn at 1440 wide; coordinates below are for 720 wide
src=cv2.imread(str(D/'wrong-hotel.png'));print(src.shape)
O=cv2.resize(src,(1440,2560),interpolation=cv2.INTER_CUBIC).astype(f32);C=cv2.imread(str(D/'hotel-fixed.png')).astype(f32)
# the old roof sign stands higher than the new car: carry the hedge above it downwards
y0=572;yy=np.arange(y0*S,650*S);m=(y0*S-1-(yy-y0*S)%(22*S));fill=cv2.GaussianBlur(O[m],(0,0),2)
a=np.zeros(O.shape[:2],f32);a[(y0+4)*S:650*S,604*S:]=1;a=cv2.GaussianBlur(a,(0,0),5)[...,None];F=O.copy();F[y0*S:650*S]=fill*.8;O=O*(1-a)+F*a
CAR=[(503,611),(520,607.5),(545,604.5),(561,604),(561,613),(565.5,606),(567.5,597),(573,592.5),(595,591),(609,593.5),(613,600),(614.5,609),(620,613),(620,608.5),(640,613),(660,623),(676,632),(690,652),(705,680),(717,711),(721,716),(721,874),(545,873),(540,881),(526,888),(512,885),(503,868),(500,845),(499,821),(477,792),(470,791),(459,789),(454,772),(452,748),(446,716),(445,704),(450,692),(451,675),(453,666),(460,658.5),(465,663),(470,650),(481,631),(492,620)]
z=np.zeros(O.shape[:2],np.uint8);cv2.fillPoly(z,[np.int32(f32(CAR)*S*8)],255,cv2.LINE_AA,3);car=cv2.GaussianBlur(z.astype(f32)/255,(0,0),1)
# its shadow and the shine on the road come along too, faded into this road
g=np.zeros(O.shape[:2],f32);g[800*S:1240*S,478*S:]=1;g=cv2.GaussianBlur(g,(0,0),34);b=np.zeros_like(g);b[786*S:,455*S:]=1;g*=cv2.GaussianBlur(b,(0,0),12)
glow=np.exp(-((np.mgrid[:2560,:1440][1]/S-590)/16.)**2-((np.mgrid[:2560,:1440][0]/S-598)/12.)**2)[...,None]*f32([28,95,120])*.5
o=O*(1-g[...,None])+C*g[...,None]+glow;o=o*(1-car[...,None])+C*car[...,None]
# the name on the sign, leaning with the wall
fn=(glob.glob('/usr/share/fonts/**/NotoSansCJK-Bold.ttc',recursive=True)+glob.glob('/usr/share/fonts/**/NotoSerifCJK-Bold.ttc',recursive=True))[0]
W,H=700,200;L=Image.new('L',(W,H));d=ImageDraw.Draw(L);ft=ImageFont.truetype(fn,128,index=2)
for i,c in enumerate('你好饭店'):d.text((W/2+(i-1.5)*150,H/2),c,font=ft,fill=255,anchor='mm')
k=1440/941;Q=f32([(133,563),(282,611),(282,656),(133,620)])*k
T=cv2.getPerspectiveTransform(f32([(0,0),(W,0),(W,H),(0,H)]),Q);t=cv2.warpPerspective(np.array(L),T,(1440,2560),flags=cv2.INTER_AREA)
t=cv2.GaussianBlur(t.astype(f32)/255,(0,0),.8)[...,None];o=o*(1-t)+f32([120,52,24])*t
o=o.clip(0,255).astype(np.uint8);cv2.imwrite(str(D/'wrong-hotel-fixed.png'),o)
UP=301;h=cv2.resize(o,(780,1387),interpolation=cv2.INTER_AREA).astype(f32);dd=np.linspace(1,.45,UP)[:,None,None].astype(f32);m=cv2.GaussianBlur(h[-UP:][::-1],(0,0),2.5)*dd+f32([30,18,14])*(1-dd)
cv2.imwrite(str(D.parent.parent/'a/bg4c.jpg'),np.vstack([h,m]).clip(0,255).astype(np.uint8),[1,88])
