# Draws the Millimode icon and banner (macOS fonts). Run from the repo root: python3 assets/make-art.py
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
AV='/System/Library/Fonts/Avenir Next.ttc'
def F(sz,i=8): return ImageFont.truetype(AV,int(sz),index=i)
STOPS=[(34,211,238),(99,102,241),(168,85,247),(236,72,153)]
def grad(t):
    t=max(0,min(1,t))*(len(STOPS)-1); i=min(int(t),len(STOPS)-2); f=t-i
    a,b=STOPS[i],STOPS[i+1]; return tuple(int(a[k]+(b[k]-a[k])*f) for k in range(3))
def diag_bg(W,H):
    im=Image.new('RGB',(W,H)); px=im.load()
    g=Image.new('RGB',(512,512)); p=g.load()
    for y in range(512):
        for x in range(512):
            t=(x+y)/1022; c=grad(0.15+0.8*t); p[x,y]=tuple(int(v*0.92) for v in c)
    return g.resize((W,H),Image.BICUBIC)
def person(d,x,y,s,fill):
    # (x,y) = feet-ish baseline center; s = height
    hr=s*0.22
    d.ellipse((x-hr,y-s,x+hr,y-s+2*hr),fill=fill)
    bw=s*0.42
    d.chord((x-bw,y-s*0.5,x+bw,y+s*0.5),180,360,fill=fill)
def rounded_mask(W,r):
    m=Image.new('L',(W,W),0); ImageDraw.Draw(m).rounded_rectangle((0,0,W-1,W-1),radius=r,fill=255); return m

def final_icon(S=1024):
    k=2; W=S*k
    bg=diag_bg(W,W).convert('RGBA')
    m=Image.new('L',(W,W),0); md=ImageDraw.Draw(m)
    person(md,W*0.5,W*0.885,W*0.76,255)
    mp=m.load()
    lay=Image.new('RGBA',(W,W),(0,0,0,0)); d=ImageDraw.Draw(lay)
    s=W*0.0215; stepx=s*1.0; stepy=s*1.14; r=0; y=W*0.04
    while y<W:
        x=W*0.01+(stepx*0.5 if r%2 else 0)
        while x<W:
            h=s*0.86; base=y+h
            pts=[(x,base-h),(x-h*0.42,base),(x+h*0.42,base),(x-h*0.3,base-h*0.45),(x+h*0.3,base-h*0.45),(x,base)]
            if all(0<=px<W and 0<=py<W and mp[int(px),int(py)]>0 for px,py in pts):
                person(d,x,base,h,(255,255,255,255))
            x+=stepx
        y+=stepy; r+=1
    out=Image.alpha_composite(bg,lay)
    out.putalpha(rounded_mask(W,int(W*0.22)))
    return out.resize((S,S),Image.LANCZOS)
def banner2(out='banner.png', w=1280, h=640):
    k=2; W,H=w*k,h*k
    BG=(9,11,26)
    im=Image.new('RGB',(W,H),BG)
    cx=W*0.775
    glow=Image.new('RGB',(W,H),(0,0,0)); ImageDraw.Draw(glow).ellipse((cx-H*0.42,H*0.08,cx+H*0.42,H*0.92),fill=(70,45,150))
    im=ImageChops.add(im,glow.filter(ImageFilter.GaussianBlur(H*0.14))).convert('RGBA')
    m=Image.new('L',(W,H),0); person(ImageDraw.Draw(m),cx,H*0.93,H*0.84,255); mp=m.load()
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    s=H*0.024; stepx=s; stepy=s*1.14; r=0; y=0
    while y<H:
        x=(stepx*0.5 if r%2 else 0)
        while x<W:
            hh=s*0.86; base=y+hh
            pts=[(x,base-hh),(x-hh*0.42,base),(x+hh*0.42,base),(x,base)]
            if all(0<=px<W and 0<=py<H and mp[int(px),int(py)]>0 for px,py in pts):
                person(d,x,base,hh,grad(0.05+0.92*(y/H))+(255,))
            x+=stepx
        y+=stepy; r+=1
    im=Image.alpha_composite(im,lay); d=ImageDraw.Draw(im)
    x=W*0.065
    d.text((x,H*0.25),"Millimode",fill=(255,255,255),font=F(H*0.15,8),anchor='ls')
    sub="The 1 Million User Skill"; sf=F(H*0.062,0)
    mask=Image.new('L',(W,H),0); ImageDraw.Draw(mask).text((x,H*0.36),sub,fill=255,font=sf,anchor='ls')
    bb=mask.getbbox(); gl=Image.new('RGB',(W,H)); gd=ImageDraw.Draw(gl)
    for xx in range(bb[0],bb[2]+1): gd.line([(xx,bb[1]),(xx,bb[3])],fill=grad((xx-bb[0])/(bb[2]-bb[0])))
    im.paste(gl,(0,0),mask); d=ImageDraw.Draw(im)
    bf=F(H*0.040,5)
    for i,l in enumerate(["You describe one user.","A million different people show up.","Millimode makes your AI build for all of them."]):
        d.text((x,H*0.50+i*H*0.07),l,fill=(203,207,226),font=bf,anchor='ls')
    d.text((x,H*0.86),"Claude · ChatGPT · Codex · Cursor · Gemini · Copilot",fill=(140,146,180),font=F(H*0.032,0),anchor='ls')
    im.convert('RGB').resize((w,h),Image.LANCZOS).save(out)

icon=final_icon(); icon.save('.claude-plugin/icon.png'); icon.resize((256,256),Image.LANCZOS).save('assets/logo.png')
banner2('assets/banner.png')
