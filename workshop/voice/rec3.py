src=open('rec.py').read().split('\ninf={}')[0].replace('out2/','out4/');exec(src)
import probe
from huggingface_hub import hf_hub_download
probe.V=torch.load(hf_hub_download('hexgrad/Kokoro-82M-v1.1-zh','voices/zf_099.pt'),weights_only=True)
LN={'hi':'你好！','hi2':'你好，你好！','hizh':'你好！你会说中文吗？','zh':'你会说中文吗？','cando':'你会说中文！','where':'你是哪国人？','name':'你叫什么名字？','cnne':'我是中国人，你呢？','cn':'我是中国人。','ok':'没关系！','okwhere':'没关系！你是哪国人？','okname':'没关系！你叫什么名字？','okcnne':'没关系！我是中国人，你呢？','sorry':'对不起。','again':'请再说一遍。','slow':'请说慢一点儿。','thx':'好，谢谢！','good':'好，好！','what':'什么？','glad':'认识你很高兴！','bit':'我会说一点儿中文。'}
LN.update({'n-'+k:f'你好，{z}！' for k,z in dict(jake='杰克',mark='马克',anna='安娜',tom='汤姆',emma='艾玛',lisa='丽莎').items()})
jobs=[('d-'+k,t,1) for k,t in LN.items() if k not in('okwhere','okname','okcnne')]
jobs+=[(f'd-{k}-s',LN[k],.86) for k in('zh','where','name','cnne','ok','okwhere','okname','okcnne','again','slow','bit','glad','sorry')]
jobs+=[(f'd-{k}-f',LN[k],1.55) for k in('where','name','cnne')]
inf={};raw={}
for k,t,sp in jobs:
    if len(t)<=3:
        x,p=third(t,sp);save(k,x,t,'','',p)
    else:
        v=line(t,sp);p=v[1];save(k,v[0],t,'','',p)
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'out4/{k}.mp3','-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
    n=1280;e=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x),n)]);m=e.max()
    raw[k]=dict(t=t,m=''.join('0' if q<m*.12 else '2' if q<m*.55 else '3' for q in e));print(k,t,p,inf[k]['d'])
json.dump(raw,open('out4/clips.json','w'),ensure_ascii=False)
