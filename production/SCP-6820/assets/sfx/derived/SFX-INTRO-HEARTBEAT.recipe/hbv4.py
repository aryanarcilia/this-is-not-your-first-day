import subprocess,sys
S=sys.argv[1]; F=S+"/ffmpeg"; out=S+"/introaud/"
def run(args): subprocess.run([F,"-nostdin","-v","error","-y"]+args,check=True,timeout=120)
A=out+"_v3_A.wav"; B=out+"_v2b_nang-hon_B.wav"
# one beat = A + B@0.2, with hall echo; 'long' for slow beats, 'short' for fast ones
for name,taps,dec,blen in [("long","80|170|290|450|650","0.50|0.42|0.34|0.26|0.18",2.2),
                           ("mid","60|130|220|330","0.42|0.32|0.22|0.14",1.2),
                           ("short","40|90|150","0.35|0.24|0.14",0.6)]:
    run(["-i",A,"-i",B,"-filter_complex",
         f"[0:a]volume=-3dB[a];[1:a]atrim=0:{blen},afade=t=out:st={blen*0.5:.2f}:d={blen*0.5:.2f},volume=-12dB,adelay=200|200[b];"
         f"[a][b]amix=inputs=2:normalize=0:duration=longest,aecho=0.85:0.75:{taps}:{dec}[o]","-map","[o]",out+f"_beat_{name}.wav"])
def seq(fname, beats, total=33.0):
    ins=[]; fl=[]
    for i,(t,g) in enumerate(beats):
        iv = (beats[i+1][0]-t) if i+1<len(beats) else 4.0
        kind = "long" if iv>=2.0 else "mid" if iv>=1.1 else "short"
        ins+=["-i",out+f"_beat_{kind}.wav"]
        fl.append(f"[{i}:a]volume={g}dB,atrim=0:{min(iv+0.6,4.0):.2f},afade=t=out:st={max(0.05,min(iv+0.6,4.0)-0.3):.2f}:d=0.3,adelay={int(t*1000)}|{int(t*1000)}[a{i}]")
    # hinge: everything muted 28.8-31 (except HB12 at 31)
    fl.append("".join(f"[a{i}]" for i in range(len(beats)))+f"amix=inputs={len(beats)}:normalize=0:duration=longest,volume='if(between(t,28.8,31),0,1)':eval=frame,volume=-4dB,alimiter=limit=0.7[o]")
    run(ins+["-filter_complex",";".join(fl),"-map","[o]","-t",str(total),out+fname])
cur=[(5.0,-6),(8.2,-6),(11.4,-4),(13.8,-4),(16.2,-4),(18.6,-2),(21.0,-2),(22.6,-2),(24.2,0),(25.8,0),(27.4,0),(31.0,0)]
acc=[(5.0,-7),(8.2,-7),(11.4,-5),(13.8,-5),(16.2,-4),(18.6,-3),(20.6,-3),(22.2,-2),(23.6,-2),(24.8,-1),(25.8,-1),(26.6,0),(27.3,0),(27.9,0),(28.4,0),(31.0,0)]
seq("hb_timeline_A_hien-tai.wav",cur); seq("hb_timeline_B_don-dap.wav",acc)
print("ok")
