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
# ---- 6: the corridor, door open and shut; everything but the doorway goes over Wang Lan; the live app's dark below her waist is a layer of its own
if do('6'):
    import types;K,CX,LINE=.647,590,1006;w=1152;UP=round(1180/K-LINE);Hh=round(UP+TALL*w);t=(H/'lesson06.py').read_text();a,b=t.index("    im=cv2.imread(str(H/n))"),t.index("    o=cv2.remap(");plate=t[a:b]
    g={'cv2':cv2,'np':np,'Image':Image,'ImageDraw':__import__('PIL.ImageDraw',fromlist=['x']),'ImageFont':__import__('PIL.ImageFont',fromlist=['x']),'H':H,'f32':f32};g['fn']=__import__('glob').glob('/usr/share/fonts/**/NotoSerifCJK-Bold.ttc',recursive=True)[0]
    exec('def plate(n):\n'+plate+'\n    return im\n',g)
    def place(n):
        im=g['plate'](n);top=cv2.GaussianBlur(im[:60].mean(0,keepdims=True),(0,0),70)[0][None];yy=np.arange(-UP,38)[:,None,None];e=top*(1-.55*np.clip(-yy/500,0,1))+np.random.default_rng(4).normal(0,1.2,(UP+38,w,1))
        a=np.clip((yy+2)/40,0,1);u=np.vstack([np.repeat(im[:1],UP,0),im[:38]]);return np.vstack([e*(1-a)+u*a,down(im[:2040],Hh-UP-2040)[38:]]).clip(0,255)
    O,Sh=place('l6-open.jpg'),place('l6-shut.jpg');jpg(O,'w6.jpg');jpg(Sh,'w6s.jpg')
    yy,xx=np.mgrid[:Hh,:w].astype(f32);Y=yy-UP;hole=np.clip(xx-379+.5,0,1)*np.clip(797-xx+.5,0,1)*np.clip(Y-385+.5,0,1)*np.clip(1470-Y+.5,0,1);A=1-hole;webp(np.dstack([np.where(A[...,None]>0,O,0),A*255]),'wf6.webp')
    t=np.clip(((Y-LINE)*K+1180-1215)/60,0,1);t=t*t*(3-2*t);D=np.dstack([np.zeros(O.shape,f32)+f32([22,13,11])*.85/.9,t*.9*255]);webp(D,'d6.webp');D[...,3]*=A;webp(D,'df6.webp')
    N['06']=dict(ar=w/Hh,up=UP/Hh,back=1180/K/Hh,q=1152*K/780,cx=590/1152,floor=(1470+UP)/Hh,grow=.62/(543*1152*K/780),px=-7.5)
