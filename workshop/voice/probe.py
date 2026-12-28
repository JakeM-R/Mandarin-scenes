import re
src=open('r.py').read().split("os.makedirs('out'")[0];exec(src)
def dur(t,sp=1.0):
    ps=g(t)[0]
    with torch.no_grad(): o=M(ps,V[len(ps)-1],sp,return_output=True)
    x=o.audio.numpy();d=o.pred_dur.numpy();c=np.concatenate([[0],np.cumsum(d)])*600/SR
    return x,ps,c   # c[i+1] is the start of character i (first token is padding)
if __name__=='__main__':
    for t in('好！你好，杰克！','是，我是李明！你好！','不是，我不是李明。','你叫马克，是吗？','你好，你好！','你好！你好！你好！','什么？什么？什么？'):
        x,ps,c=dur(t);e=env(x);mx=e.max()
        out=[]
        for i,ch in enumerate(ps):
            if ch in ',!.?': a,b=c[i+1],c[i+2];s=e[int(a*SR):int(min(b+.05,len(x)/SR)*SR)];out.append((ch,round(float(a),2),round(float(b-a),2),round(float(s.min()/mx),3) if len(s) else None))
        print(t,round(len(x)/SR,2),out)
