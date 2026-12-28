import base64,json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files'])
    g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/k/k.html');g.wait_for_timeout(800)
    for n in('alb','sun','lamp','nor','dep','id','kind'): open(n+'.png','wb').write(base64.b64decode(g.evaluate(f"pass('{n}')").split(',')[1]))
    json.dump(g.evaluate('kinds'),open('kinds.json','w'))
    P={'card':[[.235,.79,-.45],[.425,.79,-.47],[.425,.905,-.5],[.235,.905,-.48]],'sill':[[-.36,1.0,-.95],[.14,1.0,-.95],[-.25,1.36,-.95]],'hook':[[.985,1.27,-.52],[.985,1.27,-.35]],'shelf':[[.95,1.673,-.6],[.95,1.673,-.3],[.95,1.673,-.36]],'wall':[[.86,1.95,-1]],'win':[[-.72,2.2,-1.12],[.62,.98,-1.12]]}
    json.dump({k:g.evaluate('a=>proj(a)',v) for k,v in P.items()},open('proj.json','w'));b.close()
import cv2,numpy as np
cv2.imwrite('t.png',np.hstack([cv2.resize(cv2.imread(n+'.png'),(420,630),interpolation=3) for n in('alb','sun','lamp','nor')]))
print(open('proj.json').read())
