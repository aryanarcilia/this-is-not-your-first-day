import subprocess,sys,json,numpy as np
ff,src,a,b=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
SR=22050
y=np.frombuffer(subprocess.run([ff,"-loglevel","error","-ss",str(a),"-to",str(b),"-i",src,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32)
hop,win=256,1024
n=1+(len(y)-win)//hop
idx=np.arange(win)[None,:]+hop*np.arange(n)[:,None]
S=np.log1p(np.abs(np.fft.rfft(y[idx]*np.hanning(win),axis=1))*10)
fl=np.maximum(0,np.diff(S,axis=0)).sum(1); fl-=fl.mean()
ac=np.correlate(fl,fl,'full')[len(fl)-1:]
fps=SR/hop
lags=np.arange(len(ac))/fps
m=(lags>0.25)&(lags<2.0)
best=lags[m][np.argsort(ac[m])[::-1][:5]]
print(f"{a}-{b}s: top beat periods(s)",np.round(best,3),"-> BPM",np.round(60/best,1))
