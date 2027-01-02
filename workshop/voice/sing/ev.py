"""python3 ev.py file...: every measurement for each file, next to her speech. Speech recognition separately (asrx.py), for memory."""
from wl import *
import glob
ref=np.load('/home/claude/work/out/ref.npy')
K=['1-2k','2-3.5k','3.5-5.5k','5.5-8k','8-11k','hnr','cpps','hi_crest','hi_periodic','mos','sig','p808','same']
print(f'{"":26}',' '.join(f'{k[:8]:>8}' for k in K))
for f in sys.argv[1:]:
    x=rd(f);x=x/np.abs(x).max()*.7;r=dict(measure(x),**buzz(x),**mos(x),same=float(emb(x)@ref));print(f'{os.path.basename(f):26}',' '.join(f'{r[k]:8.2f}' for k in K),flush=True)
