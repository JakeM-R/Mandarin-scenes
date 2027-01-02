"""python3 plot.py out.png file...: spectrogram and measured pitch"""
import sys,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt,librosa
from wl import rd;from notes import f0
F=sys.argv[2:];fig,ax=plt.subplots(len(F),1,figsize=(15,3.1*len(F)),squeeze=False)
for a,p in zip(ax[:,0],F):
    x=rd(p);x=x/abs(x).max();S=librosa.amplitude_to_db(abs(librosa.stft(x,n_fft=1024,hop_length=120)),ref=np.max);a.imshow(S[:342],origin='lower',aspect='auto',extent=[0,len(x)/24000,0,8000],vmin=-75,cmap='magma');t,f=f0(x);f[f==0]=np.nan;b=a.twinx();b.plot(t,f,'c',lw=2);b.set_ylim(100,900);a.set_title(p.split('/')[-1],fontsize=9)
plt.tight_layout();plt.savefig(sys.argv[1],dpi=65)
