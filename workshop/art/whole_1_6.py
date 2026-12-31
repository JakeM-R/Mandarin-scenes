"""python3 workshop/art/whole_1_6.py: the whole pictures for Lessons 1 to 6, into workshop/sizing/pics/a.
Each is the original, full width, with everything the live app's own picture added or corrected: nothing is cut off the sides, top or bottom.
Above and below it there is spare: the ceiling the live app already had, and plain floor, so no phone shows a gap.
It runs wayout.py's, desk.py's, lesson04.py's, lesson05.py's and lesson06.py's own code where it can, so their fixes come along.
wN.jpg is a place, wfN.webp what's drawn over the person. numbers.json has where everything ended up; build.py reads it."""
import cv2,json,pathlib,re,sys,numpy as np
from PIL import Image
H=pathlib.Path(__file__).resolve().parent;REPO=H.parent.parent;OUT=H.parent/'sizing/pics/a';TMP=pathlib.Path('/tmp/whole');(TMP/'a').mkdir(parents=True,exist_ok=True)
f32=np.float32;TALL=2.32;N={}                                       # TALL: how far the picture runs below its painted top, in widths. The longest phones are 2.23
only=set(sys.argv[1:]);do=lambda n:not only or n in only
jpg=lambda im,n:Image.fromarray(im.clip(0,255).astype(np.uint8)[...,::-1]).save(OUT/n,quality=90,subsampling=0)
def webp(im,n,q=90):o=im.clip(0,255).round().astype(np.uint8);Image.fromarray(o[...,[2,1,0,3]]).save(OUT/n,quality=q,method=6)
def down(im,rows,sig=40,dark=.55,seed=1,take=14):                    # plain floor, carrying on from the last rows and getting darker
    e=im[-take:].astype(f32).mean(0)[None];e=cv2.GaussianBlur(np.repeat(e,3,0),(0,0),sigmaX=sig,sigmaY=.1)[1:2]
    y=np.arange(rows)[:,None,None]/rows;e=np.repeat(e,rows,0)*(1-(1-dark)*np.minimum(1,y*1.6))+np.random.default_rng(seed).normal(0,.7,(rows,im.shape[1],1))
    b=im.astype(f32).copy();last=b[-1:].copy();n=min(60,rows);a=np.linspace(1,0,n)[:,None,None]**2;e[:n]+= (last-e[:1])*a        # no line where they meet
    return np.vstack([b,e]).clip(0,255)
def run(name,reps):                                                  # run another script with a few lines changed
    s=(H/name).read_text()
    for a,b in reps:
        assert a in s,(name,a);s=s.replace(a,b)
    g={'__file__':str(H/name),'__name__':'x'};exec(compile(s,name,'exec'),g);return g
# ---- 1: the hall. The picture Jake sized is left as it is; this is the glass, so planes stay behind the window frames
if do('1'):
    m=np.zeros((1672*2,941*2),np.uint8)
    for x0,x1 in((0,55),(134,289),(302,632),(646,868),(918,941)):
        for y0,y1 in((178,286) if x0 else (205,286),(300,512),(526,812)):
            m[y0*2:y1*2,x0*2:x1*2]=255
    m=cv2.resize(m,(780,1386),interpolation=cv2.INTER_AREA);webp(np.dstack([np.full((1386,780,3),255.),m]),'g1.webp')
# ---- 2: the way out
if do('2'):
    import os;cwd=os.getcwd();os.chdir(H)
    g=run('wayout.py',[("D='/home/claude/mandarin-scenes/a/'","D='/tmp/whole/a/'")]);os.chdir(cwd)
    f=g['full'].astype(f32);UP=g['UP'];ky=1688/len(f);f=down(f[:-60],round(UP+TALL*941)-len(f)+60);jpg(f,'w2.jpg')
    N['02']=dict(ar=941/len(f)*(780/941)/ky,up=UP/len(f),end=(1688/ky)/len(f),mid=.525*(1688/ky)/len(f),q=1)
