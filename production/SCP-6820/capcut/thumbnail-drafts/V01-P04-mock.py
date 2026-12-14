import sys
from PIL import Image, ImageFilter, ImageDraw, ImageFont, ImageChops, ImageOps
R="/Users/phucle/Projects/NO, THIS IS NOT YOUR FIRST DAY/production/SCP-6820/assets/visuals/"
W,H=1920,1080
base=Image.open(R+"found/IMG-M04-03.jpg").convert("RGB").resize((W,H))
g=ImageOps.grayscale(base)
g=g.point(lambda v: int(255*min(1,max(0,(v/255-0.08)*1.5))**1.9))
img=ImageOps.colorize(g,black=(10,0,3),mid=(150,14,20),white=(255,190,160),midpoint=150)
r,gg,b=base.split()
blue=ImageChops.subtract(b,r).point(lambda v:min(255,v*4))
bright=b.point(lambda v:min(255,max(0,(v-140)*4)))
blue=ImageChops.multiply(blue,bright)
img=Image.composite(Image.new("RGB",(W,H),(255,64,38)),img,blue)
glow=img.filter(ImageFilter.GaussianBlur(18))
img=ImageChops.screen(img,Image.blend(Image.new("RGB",(W,H)),glow,0.35))
def ghost(path,box,op,gray=False,feather=180):
    g=Image.open(path).convert("RGB")
    if gray: g=ImageOps.colorize(ImageOps.grayscale(g),(0,0,0),(255,190,180))
    g=g.resize((box[2]-box[0],box[3]-box[1]))
    m=Image.new("L",g.size,0); d=ImageDraw.Draw(m)
    d.rectangle((feather//2,feather//2,g.size[0]-feather//2,g.size[1]-feather//2),fill=255)
    m=m.filter(ImageFilter.GaussianBlur(feather//2))
    layer=Image.new("RGB",(W,H)); lm=Image.new("L",(W,H),0)
    layer.paste(g,box[:2]); lm.paste(m,box[:2])
    sc=ImageChops.screen(img,layer)
    return Image.composite(Image.blend(img,sc,op),img,lm)
img=ghost(R+"generated/IMG-M34-04-a02.png",(560,-160,2040,700),1.0)        # SCP-3125 behind, top-right
img=ghost(R+"generated/IMG-THUMB-V01-04-a01.png",(1100,60,2180,670),0.9)   # SCP-682 right, behind core
img=ghost(R+"generated/IMG-M28-01-a01.png",(-40,300,820,780),0.6,gray=True)  # SCP-079 lower-left
# vignette
v=Image.new("L",(W,H),0); ImageDraw.Draw(v).ellipse((-300,-250,W+300,H+250),fill=255)
v=v.filter(ImageFilter.GaussianBlur(220))
img=Image.composite(img,Image.new("RGB",(W,H),(5,0,1)),v)
# text
F="/System/Library/PrivateFrameworks/FontServices.framework/Versions/A/Resources/Fonts/ApplicationSupport/BebasNeue.otf"
d=ImageDraw.Draw(img)
big=ImageFont.truetype(F,300); small=ImageFont.truetype(F,92)
x,y=70,610
sh=Image.new("RGBA",(W,H),(0,0,0,0)); sd=ImageDraw.Draw(sh)
sd.text((x,y),"SCP-6820",font=big,fill=(0,0,0,230))
sd.text((x+6,y+300),"TERMINATION ATTEMPT",font=small,fill=(0,0,0,230))
sh=sh.filter(ImageFilter.GaussianBlur(14))
img=Image.alpha_composite(img.convert("RGBA"),sh).convert("RGB"); d=ImageDraw.Draw(img)
d.text((x,y),"SCP-6820",font=big,fill=(245,238,232))
tb=d.textbbox((x+6,y+300),"TERMINATION ATTEMPT",font=small)
d.rectangle((tb[0]-14,tb[1]-12,tb[2]+14,tb[3]+12),fill=(199,46,51))
d.text((x+6,y+300),"TERMINATION ATTEMPT",font=small,fill=(12,4,4))
flags=set(sys.argv[2:])
if "adm" in flags:
    # series mark (SERIES_IDENTITY.md): ADMONITION tag on a dark plate above the number
    tag=ImageFont.truetype(F,66); tx,ty=x+10,y-92
    tb=d.textbbox((tx,ty),"ADMONITION",font=tag)
    plate=Image.new("RGBA",(W,H),(0,0,0,0)); pd=ImageDraw.Draw(plate)
    pd.rectangle((tb[0]-18,tb[1]-14,tb[2]+18,tb[3]+14),fill=(8,2,3,215),outline=(199,46,51,255),width=4)
    img=Image.alpha_composite(img.convert("RGBA"),plate).convert("RGB"); d=ImageDraw.Draw(img)
    d.text((tx,ty),"ADMONITION",font=tag,fill=(245,238,232))
out=sys.argv[1]
full="full" in flags
if not full: img=img.resize((1280,720),Image.LANCZOS)
q=92
while True:
    img.save(out,quality=q,optimize=True)
    import os
    if os.path.getsize(out)<=2*1024*1024 or q<=60: break
    q-=6
img.resize((320,180),Image.LANCZOS).save(out.replace(".jpg",".320x180.jpg" if full else "_320.jpg"),quality=92)
