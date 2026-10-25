from pathlib import Path
import sys, html, math, json, shutil
sys.path.insert(0, str(Path(__file__).parent / 'python-packages'))
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT
ASSETS = OUT / 'assets'
ASSETS.mkdir(parents=True, exist_ok=True)
FONTS = ROOT / 'design/fonts'
MONO = instantiateVariableFont(TTFont(FONTS / 'JetBrainsMono.ttf'), {'wght': 500}, inplace=False)
BOLD = instantiateVariableFont(TTFont(FONTS / 'JetBrainsMono.ttf'), {'wght': 700}, inplace=False)
SCRIPT = instantiateVariableFont(TTFont(FONTS / 'Caveat.ttf'), {'wght': 600}, inplace=False)

PALETTES = {
 'dark': {'bg':'#0D1117','panel':'#13191F','bar':'#171D24','ink':'#F3E9D2','muted':'#A4A7A4','dim':'#667079','line':'#333B42','amber':'#F4B860','soft':'#30271D','cyan':'#91D8E9','green':'#9DCBA0'},
 'light': {'bg':'#FAF7F0','panel':'#FFFCF5','bar':'#F0EBE1','ink':'#262B2E','muted':'#62655E','dim':'#777E78','line':'#D5CEC0','amber':'#915A16','soft':'#EEDCC0','cyan':'#176878','green':'#3D704A'}
}

def txt(s, x, y, size, color, font=MONO, spacing=0, **attrs):
    glyphs=font.getGlyphSet(); cmap=font.getBestCmap(); scale=size/font['head'].unitsPerEm
    pen=SVGPathPen(glyphs); cursor=x
    for c in s:
        name=cmap.get(ord(c),'.notdef')
        glyphs[name].draw(TransformPen(pen,(scale,0,0,-scale,cursor,y)))
        cursor += glyphs[name].width*scale+spacing
    extra=' '.join(f'{k.replace("_","-")}="{html.escape(str(v),quote=True)}"' for k,v in attrs.items())
    return f'<path d="{pen.getCommands()}" fill="{color}" {extra}/>'

def text_width(s,size,font=MONO,spacing=0):
    return sum(font.getGlyphSet()[font.getBestCmap()[ord(c)]].width for c in s)*size/font['head'].unitsPerEm+max(0,len(s)-1)*spacing

def rect(x,y,w,h,fill,rx=0,stroke=None,sw=1,**attrs):
    a=' '.join(f'{k.replace("_","-")}="{v}"' for k,v in attrs.items())
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"'+(f' stroke="{stroke}" stroke-width="{sw}"' if stroke else '')+f' {a}/>'

def line(x1,y1,x2,y2,c,sw=1,**attrs):
    a=' '.join(f'{k.replace("_","-")}="{v}"' for k,v in attrs.items())
    return f'<path d="M{x1} {y1}L{x2} {y2}" fill="none" stroke="{c}" stroke-width="{sw}" {a}/>'

