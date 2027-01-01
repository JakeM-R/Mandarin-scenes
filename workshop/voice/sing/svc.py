"""python3 svc.py prompt in.wav out.wav ...: sings in.wav again in the prompt's voice (SoulX-Singer-SVC, Apache 2.0)"""
from sx import *;from notes import f0 as F0;from soulxsinger.models.soulxsinger_svc import SoulXSingerSVC;from soulxsinger.utils.file_utils import load_config
c=load_config(SXD+'/soulxsinger/config/soulxsinger.yaml');mm=SoulXSingerSVC(c).eval();mm.load_state_dict(torch.load('/home/claude/work/pre/SX/model-svc.pt',map_location='cpu',mmap=True,weights_only=False)['state_dict'],assign=True);mm.eval()
def tr(x):t,f=F0(x);return torch.tensor(np.array([f[np.argmin(abs(t-(k+.5)/50))] for k in range(len(x)//480)])).float()[None]
def tune(i,x):   # the drawn tune where there is one, silent where the sound is unvoiced
    t=tr(x);g=i.replace('.wav','.npy')
    if not os.path.exists(g):return t
    f=torch.tensor(np.load(g)).float()[None];L=t.shape[1];f=torch.nn.functional.pad(f,(0,max(0,L-f.shape[1])))[:,:L];return torch.where(t>0,f,0*f)
p=prompt(tag=sys.argv[1]);a=sys.argv[2:]
for i,o in zip(a[::2],a[1::2]):
    x=rd(i);x=x/np.abs(x).max()*.6;torch.manual_seed(1)
    with torch.no_grad():y,_=mm.infer(torch.tensor(p['wav']).float()[None],torch.tensor(x).float()[None],tr(p['wav']),tune(i,x),n_steps=16,cfg=2)
    wr(o,y.squeeze().numpy());print('made',o,flush=True)
