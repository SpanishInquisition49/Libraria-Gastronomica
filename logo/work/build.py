import re, math
from PIL import Image
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
F={k:TTFont(f'../fonts/CinzelDecorative-{k}.ttf') for k in ('Regular','Bold','Black')}
INK='#000'
def text(s,w,cap,cx,base,track=0.0,width=None):
    """outlined text, ink-centred on cx; cap = cap height in units; width = justify via tracking"""
    f=F[w]; gs=f.getGlyphSet(); cm=f.getBestCmap(); upm=f['head'].unitsPerEm
    bp=BoundsPen(gs); gs[cm[ord('H')]].draw(bp); k=cap/bp.bounds[3]
    names=[cm[ord(c)] for c in s]
    def layout(tr):
        x=0; out=[]; lo=1e9; hi=-1e9
        for n in names:
            b=BoundsPen(gs); gs[n].draw(b)
            if b.bounds: lo=min(lo,x+b.bounds[0]*k)
            if s=='G.W.': x-={1:.07,2:-.04,3:.20}.get(len(out),0)*cap
            if b.bounds: hi=max(hi,x+b.bounds[2]*k)
            out.append((n,x)); x+=gs[n].width*k+tr
        return out,lo,hi
    tr=track*cap
    out,lo,hi=layout(tr)
    if width: tr+=(width-(hi-lo))/(len(names)-1); out,lo,hi=layout(tr)
    dx=cx-(lo+hi)/2; p=''
    for n,x in out:
        pen=SVGPathPen(gs); gs[n].draw(pen)
        if pen.getCommands():
            p+=f'<path transform="matrix({k:.5f} 0 0 {-k:.5f} {x+dx:.2f} {base:.2f})" d="{pen.getCommands()}"/>'
    return p
src=open('head.svg').read()
D=' '.join(re.findall(r'<path d="([^"]+)"',src))
x0,y0,x1,y1=Image.open('mask.png').convert('L').point(lambda v:255 if v<128 else 0).getbbox()
def head(cx,top,h):
    s=h/(y1-y0); tx=cx-(x0+x1)/2*s; ty=top-y0*s
    return f'<path transform="translate({tx:.2f} {ty:.2f}) scale({s:.5f}) translate(0 1180) scale(.1 -.1)" d="{D}"/>'
def svg(name,w,h,body,title):
    open(f'../concepts/{name}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><title>{title}</title><g fill="{INK}">{body}</g></svg>\n')
def rect(x,y,w,h,t):  # hollow frame
    return f'<path fill-rule="evenodd" d="M{x} {y}h{w}v{h}h{-w}zM{x+t} {y+t}v{h-2*t}h{w-2*t}v{-(h-2*t)}z"/>'
def ell(cx,cy,rx,ry):
    return f'M{cx-rx} {cy}a{rx} {ry} 0 1 0 {2*rx} 0a{rx} {ry} 0 1 0 {-2*rx} 0z'
def diamond(x,y,r): return f'<path d="M{x-r} {y}L{x} {y-r}L{x+r} {y}L{x} {y+r}z"/>'

# A - Il Cammeo: oval cameo + name, horizontal plate
def cameo(cx,cy):
    ring=f'<path fill-rule="evenodd" d="{ell(cx,cy,84,102)}{ell(cx,cy,79,97)}"/><path fill-rule="evenodd" d="{ell(cx,cy,75,93)}{ell(cx,cy,73,91)}"/>'
    return ring+head(cx+1,cy-70,142)
svg('a-symbol',256,256,cameo(128,128),'G.W. Edizioni - cammeo')
body=rect(4,4,632,248,6)+rect(15,15,610,226,2)+cameo(128,128)
body+='<path d="M231 42h2v172h-2z"/>'
body+=text('G.W.','Bold',82,428,131,track=.07)
body+='<path d="M268 160h144v2h-144zM444 160h144v2h-144z"/>'+diamond(428,161,7)
body+=text('Edizioni','Regular',34,428,212,width=320)
svg('a-lockup',640,256,body,'G.W. Edizioni')

