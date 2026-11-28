import subprocess,sys
from PIL import Image,ImageDraw
ff,src,out,a,b,fps=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6])
cols,tw,th=8,240,135
ts=[a+i/fps for i in range(int((b-a)*fps))]
rows=(len(ts)+cols-1)//cols
sh=Image.new("RGB",(cols*tw,rows*(th+16)),(20,20,20));d=ImageDraw.Draw(sh)
for j,t in enumerate(ts):
    raw=subprocess.run([ff,"-loglevel","error","-ss",f"{t:.3f}","-i",src,"-frames:v","1","-vf",f"scale={tw}:{th}","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
    x,y=(j%cols)*tw,(j//cols)*(th+16)
    sh.paste(Image.frombytes("RGB",(tw,th),raw),(x,y+16));d.text((x+3,y+2),f"{t:.2f}",fill=(255,220,0))
sh.save(out,quality=85)
