# Draws .claude-plugin/icon.png and assets/banner.png (macOS fonts). Run: python3 assets/make-art.py
import math
from PIL import ImageChops
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AV='/System/Library/Fonts/Avenir Next.ttc'
def font(sz, idx): return ImageFont.truetype(AV, sz, index=idx)  # 8 heavy, 0 bold, 5 medium, 7 regular
BG=(9,11,26)
STOPS=[(34,211,238),(99,102,241),(168,85,247),(236,72,153)]  # cyan, indigo, violet, pink
def grad(t):
    t=max(0,min(1,t))*(len(STOPS)-1); i=min(int(t),len(STOPS)-2); f=t-i
    a,b=STOPS[i],STOPS[i+1]; return tuple(int(a[k]+(b[k]-a[k])*f) for k in range(3))
def bg(w,h): return Image.new('RGB',(w,h),BG)
def crowd(d, cx, cy, R, n, rmin, dot, angle0=0):
    ga=math.pi*(3-math.sqrt(5))
    for i in range(n):
        r=R*math.sqrt((i+0.5)/n)
        if r<rmin: continue
        a=i*ga+angle0
        x,y=cx+r*math.cos(a),cy+r*math.sin(a)
        t=(r-rmin)/(R-rmin)
        s=dot*(0.55+0.75*t)
        c=grad(t)
        d.ellipse((x-s,y-s,x+s,y+s),fill=c)
def add(a,b):
    return ImageChops.add(a,b)

def icon(S=1024, out='icon.png'):
    k=2; W=S*k
    im=bg(W,W)
    im=add(im, blur_disc(W, W/2, W/2, W*0.42, (60,40,140)))
    d=ImageDraw.Draw(im)
    crowd(d, W/2, W/2, W*0.44, 900, W*0.20, W*0.0072)
    # center: dark disc + ring + 1M
    r=W*0.18
    d.ellipse((W/2-r,W/2-r,W/2+r,W/2+r),fill=BG)
    d.ellipse((W/2-r,W/2-r,W/2+r,W/2+r),outline=(255,255,255),width=int(W*0.012))
    f=font(int(W*0.15),8)
    d.text((W/2,W/2+W*0.005),"1M",fill=(255,255,255),font=f,anchor='mm')
    im.resize((S,S),Image.LANCZOS).save(out)
def blur_disc(W,cx,cy,rad,color,H=None):
    H=H or W
    g=Image.new('RGB',(int(W),int(H)),(0,0,0)); d=ImageDraw.Draw(g)
    d.ellipse((cx-rad,cy-rad,cx+rad,cy+rad),fill=color)
    return g.filter(ImageFilter.GaussianBlur(rad*0.5))
def banner(out='banner.png', w=1280, h=640):
    k=2; W,H=w*k,h*k
    im=Image.new('RGB',(W,H),BG)
    cx,cy=W*0.775,H*0.5
    im=add(im, blur_disc(W,cx,cy,H*0.45,(55,35,130),H))
    d=ImageDraw.Draw(im)
    crowd(d,cx,cy,H*0.42,1200,H*0.085,H*0.0064)
    r=H*0.075
    im=add(im, blur_disc(W,cx,cy,r*1.6,(120,120,160),H)); d=ImageDraw.Draw(im)
    d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=(255,255,255),width=int(H*0.006))
    s=H*0.022; d.ellipse((cx-s,cy-s,cx+s,cy+s),fill=(255,255,255))
    # label for the center dot
    lf=font(int(H*0.028),5)
    tb=d.textbbox((cx,cy+r+H*0.045),"your example",font=lf,anchor="mm"); d.rounded_rectangle((tb[0]-H*0.014,tb[1]-H*0.008,tb[2]+H*0.014,tb[3]+H*0.008),radius=H*0.02,fill=BG); d.text((cx,cy+r+H*0.045),"your example",fill=(230,232,245),font=lf,anchor="mm")
    x=W*0.065
    d.text((x,H*0.25),"Millimode",fill=(255,255,255),font=font(int(H*0.15),8),anchor='ls')
    # gradient subtitle
    sub="The 1 Million User Skill"; sf=font(int(H*0.062),0)
    mask=Image.new('L',(W,H),0); ImageDraw.Draw(mask).text((x,H*0.36),sub,fill=255,font=sf,anchor='ls')
    bb=mask.getbbox(); gl=Image.new('RGB',(W,H))
    gd=ImageDraw.Draw(gl)
    for xx in range(bb[0],bb[2]+1):
        gd.line([(xx,bb[1]),(xx,bb[3])],fill=grad((xx-bb[0])/(bb[2]-bb[0])))
    im.paste(gl,(0,0),mask); d=ImageDraw.Draw(im)
    bf=font(int(H*0.038),5)
    lines=["AI builds for the one example you typed.","Millimode makes it build for a million","people: every country, language and phone."]
    for i,l in enumerate(lines):
        d.text((x,H*0.50+i*H*0.068),l,fill=(203,207,226),font=bf,anchor='ls')
    tf=font(int(H*0.032),0)
    d.text((x,H*0.86),"Claude · ChatGPT · Codex · Cursor · Gemini · Copilot",fill=(140,146,180),font=tf,anchor='ls')
    im.resize((w,h),Image.LANCZOS).save(out)
icon(1024,'.claude-plugin/icon.png'); banner('assets/banner.png')