# ---- 3: the desk. The live app stretches the wall in two bands; the sizing page takes that out again as the picture opens up, until the desk is where it was painted
if do('3'):
    g=run('desk.py',[("OUT=H.parent.parent/'a'","OUT=__import__('pathlib').Path('/tmp/whole/a')")])
    full,im,EDGE,top_y,UP=g['full'],g['im'],g['EDGE'],g['top_y'],g['UP'];pre=g['front'].copy();rows=len(pre)
    fr=np.vstack([pre,im[EDGE-2+rows:]]);tot=round(top_y+(TALL*941-EDGE));fr=down(fr,tot-(top_y-2)-len(fr),6,.7)
    base=np.vstack([full[:top_y-2],fr]);jpg(base,'w3.jpg')
    al=np.zeros((tot,941),f32);c=np.zeros((tot,941,3),f32);h1=len(g['al']);al[:h1]=g['al'];c[:h1]=g['canv'];al[h1:]=1;c[h1:]=base[h1:];webp(np.dstack([c,al*255]),'wf3.webp')
    ky=1688/g['H1'];N['03']=dict(rows=tot,ky=ky/(780/941),up=UP,back=1180/ky,q=1,split=583,low=g['low'],upw=g['UPW'],L=[[0,140,0],[140,215,g['UPW']],[215,570,0],[570,EDGE-14,g['low']],[EDGE-14,EDGE,0]],R=[[0,160,0],[160,258,g['UPW']],[258,846,0],[846,EDGE-3,g['low']],[EDGE-3,EDGE,0]],desk=top_y)
# ---- 4: the three places, from l4-*.jpg with lesson04.py's signs and repairs, and the taxis on the same canvas
if do('4'):
    HT=round(TALL*1080);RT=HT*720/1080
    s=[("A=D.parent.parent/'a'","A=pathlib.Path('/tmp/whole/a')"),("    o=im[int(cut*S):int((cut+1688*720/780)*S)];o=cv2.resize(o,(780,1688),interpolation=cv2.INTER_AREA)\n",f"    o=im[:round({RT}*S)];o=cv2.resize(o,(1080,{HT}),interpolation=cv2.INTER_AREA)\n"),
     ("    o=o[int(cut*S):int((cut+1688*720/780)*S)];o=cv2.resize(o,(780,1688)",f"    o=o[:round({RT}*S)];o=cv2.resize(o,(1080,{HT})"),("[int(65*S):int((65+1688*720/780)*S),::-1]",f"[:round({RT}*S),::-1]"),("    o=cv2.resize(o,(780,1688),interpolation=cv2.INTER_AREA);o[...,:3]",f"    o=cv2.resize(o,(1080,{HT}),interpolation=cv2.INTER_AREA);o[...,:3]"),
     ("save(ground(R,398,622,1180),46,'bg4.jpg')","save(FLOOR(R),46,'bg4.png')"),("save(ground(C,370,690,1200),92,'bg4b.jpg')","save(FLOOR(C),92,'bg4b.png')"),("save(G,65,'bg4c.jpg')","save(G,65,'bg4c.png')"),
     # the painted ground goes on to 1280, so keep it, less the generator's mark, and only then carry on
     ("# ---- taxi rank\n","def FLOOR(im):\n    z=np.zeros(im.shape[:2],np.uint8);z[int(1240*S):int(1274*S),int(644*S):int(716*S)]=255;t=cv2.inpaint(im.clip(0,255).astype(np.uint8),z,9,cv2.INPAINT_TELEA).astype(f32);im=mix(im,cv2.GaussianBlur(t,(0,0),6),cv2.GaussianBlur(z.astype(f32)/255,(0,0),3))\n    return DOWN(im[:1276*S],int(1700*S)-1276*S,60*S,.5,3,30)\n# ---- taxi rank\n")]
    t=(H/'lesson04.py').read_text()
    for a,b in s:
        assert a in t,a;t=t.replace(a,b)
    exec(compile(t,'lesson04.py','exec'),{'__file__':str(H/'lesson04.py'),'DOWN':down})
    for a,b,cut in(('bg4','w4',46),('bg4b','w4b',92),('bg4c','w4c',65)):jpg(cv2.imread(str(TMP/f'a/{a}.png')).astype(f32),b+'.jpg');N[b]=dict(ar=1080/HT,o=cut/RT,q=1,L=1688*720/780/RT)
    for a in('taxi4b','taxi4c','taxi4c-away'):
        i=cv2.imread(str(TMP/f'a/{a}.png'),-1);webp(i.astype(f32),f'w-{a}.webp')
