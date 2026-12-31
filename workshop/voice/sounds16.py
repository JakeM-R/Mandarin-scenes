"""python3 sounds16.py: platform, hotelroom, ring, ringout, rain and rain-bed for Lessons 16 to 18, into out16/.
All made here by code: filtered noise, struck tones and, for the platform, a far-off murmur of Kokoro voices none of whom are in the app.
The loops are laid round a circle, so the end runs into the start and they loop without a click. ring and ringout play once.
Uses the same helpers as ambience.py. Lessons 19 to 24 use rain and hotelroom too."""
import subprocess,numpy as np,os
src=open('ambience.py').read().split('TALK=[')[0].split('\n');exec('\n'.join(l for l in src if not l.startswith('"""python3')and not l.startswith('All made')and not l.startswith('Everything')))
exec('TALK=['+open('ambience.py').read().split('TALK=[')[1].split('def save(')[0])
rng=np.random.default_rng(1618);OUT='out16/'
def out(o,n,db=None,bits='64k'):
    if db is not None:o=o-o.mean();o=o/rms(o)*10**(db/20);o=np.tanh(o/.35)*.35
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a',bits,'-ar','44100',OUT+n+'.mp3'],input=o.astype(np.float32).tobytes(),check=True)
    print(n,'%.1fs'%(len(o)/SR),'%.1f dB'%(20*np.log10(rms(o))),'peak %.2f'%np.abs(o).max(),'step at the join %.4f, usual step %.4f'%(abs(o[0]-o[-1]),np.abs(np.diff(o)).mean()))
def quiet(o):                                                                         # start at the quietest moment
    e=np.fft.irfft(np.fft.rfft(o**2)*np.fft.rfft(np.r_[np.ones(SR//4),np.zeros(N-SR//2),np.ones(SR//4)]),N);return np.roll(o,-int(e.argmin()))
# platform: a big hall, a train idling, far voices, wheeled cases, a two-note chime a long way off
o=room(murmur(['zf_017','zf_027','zf_032','zm_011','zm_014','zm_020','zm_031','zm_037'],200,1300),1.1,.035);o=o/rms(o)*swell(3,.25)*.62
t=np.arange(N)/SR;hum=sum(a*np.sin(2*np.pi*round(f*LEN)/LEN*t+i) for i,(f,a) in enumerate(((50,.5),(100,1),(150,.45),(200,.35),(300,.15))))
o+=hum/rms(hum)*.30+noise(50,260)*.55+noise(1200,4200)*.10*swell(4,.4)
for at,L in((2.0,2.6),(8.1,2.2)):                                                       # a case rolling over the joins
    n=int(L*SR);w=noise(250,1800)[:n]*np.sin(np.linspace(0,np.pi,n))**2;u=np.arange(n)/SR;w*=.55+.45*(np.mod(u*7.5,1)<.3);put(o,at,w,.38)
c=np.zeros(N)
for at,f in((5.3,659),(5.85,523)):put(c,at,knock((f,f*2,f*3.01),(.5,.25,.12),1.6),.5)
o+=room(c,1.4,.03)*.5
out(quiet(room(o,.3,.01)),'platform',-28)
# hotelroom: nearly nothing. The air conditioning, and the city through the glass
o=noise(45,240)*swell(3,.12)+noise(240,900)*.16+noise(2000,5000)*.02
for at in(4.2,9.1):n=int(2.6*SR);put(o,at,noise(80,420)[:n]*np.sin(np.linspace(0,np.pi,n))**2,.45)      # a car, far below
out(quiet(o),'hotelroom',-41)
# rain: light, on a street and on umbrellas, with one drip
o=noise(700,7000)*.55*swell(5,.14)+noise(250,1400)*.38+noise(50,200)*.22
def drops(rate,lo,hi,d):
    c=np.zeros(N)
    for i in rng.integers(0,N,int(rate*LEN)):
        m=int(d*rng.uniform(.5,1.6)*SR);u=np.arange(m)/SR;f=rng.uniform(lo,hi);c[(i+np.arange(m))%N]+=np.sin(2*np.pi*f*u)*np.exp(-u/(d/4))*rng.uniform(.15,1)**2.2
    return c/rms(c)
o+=drops(260,1800,5200,.007)*.42+drops(26,380,900,.022)*.30
for i in range(8):put(o,.6+i*1.5+rng.uniform(-.12,.12),knock((rng.uniform(900,1250),1900),(.03,.015),.12),.8)
o=quiet(o);out(o,'rain',-30);out(o,'rain-bed',-40)
# ring: the phone by the bed, two rings. Then silence, as you pick it up
def bell(L):
    u=np.arange(int(L*SR))/SR;tr=.5+.5*np.sign(np.sin(2*np.pi*13*u));tr=np.convolve(tr,np.ones(150)/150,'same')
    return (np.sin(2*np.pi*880*u)*tr+np.sin(2*np.pi*1108*u)*(1-tr)+.22*np.sin(2*np.pi*2640*u)*tr)*np.clip(u/.01,0,1)*np.clip((L-u)/.05,0,1)
z=lambda s:np.zeros(int(s*SR));o=np.r_[z(.08),bell(1.0),z(.75),bell(1.0),z(.25)]
h=rng.normal(0,1,int(.12*SR))*np.exp(-np.arange(int(.12*SR))/(.025*SR));o=o+.05*np.convolve(o,h)[:len(o)];o=o/np.abs(o).max()*.22;out(o,'ring')
# ringout: what you hear when you call someone in China: 450 Hz, a second on and four off. Shortened, so nobody waits
u=np.arange(int(1.0*SR))/SR;p=np.sin(2*np.pi*450*u)*np.clip(u/.01,0,1)*np.clip((1-u)/.01,0,1);o=np.r_[z(.15),p,z(1.4),p,z(.35)];o=np.tanh(o*1.3)*.13+np.random.default_rng(3).normal(0,.0012,len(o));out(o,'ringout')
