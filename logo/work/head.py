from PIL import Image, ImageDraw, ImageFilter
import numpy as np, subprocess, re
im=Image.open('big.png').filter(ImageFilter.GaussianBlur(1.2))
a=np.asarray(im).astype(int)
fg=((a[...,2]-a[...,0])<35).astype(np.uint8)*255
m=Image.fromarray(fg)
H,W=fg.shape
def bez(p0,p1,p2,p3,n=60):
    return [tuple((1-t)**3*np.array(p0)+3*(1-t)**2*t*np.array(p1)+3*(1-t)*t*t*np.array(p2)+t**3*np.array(p3)) for t in np.linspace(0,1,n)]
# hand-drawn nape, shoulder and classical bust cut; the photo's jacket hides them
back=(bez((112,690),(140,760),(215,790),(235,880))
     +bez((235,880),(255,975),(215,1045),(140,1095)))
cut=(bez((140,1095),(250,1085),(330,1160),(430,1150))
    +bez((430,1150),(520,1140),(540,1085),(650,1085)))
front=[(650,1040)]
# keep the photographed outline only above the jaw line / in front of the neck
keep=Image.new('L',m.size,0); d=ImageDraw.Draw(keep)
d.polygon([(0,0),(W,0),(W,960),(760,1000),(640,1030),(300,800),(112,690),(0,690)],fill=255)
out=Image.fromarray(np.minimum(np.asarray(m),np.asarray(keep)))
d=ImageDraw.Draw(out)
poly=[(112,690)]+back+cut+bez((650,1085),(642,1040),(655,1005),(700,975))+[(600,780),(300,600),(130,640)]
d.polygon([tuple(map(float,p)) for p in poly],fill=255)
d.polygon([(878,762),(838,777),(874,790)],fill=0)
out=out.filter(ImageFilter.GaussianBlur(3)).point(lambda v:255 if v>127 else 0)
out.save('mask.png')
out.point(lambda v:0 if v else 255).convert('1').save('mask.pbm')
subprocess.run(['potrace','mask.pbm','-s','-o','head.svg','-t','4000','-a','1.0','-O','0.6','--flat'],check=True)
