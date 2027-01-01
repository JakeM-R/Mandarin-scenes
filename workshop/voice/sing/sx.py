"""SoulX-Singer (Apache 2.0) singing as Wang Lan. Her voice comes from a few seconds of her own Kokoro speech, never from a real person."""
import sys,os;SXD='/home/claude/work/SoulX-Singer';sys.path.insert(0,SXD)
from wl import *
import torch,pickle
SR=24000;O='/home/claude/work/out/';torch.set_num_threads(2)
PH=set(json.load(open(SXD+'/soulxsinger/utils/phoneme/phone_set.json')))
def prompt(text='爱！你听！我爱看电影！真好听！我也觉得！',sp=.9,tag='p1'):
    """her speech with every syllable's time and pitch, in the shape the model wants"""
    f=f'{O}{tag}.pkl'
    if os.path.exists(f):return pickle.load(open(f,'rb'))
    ns={};exec(open('probe.py').read().split("if __name__")[0],ns);import parselmouth
    from pypinyin import pinyin,Style
    x,ps,c=ns['dur'](text,sp);x=x/np.abs(x).max()*.6
    syl=[];st=None
    for i,ch in enumerate(ps):
        if ch in ',.!?/ ':continue
        if st is None:st=i
        if ch in '12345':syl.append((float(c[st+1])-.065,float(c[i+2])-.065));st=None
    e=ns['env'](x);syl=[(a,min(b,a+np.where(e[int(a*SR):int(b*SR)]>e.max()*.04)[0][-1]/SR+.02)) for a,b in syl];z0=max(0,syl[0][0]-.15);z1=syl[-1][1]+.15;x=x[int(z0*SR):int(z1*SR)];syl=[(a-z0,b-z0) for a,b in syl]
    han=re.sub(r'[^\u4e00-\u9fff]','',text);py=[(p[0] if 'zh_'+p[0] in PH else p[0][:-1]+'1' if 'zh_'+p[0][:-1]+'1' in PH else p[0][:-1]+'4') for p in pinyin(han,style=Style.TONE3,neutral_tone_with_five=True)];assert len(py)==len(syl),(py,ps)
    N=int(len(x)/SR*50);P=parselmouth.Sound(x.astype(np.float64),SR).to_pitch_ac(time_step=.005,pitch_floor=120,pitch_ceiling=600);F=P.selected_array['frequency'];T=P.xs();f0=np.array([F[np.argmin(abs(T-(k+.5)/50))] for k in range(N)])
    ph,du,no,ty=[],[],[],[];t=0
    for (a,b),q in zip(syl,py):
        if a-t>.03:ph.append('<SP>');du.append(a-t);no.append(0);ty.append(1);t=a
        v=f0[int(a*50):int(b*50)];v=v[v>0];ph.append('zh_'+q);du.append(b-t);no.append(int(round(69+12*np.log2(np.median(v)/440))) if len(v) else 60);ty.append(2);t=b
    if len(x)/SR-t>.03:ph.append('<SP>');du.append(len(x)/SR-t);no.append(0);ty.append(1)
    r=dict(wav=x,phoneme=ph,duration=du,note_pitch=no,note_type=ty,f0=f0);pickle.dump(r,open(f,'wb'));wr(f'{O}{tag}.wav',x);return r
_M=None
def model():
    global _M
    if _M is None:
        from soulxsinger.utils.file_utils import load_config
        from soulxsinger.models.soulxsinger import SoulXSinger
        from soulxsinger.utils.data_processor import DataProcessor
        c=load_config(SXD+'/soulxsinger/config/soulxsinger.yaml');mm=SoulXSinger(c).eval();mm.load_state_dict(torch.load('/home/claude/work/pre/SX/model.pt',map_location='cpu',mmap=True,weights_only=False)['state_dict'],assign=True);mm.eval();import gc;gc.collect();_M=(mm,DataProcessor(480,SR,SXD+'/soulxsinger/utils/phoneme/phone_set.json','cpu'))
    return _M
def item(dp,m,wav=None):
    i=dp.preprocess(list(m['duration']),list(m['phoneme']),[int(n) for n in m['note_pitch']],list(m['note_type']));L=i['mel2note'].shape[1]
    f=m.get('f0');i['f0']=None
    if f is not None:f=np.pad(f,(0,max(0,L-len(f))))[:L];i['f0']=torch.tensor(f).float()[None]
    if wav is not None:i['waveform']=torch.tensor(wav).float()[None][:,:L*480]
    return i
def sing(tgt,pr,control='score',seed=0,steps=32,cfg=3):
    m,dp=model();torch.manual_seed(seed)
    with torch.no_grad():y=m.infer(dict(prompt=item(dp,pr,pr['wav']),target=item(dp,tgt)),n_steps=steps,cfg=cfg,control=control)
    return y.squeeze().numpy()
def score(words,notes,bpm,lead=.15,tail=.25):
    """words: pinyin with tone. notes: (midi or list of (midi,beats), beats, rest after)"""
    ph,du,no,ty=['<SP>'],[lead],[0],[1];b=60/bpm
    for w,(n,beats,rest) in zip(words,notes):
        for j,(m,z) in enumerate(n if isinstance(n,list) else [(n,beats)]):ph.append('zh_'+w);du.append(z*b);no.append(m);ty.append(2 if j==0 else 3)
        if rest:ph.append('<SP>');du.append(rest*b);no.append(0);ty.append(1)
    ph.append('<SP>');du.append(tail);no.append(0);ty.append(1);return dict(phoneme=ph,duration=du,note_pitch=no,note_type=ty)
def report(y,tag=''):
    r=dict(measure(y),**buzz(y),**mos(y),same=float(emb(y)@np.load(O+'ref.npy')));print(f'{tag:28}',' '.join(f'{a}={b:.2f}' for a,b in r.items()),flush=True);return r
LOVE=['wo3','ai4','chang4','ge1']*2