# ---- 5: the lobby
if do('5'):
    im=cv2.imread(str(H/'l5-lobby.jpg')).astype(f32);w=1152;EDGE=1220;K=620/1152;UP=round(1180/K-EDGE);Hh=round(UP+TALL*w)
    p=down(im[:2040],Hh-UP-2040);yy,xx=np.mgrid[:UP+14,:w].astype(f32);y=yy-UP;big=cv2.copyMakeBorder(im,0,0,300,300,cv2.BORDER_REPLICATE)
    q=cv2.remap(big,(621+(xx-621)*.5+300).astype(f32),(1003+(y-1003)*.5).astype(f32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);pp=np.vstack([np.repeat(im[:1],UP,0),im[:14]]);a=np.clip(y/14,0,1)[...,None]
    q*=im[20:60].mean((0,1))/np.maximum(q[UP-60:UP-20].mean((0,1)),1);full=np.vstack([pp*a+q*(1-a),p[14:]]);jpg(full,'w5.jpg')
    # the counter, and the lamp, bell and plant standing on it, so she's always behind them
    m=np.zeros((Hh*4//4,w),np.uint8);S=8
    poly=lambda pts:cv2.fillPoly(m,[np.int32(np.round((f32(pts)+f32([0,UP]))*S))],255,cv2.LINE_AA,3)
    poly([(82,1120),(88,1106),(98,1091),(112,1080),(126,1073),(133,1070),(134,1064),(141,1060),(143,1054),(148,1054),(150,1060),(158,1066),(172,1072),(188,1083),(200,1098),(207,1112),(208.5,1121),(200,1125),(180,1127.5),(158,1128),(155,1138),(151,1142),(153.5,1149),(152,1154),(152.5,1208),(156,1213),(155,1217),(163,1226),(125,1226),(136,1217),(135,1212),(139,1208),(139.5,1154),(138,1149),(141,1142),(136,1136),(133,1128),(104,1127)])
    poly([(947,1226),(951,1217),(957,1208),(966,1202),(976,1199.5),(977,1197),(974,1193),(976,1190),(981,1189.5),(984,1193),(983,1197),(981,1199.5),(990,1201),(1000,1206),(1006,1214),(1009,1226)])
    poly([(1054,1226),(1053,1205),(1053,1188),(1057,1184),(1053,1180),(1051,1176),(1058,1169),(1052,1168),(1042,1176),(1035,1177),(1034,1171),(1040,1163),(1050,1159),(1040,1154),(1038,1147),(1044,1142.5),(1056,1143),(1061,1141),(1056,1133),(1057,1125),(1063,1121.5),(1074,1124),(1073,1118),(1078,1114),(1086,1114),(1092,1118),(1100,1113.5),(1107,1115),(1108,1122),(1106,1130),(1115,1123),(1125,1122),(1128,1127),(1123,1134),(1112,1139),(1123,1140),(1125,1147),(1135,1148),(1138,1152),(1132,1158),(1125,1159),(1136,1160),(1145,1166),(1145,1171),(1135,1171),(1131,1168),(1132,1177),(1127,1181),(1116,1180),(1113,1184),(1124,1186),(1126,1190),(1124,1205),(1126,1226)])
    m[EDGE+UP:]=255;m[EDGE+UP-1]=np.maximum(m[EDGE+UP-1],150);webp(np.dstack([np.where(m[...,None]>0,full,0),m]),'wf5.webp')
    N['05']=dict(ar=w/Hh,up=UP/Hh,back=1180/K/Hh,q=620/780)
# ---- 6: the corridor, door open and shut; everything but the doorway goes over Wang Lan
if do('6'):
    import types;K,CX,LINE=.647,590,1006;w=1152;UP=round(1180/K-LINE);Hh=round(UP+TALL*w);t=(H/'lesson06.py').read_text();a,b=t.index("    im=cv2.imread(str(H/n))"),t.index("    o=cv2.remap(");plate=t[a:b]
    g={'cv2':cv2,'np':np,'Image':Image,'ImageDraw':__import__('PIL.ImageDraw',fromlist=['x']),'ImageFont':__import__('PIL.ImageFont',fromlist=['x']),'H':H,'f32':f32};g['fn']=__import__('glob').glob('/usr/share/fonts/**/NotoSerifCJK-Bold.ttc',recursive=True)[0]
    exec('def plate(n):\n'+plate+'\n    return im\n',g)
    def place(n):
        im=g['plate'](n);top=cv2.GaussianBlur(im[:60].mean(0,keepdims=True),(0,0),70)[0][None];yy=np.arange(-UP,38)[:,None,None];e=top*(1-.55*np.clip(-yy/500,0,1))+np.random.default_rng(4).normal(0,1.2,(UP+38,w,1))
        a=np.clip((yy+2)/40,0,1);u=np.vstack([np.repeat(im[:1],UP,0),im[:38]]);return np.vstack([e*(1-a)+u*a,down(im[:2040],Hh-UP-2040)[38:]]).clip(0,255)
    O,Sh=place('l6-open.jpg'),place('l6-shut.jpg');jpg(O,'w6.jpg');jpg(Sh,'w6s.jpg')
    yy,xx=np.mgrid[:Hh,:w].astype(f32);Y=yy-UP;hole=np.clip(xx-379+.5,0,1)*np.clip(797-xx+.5,0,1)*np.clip(Y-385+.5,0,1)*np.clip(1470-Y+.5,0,1);A=1-hole;webp(np.dstack([np.where(A[...,None]>0,O,0),A*255]),'wf6.webp')
    N['06']=dict(ar=w/Hh,up=UP/Hh,back=1180/K/Hh,q=1152*K/780,cx=590/1152,floor=(1446+UP)/Hh,grow=910/1152/(814.4-62),px=-7.5)
if do('wanglan'):
    # ---- all of Wang Lan, from Jake's full drawing of her (l6-wanglan-full.webp). It lines up with her portrait, so her own face goes back in and her eyes and mouths still fit
    t=(H/'lesson06.py').read_text();a,b,c=t.index('# ---- cut from her grey'),t.index('# ---- her six faces'),t.index('# ---- to size');g={'cv2':cv2,'np':np,'H':H,'f32':f32};exec(t[a:c],g)
    TH=3500;M=f32([[2.0081,.0058,-524.73],[-.0058,2.0081,-58.38]]);src=cv2.imread(str(H/'l6-wanglan-full.webp'));full=cv2.warpAffine(src,M,(1280,TH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    k=t[a:b].replace("P=cv2.imread(str(H/'wanglan.png'))","P=FULL").replace('near[int(.38*h):int(.48*h),int(.40*w):int(.61*w)]=0','near[730:922,512:781]=0;near[3080:]=0').replace('near[int(.18*h):int(.33*h),int(.36*w):int(.60*w)]=0','near[345:634,460:768]=0');q={**g,'FULL':full};exec(k,q)
    C,AL=q['C'],q['AL'];inner=np.zeros((TH,1280),np.uint8);cv2.ellipse(inner,(628,490),(150,170),0,0,360,255,-1);inner=cv2.GaussianBlur(inner.astype(f32)/255,(0,0),8)[...,None];face=np.zeros_like(C);face[:1920]=g['face'][0];C=C*(1-inner)+face*inner
    S=.46;OY=72;HB=1690;W0=f32([[S,0,390-640*S],[0,S,OY]]);sm=lambda i:cv2.warpAffine(cv2.GaussianBlur(i,(0,0),.75),W0,(780,HB),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)
    a=sm(AL).clip(0,1);a[:8]=0;body=np.where(a[...,None]>.004,sm(C*AL[...,None])/np.maximum(a,.004)[...,None],0).clip(0,255)
    # the same light as lesson06.py: the wall lamp on her left, and the warm room behind her round both edges
    yy,xx=np.mgrid[:HB,:780].astype(f32);u=np.clip((xx-210)/360,0,1);u=u*u*(3-2*u);tint=(f32([.70,.83,.95])*(1-u[...,None])+f32([.66,.75,.85])*u[...,None])*(1-.22*np.clip((yy-420)/420,0,1))[...,None]
    def rim(dx,dy,s):z=cv2.warpAffine(a,f32([[1,0,dx],[0,1,dy]]),(780,HB));return cv2.GaussianBlur(np.clip(a-z,0,1),(0,0),s)
    R=(((rim(9,3,4)*.7+rim(4,1,1.3)*.5)*np.clip(1.1-(xx-200)/300,.0,1)+(rim(-8,3,4)*.5+rim(-4,1,1.3)*.4)*np.clip((xx-380)/160,0,1))*a)[...,None]
    body=(body*tint+R*f32([40,112,205])*(.30+.75*body.mean(2,keepdims=True)/255)).clip(0,255)
    at=lambda x,y:(390+(2.0081*x+.0058*y-524.73-640)*S,OY+(2.0081*y-.0058*x-58.38)*S);feet=at(575,1716)[1]
    sh=np.zeros((HB,780),f32)                                         # a soft shadow: tight under each slipper, wide and faint under both
    for x,y,rx,ry,al in((484,1708,80,13,.62),(662,1708,80,13,.62),(573,1706,185,24,.34)):
        X,Y=at(x,y);d=((xx-X)/(rx*.924))**2+((yy-Y)/(ry*.924*1.35))**2;sh=1-(1-sh)*(1-al*np.exp(-d*.95))
    oa=a+sh*(1-a);o=(body*a[...,None]+f32([12,16,30])*(sh*(1-a))[...,None])/np.maximum(oa,1e-3)[...,None];webp(np.dstack([o,oa*255]),'wl-full.webp',92)
    N['wanglan']=dict(h=HB/2,feet=round(float(feet)/2,1))
f=OUT/'numbers.json';o=json.loads(f.read_text()) if f.exists() else {};o.update(N);f.write_text(json.dumps(o,indent=0))
for n in sorted(N):print(n,N[n])
