"""python3 ambience.py: market.mp3, teahouse.mp3 and kitchen.mp3 for Lessons 7 to 9, into /a/.
All made here: filtered noise, small synthesised knocks and birds, and a murmur of many Kokoro voices (free, Apache 2.0) none of whom are in the app.
Everything is laid round a circle of LEN seconds, so the end runs into the start and it loops without a click."""
import os,pathlib
src=open('r.py').read().split("os.makedirs('out'")[0];exec(src)
from huggingface_hub import hf_hub_download
A=pathlib.Path(os.environ.get('REPO',pathlib.Path(__file__).resolve().parents[2]))/'a';LEN=12;N=LEN*SR;rng=np.random.default_rng(7);rms=lambda x:np.sqrt((x**2).mean());fr=np.fft.rfftfreq(N,1/SR)
def band(x,lo,hi,k=2):                                                                 # filters round the circle, so no seam
    return np.fft.irfft(np.fft.rfft(x)/np.sqrt((1+(lo/np.maximum(fr,1))**(2*k))*(1+(fr/hi)**(2*k))),N)
noise=lambda lo,hi:(lambda x:x/rms(x))(band(rng.normal(0,1,N),lo,hi))
def swell(n,d):                                                                        # slow changes in level, also circular
    t=np.arange(N)/N*2*np.pi;return 1+d*sum(np.sin(k*t+rng.uniform(0,6.28))/k for k in range(1,n+1))/1.8
def put(o,at,x,g=1):o[(int(at*SR)+np.arange(len(x)))%N]+=x*g
def room(x,s,g):                                                                       # a bit of echo, circular
    n=int(s*SR);h=np.zeros(N);h[0]=1;h[1:n]=rng.normal(0,1,n-1)*np.exp(-np.arange(n-1)/(n/5))*g;return np.fft.irfft(np.fft.rfft(x)*np.fft.rfft(h),N)
def knock(fs,ds,L=.5):                                                                 # something struck: a few ringing tones
    t=np.arange(int(L*SR))/SR;return sum(np.sin(2*np.pi*f*t+i)*np.exp(-t/d)/(i+1) for i,(f,d) in enumerate(zip(fs,ds)))*np.clip(t/.002,0,1)
def bird(f,n):
    o=[]
    for _ in range(n):t=np.arange(int(.075*SR))/SR;o+=[np.sin(2*np.pi*(f*t+rng.uniform(4,9)*1e3*t*t))*np.sin(np.pi*t/.075)**2,np.zeros(int(rng.uniform(.04,.09)*SR))]
    return np.concatenate(o)
TALK=['今天的苹果很新鲜，你看看。','我昨天去了我朋友的家。','下午有时间吗，我们一起去。','这个颜色很漂亮，我很喜欢。','孩子们都在学校里。','明天可能会下雨，记得带伞。','他说他马上就到了。','最近工作太忙了，没有时间休息。']
def murmur(vs,lo,hi):                                                                  # each voice talks round the circle from its own place
    o=np.zeros(N)
    for i,v in enumerate(vs):
        v=torch.load(hf_hub_download('hexgrad/Kokoro-82M-v1.1-zh',f'voices/{v}.pt'),weights_only=True);at=rng.uniform(0,LEN);end=at+LEN*.85
        for j in range(9):
            p=g(TALK[(i*3+j)%len(TALK)])[0]
            with torch.no_grad():x=trim(M(p,v[len(p)-1],rng.uniform(.95,1.15)).numpy().astype(np.float32))
            if at+len(x)/SR>end:break
            put(o,at,x/rms(x),rng.uniform(.5,1));at+=len(x)/SR+rng.uniform(.2,.9)
    o=band(o,lo,hi);return o/rms(o)
