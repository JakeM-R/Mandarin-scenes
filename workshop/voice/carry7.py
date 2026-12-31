"""python3 carry7.py: for lines that still come out unclear, say them at the end of a longer sentence and keep the end."""
import sys;sys.argv=['x','none']
exec(open('fix7.py').read().split("\nfor k in _a")[0])
SPL={'o-no':[('ㄅㄨ2ㄕ十4','ㄅㄨ2/ㄕ十4')]}
T={'z-mild':['是，是，好，不辣！'],'z-hurt':['太辣？太辣？','不好吃吗？太辣？','不要太辣？太辣？','什么？太辣？'],'z-veryhot':['是，是！好！非常辣！','不要太辣？好！非常辣！','好！非常辣！好！非常辣！'],
'z-hotq-s':['您要什么？要辣的吗？','要热的吗？要辣的吗？','您好，要辣的吗？'],'s-what':['您要什么？什么？','您说什么？什么？','你要什么，什么？','什么什么？什么？'],
'o-no':['这个不是，不是，不是。','我不是，不是，不是。','这个不是我的。不是，不是。'],'o-ishot':['是，是，这个是热的。','这个是茶，这个是热的。','茶是热的。这个是热的。']}
for k,cs in T.items():
    probe.V=torch.load(hf_hub_download('hexgrad/Kokoro-82M-v1.1-zh',f'voices/{who[k[0]]}.pt'),weights_only=True);t=raw[k]['t'];np0=len(re.findall('[，。！？]',t));C=[];sp0=J['speeds'][J2[k]['speed']]
    for c in cs:
        for s in(1,.94,1.06):
            for ab in[None]+SPL.get(k,[]):
                q=probe.g(c)[0];q=q.replace(*ab) if ab else q
                with torch.no_grad():o=M(q,probe.V[len(q)-1],sp0*s,return_output=True)
                x=o.audio.numpy();d=np.concatenate([[0],np.cumsum(o.pred_dur.numpy())])*600/SR;m=[i for i,ch in enumerate(q) if ch in GAP][-np0-1];x=x[cutpt(x,d[m+1],d[m+2]):]
                f=f'{k}_k{len(C)}';save('../try12/'+f,x,t,'','','');h=quick(f'try12/{f}.mp3');h2,lp=slow(f'try12/{f}.mp3');C.append(((py(h)==py(t))+(py(h2)==py(t)),lp-abs(1-s),f,c,s,ab,(h,h2),q))
    C.sort(key=lambda c:c[:2],reverse=True);n,lp,f,c,s,ab,h,q=C[0];old=sum(py(y)==py(t) for y in raw[k]['heard'])
    print(['?? ','1  ','ok '][n],k,t,'before',old,'takes',len(C),'both',sum(c[0]==2 for c in C),f,c,s,ab,h,'' if n==2 else [c[6] for c in C],flush=True)
    if n>old:shutil.copy(f'try12/{f}.mp3',f'{OUT}/{k}.mp3');raw[k].update(m=mouth(f'{OUT}/{k}.mp3'),ps=probe.g(t)[0],how='end of '+c,s=s,heard=h,ok=n,d=round(len(read(f'{OUT}/{k}.mp3'))/16000,2));json.dump(raw,open(P,'w'),ensure_ascii=False,indent=0)
