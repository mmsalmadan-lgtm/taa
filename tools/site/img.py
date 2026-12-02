# Demo placeholder images (SVG) for the v2 templates — architectural scenes in the brand palette.
# Each carries a small «صورة تجريبية» tag so nobody mistakes it for a real project photo.
import random, os, sys
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
def tag(w,h):
    return f'<g transform="translate({w-150},{h-44})"><rect width="134" height="28" rx="6" fill="#000" fill-opacity=".35"/><text x="67" y="19" text-anchor="middle" font-family="IBM Plex Sans Arabic,Arial" font-size="13" fill="#fff">صورة تجريبية</text></g>'
def sky(w,h,top,bot,sun=None):
    s=f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient></defs><rect width="{w}" height="{h}" fill="url(#g)"/>'
    if sun: s+=f'<circle cx="{sun[0]}" cy="{sun[1]}" r="{sun[2]}" fill="#f6c58a" fill-opacity=".55"/>'
    return s
def villa(x,y,s,c1="#d9d4cb",c2="#bfb8ad",win="#2b3446",stage="done"):
    # simple two-storey villa elevation; stage 'frame' shows concrete frame with formwork
    if stage=="frame":
        g=''
        for i in range(5): g+=f'<rect x="{x+i*s*.5}" y="{y-s*1.6}" width="{s*.06}" height="{s*1.6}" fill="#9aa1a8"/>'
        g+=f'<rect x="{x-s*.05}" y="{y-s*.85}" width="{s*2.15}" height="{s*.08}" fill="#8d949b"/>'
        g+=f'<rect x="{x-s*.05}" y="{y-s*1.68}" width="{s*2.15}" height="{s*.08}" fill="#c62026" fill-opacity=".85"/>'
        for i in range(12): g+=f'<line x1="{x+i*s*.18}" y1="{y-s*1.68}" x2="{x+i*s*.18}" y2="{y-s*1.95}" stroke="#7a5a3a" stroke-width="2"/>'
        g+=f'<rect x="{x+s*.06}" y="{y-s*.77}" width="{s*.44}" height="{s*.77}" fill="#b7b0a4"/>'
        for r in range(6): g+=f'<line x1="{x+s*.06}" y1="{y-s*.77+r*s*.13}" x2="{x+s*.5}" y2="{y-s*.77+r*s*.13}" stroke="#9f978a" stroke-width="1"/>'
        return g
    g=f'<rect x="{x}" y="{y-s*1.7}" width="{s*2.1}" height="{s*1.7}" fill="{c1}"/>'
    g+=f'<rect x="{x+s*1.2}" y="{y-s*2.05}" width="{s*.9}" height="{s*.35}" fill="{c2}"/>'
    g+=f'<rect x="{x-s*.04}" y="{y-s*1.74}" width="{s*2.18}" height="{s*.06}" fill="{c2}"/>'
    g+=f'<rect x="{x-s*.04}" y="{y-s*.9}" width="{s*2.18}" height="{s*.05}" fill="{c2}"/>'
    for i in range(4):
        g+=f'<rect x="{x+s*.18+i*s*.48}" y="{y-s*1.5}" width="{s*.26}" height="{s*.42}" fill="{win}" fill-opacity=".85"/>'
    g+=f'<rect x="{x+s*.18}" y="{y-s*.7}" width="{s*.7}" height="{s*.52}" fill="{win}" fill-opacity=".85"/>'
    g+=f'<rect x="{x+s*1.25}" y="{y-s*.72}" width="{s*.3}" height="{s*.72}" fill="#5b4636"/>'
    g+=f'<rect x="{x+s*1.62}" y="{y-s*.62}" width="{s*.32}" height="{s*.34}" fill="{win}" fill-opacity=".85"/>'
    return g
def palm(x,y,s):
    g=f'<path d="M{x} {y} q{s*.05} {-s*.6} {s*.02} {-s*1.1}" stroke="#6b5a45" stroke-width="{s*.05}" fill="none"/>'
    for a in (-60,-25,10,45,80,120):
        g+=f'<path d="M{x+s*.02} {y-s*1.1} q{s*.3} {-s*.2} {s*.5} {s*.05}" stroke="#3f5a3a" stroke-width="{s*.06}" fill="none" transform="rotate({a} {x+s*.02} {y-s*1.1})"/>'
    return g
