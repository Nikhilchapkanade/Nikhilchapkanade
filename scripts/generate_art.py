"""Generate original SVG artwork for the GitHub profile. Python 3, no dependencies."""
from pathlib import Path
import math, random, html

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)
rng = random.Random(42)

def esc(s): return html.escape(str(s), quote=True)
def text(x,y,s,size=14,fill="#9aafc5",weight=400,spacing=0,font="Arial, sans-serif"):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-family="{font}" font-size="{size}" font-weight="{weight}" letter-spacing="{spacing}">{esc(s)}</text>'
def path(points, color, opacity=1, width=1):
    d="M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in points)
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-opacity="{opacity:.2f}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'
def bg(w,h):
    return f"""<defs>
      <linearGradient id="base" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#101b2c"/><stop offset=".55" stop-color="#0b1424"/><stop offset="1" stop-color="#17152d"/></linearGradient>
      <radialGradient id="halo"><stop stop-color="#6555bf" stop-opacity=".34"/><stop offset="1" stop-color="#1d2845" stop-opacity="0"/></radialGradient>
      <linearGradient id="edge" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#43dfc0"/><stop offset=".5" stop-color="#69b9ff"/><stop offset="1" stop-color="#b18aff"/></linearGradient>
      <pattern id="grid" width="36" height="36" patternUnits="userSpaceOnUse"><path d="M36 0H0V36" fill="none" stroke="#9ab8e2" stroke-opacity=".075"/></pattern>
      <clipPath id="clip"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18"/></clipPath>
    </defs><g clip-path="url(#clip)"><rect width="{w}" height="{h}" fill="url(#base)"/>
    <rect width="{w}" height="{h}" fill="url(#grid)"/>
    <ellipse cx="{w*.79}" cy="{h*.50}" rx="{w*.33}" ry="{h*.8}" fill="url(#halo)"/>"""
def finish(w,h):
    return f'</g><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="none" stroke="#34465e"/><path d="M20 1H{w-20}" stroke="url(#edge)" stroke-opacity=".7"/></svg>'
def stars(w,h,n):
    a=[]
    for _ in range(n):
        x,y=rng.uniform(3,w-3),rng.uniform(3,h-3)
        r=rng.choice([.6,.8,1.2,1.6])
        a.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#a8c8ef" opacity="{rng.uniform(.14,.48):.2f}"/>')
    return "".join(a)
def unit(a):
    d=math.sqrt(sum(v*v for v in a)) or 1
    return tuple(v/d for v in a)
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def rot(p):
    x,y,z=p
    for axis,a in [(0,.63),(1,-.42),(2,-.32)]:
        c,s=math.cos(a),math.sin(a)
        if axis==0:y,z=y*c-z*s,y*s+z*c
        elif axis==1:x,z=x*c+z*s,-x*s+z*c
        else:x,y=x*c-y*s,x*s+y*c
    return x,y,z
def knot(u,v):
    def center(t):
        r=2+.62*math.cos(3*t)
        return (r*math.cos(2*t),r*math.sin(2*t),.62*math.sin(3*t))
    c=center(u); a=center(u-.001);b=center(u+.001)
    t=unit(tuple(b[i]-a[i] for i in range(3)))
    n=unit(cross(t,(0,0,1))); q=unit(cross(t,n))
    return rot(tuple(c[i]+.19*(math.cos(v)*n[i]+math.sin(v)*q[i]) for i in range(3)))
def knot_art(cx,cy,scale):
    def project(p):return (cx+p[0]*scale,cy-p[1]*scale)
    strands=[]
    for j in range(18):
        pts=[knot(math.tau*i/380,math.tau*j/18) for i in range(381)]
        z=sum(p[2] for p in pts)/len(pts)
        strands.append((z,path([project(p) for p in pts],["#62e8d1","#67baff","#a693ff"][j%3],.72,.95)))
    for i in range(110):
        u=math.tau*i/110
        pts=[knot(u,math.tau*j/18) for j in range(19)]
        z=pts[0][2]
        strands.append((z,path([project(p) for p in pts],"#8cbaff",.38,.8)))
    return "".join(s for _,s in sorted(strands,key=lambda x:x[0]))

