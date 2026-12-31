"""python3 station.py: a/station.mp3 for Lesson 15, the ticket hall of a big railway station. Needs ambience.py beside it.
All made here: a murmur of Kokoro voices nobody in the app has, in a large echoing hall, with footsteps, suitcase wheels, a chime and a train passing outside. Nothing in it can be followed. It loops without a click."""
exec(open('ambience.py').read().split('# market:')[0]);rng=np.random.default_rng(15)
o=murmur(F+G,170,1500);o=room(o,1.5,.035);o=o/rms(o)*swell(4,.22)+noise(45,240)*.40+noise(700,3200)*.05
hall=np.zeros(N)
for at,n,gap,v in((.6,9,.52,.5),(5.2,11,.47,.38),(9.3,6,.56,.45)):                    # people walking past on a stone floor
    for i in range(n):put(hall,at+i*gap+rng.uniform(-.015,.015),knock((160,420,1150),(.03,.018,.007),.12),v*np.sin(np.pi*(i+1)/(n+1)))
t=np.arange(int(3.4*SR))/SR;w=noise(260,2100)[:len(t)]*(.75+.25*np.sign(np.sin(2*np.pi*8.5*t)))                              # a suitcase on wheels, over the joins in the tiles
put(hall,2.4,w*np.sin(np.pi*t/3.4)**2,.33)
for at,f in((7.4,659.3),(7.85,523.3)):put(hall,at,knock((f,f*2,f*3),(.55,.25,.1),1.8),.30)                                  # the two notes before an announcement
t=np.arange(int(5*SR))/SR;put(hall,8.0,noise(40,330)[:len(t)]*np.sin(np.pi*t/5)**2,.75)                                    # a train going by outside
save(o+room(hall,1.8,.045),'station',-28)
