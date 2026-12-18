"""Run with Python 3.13, Pillow 13.0.0 and Consolas to rebuild the README and panels."""
from pathlib import Path
from functools import lru_cache
import html
import math
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "assets"
ART.mkdir(exist_ok=True)
FONT_DIR = Path(os.environ.get("CONSOLAS_DIR", Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"))
BG="#060f19"
TOP="#102535"
LINE="#1b3946"
MINT="#45f9b2"
ICE="#afffe4"
CYAN="#41dbed"
BLUE="#7ebfff"
VIOLET="#be9bff"
CORAL="#ff657c"
WHITE="#e2f7fa"
TEXT="#c0d5df"
DIM="#84a6b8"
DARK="#071522"
DARKER="#030a12"
SHADE="#144551"
SEA="#168374"

@lru_cache(None)
def font(size,bold):
    return ImageFont.truetype(str(FONT_DIR/("consolab.ttf" if bold else "consola.ttf")),size)

def text(x,y,msg,color=TEXT,size=24,bold=False,limit=None):
    f=font(size,bold)
    right=x+draw.textlength(msg,font=f)
    assert right <= (limit or W-10), (right,msg,limit or W)
    draw.text((x,y),msg,font=f,anchor="lm",fill=color)
    return round(right)

def rect(x,y,w,h,c):
    draw.rectangle((x,y,x+w-1,y+h-1),fill=c)

def panel(height,width=None):
    global img,draw
    img=Image.new("RGB",(width or W,height),BG)
    draw=ImageDraw.Draw(img)

def terminal(command,t):
    rect(0,0,W,46,TOP)
    x=text(21,24,'vexoren@github',MINT,22,True)
    phase=(t+{'whoami':60,'ls ~/projects':44,'cat ~/milestones.log':28,'cat ~/stack.conf':12}[command])%72
    typing = 1 <= phase <= 4
    prefix = command[:round(len(command)*(phase-1)/4)] if typing else command
    if typing and command == 'cat ~/milestones.log':
        end = text(x,24,' $ '+command,TEXT,22,True)
        text(x,24,' $ '+prefix,WHITE,22,True)
    else:
        end = text(x,24,' $ '+prefix,WHITE,22,True)
    if typing or t%12<7:rect(end+10,15,11,18,MINT)
    for i,c in enumerate([MINT,CYAN,CORAL]):
        rect(W-70+18*i,19,9,9,c)

def pixels(width,height):
    global sprite,p
    sprite=Image.new("RGBA",(width,height))
    p=ImageDraw.Draw(sprite)

def paste(x,y,scale):
    s=sprite.resize((sprite.width*scale,sprite.height*scale),Image.Resampling.NEAREST)
    img.paste(s,(x,y),s)

def box(x,y,w,h,c):
    p.rectangle((x,y,x+w-1,y+h-1),c)

def path(c,*pts):
    p.line(pts,fill=c)

def shape(c,*pts):
    p.polygon(pts,fill=c)

def brackets(w,h,color):
    for x,sx in [(0,1),(w-1,-1)]:
        for y,sy in [(0,1),(h-1,-1)]:
            path(color,x+sx*4,y,x,y,x,y+sy*4)

def portrait(t):
    pixels(62,60)
    a,b,c,d,e="#0c1e30","#143449","#155061","#13716d","#27c597"
    for i in range(3,60,5):
        for j in range(2,59,5):box(i,j,1,1,LINE)
    for r in (27,24):
        p.ellipse((30-r,29-r,30+r,29+r),outline="#10353d")
    for x in (4,51):
        for i in range(4):box(x+i*2,36-i*2,1,1,SEA)
        box(x,23,5,1,SEA);box(x+1,22,1,3,d)
    shape(DARKER,3,56,7,48,18,42,12,39,11,31,16,15,24,7,30,4,36,5,46,14,51,32,49,40,44,43,55,49,59,56)
    shape(b,12,35,17,15,24,8,31,5,38,7,45,14,51,35,43,42,32,50,18,44)
    shape(a,17,31,23,13,31,7,42,14,47,30,44,40,33,49,18,40)
    shape(c,12,35,17,15,24,8,32,5,25,11,20,20,30,14,18,27)
    shape(b,39,11,45,16,50,34,41,26,34,18,43,22)
    path(MINT,12,34,17,15,25,7,31,5,35,6)
    path(SEA,17,22,26,13,33,12)
    path("#ad3255",37,7,45,14,48,23,51,34,49,39)
    path(CORAL,45,15,47,21)
    shape(DARKER,16,32,22,23,30,18,35,20,45,29,44,37,35,46,27,46,18,38)
    path(d,15,35,21,24,30,18,35,20,45,29)
    path(e,18,30,23,23,30,18)
    shape(a,19,32,23,27,31,24,41,28,44,33,36,36,29,36)
    shape(c,20,29,29,31,34,31,42,29,39,33,31,35,23,33)
    for i in range(2):
        x=21+12*i
        path(MINT,x,30+i,x+7,31-i)
        path(ICE,x+1,31+i,x+6,32-i)
    shape(b,24,37,31,34,38,37,35,43,31,46,27,43)
    path(d,24,37,31,34,37,37)
    for i in range(4):box(28+i*2,38,1,4,DARKER)
    shape(a,4,56,7,49,17,43,13,39,29,46,31,50,44,41,54,49,58,56)
    shape(b,7,54,8,49,17,43,29,49,32,56,23,49,15,46)
    shape(c,13,39,28,46,32,52,25,47,17,44)
    path(e,4,55,7,49,17,43,13,39,22,43)
    path(d,32,51,43,43,47,43)
    path("#ae3354",46,42,55,49,58,55)
    for j in range(3):path(d,37+3*j,54,39+3*j,51)
    brackets(62,60,SEA)
    y=(t*3+47)%72
    if y<59:
        path(d,1,y,8,y);path(d,53,y,60,y)
        box(2,y,2,1,MINT);box(58,y,2,1,MINT)

NAME = 'Wojciech Aleksander'
ROLE = 'B.Eng. Cybersecurity student'
SCHOOL = 'AGH University of Krakow'
BIO = [
    'I trace network alerts back to packets,',
    'build tools for my networking labs and',
    'study app security through bug bounties.',
]

def bio(t):
    panel(360 if mobile else 327)
    terminal('whoami',t)
    portrait(t)
    paste(24,73 if mobile else 87,2 if mobile else 3)
    x=172 if mobile else 238
    text(x,98,NAME,WHITE,36 if mobile else 42,True)
    text(x,144,ROLE,MINT,26 if mobile else 28,True)
    text(x,179,SCHOOL,TEXT,25)
    if mobile:
        rect(26,214,W-52,2,LINE)
    for i, line in enumerate(BIO):
        if mobile:
            text(27,248+i*37,line,WHITE,25)
        else:
            text(x,224+i*33,line,WHITE,24)

def monitor(t):
    t %= 24
    box(2,5,36,25,LINE);box(3,6,34,23,SEA);box(4,7,32,20,DARKER)
    for x in range(6,35,5):box(x,9,1,16,TOP)
    for y in range(10,26,4):box(6,y,28,1,TOP)
    path(MINT,6,18,10,18,13,14,16,22,20,10,23,24,26,16,29,18,34,18)
    x=6+round(t*28/24)
    box(x,10,1,15,SEA);box(x,17,1,2,ICE)
    box(16,30,8,4,SHADE);box(12,34,16,2,SEA);box(29,28,2,1,ICE)
    path(ICE,3,14,3,6,15,6)

def cubes(t):
    path("#296b89",20,10,20,20,9,26,31,26,20,20)
    box(9+t%22,26,2,1,WHITE)
    for x,y in [(20,4),(9,20),(31,20)]:
        shape("#3186ab",x-7,y+4,x,y+8,x,y+16,x-7,y+12)
        shape("#144964",x,y+8,x+7,y+4,x+7,y+12,x,y+16)
        shape(CYAN,x-7,y+4,x,y,x+7,y+4,x,y+8)
        path(WHITE,x-6,y+4,x,y+1,x+5,y+4)
        path("#73c9de",x,y+8,x,y+15)

def report(t):
    shape("#514471",6,4,25,4,31,10,31,34,6,34)
    shape("#221f3e",7,5,23,5,29,11,29,32,7,32)
    path(VIOLET,6,28,6,4,24,4,31,11)
    shape("#8970bf",24,5,24,11,30,11)
    for i in range(6):
        box(10,10+i*3,2,1,VIOLET);box(14,10+i*3,5+i%3,1,"#685788")
    shape(VIOLET,19,19,27,16,36,19,35,29,31,34,27,36,21,31)
    shape("#272044",21,20,27,18,34,20,33,28,27,34,22,29)
    path(WHITE if t%12<9 else VIOLET,24,26,27,29,32,23)
    path(VIOLET,24,25,27,28,32,22)

def radar(t):
    p.ellipse((2,2,38,38),fill=DARK,outline=BLUE)
    for r in (6,12,17):
        p.ellipse((20-r,20-r,20+r,20+r),outline=LINE)
    path(SHADE,3,20,37,20)
    path(SHADE,20,3,20,37)
    for lag, color in [(3,LINE),(2,SHADE),(1,SEA),(0,CYAN)]:
        angle=(t-lag)*math.tau/24
        path(color,20,20,20+round(17*math.sin(angle)),20-round(17*math.cos(angle)))
    for x,y in [(15,10),(28,15),(12,26),(25,30)]:
        box(x-1,y-1,3,3,BLUE)
        box(x,y,1,1,WHITE)
    box(19,19,3,3,WHITE)

projects=[
 ('wazuh','Wazuh SIEM Detection Lab',BLUE,radar,
  ['I linked host logs and Suricata alerts in Wazuh.', 'My rule reduced six alerts per scan to one.'],
  ['I linked host logs and Suricata alerts', 'in Wazuh. My rule reduced six alerts', 'per scan to one.'],
  'https://github.com/VEXOREN/wazuh-siem-detection-lab'),
 ('suricata','Suricata homelab',MINT,monitor,
  ['I matched IDS alerts to packets in Wireshark','on a network I segmented with OPNsense.'],
  ['I matched IDS alerts to packets in','Wireshark on a network I segmented','with OPNsense.'],
  'https://github.com/VEXOREN/homelab-ids-nmap-detection'),
 ('subnets','IPv4 subnetting trainer',CYAN,cubes,
  ['Practice VLSM offline with 32-bit diagrams','or go online for a live 1v1 match.'],
  ['Practice VLSM offline with 32-bit diagrams','or go online for a live 1v1 match.'],
  'https://github.com/VEXOREN/net-app'),
 ('sentinel','Simple Log Sentinel',VIOLET,report,
  ['My Python script groups failed logins by IP','and flags addresses that cross a threshold.'],
  ['My Python script groups failed logins by IP','and flags addresses that cross a threshold.'],
  'https://github.com/VEXOREN/security_scripts')]
def project(idx,t):
    name,title,color,icon,desktop,compact,_=projects[idx]
    lines=compact if mobile else desktop
    off=46 if idx==0 else 0
    panel(off+(110+len(lines)*36 if mobile else 156))
    if not idx:terminal('ls ~/projects',t)
    rect(0,off,5,img.height-off,color)
    pixels(40,40);icon(t)
    paste(23 if mobile else 33,off+(7 if mobile else 18),2 if mobile else 3)
    x=117 if mobile else 184
    text(x,off+45 if mobile else off+37,title,color,32,True)
    for i,msg in enumerate(lines):
        text(25 if mobile else x,off+(105+i*36 if mobile else 82+i*33),msg,WHITE,23 if mobile else 25)
    pixels(14,14)
    path(color,2,12,12,2,12,10)
    path(color,4,2,12,2,12,9)
    path(color,3,12,12,3)
    paste(W-63,off+26,2)

FINDINGS = [
    ('Personal data exposure','6.9','Medium','#ffca74','Fixed · Bounty awarded'),
    ('Patch bypass on retest','8.7','High','#ff8c94','Confirmed · Fixed'),
]

def history(t):
    y2 = 369 if mobile else 323
    panel(y2 + (114 if mobile else 95))
    terminal('cat ~/milestones.log',t)
    rect(42,87,3,y2-87,LINE)
    for y,c,title in [(87,MINT,'CERT Polska Bug Bounty'),(y2,CYAN,'Cisco Networking Academy')]:
        rect(32,y-11,23,23,c)
        rect(35,y-8,17,17,BG)
        rect(39,y-4,9,9,c)
        text(79,y,title,c,29,True)
    text(W-174,87,'hack.cert.pl',DIM,22)
    for i,(title,score,severity,color,status) in enumerate(FINDINGS):
        y=137+i*(111 if mobile else 88)
        text(79,y,title,WHITE,26,True)
        text(79,y+34,'CVSS 4.0',DIM,22)
        text(193,y+34,score+' '+severity,color,23,True)
        text(79 if mobile else 395,y+(65 if mobile else 34),status,MINT,23)
        if i==0:
            rect(79,y+(87 if mobile else 60),W-109,1,LINE)
    lines=(['I completed CCNA: Introduction to','Networks in March 2026.'] if mobile else
           ['I completed the CCNA: Introduction to Networks course','in March 2026.'])
    for j,s in enumerate(lines):
        text(79,y2+39+j*32 if mobile else y2+37+j*30,s,WHITE,24)

STACK = [
    ('Network defense', ['TCP/IP, VLANs, OPNsense,', 'Suricata, Wireshark'], MINT),
    ('Development', ['TypeScript, React, Python, Bash'], CYAN),
    ('Systems and data', ['Linux, Docker, PostgreSQL, Supabase'], VIOLET),
    ('AppSec', ['Burp Suite, Nmap, ffuf'], MINT),
]

def stack(t):
    panel(545 if mobile else 345)
    terminal('cat ~/stack.conf',t)
    for i,(title,lines,color) in enumerate(STACK):
        y=86+i*71 if not mobile else [86,228,341,454][i]
        pixels(22,20)
        if i==0:
            path(color,10,5,10,10,3,10,3,14,3,10,17,10,17,14)
            for x,k in [(7,0),(0,13),(14,13)]:
                box(x,k,7,6,color);box(x+1,k+1,5,4,BG)
        elif i==1:
            for j in range(2):
                path(color,6+j,4,0+j,10,6+j,16)
                path(color,14+j,4,20+j,10,14+j,16)
                path(WHITE,12+j,2,8+j,18)
        elif i==2:
            for j in range(3):
                box(1,j*7,20,5,color);box(2,j*7+1,18,3,BG)
                box(4,j*7+2,2,1,WHITE);box(16,j*7+2,2,1,color)
        else:
            path(color,10,0,19,3,19,9,17,14,10,19,3,14,1,9,1,3,10,0)
            path(color,10,1,18,4,18,9,16,13,10,18,4,13,2,9,2,4,10,1)
            path(WHITE,6,9,9,12,14,6)
            path(WHITE,6,8,9,11,14,5)
        paste(26,y-19,2)
        text(88,y,title,color,27 if mobile else 24,True)
        if not mobile:
            text(333,y,' '.join(lines),WHITE,23)
        else:
            for j,msg in enumerate(lines):
                text(88,y+39+32*j,msg,WHITE,25)
        if i < len(STACK)-1:rect(25,y+(77 if i==0 else 46)+20 if mobile else y+35,W-50,1,LINE)


def portfolio():
    panel(74,642)
    rect(0,0,642,74,MINT)
    rect(2,2,638,70,'#09242a')
    pixels(24,24)
    p.ellipse((1,1,22,22),outline=MINT,width=2)
    p.ellipse((7,1,16,22),outline=MINT)
    for y in (8,15):box(2,y,20,1,MINT)
    paste(18,13,2)
    text(82,38,'Portfolio',MINT,30,True)
    text(263,38,'vex-workbench.netlify.app',WHITE,22)
    pixels(14,14)
    path(MINT,1,12,12,1,12,10)
    path(MINT,3,1,12,1,12,10)
    path(MINT,2,12,12,2)
    paste(593,23,2)
    img.save(ART/'portfolio.png')

def contact(name,title,color):
    panel(74,316)
    rect(0,0,316,74,color)
    rect(2,2,312,70,DARK)
    pixels(21,19)
    if name=='cv':
        box(9,1,2,11,color)
        for i in range(2):
            path(color,4,7+i,9,12+i,10,12+i,15,7+i)
        path(color,1,13,1,17,18,17,18,13)
    if name=='linkedin':
        box(1,1,16,16,color);box(4,7,2,8,BG);box(4,4,2,2,BG)
        box(8,7,2,8,BG);box(10,7,4,2,BG);box(13,8,2,7,BG)
    if name=='mail':
        box(0,3,20,14,color);box(1,4,18,12,BG)
        path(color,0,3,10,11,19,3)
        path(color,1,15,7,9);path(color,13,9,18,15)
    if name=='repos':
        path(color,1,17,1,3,7,3,10,6,19,6,19,17,1,17)
        box(2,8,17,2,color)
    paste(20,18,2)
    text(79,38,title,color,28,True,280)
    for i in range(2):
        draw.line([(277+i,28),(286+i,37),(277+i,46)],fill=color,width=3)
    img.save(ART/(name+'.png'))

def animate(name,paint):
    frames=[]
    for tick in range(72 if name in ("identity",projects[0][0],"milestones","stack") else 24):
        paint(tick)
        frames.append(img.quantize(colors=128,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE))
    out=ART/(name+('-sm' if mobile else '')+'.gif')
    frames[0].save(out,save_all=True,append_images=frames[1:],loop=0,duration=140,disposal=1,optimize=True)

def picture(name,alt,href=None):
    pic=(f'<picture>\n  <source media="(max-width: 700px)" srcset="./assets/{name}-sm.gif">\n'
         f'  <img src="./assets/{name}.gif" width="100%" alt="{html.escape(alt)}">\n</picture>')
    if href:pic=f'<a href="{href}">'+pic+'</a>'
    return pic

def main() -> None:
    global mobile, W
    for mobile in (False,True):
        W=640 if mobile else 960
        animate('identity',bio)
        for i,item in enumerate(projects):
            animate(item[0],lambda tick:project(i,tick))
        animate('milestones',history)
        animate('stack',stack)
    W=960
    portfolio()
    contact('cv','View CV',CYAN)
    contacts=[
        ('linkedin','LinkedIn',MINT,'https://www.linkedin.com/in/wojciech-aleksander'),
        ('mail','Email',CYAN,'mailto:w.aleksander05@gmail.com'),
        ('repos','All repos',VIOLET,'https://github.com/VEXOREN?tab=repositories')]
    buttons=[]
    for name,title,color,url in contacts:
        contact(name,title,color)
        buttons.append(f'<a href="{url}"><img width="32%" src="./assets/{name}.png" alt="{html.escape(title)}"></a>')
    milestones_alt = 'CERT Polska Bug Bounty (hack.cert.pl), CVSS 4.0. ' + ' '.join(
        f"{title} ({score} {severity}). {status}." for title,score,severity,_,status in FINDINGS
    ) + ' Cisco Networking Academy. I completed the CCNA: Introduction to Networks course in March 2026.'
    stack_alt = ' '.join(f"{title} — {' '.join(lines)}." for title,lines,_ in STACK)
    parts=['<img width="100%" src="./vexoren.gif" alt="VEXOREN — Access granted">',
           picture('identity',f"{NAME}. {ROLE} at {SCHOOL}. {' '.join(BIO)}"),
           '<p align="center"><a href="https://vex-workbench.netlify.app/?mode=security"><img width="65%" src="./assets/portfolio.png" alt="Portfolio — vex-workbench.netlify.app"></a> '
           '<a href="https://vex-workbench.netlify.app/Wojciech_Aleksander_CV.pdf"><img width="32%" src="./assets/cv.png" alt="View CV — Wojciech Aleksander (PDF)"></a><br>'
           +' '.join(buttons)+'</p>',
           '<p>\n'+'\n'.join(picture(name,title+'. '+' '.join(description),link) for name,title,_,_,description,_,link in projects)+'\n</p>',
           picture('milestones',milestones_alt),
           picture('stack',stack_alt)]
    (ROOT/'README.md').write_text('\n\n'.join(parts)+'\n',encoding='utf-8')

if __name__ == '__main__':
    main()