w,h=1200,400
s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="Nikhil Chapkanade, AI and creative systems">'
s+=bg(w,h)+stars(w,h,95)
s+='<path d="M600 25V375" stroke="#7291b5" stroke-opacity=".16" stroke-dasharray="3 7"/>'
s+='<rect x="52" y="40" width="226" height="30" rx="15" fill="#12352f" stroke="#367866"/>'
s+='<circle cx="69" cy="55" r="4" fill="#55e9be"/>'
s+=text(82,60,"SYSTEMS  /  RESEARCH",12,"#79e9c7",700,1.1)
s+=text(48,155,"Nikhil",78,"#f4f7ff",700,-3)
s+=text(48,231,"Chapkanade",78,"#f4f7ff",700,-3)
s+=text(53,273,"AI / ML  ·  Creative systems  ·  Full-stack",22,"#adbed4",400,.2)
s+='<path d="M53 307H520" stroke="#52667f" stroke-opacity=".55"/>'
s+=text(53,341,"PUNE, INDIA",13,"#8ca3bf",700,2,"monospace")
s+=text(240,341,"GITHUB PROFILE / 01",13,"#8ca3bf",400,1.5,"monospace")
for rx,ry in [(252,132),(223,155)]:
    s+=f'<ellipse cx="902" cy="199" rx="{rx}" ry="{ry}" transform="rotate(-19 902 199)" fill="none" stroke="#91a8d4" stroke-opacity=".2" stroke-dasharray="4 6"/>'
s+=knot_art(906,201,75)
s+=text(1000,363,"ORBITAL STUDY",11,"#a6b8d3",400,1.4,"monospace")
s+=finish(w,h)
(ASSETS/"banner.svg").write_text(s,encoding="utf-8")

def cover(kind,title,num,accent):
    w,h=560,230
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)} illustration">'
    s+=bg(w,h)+stars(w,h,30)
    s+=text(22,29,f"PROJECT / {num:02}",11,"#a3b8d4",700,1.5,"monospace")
    s+=text(22,202,title,24,"#f1f5ff",700,-.5)
    s+=f'<path d="M22 211h70" stroke="{accent}" stroke-width="3" stroke-linecap="round"/>'
    if kind=="mesh":
        for j in range(12):
            pts=[(365+(66-j*3)*math.cos(t),105+(69-j*2)*math.sin(t)) for t in [math.tau*i/100 for i in range(101)]]
            s+=path(pts,accent,.25,.75)
        for j in range(15):
            a=math.pi*j/14
            pts=[(365+66*math.cos(a)*math.cos(t),105+69*math.sin(t)) for t in [math.tau*i/80 for i in range(81)]]
            s+=path(pts,accent,.55,.85)
    elif kind=="graph":
        nodes=[(278,94),(332,55),(332,135),(394,92),(468,57),(468,133)]
        for a,b in [(0,1),(0,2),(1,3),(2,3),(3,4),(3,5)]:
            x,y=nodes[a];xx,yy=nodes[b];s+=path([(x,y),(xx,yy)],accent,.62,1.6)
        for x,y in nodes:
            s+=f'<rect x="{x-13}" y="{y-10}" width="26" height="20" rx="5" fill="#182840" stroke="{accent}"/><circle cx="{x}" cy="{y}" r="3" fill="{accent}"/>'
    elif kind=="wave":
        for j in range(16):
            pts=[(258+i*2.6,80+j*4+19*math.sin(i*.105+j*.17)*math.sin(math.pi*i/105)) for i in range(106)]
            s+=path(pts,accent,.32+j*.035,1)
        s+='<path d="M260 110H530" stroke="#d5dfff" stroke-opacity=".35" stroke-dasharray="3 5"/>'
    else:
        for x,y,col in [(269,47,accent),(363,69,"#ad95ff")]:
            s+=f'<rect x="{x}" y="{y}" width="125" height="80" rx="9" fill="#182840" stroke="{col}" stroke-opacity=".85"/>'
            for j in range(4):
                s+=f'<path d="M{x+13} {y+21+j*12}h{90-j*8}" stroke="{col}" stroke-opacity=".55" stroke-width="2" stroke-linecap="round"/>'
    return s+finish(w,h)
for kind,title,num,accent in [
    ("mesh","GNM-3D",1,"#67dccc"),("graph","Local Agent Studio",2,"#75b8ff"),
    ("wave","NeuroPrism",3,"#aa98ff"),("panels","Paper-Prover",4,"#64ddc0")]:
    (ASSETS/f"project-{num:02}.svg").write_text(cover(kind,title,num,accent),encoding="utf-8")
print("Generated banner and four project covers in",ASSETS)

