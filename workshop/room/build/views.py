"""python3 views.py: paints the four views and four skies outside the window. Views are in daylight colours; the page tints them for dusk, night and rain."""
import views_lib as L,cairocffi as C,cv2,numpy as np,random,math,os,sys
from PIL import Image
OUT=os.path.abspath('../../../room');L.W,L.H=1024,1180;L.V.sky=lambda s,h:None;WIN='ffd08a'
def curve(v,pts,f):
    c=v.c;P=[v.P(*p) for p in pts];c.move_to(*P[0])
    for a,b in zip(P,P[1:]):m=(a[0]+b[0])/2;c.curve_to(m,a[1],m,b[1],*b)
    c.line_to(v.x1+99,v.y1+400);c.line_to(v.x0-99,v.y1+400);c.close_path();c.set_source_rgb(*L.hx(f));c.fill()
def line(v,a,b,f,w):v.c.move_to(*v.P(*a));v.c.line_to(*v.P(*b));v.c.set_source_rgb(*L.hx(f));v.c.set_line_width(w);v.c.stroke()
def roof(v,x,y,w,h,f='565d66',rid='7e858c'):
    """grey tile, with eaves that lift a little at the ends"""
    c=v.c;X=lambda a,b:v.P(a,b);o=.014*w/.2
    c.move_to(*X(x-o*1.6,y-h*.10));c.curve_to(*X(x+w*.05,y-h*.18),*X(x+w*.09,y-h*.6),*X(x+w*.13,y-h));c.line_to(*X(x+w*.87,y-h));c.curve_to(*X(x+w*.91,y-h*.6),*X(x+w*.95,y-h*.18),*X(x+w+o*1.6,y-h*.10));c.curve_to(*X(x+w*.8,y+h*.05),*X(x+w*.2,y+h*.05),*X(x-o*1.6,y-h*.10));c.set_source_rgb(*L.hx(f));c.fill()
    n=max(8,int(w*85))
    for i in range(1,n):t=i/n;line(v,(x+w*(.13+.74*t),y-h*.96),(x+w*t,y-h*.04),'474e58',1.1)
    line(v,(x+w*.115,y-h),(x+w*.885,y-h),rid,5*w/.2)
def gable(v,x,y,w,h):
    """stepped white fire wall with dark tile caps"""
    for a,b in((0,.62),(.17,.82),(.34,1.)):
        v.rect(x+w*a,y-h*b,w*(1-2*a),h*b+.2,'e9e3d8',False);v.rect(x+w*a-.006,y-h*b-.009,w*(1-2*a)+.012,.011,'4f565f',False)
def lantern(v,x,y,s):line(v,(x,y-.03*s),(x,y+.03*s),'5b3a34',1.2);v.blob(x,y,.0125*s,'b8453a',random.Random(1),n=10,sq=.95);v.rect(x-.005*s,y-.0145*s,.010*s,.003*s,'d9b26a',False);v.rect(x-.005*s,y+.0115*s,.010*s,.003*s,'d9b26a',False)
def lat(v,x,y,w,h,lit):
    v.rect(x-.004,y-.004,w+.008,h+.008,'6b4a3b',False);v.rect(x,y,w,h,WIN if lit else '7f8f98',False)
    for i in(1,2):line(v,(x+w*i/3,y),(x+w*i/3,y+h),'6b4a3b',1.6)
    line(v,(x,y+h*.35),(x+w,y+h*.35),'6b4a3b',1.6)
def tower(v,r,x,base,w,h,c,sh,nx,ny,lit=.3,ac=True):
    v.rect(x,base-h,w,h+.4,c,False);v.rect(x+w*.72,base-h,w*.28,h+.4,sh,False);v.rect(x+w*.3,base-h-.018,w*.36,.02,sh,False)
    for j in range(ny):
        for i in range(nx):
            X,Y=x+w*(i+.18)/nx,base-h+h*(j+.3)/ny;W_,H_=w*.6/nx,h*.42/ny
            v.rect(X,Y,W_,H_,WIN if r.random()<lit else('8296a3' if i%2 else '93a5b0'),False)
            if i%2==0:v.rect(X-W_*.12,Y+H_,W_*1.24,h*.10/ny,sh,False)
            elif ac and r.random()<.75:v.rect(X+W_*1.02,Y+H_*.6,w*.17/nx,h*.17/ny,'eeeae2',False)
