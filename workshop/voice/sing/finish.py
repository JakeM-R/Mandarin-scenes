"""python3 finish.py raw.wav out.mp3 [say] [loud]: a small tone match to her speech, her spoken question, her usual loudness, mp3.
The tone match is one smooth curve, half of the difference from her saying the same words, never more than 4 dB"""
from ksing import *;from ksing import _ns;from wl import wr,mp3,rd;import librosa,sys,os
from scipy.signal import firwin2,fftconvolve
C=np.array([150,300,600,1200,2400,4000,6000,8500])
def ltas(x):
    S=abs(librosa.stft(x,n_fft=2048,hop_length=480))**2;p=S.sum(0);s=S[:,p>p.max()*.01].mean(1);f=np.arange(1025)*SR/2048;r=np.array([10*np.log10(s[(f>=c/1.45)&(f<c*1.45)].sum()/s.sum()+1e-12) for c in C]);return r
def match(x,words,cap=4,share=.5):
    ref=_ns['dur'](words,.8)[0];g=np.clip((ltas(ref)-ltas(x))*share,-cap,cap);g=np.convolve(np.pad(g,1,'edge'),[.25,.5,.25],'valid');g[-1]=min(g[-1],2);f=np.concatenate([[0],C,[12000]]);h=firwin2(513,f/12000,10**(np.concatenate([[g[0]],g,[0]])/20));return fftconvolve(x,h,'same').astype(np.float32),np.round(g,1)
def level(y,v=.1):e=env(y);a=e>e.max()*.1;return y*(v/np.sqrt((y[a]**2).mean()))
def question():
    t='我爱唱歌！好听吗？';x,ps,c=_ns['dur'](t,1);i=ps.index('!');ns={};src=open('rec.py').read();exec(src[src.index('def cutpt'):src.index('GAP=')],dict(env=env,SR=SR,np=np),ns)
    return _ns['trim'](x[cut(x,c[i+1],c[i+2]):])
def cut(x,a,b):e=env(x,160);i=int((a-.04)*SR);j=int((b+.07)*SR);return i+int(np.argmin(e[i:j]))
def finish(x,out,words,say=False,loud=1.,gap=.28):
    x,g=match(x,words);e=env(x);o=np.where(e>e.max()*.02)[0];x=x[max(0,o[0]-int(.06*SR)):o[-1]+int(.03*SR)].copy();n=int(.07*SR);x[-n:]*=np.linspace(1,0,n)**1.5;x[:480]*=np.linspace(0,1,480);x=level(x)
    if say:x=np.concatenate([x,np.zeros(int(gap*SR),np.float32),level(question())])
    x=np.concatenate([np.zeros(int(.03*SR)),x,np.zeros(int(.08*SR))])*loud;pk=abs(x).max()
    if pk>.95:
        import scipy.ndimage as nd;m=nd.minimum_filter1d(np.minimum(1,.93/np.maximum(nd.maximum_filter1d(abs(x),241),1e-6)),481);x=x*nd.uniform_filter1d(m,481);x=np.clip(x,-.95,.95)
    mp3(out,x);return g
