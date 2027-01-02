"""Generate original illustrative previews from the checked-in palette data."""
from pathlib import Path
import json
from PIL import Image, ImageDraw, ImageFont, ImageColor
ROOT = Path(__file__).resolve().parents[1]
P = json.loads((ROOT/'tests/palettes.json').read_text())
W,H = 1600,1120
BG="#101719"; WHITE="#ebf2ed"; MUTED="#a4b6b0"; LINE="#344640"; ACCENT="#a4d6ad"
def font(size,bold=False):
    return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
def text(x,y,s,size=22,color=WHITE,bold=False):
    d.text((x,y),s,font=font(size,bold),fill=color)
def box(x,y,w,h,fill,outline=None,r=14):
    d.rounded_rectangle((x,y,x+w,y+h),radius=r,fill=fill,outline=outline,width=2 if outline else 1)
def gradbox(x,y,w,h,base,light,pink,outline,r,highlight=.10,shadow=.07):
    # Small illustrative metallic gradient, not a screenshot.
    a,b,c=map(ImageColor.getrgb,(base,light,pink))
    g=Image.new("RGB",(w+1,h+1))
    pixels=[]
    for j in range(h+1):
        for i in range(w+1):
            u,v=i/w,j/h
            t=highlight*max(0,1-(u*.65+v*.85))
            q=shadow*max(0,(u+v-1))
            pixels.append(tuple(round(A*(1-t-q)+B*t+C*q) for A,B,C in zip(a,b,c)))
    g.putdata(pixels)
    mask=Image.new("L",g.size);ImageDraw.Draw(mask).rounded_rectangle((0,0,w,h),radius=r,fill=255)
    im.paste(g,(x,y),mask)
    if outline:d.rounded_rectangle((x,y,x+w,y+h),radius=r,outline=outline,width=2)
def line(x,y,x2,c=LINE):d.line((x,y,x2,y),fill=c,width=2)
def start(title,sub):
    global im,d
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    text(48,30,"X — ADVANCED CUSTOMIZATION",22,ACCENT,True)
    text(48,67,title,53,WHITE,True);text(50,139,sub,23,MUTED)
def save(name):
    version="v0.1.1"
    text(50,H-48,f"CtrlasAltas  •  {version}  •  Illustrative mockup, not a live screenshot",18,MUTED)
    im.save(ROOT/'assets'/name,optimize=True)
start(f"{len(P)} built-in palettes","Choose a preset, customize colors, and optionally enable glass effects.")
for i,(key,pal) in enumerate(P.items()):
    row,col=divmod(i,5)
    count=min(5,len(P)-row*5)
    x=(W-(count*300-10))//2+col*300;y=198+row*286
    bg,sur,acc,tx,mut,bd,sel,st,warn=pal['colors']
    btn=pal.get("button_text","#FFFFFF" if not pal["dark"] or key == "black-terminal-green" else "#000000")
    if pal.get("glass"):gradbox(x,y,290,264,bg,acc,pal["link"],bd,17)
    else:box(x,y,290,264,bg,bd,17)
    # external label contrast retained even in the intentionally dim terminal palette
    box(x+10,y+10,270,42,"#182224",None,10)
    text(x+21,y+19,pal['label'],19 if len(pal['label'])>17 else 22,WHITE,True)
    if pal.get("glass"):gradbox(x+16,y+64,258,150,sur,acc,pal["link"],bd,10)
    else:box(x+16,y+64,258,150,sur,bd,10)
    text(x+29,y+75,"Sample headline",22,tx,True)
    text(x+29,y+109,"Secondary text · 2 min",16,mut)
    text(x+29,y+192,"Sample link",15,pal.get("link",acc))
    if pal.get("glass"):gradbox(x+29,y+147,98,40,acc,"#ffffff",pal["link"],None,18,.27,.22)
    else:box(x+29,y+147,98,40,acc,None,18)
    text(x+41,y+156,"Action",17,btn,True)
    box(x+135,y+147,125,40,sel,None,10);text(x+148,y+156,"Selected",17,st)
    for j,c in enumerate([bg,sur,acc,tx,mut,pal.get("link",acc)]):
        box(x+16+j*43,y+215,38,32,c,"#63746c",6)