def tree(v,x,y,s,r,cs=('5f8467','7a9b74')):
    v.rect(x-.004*s,y,.008*s,.05*s,'6a5848',False)
    for k in range(5):v.blob(x+r.uniform(-.026,.026)*s,y-r.uniform(-.004,.03)*s,.026*s,cs[k>2],r,ln=False)
def wash(v,x0,x1,y,r,s=1):
    line(v,(x0,y),(x1,y-.004),'8d8276',2.2);x=x0+.012
    while x<x1-.03*s:w=r.uniform(.018,.03)*s;v.rect(x,y,w,r.uniform(.034,.055)*s,r.choice(['c98f7c','8ea3b8','e4d8c5','a9b79b','c9b07e','7d8aa6']),False);x+=w+.007
def lanes(v):
    r=random.Random(12)
    for i in range(9):h=.07+r.random()*.12;x=i/8-.06+r.random()*.03;tower(v,r,x,.66,.052,h,'c3cad0','b3bcc6',3,int(h*85),.06,False)
    curve(v,[(-.1,.655),(.2,.63),(.5,.65),(.8,.628),(1.1,.65)],'9db0a4')
    # far roofs
    for i,x in enumerate((-.06,.10,.27,.43,.60,.76,.92)):
        w=.17;y=.70+.01*(i%2);v.rect(x+.01,y,w-.02,.3,'d8d5cd',False);roof(v,x,y,w,.042,'727a83','949a9f')
        for k in range(3):v.rect(x+.03+k*.045,y+.014,.02,.022,WIN if r.random()<.4 else '8797a0',False)
    for x in(.235,.735):tree(v,x,.715,1.0,r)
    # middle row, with a fire wall and solar heaters
    gable(v,.30,.80,.125,.085)
    for x,w in((-.10,.27),(.17,.13),(.44,.30),(.78,.32)):
        y=.80;v.rect(x+.012,y,w-.024,.4,'e6dfd3',False);roof(v,x,y,w,.066)
        for k in range(int(w/.075)):lat(v,x+.035+k*.075,y+.022,.036,.038,r.random()<.55)
    # near row and the lane between
    gable(v,.60,.93,.17,.125)
    for x,w in((-.12,.44),(.36,.235),(.79,.36)):
        y=.925;v.rect(x+.015,y,w-.03,.4,'efe8dc',False);v.rect(x+.015,y,w-.03,.012,'cbc3b6',False);roof(v,x,y,w,.088)
    for x in(.02,.12,.22,.40,.49,.84,.94):lat(v,x,.952,.055,.07,x in(.12,.40,.94))
    for x in(.085,.185,.465,.905):lantern(v,x,.948,1.15)
    for x in(-.02,.20,.42,.88):v.rect(x,1.075,.075,.25,'6b4a3b',False);v.rect(x+.036,1.075,.003,.25,'4c342a',False);v.rect(x-.01,1.062,.095,.014,'565d66',False)
    v.rect(-.1,1.20,1.2,.2,'b7b0a4',False)
    wash(v,.615,.755,.862,r,.9);tree(v,.345,.90,1.7,r)
