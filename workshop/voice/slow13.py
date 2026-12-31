"""python3 slow13.py: two slow lines whose last word stretched into an extra syllable. The natural take, slowed without changing its pitch."""
exec(open('redo13.py').read())
for k in('tk-hi-s','o-14-where-s'):
    o=k[:-2]
    for r in(.85,.88):
        f=f'{OUT}/try/{k}_t{r}.mp3';subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{OUT}/{o}.mp3','-af',f'atempo={r}','-b:a','80k','-ar','44100',f],check=True);h=hear(f);t=C[o]['t'];q=sum(py(y)==py(t) for y in h);d=round(len(read(f))/16000,2);print('##',q,k,r,d,h,flush=True)
        if q==3:shutil.copy(f,f'{OUT}/{k}.mp3');C[k]={**C[o],'m':mouth(f),'how':f'{o} slowed to {r}','d':d,'heard':h,'ok':3};json.dump(C,open(P,'w'),ensure_ascii=False,indent=0);break
