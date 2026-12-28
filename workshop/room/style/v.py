import cairocffi as C,numpy as np,random,math
W,H=1000,1500
hx=lambda h:tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
class V:
    def __init__(s,box,line=None,lw=1.6):
        s.S=C.ImageSurface(C.FORMAT_ARGB32,W,H);s.c=C.Context(s.S);(s.x0,s.y0),(s.x1,s.y1)=box;s.w=s.x1-s.x0;s.h=s.y1-s.y0;s.line=line;s.lw=lw
        s.c.set_line_join(C.LINE_JOIN_ROUND);s.c.set_line_cap(C.LINE_CAP_ROUND)
    def P(s,x,y): return s.x0+x*s.w,s.y0+y*s.h
    def poly(s,pts,f,ln=True,a=1):
        c=s.c
        for i,p in enumerate(pts): (c.line_to if i else c.move_to)(*s.P(*p))
        c.close_path();c.set_source_rgba(*hx(f),a);c.fill_preserve() if ln and s.line else c.fill()
        if ln and s.line: c.set_source_rgba(*hx(s.line),.75);c.set_line_width(s.lw);c.stroke()
    def rect(s,x,y,w,h,f,ln=True,a=1): s.poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],f,ln,a)
    def blob(s,cx,cy,r,f,rnd,n=9,sq=.85,ln=True):
        c=s.c;X,Y=s.P(cx,cy);R=r*s.w;pts=[(X+math.cos(t)*R*(1+rnd.uniform(-.1,.12)),Y+math.sin(t)*R*sq*(1+rnd.uniform(-.1,.12))) for t in[2*math.pi*i/n for i in range(n)]]
        m=[((pts[i][0]+pts[(i+1)%n][0])/2,(pts[i][1]+pts[(i+1)%n][1])/2) for i in range(n)];c.move_to(*m[-1])
        for i in range(n):
            p,q=pts[i],m[i];o=c.get_current_point();c.curve_to((o[0]+2*p[0])/3,(o[1]+2*p[1])/3,(q[0]+2*p[0])/3,(q[1]+2*p[1])/3,*q)
        c.set_source_rgb(*hx(f));c.fill_preserve() if ln and s.line else c.fill()
        if ln and s.line: c.set_source_rgba(*hx(s.line),.7);c.set_line_width(s.lw);c.stroke()
    def cloud(s,cx,cy,w,h,f,lit,rnd):
        for col,dy in((lit,.012),(f,0)):
            c=s.c;r=random.Random(rnd);n=9;pts=[(cx-w/2,cy)];
            for i in range(n+1): t=i/n;pts.append((cx-w/2+w*t,cy-h*math.sin(math.pi*t)**.7*r.uniform(.6,1.1)))
            pts.append((cx+w/2,cy));top=len(pts);pts+=[(cx+w/2-w*k/6,cy+h*.16*math.sin(math.pi*k/6)*r.uniform(.3,1.3)) for k in range(1,6)];X=[s.P(cx+(a-cx)*(1 if dy==0 else .93),b+dy*.55) for a,b in pts];c.move_to(*X[0])
            for a,b in zip(X,X[1:]): c.curve_to(a[0]+(b[0]-a[0])*.2,a[1]-7,b[0]-(b[0]-a[0])*.2,b[1]-7,*b)
            c.curve_to(X[-1][0]-20,X[-1][1]-2,X[0][0]+20,X[0][1]+2,*X[0]);c.set_source_rgb(*hx(col));c.fill()
    def sky(s,hor):
        g=C.LinearGradient(0,s.y0,0,s.y0+hor*s.h)
        for o,f in((0,'36406a'),(.4,'72709a'),(.7,'c98f98'),(.9,'f0ac86'),(1,'f6c897')): g.add_color_stop_rgb(o,*hx(f))
        s.c.set_source(g);s.c.paint()
        for a in((.2,.16,.62,.075,1),(.86,.24,.5,.06,2),(.5,.33,.5,.04,3),(.1,.42,.42,.035,4),(.84,.46,.4,.03,5)): s.cloud(*a[:4],'56597f' if a[1]<.3 else '8b7391','e9a18d',a[4])
    def arr(s): 
        a=np.frombuffer(s.S.get_data(),np.uint8).reshape(H,W,4)[...,:3].astype(np.float32)/255;return a
def wins(v,r,x,y,w,h,nx,ny,p=.4,f='ffd08a'):
    for i in range(nx):
        for j in range(ny):
            if r.random()<p: v.rect(x+w*(i+.28)/nx,y+h*(j+.3)/ny,w*.44/nx,h*.4/ny,f,False)