def suburb(v):
    r=random.Random(5)
    curve(v,[(-.1,.60),(.12,.565),(.35,.60),(.62,.56),(.85,.59),(1.1,.57)],'b4c3c9')
    for i in range(8):h=.17+r.random()*.07;tower(v,r,i/7.2-.07,.70,.075,h,'cfcbc6','bbb9b8',4,14,.08,False)
    for x,h,c,s in((-.06,.40,'e2cfb9','c9b39e'),(.20,.44,'e2cfb9','c9b39e'),(.47,.40,'dcc0ad','c4a593'),(.74,.44,'e2cfb9','c9b39e')):
        tower(v,r,x,.84,.17,h,c,s,5,17,.17);v.rect(x-.004,.84-h,.178,.012,'a4604e',False);v.rect(x,.79,.17,.06,'b98b78',False)
        for k in range(17):
            if r.random()<.35:wash(v,x+.01,x+.05,.84-h+h*(k+.78)/17,r,.28)
    curve(v,[(-.1,.835),(.3,.825),(.7,.838),(1.1,.826)],'8aa680')
    v.poly([(.40,.83),(.47,.83),(.86,1.30),(.14,1.30)],'d8cfc0',False)
    for i in range(12):tree(v,i/11-.02+r.uniform(-.02,.02),.835+r.random()*.02,1.25,r)
    # a small tiled pavilion in the garden, and the estate's court
    v.poly([(.70,.905),(.99,.905),(1.06,.985),(.66,.985)],'5d8a86',False);line(v,(.845,.905),(.86,.985),'e6ebe6',2);line(v,(.685,.945),(1.02,.945),'e6ebe6',2)
    for x in(.115,.165,.225,.275):v.rect(x,.895,.007,.07,'9a4a3e',False)
    roof(v,.085,.90,.22,.05);v.rect(.105,.96,.18,.01,'cfc6b7',False)
    for i in range(7):tree(v,i/6-.01+(.05 if i%2 else 0),1.0,2.0,r,('55795c','6d9169'))
    for i in range(6):tree(v,i/5+.04,1.13,2.6,r,('4c6f54','638a60'))
def sign(v,x,y,t,bg,fg,s=.036,round_=0):
    v.rect(x,y,s*1.25,s*1.38*len(t)+.012,bg,False);v.c.select_font_face('Noto Sans CJK SC',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);v.c.set_font_size(s*v.w);v.c.set_source_rgb(*L.hx(fg))
    for i,ch in enumerate(t):e=v.c.text_extents(ch);X,Y=v.P(x+s*.625,y+s*1.38*(i+.5)+.006);v.c.move_to(X-e[0]-e[2]/2,Y-e[1]-e[3]/2);v.c.show_text(ch)
