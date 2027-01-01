"""The songs. N: notes. Each: words, pinyin, speed, notes (midi.., beats, rest after, cents off, cents it slides, vibrato), and lines drawn on top"""
W='我爱唱歌，我爱唱歌！';PY=['wo3','ai4','chang4','ge1']*2;N=[58,61,63,61,58,61,63,66]
GOOD=[(n,b,.35 if i==3 else 0,0,0,None) for i,(n,b) in enumerate(zip(N,[1,1,1,2,1,1,1,2.6]))]
BAD=[(n,b,.4 if i==3 else 0,o,s,v) for i,(n,b,o,s,v) in enumerate(zip(N,[1.1,1.4,.7,2.4,.75,1.5,1.1,3.2],[0,-30,-150,-240,80,-180,-260,-230],[0,-40,-60,-130,-30,-60,-40,0],[None,None,None,45,None,None,None,55]))]
BEND={7:([0,.12,.35,.5,.56,.64,1],[-260,-60,60,90,0,-90,-170])}
S={'w-22-song':dict(t=W,py=PY,n=GOOD,bpm=112,say=1),'w-22-songbad':dict(t=W,py=PY,n=BAD,bpm=112,bend=BEND,jit=22,say=1)}
# louder, prouder, a tone higher and further out: each 我爱 lands somewhere new, and she hangs on to a top note she never reaches
S['w-22-songbad2']=dict(t='我爱，我爱，我爱唱歌！',py=['wo3','ai4']*3+['chang4','ge1'],bpm=116,jit=26,loud=1.4,n=[(m,b,r,o,s,v) for m,b,r,o,s,v in zip([60,63,60,63,60,63,65,68],[.8,1.6,.7,1.9,.8,1.5,1.2,4.4],[0,.3,0,.3,0,0,0,0],[-60,-220,130,-330,-170,90,-310,-280],[0,-90,0,120,-40,-90,-60,0],[None,45,None,55,None,None,None,80])],bend={7:([0,.1,.28,.42,.5,.56,.75,1],[-300,-120,40,110,120,-60,-120,-240])})
B24=[61,58,61,58,63,61,58,[(56,1),(54,2.6)]];P24=['zai4','jian4']*2+['wo3','de5','peng2','you3']
S['w-24-song']=dict(t='再见，再见，我的朋友！',py=P24,bpm=88,n=[(m,b,r,0,0,None) for m,b,r in zip(B24,[1,1.8,1,1.8,1,1,1,3.6],[0,.3,0,.3,0,0,0,0])])
S['w-24-songbad']=dict(t='再见，再见，我的朋友！',py=P24,bpm=86,jit=22,n=[(m,b,r,o,s,v) for m,b,r,o,s,v in zip([61,58,61,58,63,61,58,54],[1.1,2,.8,2.4,1.4,.8,1.3,4],[0,.3,0,.4,0,0,0,0],[0,-170,110,-300,-250,90,-260,180],[-30,-80,-60,110,-90,-40,-60,-150],[None,40,None,50,None,None,None,70])],bend={4:([0,.4,.7,1],[-220,-20,60,-80])})
# the same sour goodbye as a score: notes that slide into the next wrong one
S['w-24-songbad']['score']=[([(61,.5),(60,.6)],1.1,0),([(57,.8),(56,1.2)],2,.3),(62,.8,0),([(56,1),(55,1.4)],2.4,.4),([(60,.5),(61,.5),(62,.4)],1.4,0),(62,.8,0),(56,1.3,0),([(56,1.2),(55,1.2),(54,.8),(55,.8)],4,0)]
