"""Paints a picture over into the airport's style: hardly any ink lines, smooth light, blurred reflections, indigo shadows.
Turns NAME-fixed.png into NAME-soft.png. solid: outlines that must not smear with the ground. sharp: signs to keep crisp. Both in 720-wide pixels."""
import cv2,pathlib,numpy as np
D=pathlib.Path(__file__).resolve().parent;f32=np.float32
CAR=[(503,611),(520,607),(562,604),(562,592),(619,592),(620,608),(660,623),(690,652),(717,711),(721,716),(721,874),(545,873),(526,888),(512,885),(503,868),(499,821),(470,791),(459,789),(446,716),(451,675),(460,658),(481,631)]
k=720/941
P={'hotel':dict(solid=[CAR],sharp=[(561,590,618,617),(37,420,111,445)],ground=.52),
   'taxi-rank':dict(solid=[[((x-107.8)/.869,(y-209.2)/.869) for x,y in CAR]],sharp=[(521,438,588,470)],ground=.52),
   'wrong-hotel':dict(solid=[[(x*k,y*k) for x,y in((735,795),(780,780),(941,778),(941,1115),(835,1130),(800,1130),(778,1080),(720,1010),(703,920),(715,850))]],sharp=[(822*k,748*k,905*k,784*k),[(83*k,443*k),(296*k,500*k),(296*k,558*k),(83*k,512*k)]],ground=.55)}
def soften(im,solid=(),sharp=(),ground=.52):
    im=cv2.resize(im,(1440,2560),interpolation=cv2.INTER_AREA);o=im.astype(f32)
    cl=cv2.morphologyEx(im,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(9,9))).astype(f32)   # thin dark lines take the colour beside them
    w=np.clip((cl-o).mean(2,keepdims=True)/26,0,1)*.76;o=(o*(1-w)+cl*w).clip(0,255).astype(np.uint8)
    for _ in range(3):o=cv2.bilateralFilter(o,11,26,7)                                        # grain and jagged patches
    o=o.astype(f32);crisp=o.copy();o=o*.68+cv2.GaussianBlur(o,(0,0),3)*.32
    y=np.linspace(0,1,2560)[:,None];g=np.repeat(np.clip((y-ground)/.09,0,1).astype(f32),1440,1);m=np.zeros(g.shape,np.uint8)
    for q in solid:cv2.fillPoly(m,[np.int32(f32(q)*2)],255)
    g*=1-cv2.GaussianBlur(m.astype(f32)/255,(0,0),2.5);g=g[...,None]
    n=1-m.astype(f32)[...,None]/255;s=cv2.blur(cv2.GaussianBlur(o*n,(0,0),4),(9,61))/np.maximum(cv2.blur(cv2.GaussianBlur(n[...,0],(0,0),4),(9,61)),.05)[...,None]
    o=o*(1-g*.8)+s*g*.8                                                                       # the ground: long, blurred reflections
    o=o+cv2.GaussianBlur(np.clip(o-120,0,255),(0,0),26)*.5;sh=np.clip(1-o.mean(2,keepdims=True)/128,0,1);o=o+sh*f32([32,13,19])
    a=np.zeros(m.shape,f32)
    for q in sharp:
        if isinstance(q,tuple):x0,y0,x1,y1=q;q=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
        cv2.fillPoly(a,[np.int32(f32(q)*2)],1)
    a=cv2.GaussianBlur(a,(0,0),2.5)[...,None];o=o*(1-a)+(im*.75+crisp*.25+f32([8,3,5]))*a
    return o.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    for n,q in P.items():cv2.imwrite(str(D/f'{n}-soft.png'),soften(cv2.imread(str(D/f'{n}-fixed.png')),**q));print(n)