def city(v):
    r=random.Random(21)
    for i in range(12):h=.16+r.random()*.2;x=i/11-.05;v.rect(x,.76-h,.06,h+.2,'c2cdd6',False)
    # broadcast tower with two globes
    X=.31;v.poly([(X-.006,.40),(X+.006,.40),(X+.017,.80),(X-.017,.80)],'a9a7b3',False);v.poly([(X-.05,.82),(X-.008,.66),(X+.008,.66),(X+.05,.82)],'9d9cab',False)
    for y,q in((.665,.034),(.46,.021),(.405,.009)):v.c.arc(*v.P(X,y),q*v.w,0,7);v.c.set_source_rgb(*L.hx('b98a92'));v.c.fill();v.rect(X-q,y-.004,q*2,.007,'e3cfc8',False)
    line(v,(X,.40),(X,.30),'9d9cab',3)
    for x,w,h,c,s in((.05,.10,.42,'9fb1bf','8a9dad'),(.43,.085,.50,'8fa5b6','7b91a4'),(.60,.12,.36,'aebbc2','98a7b1'),(.81,.10,.46,'93a9b8','7f95a6')):
        top=.84-h;v.poly([(x,.9),(x,top+.03),(x+w*.35,top),(x+w,top+.045),(x+w,.9)],c,False);v.poly([(x+w*.62,.9),(x+w*.62,top+.021),(x+w,top+.045),(x+w,.9)],s,False)
        for j in range(int(h*62)):
            y=top+.06+j*.0155
            if y<.83:
                for k in range(5):
                    if r.random()<.34:v.rect(x+w*(.08+k*.18),y,w*.13,.007,WIN,False)
                line(v,(x,y+.011),(x+w,y+.011),s,1)
    for i in range(10):x=i/9-.05;h=.08+r.random()*.10;tower(v,r,x,.88,.09,h,r.choice(['d5c9ba','cdbfb2','c3c0bd']),'b3a89d',4,max(4,int(h*55)),.3)
    # raised road
    v.rect(-.1,.862,1.2,.020,'b9b7b2',False);v.rect(-.1,.858,1.2,.005,'dcd9d2',False)
    for i in range(8):v.rect(i/7-.01,.88,.018,.1,'a3a19d',False)
    for i in range(13):v.rect(r.random(),.8515,.018,.0085,r.choice(['e8e4dc','9c4a42','5d6f86','3f4550']),False)
    # near street: older blocks with signs
    for x,w,y,c in((-.06,.29,.915,'d9c8b4'),(.25,.22,.935,'cfb9a8'),(.49,.26,.92,'dccdb9'),(.77,.33,.93,'cdbcad')):
        v.rect(x,y,w,.4,c,False);v.rect(x-.004,y-.008,w+.008,.011,'8f7d70',False)
        for k in range(int(w/.062)):v.rect(x+.018+k*.062,y+.028,.036,.042,WIN if r.random()<.6 else '7f929d',False);v.rect(x+.018+k*.062,y+.071,.036,.004,'a08f82',False)
    for a in((.225,.885,'茶馆','8f3a33','f3dfae'),(.475,.892,'书店','35586b','f0ead8'),(.742,.880,'饭店','a8453b','f5e2b5')):sign(v,*a[:3],a[3],a[4],.034)
    for k,x in enumerate((-.04,.09,.27,.37,.52,.64,.80,.92)):v.rect(x,1.045,.10,.02,('a8584a','5d7f86','c49a5f')[k%3],False);v.rect(x+.006,1.066,.088,.075,WIN,False)
    v.rect(-.1,1.14,1.2,.2,'8f8d8b',False)
    for x in(.10,.38,.63,.92):tree(v,x,.985,1.5,r);v.rect(x-.006,1.05,.012,.10,'6a5848',False)
def farm(v):
    r=random.Random(9)
    def peak(x,w,h,y,f):
        c=v.c;c.move_to(*v.P(x-w/2,y));c.curve_to(*v.P(x-w*.34,y-h*.55),*v.P(x-w*.30,y-h),*v.P(x-w*.02,y-h));c.curve_to(*v.P(x+w*.26,y-h),*v.P(x+w*.30,y-h*.45),*v.P(x+w/2,y));c.close_path();c.set_source_rgb(*L.hx(f));c.fill()
    for x,w,h in((.02,.17,.20),(.16,.13,.15),(.33,.16,.25),(.47,.12,.17),(.63,.18,.22),(.79,.13,.27),(.95,.18,.18)):peak(x,w,h,.64,'b9cbd1')
    for x,w,h in((-.03,.18,.16),(.11,.15,.21),(.25,.13,.12),(.56,.15,.14),(.71,.16,.19),(.90,.17,.14),(1.02,.15,.2)):peak(x,w,h,.665,'93adac')
    curve(v,[(-.1,.655),(.2,.645),(.5,.66),(.8,.645),(1.1,.655)],'86a583')
    for i in range(16):v.blob(r.random(),.66,.018,'6d9070',r,ln=False)
    # white houses with grey roofs
    for x,y,w in((.40,.672,.062),(.455,.68,.055),(.505,.67,.06),(.555,.682,.05),(.35,.683,.05)):v.rect(x,y,w,.03,'eee8dc',False);roof(v,x-.004,y,w+.008,.020,'5d656d','83898e');v.rect(x+w*.2,y+.009,w*.18,.012,WIN if r.random()<.6 else '7f8f98',False);v.rect(x+w*.62,y+.009,w*.18,.012,'7f8f98',False)
    # terraces: curved banks, some full of water and holding the sky
    y=.705;k=0
    while y<1.27:
        d=.017+.0125*k;f=['8fae78','c3d6de','7e9f6b','a9bf78','cfdde2','86a670','b7c77f','c9d9e0','789a66'][k%9]
        amp=.018+.004*k;ph=k*.75;pts=[(-.12+i*.082,y+amp*math.sin(i*.62+ph)+.010*math.sin(i*1.5+k)) for i in range(17)]
        curve(v,pts,'6b7f55');curve(v,[(a,b+.004+.0011*k) for a,b in pts],f);y+=d;k+=1
    for x,yy,s in((.09,.77,1.),(.86,.80,1.3)):
        for q in range(16):
            a=r.uniform(-.5,.5);X=x+r.uniform(-.02,.02)*s;h=r.uniform(.07,.12)*s;v.c.move_to(*v.P(X,yy));v.c.curve_to(*v.P(X,yy-h*.6),*v.P(X+a*.03,yy-h),*v.P(X+a*.10*s,yy-h*.9));v.c.set_source_rgb(*L.hx(r.choice(['5f8a5c','75a06a','4f7a54'])));v.c.set_line_width(5*s);v.c.stroke()
