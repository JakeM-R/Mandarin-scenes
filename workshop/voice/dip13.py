"""Is the b in 前边 a real b, or has it softened to the m of 前面? A b shuts the lips: the sound all but stops. An m hums on. Compares both, each voice."""
exec(open('basel.py').read())
def dip(x,c,p,ch='ㄅ'):
    e=env(x,120);r=[]
    for i,q in enumerate(p):
        if q==ch and p[i+1]=='言':a=c[i+1];z=c[i+3];r.append(round(float(e[int((a-.05)*SR):int((a+.09)*SR)].min()/e[int((a-.15)*SR):int((z+.05)*SR)].max()),3))
    return r
if __name__=='__main__':
    for v in('zf_086','zm_025'):
        voice(v)
        for t in('在超市前边的商店里。','在超市前边。','不在左边，在右边。','在商店后边。','在上边，在书店里。','不在下边，在上边。'):
            for m in('ㄅ','ㄇ'):
                p=probe.g(t)[0].replace('ㄕㄤ4ㄅ言1','ㄕㄤ4ㄅ言5').replace('ㄅ言5',m+'言5');o=[]
                for s in(1,.94):
                    with torch.no_grad():q=M(p,probe.V[len(p)-1],s,return_output=True)
                    x=q.audio.numpy();c=np.concatenate([[0],np.cumsum(q.pred_dur.numpy())])*600/SR;save('d',x,'','','','');o+=[dip(x,c,p,m),h0(OUT+'/try/d.mp3')]
                print(v,m,o,flush=True)
