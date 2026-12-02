import subprocess,sys,os
S=sys.argv[1]; F=S+"/ffmpeg"; A="production/SCP-6820/assets/sfx/found/"
HA=A+"SFX-INTRO-HB-A.wav"; HB=A+"SFX-INTRO-HB-B-C02.mp3"
out=S+"/introaud/"
def run(args): subprocess.run([F,"-nostdin","-v","error","-y"]+args,check=True,timeout=60)
V={ # name: (pitch ratio, sub Hz, reverb taps/decays, HB-B tail s)
 "v2a_nang": (0.84, 55, "60|130|220|340", "0.40|0.32|0.24|0.16", 1.6),
 "v2b_nang-hon": (0.75, 45, "80|170|290|450|650", "0.50|0.42|0.34|0.26|0.18", 2.2),
}
beats=[0.5,3.7,6.1,8.5,10.1,11.7]
for n,(r,hz,taps,dec,tail) in V.items():
    # single heavy beat = pitched HB-A + sub thump, HB-B pitched at +0.2, both into a hall echo
    a=f"{out}_{n}_A.wav"; b=f"{out}_{n}_B.wav"
    run(["-i",HA,"-f","lavfi","-i",f"aevalsrc=0.9*sin(2*PI*{hz}*t)*exp(-t*6):s=48000:d=1.0",
         "-filter_complex",f"[0:a]aformat=sample_rates=48000:channel_layouts=mono,atrim=0:0.75,asetrate={int(48000*r)},aresample=48000,bass=g=6:f=100[x];[1:a]volume=-3dB[s];[x][s]amix=inputs=2:normalize=0:duration=longest,aformat=channel_layouts=stereo[o]",
         "-map","[o]",a])
    run(["-i",HB,"-af",f"aformat=sample_rates=48000:channel_layouts=stereo,atrim=0.05:{0.05+tail},asetpts=PTS-STARTPTS,asetrate={int(48000*r)},aresample=48000,bass=g=4:f=150,afade=t=out:st={tail*0.6:.2f}:d={tail*0.4/r:.2f}",b])
    ins=[]; fl=[]
    for i,t in enumerate(beats):
        g=[-6,-6,-4,-4,-2,0][i]
        for f,at,gg in [(a,t,g-5),(b,t+0.2,g-9)]:
            k=len(ins)//2; ins+=["-i",f]
            fl.append(f"[{k}:a]volume={gg}dB,adelay={int(at*1000)}|{int(at*1000)}[a{k}]")
    fl.append("".join(f"[a{k}]" for k in range(len(ins)//2))+f"amix=inputs={len(ins)//2}:normalize=0:duration=longest,aecho=0.85:0.75:{taps}:{dec},alimiter=limit=0.7[o]")
    run(ins+["-filter_complex",";".join(fl),"-map","[o]","-t","15",f"{out}pair1_{n}.wav"])
    print(n,"ok")