VI=dict(lanes=lanes,suburbia=suburb,city=city,farmland=farm)
if __name__=='__main__':
    for k,f in VI.items():
        v=L.V(((0,0),(1024,930)));f(v);a=np.frombuffer(v.S.get_data(),np.uint8).reshape(1180,1024,4).copy();al=a[...,3:].astype(float)/255;a[...,:3]=np.clip(a[...,:3]/np.maximum(al,1e-3),0,255);im=Image.fromarray(a[...,[2,1,0,3]]);im.quantize(128,method=2,dither=0).save(f'{OUT}/v-{k}.png')
    # skies: colours top to bottom, cloud in the upper sky, cloud lower down, lit edge
    T=dict(dusk=(['36406a','72709a','c98f98','f0ac86','f6c897'],'56597f','8b7391','e9a18d'),night=(['0f1730','1a2547','2b3862','44507c','626a94'],'1d2747','2c3860','4a5684'),rain=(['4a5568','5f6b7d','768292','8d98a4','a0a9b1'],'505b6d','667282','8d98a4'),day=(['5f97cf','92bbe0','b4d0e8','c3dbec','deebf0'],'f4f7f9','f4f7f9','cfdeea'))
    for n,(g_,a,b,l) in T.items():
        v=L.V(((0,0),(1024,930)));g=C.LinearGradient(0,0,0,.72*930)
        for o,f in zip((0,.4,.7,.9,1),g_):g.add_color_stop_rgb(o,*L.hx(f))
        v.c.set_source(g);v.c.paint()
        if n=='night':      # none near the top: the page stretches that row upwards
            r=np.random.default_rng(3)
            for _ in range(90):x,y,k=r.random()*1024,24+r.random()**1.5*500,r.random();v.c.arc(x,y,.7+k*1.1,0,7);v.c.set_source_rgba(.94,.93,1,.35+.6*k);v.c.fill()
        S_=((.2,.20,.62,.095,1),(.86,.30,.5,.075,2),(.5,.42,.5,.05,3),(.08,.50,.42,.04,4),(.84,.53,.4,.035,5)) if n=='day' else ((.2,.16,.62,.075,1),(.86,.24,.5,.06,2),(.5,.33,.5,.04,3),(.1,.42,.42,.035,4),(.84,.46,.4,.03,5))
        for q in S_:v.cloud(*q[:4],a if q[1]<.3 else b,l,q[4])
        im=cv2.GaussianBlur(v.arr()[:930],(0,0),1.6 if n=='day' else 1.1);cv2.imwrite(f'{OUT}/s-{n}.jpg',(im*255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,89])