if do('legs'):
    # ---- the rest of Wang Lan. Her portrait stops at the top of her trousers, and with the whole doorway showing you can see further down than that
    t=(H/'lesson06.py').read_text();a,b=t.index('# ---- cut from her grey'),t.index('# ---- her six faces');g={'cv2':cv2,'np':np,'H':H,'f32':f32};exec(t[a:b],g);C,AL=g['C'],g['AL']
    Y0,Y1=1700,2830;W2=1280;SS=2;L=np.zeros(((Y1-Y0)*SS,W2*SS,4),f32);BL,IN=(58,42,34),(24,21,20)
    def crv(p,n=14):
        p=f32(p);o=[]
        for i in range(len(p)):
            a,b,c,d=p[i-1],p[i],p[(i+1)%len(p)],p[(i+2)%len(p)]
            for u in np.arange(n)/n:o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
        return f32(o)
    q=lambda p:np.int32(np.round((f32(p)-f32([0,Y0]))*SS*16))
    def fill(p,c,clip=None):
        m=np.zeros(L.shape[:2],np.uint8);cv2.fillPoly(m,[q(p)],255,cv2.LINE_AA,4);m=m.astype(f32)/255
        if clip is not None:m=m*clip
        L[...,:3]=L[...,:3]*(1-m[...,None])+f32(c)*m[...,None];L[...,3]=np.maximum(L[...,3],m);return m
    def line(p,wd=6,c=IN,close=False):
        m=np.zeros(L.shape[:2],np.uint8);cv2.polylines(m,[q(p)],close,255,int(wd*SS),cv2.LINE_AA,4);m=m.astype(f32)/255;L[...,:3]=L[...,:3]*(1-m[...,None])+f32(c)*m[...,None];L[...,3]=np.maximum(L[...,3],m)
    flip=lambda p,on:[(1272-x if on else x,y) for x,y in p]
    SK,SKD=(164,193,239),(124,151,191);BK,BK2=(28,30,30),(34,36,38);BLU,BLD=(139,116,90),(110,88,62)
    for r in(0,1):                                                   # shoes, ankles, trousers
        F=lambda p:flip(p,r)
        ank=F([(446,2690),(530,2690),(527,2745),(450,2745)]);fill(ank,SKD);line(ank[1:3]);line([ank[0],ank[3]])
        sh=crv(F([(441,2738),(490,2752),(534,2738),(545,2768),(541,2797),(505,2808),(455,2806),(424,2797),(426,2768)]));fill(sh,(66,56,60));line(sh,6,IN,True)
        leg=F([(318,1980),(340,2140),(378,2350),(412,2560),(428,2712),(546,2712),(566,2560),(598,2350),(624,2140),(640,2030),(640,1900),(330,1900)]);m=fill(leg,BK2);fill(F([(560,1900),(642,1900),(640,2030),(624,2140),(598,2350),(566,2560),(546,2712),(505,2712),(522,2500),(545,2250)]),BK,m);line(leg[:9])
        line(F([(470,2080),(462,2300),(474,2520),(482,2700)]),3,(20,21,23))
    for r in(0,1):                                                   # cardigan down to its hem, then hands
        F=lambda p:flip(p,r);car=F([(268,1890),(262,1960),(256,2050),(262,2076),(330,2090),(410,2092),(462,2084),(474,2070),(480,1960),(486,1890)]);m=fill(car,BLU);fill(F([(255,1880),(302,1880),(306,1960),(312,2095),(240,2095)]),BLD,m);line(car);line(F([(262,2040),(330,2054),(410,2056),(474,2040)]),3,(70,54,38));line(F([(441,1890),(434,1980),(428,2052)]),3,(70,54,38))
        hand=crv(F([(172,1880),(165,1916),(158,1960),(154,2010),(157,2062),(168,2108),(186,2142),(203,2147),(219,2124),(232,2082),(246,2052),(260,2060),(272,2038),(272,1995),(268,1955),(264,1916),(258,1880)]));m=fill(hand,SK);fill(crv(F([(140,1890),(180,1905),(176,1980),(180,2060),(196,2130),(210,2170),(150,2160)])),SKD,m);line(hand,6,IN,True)
        for a,b in(((186,2070),(192,2136)),((210,2066),(212,2128))):line(F([a,b]),3,(70,84,120))
    L=cv2.resize(L,(W2,Y1-Y0),interpolation=cv2.INTER_AREA);n=1916-Y0;k=np.clip((np.arange(n)-(n-10))/10,0,1)[:,None]      # her own pixels as far as they go
    a=AL[Y0:1916]*(1-k)+L[:n,:,3]*k;c=C[Y0:1916]*(1-k[...,None])+L[:n,:,:3]*k[...,None];L[:n]=np.dstack([c,a])
    S=.46;OY=72;y0=900;hh=round(OY+Y1*S)-y0;M=f32([[S,0,390-640*S],[0,S,OY+Y0*S-y0]]);sm=lambda i:cv2.warpAffine(cv2.GaussianBlur(i,(0,0),.75),M,(780,hh),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)
    a=sm(L[...,3]).clip(0,1);body=np.where(a[...,None]>.004,sm(L[...,:3]*L[...,3:])/np.maximum(a,.004)[...,None],0).clip(0,255);x=np.arange(780)[None,:].astype(f32);t=np.clip((x-210)/360,0,1);t=t*t*(3-2*t)
    body=body*(f32([.70,.83,.95])*(1-t[...,None])+f32([.66,.75,.85])*t[...,None])*.78*(1-.18*(np.arange(hh)[:,None,None]/hh));a[:2]=0;webp(np.dstack([body,a*255]),'wl-legs.webp');N['legs']=dict(top=y0/2+0,h=hh/2)
f=OUT/'numbers.json';o=json.loads(f.read_text()) if f.exists() else {};o.update(N);f.write_text(json.dumps(o,indent=0))
for n in sorted(N):print(n,N[n])
