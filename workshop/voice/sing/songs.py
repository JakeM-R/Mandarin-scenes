"""The songs. N: notes. Each: words, pinyin, speed, notes (midi.., beats, rest after, cents off, cents it slides, vibrato), and lines drawn on top"""
W='我爱唱歌，我爱唱歌！';PY=['wo3','ai4','chang4','ge1']*2;N=[58,61,63,61,58,61,63,66]
GOOD=[(n,b,.35 if i==3 else 0,0,0,None) for i,(n,b) in enumerate(zip(N,[1,1,1,2,1,1,1,2.6]))]
BAD=[(n,b,.4 if i==3 else 0,o,s,v) for i,(n,b,o,s,v) in enumerate(zip(N,[1.1,1.4,.7,2.4,.75,1.5,1.1,3.2],[0,-30,-150,-240,80,-180,-260,-230],[0,-40,-60,-130,-30,-60,-40,0],[None,None,None,45,None,None,None,55]))]
BEND={7:([0,.12,.35,.5,.56,.64,1],[-260,-60,60,90,0,-90,-170])}
S={'w-22-song':dict(t=W,py=PY,n=GOOD,bpm=112,say=1),'w-22-songbad':dict(t=W,py=PY,n=BAD,bpm=112,bend=BEND,jit=22,say=1)}
