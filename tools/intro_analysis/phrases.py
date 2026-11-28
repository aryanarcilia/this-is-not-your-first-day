"""Segment speech-like phrases by voice-band (250-3500 Hz) excess over the music bed.
usage: phrases.py <ffmpeg> <video> <start> <end> [min_gap]"""
import subprocess,sys,numpy as np
ff,src,a,b=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]); gap=float(sys.argv[5]) if len(sys.argv)>5 else 0.35
SR=16000
y=np.frombuffer(subprocess.run([ff,"-loglevel","error","-ss",str(a),"-to",str(b),"-i",src,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32)
hop,win=160,640
n=1+(len(y)-win)//hop; idx=np.arange(win)[None,:]+hop*np.arange(n)[:,None]
S=np.abs(np.fft.rfft(y[idx]*np.hanning(win),axis=1)); f=np.fft.rfftfreq(win,1/SR)
v=S[:,(f>=250)&(f<3500)].sum(1); e=20*np.log10(v+1e-9)
e=np.convolve(e,np.ones(5)/5,'same')
floor=np.percentile(e,20); th=floor+0.45*(np.percentile(e,95)-floor)
on=e>th; t=np.arange(n)*hop/SR
segs=[];s=None
for i,x in enumerate(on):
    if x and s is None: s=i
    if not x and s is not None:
        segs.append([t[s],t[i]]); s=None
if s is not None: segs.append([t[s],t[-1]])
m=[]
for sg in segs:
    if m and sg[0]-m[-1][1]<gap: m[-1][1]=sg[1]
    else: m.append(sg)
m=[x for x in m if x[1]-x[0]>0.15]
prev=None
for x in m:
    pk=e[int(x[0]*SR/hop):int(x[1]*SR/hop)].max()
    print(f"{a+x[0]:6.2f}-{a+x[1]:6.2f} ({x[1]-x[0]:.2f}s) gap_before={'' if prev is None else f'{x[0]-prev:.2f}'} peak={pk-floor:.0f}dB")
    prev=x[1]
