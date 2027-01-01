"""python3 workshop/art/final_1_6.py, after whole_1_6.py: Lessons 1 to 6's pictures at the sizes Jake picked on 31 December, into a/.
Prints the numbers for each lesson's `view`. Lesson 4's two hotels stay as the live app has them, so their pictures don't change."""
import cv2,json,pathlib,numpy as np
from PIL import Image
R=pathlib.Path(__file__).resolve().parents[2];P=R/'workshop/sizing/pics/a';A=R/'a';N=json.loads((P/'numbers.json').read_text());g={'__file__':str(R/'workshop/art/whole_1_6.py')}
exec(compile((R/'workshop/art/whole_1_6.py').read_text().split('def run(')[0].replace('only=set(sys.argv[1:])','only={0}'),'w','exec'),g);down=g['down']
jpg=lambda im,n:Image.fromarray(im.clip(0,255).round().astype(np.uint8)[...,::-1]).save(A/n,quality=88,subsampling=0);r=lambda v:round(v,5)
# 1: the hall Jake sized, with more floor. mid and end keep it exactly where it was on his page
im=cv2.imread(str(P/'w1.jpg'));f=down(im[:1380],1810-1380);jpg(f,'bg1.jpg');Image.open(P/'g1.webp').save(A/'glass1.webp',quality=90);print('01',dict(ar=r(780/1810),mid=r(.525*1386/1810),end=r(1386/1810),old=[r(44.75/780),r(.4/1810),.8207]))
# 2, 4, 5 and 6 are used as they are
for a,b in(('w2.jpg','bg2.jpg'),('w4.jpg','bg4.jpg'),('w5.jpg','bg5.jpg'),('wf5.webp','front5.webp'),('w6.jpg','bg6.jpg'),('w6s.jpg','bg6s.jpg'),('wf6.webp','front6.webp'),('wl-full.webp','wl-full.webp')):(A/b).write_bytes((P/a).read_bytes())
n=N['02'];print('02',{k:r(v) for k,v in n.items()});n=N['w4'];print('04',dict(ar=r(n['ar']),o=r(n['o']),back=r(n['o']+.4*n['L']),old=[0,r(n['o']),1]));n=N['05'];print('05',{k:r(v) for k,v in n.items()},'old',[r(-80/620),0,r(780/620)])
n=N['06'];print('06',{k:(v if k=='grow' else r(v)) for k,v in n.items()},'old',[r((390-590*.647)/(1152*.647)*-1),0,r(780/(1152*.647))],N['wanglan'])
# 3: part of the live picture's extra wall comes out, as on the page at 123 on a 393-wide phone
B=N['03'];near=(1.23-1)*393/150;cut=round((B['low']+B['upw'])*(1-near));F=B['rows']-cut;im=cv2.imread(str(P/'w3.jpg')).astype(np.float32);o=np.zeros((F,941,3),np.float32);o[:B['up']]=im[:B['up']]
for x,w,l in((0,B['split'],B['L']),(B['split'],941-B['split'],B['R'])):
    s=d=B['up'];left=cut
    for a,b,m in l:
        h=b-a+m;less=0
        if m:less=left if left<cut else round(cut*m/(B['low']+B['upw']))
        t=h-less;left-=less;band=im[s:s+h,x:x+w];o[d:d+t,x:x+w]=band if t==h else cv2.resize(band,(w,t),interpolation=cv2.INTER_AREA);s+=h;d+=t
o[B['desk']-cut:]=im[B['desk']:];jpg(o,'bg3.jpg');Image.open(P/'wf3.webp').crop((0,cut,941,B['rows'])).save(A/'desk3.webp',quality=90,method=6)
G=np.array(Image.open(A/'glass3.png'));print('03',dict(ar=r(941/(F*B['ky'])),up=r(B['up']/F),back=r((B['back']-cut)/F),q=1,old=[0,r(-cut/F),1]),'cut',cut)