def save(o,n,db):
    e=np.convolve(np.r_[o[-SR//4:],o,o[:SR//4]]**2,np.ones(SR//2)/(SR//2),'same')[SR//4:-(SR//4)];o=np.roll(o,-int(e.argmin()))      # start at the quietest moment
    o=o-o.mean();o=o/rms(o)*10**(db/20);o=np.tanh(o/.35)*.35                           # keeps the odd clink from jumping out
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','64k','-ar','44100',str(A/f'{n}.mp3')],input=o.astype(np.float32).tobytes(),check=True)
    print(n,'%.1f dB'%(20*np.log10(rms(o))),'peak %.2f'%np.abs(o).max(),'step at the join %.4f, usual step %.4f'%(abs(o[0]-o[-1]),np.abs(np.diff(o)).mean()))
F=['zf_002','zf_004','zf_017','zf_022','zf_027','zf_032'];G=['zm_011','zm_012','zm_014','zm_020','zm_031','zm_037']
# market: a crowd in the open, carts, bags, birds, a bicycle bell
o=room(murmur(F+G,180,1900),.25,.03);o=o/rms(o)*swell(4,.25)+noise(60,320)*.35+noise(900,4200)*.10*swell(5,.5)
for at in(1.3,4.6,7.9,10.7):r=noise(1800,6500)[:int(.35*SR)];put(o,at,r*np.sin(np.linspace(0,np.pi,len(r)))**2,.22)          # a plastic bag
for at,f,n in((2.2,3300,3),(5.8,3700,4),(9.4,3100,3)):put(o,at,bird(f,n),.30)
for at in(6.6,6.78):put(o,at,knock((2350,3720,5200),(.22,.15,.08),.8),.35)
for at in(3.4,8.6,11.2):put(o,at,knock((190,410),(.05,.03),.2),.7)                                                          # a crate put down
save(o,'market',-27)
# teahouse: a still wooden room, two tables talking low, tea poured, china, a caged bird
o=room(murmur(['zm_011','zm_020','zf_004','zm_037'],140,1000),.5,.03);o=o/rms(o)*swell(3,.3)*.8+noise(50,260)*.45
t=np.arange(int(2.6*SR))/SR;w=noise(500,2600)[:len(t)]*(1+.5*np.sin(2*np.pi*11*t+3*np.sin(2*np.pi*2.3*t)));b=np.zeros(len(t))
for s in range(70):
    a=rng.uniform(0,2.4);u=np.arange(int(.03*SR))/SR;i=int(a*SR);b[i:i+len(u)]+=np.sin(2*np.pi*((600+a*280+rng.uniform(-90,90))*u+4000*u*u))*np.exp(-u/.009)      # drops: the note rises as the cup fills
put(o,3.2,(w*.20+b*.55)*np.clip(t/.3,0,1)*np.clip((2.6-t)/.4,0,1),.8)
for at,f in((1.1,2100),(6.7,2450),(6.95,1900),(10.3,2250)):put(o,at,knock((f,f*1.52,f*2.31),(.07,.05,.03),.4),.42)
for at,f,n in((8.3,2700,4),(11.3,2900,2)):put(o,at,bird(f,n),.22)
save(o,'teahouse',-31)
# kitchen: the fan, a pan sizzling, chopping, a ladle on a wok
o=noise(70,420)*.8+sum(np.sin(2*np.pi*round(f*LEN)/LEN*np.arange(N)/SR) for f in(98,196))*.18
c=np.zeros(N);k=np.flatnonzero(rng.random(N)<380/SR)
for i in k:m=int(rng.uniform(.001,.006)*SR);c[(i+np.arange(m))%N]+=rng.normal(0,1,m)*np.exp(-np.arange(m)/(m/4))*rng.uniform(.2,1)**2
hiss=.6+.4*np.clip(np.sin(2*np.pi*(np.arange(N)/N*2+.1)),-1,1);c=band(c,1700,6500);o+=(c/rms(c)*.50+noise(2200,7000)*.28)*hiss
for i in range(9):put(o,1+i*.21+rng.uniform(-.015,.015),knock((230,520,900),(.035,.02,.01),.15),1.0)
for at in(5.4,5.7,6.3,9.8,10.05):put(o,at,knock((830,1370,2210,3300),(.12,.10,.06,.04),.5),.55)
x=murmur(['zm_012','zf_017'],200,1500);o+=x*.35
save(room(o,.18,.02),'kitchen',-28)
