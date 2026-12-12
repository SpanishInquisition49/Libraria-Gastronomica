# colour, reversed and a mock-up of spines at real proportions
import re
def inner(n):
    s=open(f'../concepts/{n}.svg').read()
    return s[s.index('<g '):s.rindex('</svg>')].replace('fill="#000"','fill="{c}"')
OX,IV='#4A1C1C','#F2E9D5'
def shadow(n,fg,bg):
    # on dark grounds: ivory oval, profile in the ground colour, so it stays a shadow
    body=inner(n).format(c=fg)
    if fg!=IV: return body
    cx,cy,k=(180,157,1.14) if n=='a-costa' else (120,160,1.12)
    return re.sub(r'<path (transform="translate\([^"]*translate\(0 1180\)[^"]*")',
                  lambda m:f'<ellipse cx="{cx}" cy="{cy}" rx="{70*k:.2f}" ry="{88*k:.2f}" fill="{IV}"/><path fill="{bg}" {m[1]}',body)
for n,w in (('a-costa',360),('a-costa-stretta',240)):
    for suf,fg,bg in (('colore',OX,IV),('negativo',IV,OX)):
        open(f'../concepts/{n}-{suf}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 480" width="{w}" height="480"><rect width="{w}" height="480" fill="{bg}"/>{shadow(n,fg,bg)}</svg>\n')
# mock-up: 8 px per mm
books=[(30,210,OX,IV,'a-costa',22),(22,200,'#1F3128',IV,'a-costa',17),(16,190,IV,OX,'a-costa',13),(11,190,'#1B2338',IV,'a-costa-stretta',8)]
x=40; out=''
for bw,bh,bg,fg,logo,lw in books:
    W,H=bw*8,bh*8; y=1760-H
    lv=360 if logo=='a-costa' else 240
    s=lw*8/lv
    out+=f'<rect x="{x}" y="{y}" width="{W}" height="{H}" fill="{bg}"/><g transform="translate({x+(W-lw*8)/2} {1760-60-480*s}) scale({s})">{shadow(logo,fg,bg)}</g>'
    out+=f'<text x="{x+W/2}" y="1800" font-family="sans-serif" font-size="24" text-anchor="middle" fill="#333">{bw} mm</text>'
    x+=W+30
open('mock.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{x+10}" height="1830"><rect width="100%" height="100%" fill="#d9d6cf"/>{out}</svg>')
