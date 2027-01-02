"""measured pitch of each note: cents from the tune, and a pitch trace"""
import numpy as np,parselmouth
def f0(y,sr=24000,lo=120,hi=750):P=parselmouth.Sound(y.astype(np.float64),sr).to_pitch_ac(time_step=.005,pitch_floor=lo,pitch_ceiling=hi);return P.xs(),P.selected_array['frequency']
def cents(y,nn):
    t,f=f0(y);r=[]
    for a,L,m,*_ in nn:
        m=m[-1][0] if isinstance(m,list) else m;q=f[(t>a+L*.35)&(t<a+L*.92)];v=q[q>0];r.append((int(round(1200*np.log2(np.median(v)/440)+6900-100*m)),round(len(v)/max(1,len(q)),2)) if len(v) else None)
    return r
