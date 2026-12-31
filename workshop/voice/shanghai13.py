"""How does zf_022 say 上海? Tries spellings and speeds, and measures the vowel: 上 (ang) has a much higher first formant than 盛 (eng)."""
exec(open('base13.py').read());import scipy.signal as ss
def raw(p,sp=1.):
    with torch.no_grad():o=M(p,probe.V[len(p)-1],sp,return_output=True)
    return o.audio.numpy(),np.concatenate([[0],np.cumsum(o.pred_dur.numpy())])*600/SR
def formants(x):
    x=ss.resample_poly(x,5,12);x=np.append(x[0],x[1:]-.95*x[:-1])*np.hamming(len(x));r=np.correlate(x,x,'full')[len(x)-1:][:13];from scipy.linalg import solve_toeplitz
    a=np.r_[1,-solve_toeplitz(r[:12],r[1:13])];z=[q for q in np.roots(a) if q.imag>0];return sorted(round(float(np.angle(q)*1e4/6.2832)) for q in z if -np.log(abs(q))*1e4/np.pi<500 and np.angle(q)*1e4/6.2832>200)[:3]
def vowel(x,c,p,ch='ㄤ'):
    r=[]
    for i,q in enumerate(p):
        if q==ch:a,b=c[i+1],c[i+2];m=(a+b)/2;r.append(formants(x[int((m-.02)*SR):int((m+.02)*SR)]))
    return r
for v in('zf_022','zf_086','zm_010','zf_099'):
    voice(v)
    for t,ch in(('明天上午去上海，是吗？','ㄤ'),('明天省午去省海，是吗？','ㄥ')):
        p=probe.g(t)[0];x,c=raw(p);print(v,t,p,vowel(x,c,p,ch),flush=True)
voice('zf_022')
for base in('ㄇ应2ㄊ言1/ㄕㄤ4ㄨ3/ㄑㄩ4/@, ㄕ十4/ㄇㄚ5?','@/ㄏㄣ2ㄏㄠ3! 我3ㄝ2ㄒ阳3/ㄑㄩ4!'):
    for w in('ㄕㄤ4ㄏㄞ3','ㄕㄤ4/ㄏㄞ3','ㄕㄤ1ㄏㄞ3','ㄕㄚ4ㄤ4ㄏㄞ3','ㄕㄤ5ㄏㄞ3','ㄕㄤ4ㄤ4ㄏㄞ3'):
        for sp in(1.,.9):
            p=base.replace('@',w);x,c=raw(p,sp);save('sh',x,'','','','');print(w,sp,vowel(x,c,p),hear(OUT+'/try/sh.mp3'),flush=True)
