# everyone beside Li Ming, faces the same size, then whole figures
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
R=str(__import__('pathlib').Path(__file__).resolve().parents[2])+'/';N=__import__('json').load(open(R+'workshop/sizing/pics/a/numbers-13-24.json'))
L=[('Li Ming','pln',428*1.7778,182*1.7778,307*1.7778,1520),('Waitress, day off','p13',644,463,710,1280),('Teahouse owner','p14',760,365,576,1600),('Ticket clerk','p15',760,328,553,1520),('Cook, travelling','p16',638,430,707,1280),('Newcomer','pnc',631,445,692,1280),('Wang Lan','wl-body',388,276,386,900),('Driver','dr-body',390,190,345,900),('Woman','p18a',640,500,760,1280),('Man','p18b',640,460,720,1280)]
S={'pln':'l19-liming-indoors','p13':'l13-waitress-day-off','p14':'l14-teahouse-owner-cage','p15':'l15-ticket-clerk','p16':'l16-cook-travelling','pnc':'l24-newcomer','p18a':'l18-stranger-1','p18b':'l18-stranger-2'}
W,H1,H2=400,470,560;f=lambda s:ImageFont.truetype('DejaVuSans.ttf',s);O=Image.new('RGB',(W*10,H1+H2+70),'#dfe2e6');d=ImageDraw.Draw(O)
for i,(t,n,ex,ey,ch,w) in enumerate(L):
    im=Image.open(R+(f'a/{n}.png' if 'body' in n else f'workshop/sizing/pics/a/{n}.webp')).convert('RGBA');z=900/w;ex,ey,ch=ex*z,ey*z,ch*z;x=i*W;d.rectangle((x+3,3,x+W-4,H1+H2+66),fill='#eef0f2');d.text((x+W/2,36),t,font=f(30),fill='#222',anchor='mm')
    def put(k,y0,h,top):
        v=im.resize((round(im.width*k),round(im.height*k)),3);q=Image.new('RGBA',(W-8,h),(0,0,0,0));q.paste(v,(round((W-8)/2-ex*k),round(top-ey*k)));O.paste(q,(x+4,y0),q)
    face=n not in('p18a','p18b');put(150/(ch-ey) if face else .55,70,H1-10,235 if face else 190);put((62 if face else 58)/(ch-ey),70+H1,H2-6,145)
d.line((W,70,W,H1+H2+66),fill='#c0392b',width=4);O.save(R+'workshop/sizing/everyone-beside-li-ming.png')