def lanes(v):
    r=random.Random(3);v.sky(.66)
    for i in range(13):
        h=.05+r.random()*.09;x=i/12-.05;v.rect(x,.66-h,.075,h+.05,'8a7898',False)
    for row,(y,sc,wl,rf) in enumerate(((.66,.55,'8c7a8e','74607a'),(.73,.8,'9a8590','6d5468'),(.83,1.15,'a88f90','6a4a58'))):
        x=-.12-r.random()*.1
        while x<1.1:
            w=(.2+r.random()*.08)*sc*1.3;h=.07*sc
            v.rect(x+.012,y,w-.024,.4,wl);wins(v,r,x+.02,y+.015,w-.04,.075*sc,3,1,.65);v.poly([(x-.012,y+.008),(x+w*.12,y-h),(x+w*.88,y-h),(x+w+.012,y+.008)],rf)
            if v.line and sc>.7:
                for k in range(1,8): 
                    t=k/8;a=v.P(x+w*.12+w*.76*t,y-h);b=v.P(x-.012+(w+.024)*t,y+.008);v.c.move_to(*a);v.c.line_to(*b);v.c.set_source_rgba(.15,.1,.15,.3);v.c.set_line_width(1);v.c.stroke()
            x+=w+r.random()*.015
        if row<2:
            for _ in range(3): v.blob(r.random(),y+.09*sc,.055*sc,'4f665c',r)
def suburb(v):
    r=random.Random(8);v.sky(.62)
    v.poly([(-.1,.62),(.15,.57),(.4,.6),(.7,.55),(1.1,.61),(1.1,.8),(-.1,.8)],'7d7a98',False);v.poly([(-.1,.66),(.3,.625),(.7,.655),(1.1,.63),(1.1,1.1),(-.1,1.1)],'66806f',False)
    for i in range(14): v.blob(i/13,.655+r.random()*.012,.032,'54705f',r)
    for y,sc in((.72,.62),(.86,1.05)):
        v.poly([(-.1,y+.07*sc),(1.1,y+.06*sc),(1.1,1.1),(-.1,1.1)],'7c9074' if sc<1 else '6d8468',False)
        x=-.08+r.random()*.06
        while x<1.05:
            w=.23*sc;h=.085*sc;wl=r.choice(['d3b9a4','c6a59b','b9b0ad']);v.rect(x,y-h*.1,w,h*1.1,wl);v.poly([(x-.015,y-h*.05),(x+w/2,y-h*1.15),(x+w+.015,y-h*.05)],r.choice(['7a4f52','665a74','8a5a4c']));wins(v,r,x+w*.08,y+h*.12,w*.84,h*.6,3,1,.9);v.blob(x+w+.045*sc,y+h*.45,.05*sc,'48685a',r);x+=w+.1*sc
        for k in range(12): v.rect(k/11-.02,y+h*1.05,.012,.03*sc,'d9cdbd',False)
def city(v):
    r=random.Random(5);v.sky(.74)
    for col,n,lo,hi,base in(('9a86a0',14,.12,.34,.74),('766a8d',11,.16,.42,.82),('544f70',8,.14,.34,.98)):
        for i in range(n):
            w=.06+r.random()*.06+(.05 if n<9 else 0);h=lo+r.random()*(hi-lo);x=i/(n-1)-.06+r.random()*.03
            v.rect(x,base-h,w,h+.3,col,n<14);wins(v,r,x,base-h,w,h+.1,4 if n<14 else 3,int((h+.1)*(30 if n<9 else 40)),.42 if n<14 else .22)
            if r.random()<.25: v.rect(x+w*.47,base-h-.05,w*.06,.05,col,False)
def farm(v):
    r=random.Random(4);v.sky(.58)
    v.poly([(-.1,.58),(.1,.5),(.27,.55),(.46,.47),(.66,.545),(.85,.49),(1.1,.57),(1.1,.7),(-.1,.7)],'857fa0',False);v.poly([(-.1,.61),(.2,.565),(.5,.6),(.8,.56),(1.1,.6),(1.1,.8),(-.1,.8)],'68798a',False)
    ys=[.615,.65,.695,.755,.835,.95,1.1];cs=['88966f','e3a98a','7d9168','a3a06e','d99a86','6f8a60']
    for a,b,f in zip(ys,ys[1:],cs):
        k=lambda x,y:(x,y+.012*math.sin(x*5+y*20));xs=[-.1+i*.1 for i in range(13)];v.poly([k(x,a) for x in xs]+[k(x,b) for x in xs[::-1]],f)
        cut=r.uniform(.25,.75);v.poly([k(cut,a),k(cut+.02,a),k(cut+.1,b),k(cut+.05,b)],'5f7458',False)
    for i in range(6): v.blob(.04+i*.045,.63,.026,'4e6a58',r)
    v.rect(.64,.6,.12,.045,'cdb3a2');v.poly([(.625,.603),(.655,.565),(.745,.565),(.775,.603)],'71505a');wins(v,r,.645,.605,.11,.035,3,1,1);v.blob(.81,.61,.036,'47654f',r);v.blob(.6,.622,.026,'54705a',r)
VIEWS=dict(lanes=lanes,suburbia=suburb,city=city,farmland=farm)
def view(n,box,line=None): 
    v=V(box,line);VIEWS[n](v);return v.arr()
