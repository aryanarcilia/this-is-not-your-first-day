import subprocess,sys
S=sys.argv[1]; F=S+"/ffmpeg"; A="production/SCP-6820/assets/sfx/found/"; out=S+"/introaud/"
def run(args): subprocess.run([F,"-nostdin","-v","error","-y"]+args,check=True,timeout=60)
r,hz,taps,dec=0.75,45,"80|170|290|450|650","0.50|0.42|0.34|0.26|0.18"
a=out+"_v3_A.wav"; b=out+"_v2b_nang-hon_B.wav"
# HB-A heavier AND audible: pitched body + original-pitch attack layer (mid presence) + sub, then compress
run(["-i",A+"SFX-INTRO-HB-A.wav","-i",A+"SFX-INTRO-HB-A.wav","-f","lavfi","-i",f"aevalsrc=0.9*sin(2*PI*{hz}*t)*exp(-t*6):s=48000:d=1.0",
     "-filter_complex",
     f"[0:a]aformat=sample_rates=48000:channel_layouts=mono,atrim=0:0.75,asetrate={int(48000*r)},aresample=48000,bass=g=6:f=100,equalizer=f=900:t=q:w=1:g=5[x];"
     "[1:a]aformat=sample_rates=48000:channel_layouts=mono,atrim=0:0.25,afade=t=out:st=0.08:d=0.17,volume=-6dB[t];"
     "[2:a]volume=-3dB[s];[x][t][s]amix=inputs=3:normalize=0:duration=longest,acompressor=threshold=0.2:ratio=4:attack=5:release=120:makeup=2,aformat=channel_layouts=stereo[o]",
     "-map","[o]",a])
beats=[0.5,3.7,6.1,8.5,10.1,11.7]
for n,da,db in [("v3",-3,-12),("v3-plus",0,-13)]:
    ins=[]; fl=[]
    for i,t in enumerate(beats):
        g=[-6,-6,-4,-4,-2,0][i]
        for f,at,gg in [(a,t,g+da),(b,t+0.2,g+db)]:
            k=len(ins)//2; ins+=["-i",f]
            fl.append(f"[{k}:a]volume={gg}dB,adelay={int(at*1000)}|{int(at*1000)}[a{k}]")
    fl.append("".join(f"[a{k}]" for k in range(len(ins)//2))+f"amix=inputs={len(ins)//2}:normalize=0:duration=longest,aecho=0.85:0.75:{taps}:{dec},volume=-4dB,alimiter=limit=0.7[o]")
    run(ins+["-filter_complex",";".join(fl),"-map","[o]","-t","15",f"{out}pair1_{n}.wav"])
print("ok")
