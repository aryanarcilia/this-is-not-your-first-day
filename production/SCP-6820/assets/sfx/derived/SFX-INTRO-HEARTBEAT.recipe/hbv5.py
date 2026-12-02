import subprocess,sys
S=sys.argv[1]; F=S+"/ffmpeg"; out=S+"/introaud/"
def run(args): subprocess.run([F,"-nostdin","-v","error","-y"]+args,check=True,timeout=120)
A=out+"_v3_A.wav"; B=out+"_v2b_nang-hon_B.wav"
# final payoff beat: same A+B, extra sub boom, longest hall, 4.5 s tail
run(["-i",A,"-i",B,"-f","lavfi","-i","aevalsrc=0.9*sin(2*PI*38*t)*exp(-t*2.5):s=48000:d=2.5",
     "-filter_complex","[0:a]volume=-3dB[a];[1:a]atrim=0:2.2,afade=t=out:st=1.2:d=1.0,volume=-11dB,adelay=200|200[b];[2:a]volume=-4dB,aformat=channel_layouts=stereo[s];"
     "[a][b][s]amix=inputs=3:normalize=0:duration=longest,aecho=0.9:0.8:100|220|380|600|850|1150:0.55|0.46|0.38|0.30|0.22|0.15,apad=pad_dur=1[o]","-map","[o]","-t","4.5",out+"_beat_final.wav"])
def seq(fname, beats, total=36.0):
    ins=[]; fl=[]
    for i,(t,g,kind) in enumerate(beats):
        iv = (beats[i+1][0]-t) if i+1<len(beats) else 4.5
        if not kind: kind = "long" if iv>=2.0 else "mid" if iv>=1.1 else "short"
        ins+=["-i",out+f"_beat_{kind}.wav"]; L=min(iv+0.6,4.5)
        fl.append(f"[{i}:a]volume={g}dB,atrim=0:{L:.2f},afade=t=out:st={max(0.05,L-0.4):.2f}:d=0.4,adelay={int(t*1000)}|{int(t*1000)}[a{i}]")
    fl.append("".join(f"[a{i}]" for i in range(len(beats)))+f"amix=inputs={len(beats)}:normalize=0:duration=longest,volume='if(between(t,28.8,31),0,1)':eval=frame,volume=-5dB,alimiter=limit=0.85[o]")
    run(ins+["-filter_complex",";".join(fl),"-map","[o]","-t",str(total),out+fname])
acc=[(5.0,-7),(8.2,-7),(11.4,-5),(13.8,-5),(16.2,-4),(18.6,-3),(20.6,-3),(22.2,-2),(23.6,-2),(24.8,-1),(25.8,-1),(26.6,0),(27.3,0),(27.9,0),(28.4,0)]
seq("hb_timeline_B2_nhip-cuoi-lon.wav",[(t,g,None) for t,g in acc]+[(31.0,+6,"final")])
print("ok")