def scene(name,w,h,kind,seed=1):
    random.seed(seed)
    if kind=="dusk":
        s=sky(w,h,"#1d2533","#c98a5e",(w*.22,h*.58,h*.09))
        s+=f'<rect y="{h*.78}" width="{w}" height="{h*.22}" fill="#2a2622"/>'
        s+=villa(w*.42,h*.8,h*.22,"#d6cfc4","#b9b0a3","#f3c97a")
        s+=palm(w*.36,h*.8,h*.2)+palm(w*.88,h*.8,h*.17)
    elif kind=="day":
        s=sky(w,h,"#8fb3cf","#e8edf0")
        s+=f'<rect y="{h*.76}" width="{w}" height="{h*.24}" fill="#cbbfa9"/>'
        s+=villa(w*.18,h*.78,h*.2)+villa(w*.58,h*.8,h*.17,"#e4dfd6","#c8c0b3")
        s+=palm(w*.52,h*.8,h*.18)
    elif kind=="frame":
        s=sky(w,h,"#a9c1d3","#eef0ee")
        s+=f'<rect y="{h*.78}" width="{w}" height="{h*.22}" fill="#bda98a"/>'
        s+=villa(w*.22,h*.8,h*.26,stage="frame")
        s+=f'<rect x="{w*.8}" y="{h*.2}" width="{w*.012}" height="{h*.6}" fill="#e0b23a"/><rect x="{w*.62}" y="{h*.2}" width="{w*.2}" height="{h*.012}" fill="#e0b23a"/>'
    elif kind=="rebar":
        s=f'<rect width="{w}" height="{h}" fill="#8a7a66"/>'
        for i in range(0,w+h,22): s+=f'<line x1="{i}" y1="0" x2="{i-h*.6}" y2="{h}" stroke="#5a4a3a" stroke-width="5"/>'
        for i in range(-h,w,22): s+=f'<line x1="{i}" y1="0" x2="{i+h*.6}" y2="{h}" stroke="#6a5845" stroke-width="5"/>'
        s+=f'<rect width="{w}" height="{h}" fill="url(#v)"/><defs><radialGradient id="v"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".45"/></radialGradient></defs>'
    elif kind=="interior":
        s=f'<rect width="{w}" height="{h}" fill="#eae6df"/>'
        s+=f'<polygon points="0,{h*.72} {w},{h*.72} {w},{h} 0,{h}" fill="#cfc6b8"/>'
        for i in range(0,w,int(w/9)): s+=f'<line x1="{i}" y1="{h*.72}" x2="{i-w*.1}" y2="{h}" stroke="#bcb2a3"/>'
        s+=f'<rect x="{w*.58}" y="{h*.12}" width="{w*.26}" height="{h*.5}" fill="#9fc1d8"/><rect x="{w*.58}" y="{h*.12}" width="{w*.26}" height="{h*.5}" fill="none" stroke="#fff" stroke-width="8"/>'
        s+=f'<rect x="0" y="0" width="{w}" height="{h*.06}" fill="#f7f5f1"/>'
        for i in range(5): s+=f'<circle cx="{w*.12+i*w*.09}" cy="{h*.03}" r="{h*.008}" fill="#fff6d8"/>'
        s+=f'<rect x="{w*.1}" y="{h*.52}" width="{w*.34}" height="{h*.12}" rx="8" fill="#5b6474"/><rect x="{w*.1}" y="{h*.44}" width="{w*.34}" height="{h*.1}" rx="8" fill="#6b7484"/>'
    elif kind=="tiles":
        s=f'<rect width="{w}" height="{h}" fill="#d8d2c8"/>'
        for x in range(0,w,90):
            for y in range(0,h,90): s+=f'<rect x="{x+2}" y="{y+2}" width="86" height="86" fill="#{random.choice(["e3ded6","dcd6cc","e8e4dd"])}"/>'
    elif kind=="team":
        s=sky(w,h,"#c9d6df","#eef1f3")
        s+=f'<rect y="{h*.75}" width="{w}" height="{h*.25}" fill="#bfae92"/>'
        for i in range(4):
            x=w*(.2+i*.18); s+=f'<circle cx="{x}" cy="{h*.45}" r="{h*.06}" fill="#8a6e57"/><rect x="{x-h*.08}" y="{h*.52}" width="{h*.16}" height="{h*.25}" rx="12" fill="{["#1d2533","#c62026","#3a4253","#e0b23a"][i]}"/><path d="M{x-h*.075} {h*.43} a{h*.075} {h*.06} 0 0 1 {h*.15} 0z" fill="#f3f3f3"/>'
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice">{s}{tag(w,h)}</svg>'
    open(os.path.join(OUT,name+'.svg'),'w').write(svg)
scene('hero',1920,1080,'dusk',1)
scene('structure',1200,900,'frame',2)
scene('rebar',1200,900,'rebar',3)
scene('finishing',1200,900,'interior',4)
scene('tiles',1200,900,'tiles',5)
scene('team',1200,900,'rebar',6)
for i,k in enumerate(['day','frame','dusk','interior','day','frame']): scene(f'p{i+1}',1200,800,k,10+i)
print('ok')
