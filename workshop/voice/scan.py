import re,glob,json,sys,os,types
src=open('r.py').read().split("os.makedirs('out'")[0];exec(src)
S={'s':("zf",1.12,"您好！您好！七块一个。要几个？不是二个，是两个！你会说中文！这个不要钱！"),'o':("zm",.86,"您好！您想喝什么？有茶，有水，也有牛奶。好，热的。您的茶。"),'c':("zm",1.06,"您好！您想吃什么？对不起，没有饺子。好！非常辣！我的菜非常好吃！")}
used={'zm_010','zf_099','zm_053','zf_083','zf_019'}
def f0(x):
    r=[];n=int(.04*SR);x=x/np.abs(x).max()
    for i in range(0,len(x)-n,n//2):
        w=x[i:i+n]*np.hanning(n)
        if np.sqrt((w*w).mean())<.03:continue
        a=np.fft.irfft(np.abs(np.fft.rfft(w,4*n))**2)[:n];lo,hi=int(SR/420),int(SR/65);k=lo+a[lo:hi].argmax()
        if a[k]>.5*a[0]:r.append(SR/k)
    r=np.array(r);return np.median(r),np.percentile(r,90)/np.percentile(r,10)
os.makedirs('scan',exist_ok=True);R=[]
for who,(pre,sp,t) in S.items():
    ps=[g(q)[0] for q in re.findall(r'.*?[！？。]',t)]
    for f in sorted(glob.glob(b+f'voices/{pre}_*.pt')):
        n=os.path.basename(f)[:-3]
        if n in used:continue
        V=torch.load(f,weights_only=True);out=[]
        for p in ps:
            with torch.no_grad():x=M(p,V[len(p)-1],sp).numpy().astype(np.float32)
            out+=[trim(x),np.zeros(int(.22*SR*(1.3 if who=='o' else 1)),np.float32)]
        x=np.concatenate(out);m,q=f0(x);e=env(x);x=x*(.1/np.sqrt((x[e>e.max()*.1]**2).mean()));x=np.clip(x,-.97,.97)
        X=np.abs(np.fft.rfft(x))**2;fr=np.fft.rfftfreq(len(x),1/SR);br=X[fr>2500].sum()/X.sum()
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-b:a','64k','-ar','44100',f'scan/{who}-{n}.mp3'],input=(x*32767).astype(np.int16).tobytes(),check=True)
        R.append([who,n,round(float(m)),round(float(q),2),round(len(x)/SR,1),round(float(br),3)])
json.dump(R,open('scan.json','w'))