def wrap(w,h,body,title,desc=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc"><title id="title">{html.escape(title)}</title><desc id="desc">{html.escape(desc)}</desc>{body}</svg>\n'

def reveal(content,clip_id,x,y,w,h,delay,duration,animated):
    if not animated: return content
    return f'<defs><clipPath id="{clip_id}"><rect class="reveal-window" x="{x}" y="{y}" width="{w}" height="{h}" style="--delay:{delay}s;--duration:{duration}s;--width:{w}px"/></clipPath></defs><g clip-path="url(#{clip_id})">{content}</g>'

def cup(c,x,y,scale=1,animated=True):
    b=f'<g transform="translate({x} {y}) scale({scale})">'
    # Quiet orbital rings and a small terminal label make the cup feel like a personal emblem.
    b+=f'<circle cx="94" cy="112" r="120" fill="none" stroke="{c["line"]}" stroke-dasharray="3 9"/>'
    b+=f'<circle cx="94" cy="112" r="101" fill="{c["soft"]}" opacity=".35"/>'
    b+=f'<ellipse cx="94" cy="188" rx="78" ry="12" fill="{c["soft"]}"/>'
    b+=f'<path d="M155 92h13c43 0 41 62 0 62h-13" fill="none" stroke="{c["amber"]}" stroke-width="9"/>'
    b+=f'<path d="M36 79h124l-10 75c-3 24-101 24-105 0z" fill="{c["panel"]}" stroke="{c["amber"]}" stroke-width="3"/>'
    b+=f'<ellipse cx="98" cy="80" rx="62" ry="13" fill="{c["soft"]}" stroke="{c["amber"]}" stroke-width="3"/>'
    b+=f'<ellipse cx="98" cy="81" rx="49" ry="7" fill="{c["amber"]}" opacity=".45"/>'
    b+=txt('</>',67,137,30,c['amber'],BOLD)
    b+=line(38,183,158,183,c['amber'],3,stroke_linecap='round')
    for i in range(3):
        xx=64+i*33
        cls=' class="steam"' if animated else ''
        b+=f'<path{cls} style="--steam-delay:{.8+i*.22}s" d="M{xx} 56c-16-14 17-20 2-38" fill="none" stroke="{c["amber"]}" stroke-width="3" stroke-linecap="round" opacity=".5"/>'
    b+=txt('CHAI / IDEAS / REPEAT',7,246,12,c['muted'])
    return b+'</g>'

def banner(theme='dark',mobile=False,animated=True):
    c=PALETTES[theme]; w,h=(640,700) if mobile else (1280,480)
    b='''<style>
@keyframes reveal { from { width:0px; } to { width:var(--width); } }
.reveal-window { animation:reveal var(--duration) steps(24,end) var(--delay) both; }
@keyframes steam { 0% {opacity:.12;transform:translateY(8px)} 50% {opacity:.65} 100% {opacity:.3;transform:translateY(-5px)} }
.steam {animation:steam 1.35s ease-in-out var(--steam-delay) 2 both;}
@keyframes cursor {0%,44% {opacity:1} 45%,100% {opacity:0}}
.cursor {animation:cursor .65s steps(1,end) 0s 6 forwards;}
@media (prefers-reduced-motion:reduce) { .reveal-window,.steam,.cursor {animation:none!important} .cursor{opacity:0} }
</style>'''
    b+=f'<defs><pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">'+line(0,0,4,0,c['ink'],.5,opacity='.018')+'</pattern></defs>'
    b+=rect(1,1,w-2,h-2,c['bg'],16,c['line'],2)
    b+=rect(2,2,w-4,53,c['bar'],14)
    b+=rect(2,30,w-4,25,c['bar'])
    for i,col in enumerate([c['amber'],c['muted'],c['cyan']]):
        b+=f'<circle cx="{28+i*20}" cy="28" r="5" fill="{col}" opacity="{1 if i==0 else .45}"/>'
    b+=txt('harsh-k1911 / personal terminal',104,34,13,c['muted'])
    if not mobile: b+=txt('EST. IN CURIOSITY',1070,34,12,c['dim'])
    b+=line(1,55,w-1,55,c['line'])
    if mobile:
        x=38
        b+=txt('HARSH KOTHARI',x,119,30,c['ink'],BOLD,spacing=2)
        prompt=txt('harsh@github:~$ whoami',x,166,18,c['cyan'])
        b+=reveal(prompt,'prompt',x,143,550,30,.1,.8,animated)
        b+=reveal(txt('code,',x,278,86,c['ink'],BOLD),'code',x,194,520,94,.95,.45,animated)
        b+=reveal(txt('chai,',x+12,391,125,c['amber'],SCRIPT),'chai',x,291,520,125,1.5,.6,animated)
        b+=reveal(txt('create.',x,482,86,c['ink'],BOLD),'create',x,398,550,100,2.15,.7,animated)
        b+=cup(c,398,224,.64,animated)
        b+=line(x,529,w-x,529,c['line'])
        b+=txt('Web apps. Desktop tools.',x,572,20,c['muted'])
        b+=txt('Always something brewing.',x,607,20,c['muted'])
        b+=txt('MINDShare / ReqDelta'.upper(),x,658,14,c['amber'])
    else:
        x=54
        b+=txt('HARSH KOTHARI',x,125,36,c['ink'],BOLD,spacing=2)
        prompt=txt('harsh@github:~$ whoami',x,176,19,c['cyan'])
        b+=reveal(prompt,'prompt',x,151,700,32,.1,.8,animated)
        start=54; size=80
        b+=reveal(txt('code,',start,289,size,c['ink'],BOLD),'code',start,204,270,95,.95,.45,animated)
        b+=reveal(txt('chai,',306,292,119,c['amber'],SCRIPT),'chai',300,196,246,119,1.5,.6,animated)
        b+=reveal(txt('create.',551,289,size,c['ink'],BOLD),'create',548,204,344,95,2.15,.7,animated)
        b+=txt('Web apps. Desktop tools. Always something brewing.',x,350,20,c['muted'])
        b+=cup(c,975,129,.9,animated)
        b+=line(x,398,1226,398,c['line'])
        b+=txt('BUILDING',x,439,13,c['dim'],spacing=1)
        b+=txt('MindShare  /  ReqDelta',175,439,16,c['amber'])
        b+=txt('ideas → experiments → projects',875,439,14,c['muted'])
    if animated:
        cy=148 if mobile else 158
        b+=rect(298 if mobile else 330,cy,9,20,c['amber'],**{'class':'cursor'})
    b+=rect(1,55,w-2,h-56,'url(#scan)',pointer_events='none')
    return wrap(w,h,b,'Harsh Kothari — code, chai, create.','A charcoal and amber retro terminal. The prompt types, the three-word tagline appears, and steam rises from a chai cup. The animation settles after four seconds. Building MindShare and ReqDelta.')

def button(label,kind,theme):
    c=PALETTES[theme]; w=198; h=54
    fill=c['amber'] if kind=='portfolio' else c['panel']; ink=c['bg'] if kind=='portfolio' else c['ink']
    b=rect(1,1,w-2,h-2,fill,7,c['amber'] if kind=='portfolio' else c['line'],1.5)
    if kind=='portfolio':
        b+=f'<path d="M22 34l15-15m-11 0h11v11" fill="none" stroke="{ink}" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/>'
    elif kind=='linkedin': b+=txt('in',22,34,20,c['amber'],BOLD)
    else: b+=f'<path d="M21 19h23v17H21zM21 20l11.5 9L44 20" fill="none" stroke="{c["amber"]}" stroke-width="1.8" stroke-linejoin="round"/>'
    b+=txt(label,57,33,17,ink,BOLD)
    return wrap(w,h,b,label+' contact button')

def section(label,num,theme):
    c=PALETTES[theme]
    b=txt(num,0,27,15,c['amber'])+txt('~/'+label,43,28,23,c['ink'],BOLD)
    end=43+text_width('~/'+label,23,BOLD)+25
    b+=line(end,20,1280,20,c['line'])
    return wrap(1280,48,b,label)

def project(kind,theme,mobile=False):
    c=PALETTES[theme]; w,h=1280,300
    name='MindShare' if kind=='mindshare' else 'ReqDelta'
    label='CAMPUS / COMMUNITY' if kind=='mindshare' else 'DESKTOP / DEVELOPER TOOLS'
    desc=['A place for campus ideas,','hackathons, and opportunities.'] if kind=='mindshare' else ['Make requests. Keep the response.','See exactly what changed.']
    stack='React  /  Vite  /  Supabase' if kind=='mindshare' else 'React  /  Electron  /  SQLite'
    if mobile:
        w,h=640,320
        b=rect(1,1,w-2,h-2,c['panel'],12,c['line'])
        b+=txt(label,28,40,16,c['amber'],spacing=1)
        b+=txt(name,28,128,66,c['ink'],BOLD)
        b+=txt(desc[0],28,185,27,c['muted'])+txt(desc[1],28,226,27,c['muted'])
        b+=txt(stack,28,285,20,c['amber'])
        b+=f'<path d="M575 100l30-30m-24 0h24v24" fill="none" stroke="{c["amber"]}" stroke-width="3"/>'
        return wrap(w,h,b,name+' project cover',f'{name}. '+ ' '.join(desc)+'. '+stack+'.')
    b=rect(1,1,w-2,h-2,c['panel'],12,c['line'])
    b+=txt(label,35,42,13,c['amber'],spacing=1.4)
    b+=txt(name,35,103,43,c['ink'],BOLD)
    b+=txt(desc[0],35,152,21,c['muted'])+txt(desc[1],35,183,21,c['muted'])
    b+=txt(stack,35,254,15,c['amber'])
    # Custom editorial cover art, rather than a fabricated screenshot.
    if kind=='mindshare':
        b+=rect(760,32,484,235,c['bg'],9,c['line'])
        b+=txt('IDEAS FIND THEIR PEOPLE.',785,64,14,c['muted'])
        nodes=[(814,124,'IDEA'),(992,124,'TEAM'),(904,218,'BUILD')]
        for a,d in [(nodes[0],nodes[1]),(nodes[0],nodes[2]),(nodes[1],nodes[2])]: b+=line(a[0]+30,a[1]+5,d[0]+30,d[1]+5,c['line'],2)
        for xx,yy,t in nodes:
            b+=rect(xx-18,yy-24,108,50,c['soft'],8,c['amber'],1)
            b+=txt(t,xx-1,yy+7,16,c['ink'],BOLD)
    else:
        b+=rect(760,32,484,235,c['bg'],9,c['line'])
        b+=txt('JSON / BEFORE → AFTER',785,64,14,c['muted'])
        b+=line(779,82,1225,82,c['line'])
        b+=txt('-  "name": "Harsh"',785,122,18,c['muted'])
        b+=rect(778,140,448,40,c['soft'],4)
        b+=txt('+  "fullName": "Harsh"',785,167,18,c['amber'])
        b+=txt('~  "version": 1 → 2',785,214,18,c['cyan'])
        b+=txt('ILLUSTRATIVE RESPONSE',1001,248,11,c['dim'])
    return wrap(w,h,b,name+' project cover',f'{name}. '+ ' '.join(desc)+'. '+stack+'. Stylized project illustration.')

def footer(theme):
    c=PALETTES[theme]
    b=line(0,1,1280,1,c['line'])
    b+=txt('$ keep creating_',0,48,23,c['amber'],BOLD)
    b+=txt('code, chai, create.',1020,46,19,c['muted'])
    return wrap(1280,75,b,'Keep creating. Code, chai, create.')

for theme in PALETTES:
    for mobile in [False,True]:
        name=f'hero-{"mobile-" if mobile else ""}{theme}'
        (ASSETS/f'{name}.svg').write_text(banner(theme,mobile,True))
        (ASSETS/f'{name}-static.svg').write_text(banner(theme,mobile,False))
    for kind,label in [('portfolio','Portfolio'),('linkedin','LinkedIn'),('email','Email')]:
        (ASSETS/f'button-{kind}-{theme}.svg').write_text(button(label,kind,theme))
    for n,label in enumerate(['about','projects','stack','connect'],1):
        (ASSETS/f'section-{label}-{theme}.svg').write_text(section(label,f'0{n}',theme))
    for kind in ['mindshare','reqdelta']:
        (ASSETS/f'{kind}-{theme}.svg').write_text(project(kind,theme))
        (ASSETS/f'{kind}-mobile-{theme}.svg').write_text(project(kind,theme,True))
    (ASSETS/f'footer-{theme}.svg').write_text(footer(theme))
