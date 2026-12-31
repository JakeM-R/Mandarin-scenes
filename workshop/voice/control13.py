"""Can the recognisers tell 上海 from a wrong 'shenghai'? Plays both to them, in the clerk's voice."""
exec(open('base13.py').read());voice('zf_022')
for t in('明天上午去上海，是吗？','上海很好！我也想去！'):
    for a,b in(('ㄕㄤ4ㄏㄞ3','ㄕㄤ4ㄏㄞ3'),('ㄕㄤ4ㄏㄞ3','ㄕㄥ4ㄏㄞ3')):
        p=probe.g(t)[0].replace(a,b)
        for s in(1,.94):
            with torch.no_grad():x=M(p,probe.V[len(p)-1],s).numpy()
            save('c',x,'','','','');print(b,s,hear(OUT+'/try/c.mp3'),flush=True)