save("theme-palettes.png")
W,H=1600,1400
start("Make it yours","A guide to the settings exposed in Stylus — choose presets or fine-tune individual controls.")
# Window-style layout; intentionally distinct from the extension's actual UI
box(48,204,1504,1110,"#182224","#3a534a",24)
text(77,226,"Theme configuration",31,WHITE,True)
box(1160,222,362,49,"#243b33",None,11);text(1181,232,"Theme preset     Jade  ▾",22,ACCENT,True)
line(77,289,1522)
def heading(x,y,t):text(x,y,t,24,ACCENT,True)
def label(x,y,t):text(x,y,t,18,WHITE)
def select(x,y,w,t):
    box(x,y,w,38,"#26352e","#40564a",8);text(x+12,y+7,t,17,WHITE)
def slider(x,y,w,f):
    d.rounded_rectangle((x,y+13,x+w,y+19),radius=3,fill="#43574e")
    d.rounded_rectangle((x,y+13,x+w*f,y+19),radius=3,fill=ACCENT)
    d.ellipse((x+w*f-8,y+7,x+w*f+8,y+25),fill=ACCENT)
heading(77,312,"Independent colors")
keys=["Page background","Card / surface","Accent","Link","Borders","Popup / menu","Text on accent buttons","Primary font","Secondary font"]
colors=["#123B36","#194D46","#A9CDB8","#A9CDB8","#245A51","#194D46","#000000","#E4EEEA","#A9CDB8"]
for i,(k,c) in enumerate(zip(keys,colors)):
    y=358+i*62
    label(77,y+7,k);select(302,y,123,"Preset  ▾");box(439,y+3,49,32,c,"#81978b",6)
text(77,938,"Switch a color source to Custom",17,MUTED)
text(77,966,"to enable your own color choice.",17,MUTED)
heading(77,1030,"Optional optical finish")
label(77,1075,"Glass effects (experimental)")
select(77,1104,410,"Off  ▾")
d.line((510,310,510,1280),fill=LINE,width=2)
heading(533,312,"Background & typography")
for y,k,v in [(360,"Background image","Off  ▾"),(428,"Custom image","none"),(682,"Font family","Consolas  ▾"),(750,"Custom font family","system-ui, sans-serif"),(818,"Post / input font size","Custom  ▾")]:
    label(533,y,k);select(533,y+27,474,v)
for y,k,v,f in [(505,"Wallpaper dimming","55%",.55),(563,"Wallpaper blur","0 px",0),(621,"Card opacity with wallpaper","95%",.95),(900,"Custom post / input size","15 px",.31)]:
    label(533,y,k);text(948,y,v,17,MUTED);slider(533,y+23,474,f)
heading(533,1000,"Timeline & search glass")
for y,k,v,f in [(1047,"Timeline banner opacity","85%",.85),(1122,"Timeline banner blur","12 px",.30)]:
    label(533,y,k);text(948,y,v,17,MUTED);slider(533,y+23,474,f)
d.line((1030,310,1030,1280),fill=LINE,width=2)
heading(1053,312,"Interface visibility")
items=["Home","Explore","Notifications","Chat / Messages","Calls","Grok","History / Bookmarks","Creator Studio","Articles","Premium / upsell","Communities","Lists","Profile","More menu","Post button","X logo","Account switcher","Right sidebar footer","Entire right sidebar","Right search","Right promotions","Today’s News","Right trends","Live on X / Spaces","Right people"]
for i,k in enumerate(items):
    y=355+i*35;label(1053,y+1,k)
    box(1392,y,130,28,"#26352e","#40564a",7)
    text(1400,y+3,"Hide  ▾" if k in ["Grok","Premium / upsell"] else "Site default",15,WHITE)
save("customization-options.png")
