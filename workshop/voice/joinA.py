src=open('altA.py').read().split('\nT={')[0].replace('altA/','altB/').replace("'altA'","'altB'");exec(src);import os;os.makedirs('altB',exist_ok=True);inf={}
def trim(x):
    e=env(x);i=np.where(e>e.max()*.03)[0];return fade(x[max(0,i[0]-int(.04*SR)):min(len(x),i[-1]+int(.08*SR))])
def go(k,parts,t):
    for s in((1,1.08,.94,.86) if k=='h-ok1' else (.8,.86,.74)):
        for n in range(3):
            xs=[]
            for p in parts:
                x=third(p,s)[0] if n==0 else dur(p,s)[0] if n==1 else line(p.replace('！','。').replace('，','。'),s)[0]
                x=trim(x);xs+=[x*(.1/np.sqrt((x**2).mean())),np.zeros(int((.16 if k=='h-ok1' else .4)*SR),np.float32)]
            f=f'{k}_j{n}_{s}';save(f,np.concatenate(xs[:-1]),t,'','','');a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'altB/{f}.mp3','-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
            a=np.concatenate([np.zeros(4800,np.float32),a,np.zeros(8000,np.float32)]);sg=list(W.transcribe(a,language='zh',beam_size=5,condition_on_previous_text=False)[0]);h=''.join(z.text for z in sg)
            print('GOOD' if py(h)==py(t) else 'no',f,inf[f]['d'],h,flush=True)
def who(v):probe.V=torch.load(hf_hub_download('hexgrad/Kokoro-82M-v1.1-zh',f'voices/{v}.pt'),weights_only=True)
who('zf_019')
go('h-ok1',['好！','一天！'],'好，一天！')
go('h-days-s',['几天？','一天？'],'几天？一天？')
