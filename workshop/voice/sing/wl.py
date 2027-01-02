"""Shared bits for Wang Lan's singing: her voice, loading clips, the measurements, speech recognition."""
import os,sys,re,json,subprocess,functools,numpy as np
A='/home/claude/mandarin-scenes/a/'
def rd(f,sr=24000):return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',str(f),'-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True,check=True).stdout,np.float32).copy()
def wr(f,x,sr=24000):
    import soundfile as sf;sf.write(f,x,sr)
def mp3(f,x,sr=24000):subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(sr),'-ac','1','-i','-','-b:a','80k','-ar','44100',str(f)],input=(np.clip(x,-1,1)*32767).astype(np.int16).tobytes(),check=True)
BANDS=[(80,500),(500,1000),(1000,2000),(2000,3500),(3500,5500),(5500,8000),(8000,11000)]
def measure(x,sr=24000):
    """over the loud parts only: band levels relative to all of it, centroid, harmonic to noise, CPP, noise floor"""
    import librosa,parselmouth
    from parselmouth.praat import call
    S=np.abs(librosa.stft(x,n_fft=1024,hop_length=240))**2;p=S.sum(0);on=p>p.max()*.01;f=librosa.fft_frequencies(sr=sr,n_fft=1024)
    s=S[:,on].mean(1);t=s.sum();d={f'{a/1000:g}-{b/1000:g}k':10*np.log10(s[(f>=a)&(f<b)].sum()/t+1e-12) for a,b in BANDS}
    snd=parselmouth.Sound(x.astype(np.float64),sr);h=snd.to_harmonicity_cc(.01,120,.1,1.0).values;h=h[h>-100]
    pc=call(snd,'To PowerCepstrogram',60,.005,5000,50);cpp=call(pc,'Get CPPS','yes',.02,.0005,60,800,.05,'Parabolic',.001,.05,'Straight','Robust')
    r=np.sqrt(np.convolve(x*x,np.ones(480)/480,'same'));
    return dict(d,centroid=float((s*f).sum()/t),hnr=float(np.median(h)),cpps=float(cpp),floor=float(20*np.log10(np.percentile(r,3)/r.max()+1e-9)))
# voicedness of each band: how much of 2-5 kHz is at harmonics, and how peaky each pitch period is (a buzz)
def buzz(x,sr=24000):
    import parselmouth
    P=parselmouth.Sound(x.astype(np.float64),sr).to_pitch_ac(time_step=.01,pitch_floor=120,pitch_ceiling=900);f=P.selected_array['frequency'];t=P.xs();C=[];H=[]
    from scipy.signal import butter,sosfiltfilt
    y=sosfiltfilt(butter(4,[2000,6000],'band',fs=sr,output='sos'),x)
    for a,T in zip(f,t):
        if a<=0:continue
        n=int(3*sr/a);i=int(T*sr)-n//2
        if i<0 or i+n>len(y):continue
        w=y[i:i+n];C.append(np.abs(w).max()/np.sqrt((w*w).mean()+1e-12));k=int(round(sr/a));u=y[i:i+n-k];v=y[i+k:i+n];H.append((u*v).sum()/np.sqrt((u*u).sum()*(v*v).sum()+1e-12))
    return dict(hi_crest=float(np.median(C)),hi_periodic=float(np.median(H)))
@functools.lru_cache
def _spk():
    from transformers import AutoFeatureExtractor,WavLMForXVector
    n='microsoft/wavlm-base-plus-sv';return AutoFeatureExtractor.from_pretrained(n),WavLMForXVector.from_pretrained(n).eval()
@functools.lru_cache
def _ecapa():
    from speechbrain.inference.speaker import EncoderClassifier
    return EncoderClassifier.from_hparams('speechbrain/spkrec-ecapa-voxceleb',savedir='/home/claude/work/pre/ecapa')
def emb(x):
    import torch,librosa
    y=librosa.resample(x,orig_sr=24000,target_sr=16000)
    with torch.no_grad():e=_ecapa().encode_batch(torch.tensor(y)[None])[0,0].numpy()
    return e/np.linalg.norm(e)
def mos(x):
    import librosa
    from speechmos import dnsmos
    y=librosa.resample(x,orig_sr=24000,target_sr=16000);y=y/max(1,np.abs(y).max()+1e-6);r=dnsmos.run(y.astype(np.float32),sr=16000);return dict(mos=float(r['ovrl_mos']),sig=float(r['sig_mos']),p808=float(r['p808_mos']))