# B - Il Frontespizio: portrait rectangle, bust in an arched niche
def niche(cx,top,w,h):
    r=w/2
    def arch(i): return f'M{cx-r+i} {top+h-i}V{top+r}a{r-i} {r-i} 0 0 1 {2*(r-i)} 0V{top+h-i}z'
    return (f'<path fill-rule="evenodd" d="{arch(0)}{arch(6)}"/><path fill-rule="evenodd" d="{arch(11)}{arch(13)}"/>'
            +head(cx+2,top+40,h-64))
svg('b-symbol',256,256,niche(128,6,190,244),'G.W. Edizioni - nicchia')
body=rect(4,4,352,472,6)+rect(15,15,330,450,2)
body+=text('G.W.','Bold',52,180,90,track=.06)
body+=niche(180,114,196,258)
for x in (52,308): body+=diamond(x,243,7)+f'<path d="M{x-1} 122h2v104h-2zM{x-1} 260h2v104h-2z"/>'
body+='<path d="M40 391h280v2H40z"/>'
body+=text('Edizioni','Bold',32,180,440,width=278)
svg('b-lockup',360,480,body,'G.W. Edizioni')

# C - La Marca tipografica: engraved rays behind the profile
def plate(x,y,w,h,cx,cy,r0,n=60):
    def hit(a):
        dx,dy=math.cos(a),math.sin(a); ts=[]
        if dx>1e-9: ts.append((x+w-cx)/dx)
        if dx<-1e-9: ts.append((x-cx)/dx)
        if dy>1e-9: ts.append((y+h-cy)/dy)
        if dy<-1e-9: ts.append((y-cy)/dy)
        t=min(ts); return cx+t*dx, cy+t*dy
    p=''
    for i in range(n):
        a=2*math.pi*i/n; b=a+2*math.pi/n*.36
        pts=[(cx+r0*math.cos(a),cy+r0*math.sin(a)),hit(a),hit(b),(cx+r0*math.cos(b),cy+r0*math.sin(b))]
        p+='M'+'L'.join(f'{px:.2f} {py:.2f}' for px,py in pts)+'z'
    return f'<path d="{p}"/>'
def mark_c(ox,oy):
    return (rect(ox,oy,224,224,6)+plate(ox+11,oy+11,202,202,ox+112,oy+112,92)+head(ox+113,oy+40,142))
svg('c-symbol',256,256,mark_c(16,16),'G.W. Edizioni - marca')
body=rect(4,4,672,248,6)+mark_c(16,16)+'<path d="M252 4h6v248h-6z"/>'
body+=text('G.W.','Black',80,465,129,track=.06)
body+='<path d="M288 156h354v4H288zM288 164h354v1.5H288z"/>'
body+=text('Edizioni','Bold',34,465,214,width=354)
svg('c-lockup',680,256,body,'G.W. Edizioni')

# Spine plate: concept A recomposed in B's portrait rectangle; heavier rules for small print
def oval(cx,cy,k):
    ring=(f'<path fill-rule="evenodd" d="{ell(cx,cy,84*k,102*k)}{ell(cx,cy,78*k,96*k)}"/>'
          f'<path fill-rule="evenodd" d="{ell(cx,cy,73*k,91*k)}{ell(cx,cy,70*k,88*k)}"/>')
    return ring+head(cx+k,cy-70*k,142*k)
def diamond_rule(y):
    return f'<path d="M40 {y-1.5}h120v3h-120zM200 {y-1.5}h120v3h-120z"/>'+diamond(180,y,9)
body=rect(4,4,352,472,8)+rect(19,19,322,442,3)
body+=oval(180,157,1.14)
body+=diamond_rule(300)
body+=text('G.W.','Bold',70,180,393,track=.06)
body+=text('Edizioni','Bold',31,180,444,width=278)
svg('a-costa',360,480,body,'G.W. Edizioni - costa')
# narrow spines: no "Edizioni", everything larger
body=rect(4,4,232,472,10)
body+=oval(120,160,1.12)
body+=f'<path d="M36 312h62v5h-62zM142 312h62v5h-62z"/>'+diamond(120,314.5,11)
body+=text('G.W.','Black',62,120,414,track=.04)
svg('a-costa-stretta',240,480,body,'G.W. Edizioni - costa stretta')
