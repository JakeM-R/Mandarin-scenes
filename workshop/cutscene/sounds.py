"""python3 sounds.py ride.mp3: the cutscene's sounds, into a/.
cs-slow.mp3: a car going slowly down a wet street. cs-stop-little.mp3 and cs-stop-big.mp3: it rolls to a stop, a faint tick of grit, then settles."""
import sys,subprocess,pathlib,wave,numpy as np
from scipy.signal import butter,sosfilt
A=pathlib.Path(__file__).resolve().parents[2]/'a';sr=44100
f=lambda x,k,c:sosfilt(butter(2,c,k,fs=sr,output='sos'),x)
def save(o,n):
    w=wave.open('/tmp/x.wav','wb');w.setparams((1,2,sr,len(o),'NONE',''));w.writeframes((o.clip(-1,1)*32000).astype('<i2').tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/x.wav','-b:a','96k',str(A/n)],check=True)
def engine(t,rev):                                          # a soft four-cylinder purr; rev in turns a second
    p=2*np.pi*np.cumsum(rev)/sr;r=np.random.default_rng(3);wob=1+.12*f(r.normal(0,1,len(t)),'low',6)*40
    return f((np.sin(2*p)+.5*np.sin(4*p+.6)+.22*np.sin(p+1)+.16*np.sin(6*p+2))*wob,'low',260)
rms=lambda x:np.sqrt((x**2).mean())
# slow car: the ride's own tyre sound, slowed and dulled, with the engine under it
raw=subprocess.run(['ffmpeg','-loglevel','error','-stream_loop','-1','-i',sys.argv[1],'-t','9','-af',f'asetrate=44100*0.55,aresample={sr}','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout
x=np.frombuffer(raw,np.float32)[:int(9*sr)].astype(float);t=np.arange(len(x))/sr;x=f(f(x,'low',650),'high',70);e=engine(t,17+1.2*np.sin(t*.7))
x=x/rms(x)*.020+e/rms(e)*.017
for b in(1.7,4.1,4.32,6.9):a=t-b;x+=np.where(a>0,np.sin(2*np.pi*54*a)*np.exp(-a*20),0)*.05     # joins in the road
save(x*np.clip(t/.3,0,1)*np.clip((9-t)/.3,0,1),'cs-slow.mp3')
for STOP,n in((2.9,'little'),(2.3,'big')):
    N=int(4.2*sr);t=np.arange(N)/sr;r=np.random.default_rng(8);v=np.clip(1-t/STOP,0,1);road=f(r.normal(0,1,N),'band',[110,620]);o=road/rms(road)*.013*v**.6
    e=engine(t,13+5*v);o+=e/rms(e)*.012*np.clip((STOP+.7-t)/.6,0,1)
    g=np.zeros(N)
    for k in np.flatnonzero(r.random(N)<16*v**.7/sr):m=min(N-k,900);g[k:k+m]+=r.normal(0,1,m)*np.exp(-np.arange(m)/150)*r.uniform(.3,1)
    g=f(g,'band',[500,1900]);o+=g/np.abs(g).max()*.030                                       # grit: barely there
    a=t-STOP+.02;o+=np.where(a>0,np.sin(2*np.pi*58*a)*np.exp(-a*15),0)*.055;save(o*np.clip(t/.3,0,1),f'cs-stop-{n}.mp3')
