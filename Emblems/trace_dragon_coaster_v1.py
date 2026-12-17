"""Trace the dragon emblem into a laser-ready SVG path (mm, 88.9 mm coaster).
Creature: traced from the green mask with light smoothing to keep line detail.
Ring: rebuilt as a perfect annulus. The 16 stones are isolated from the source
(their outlines separate them from the bars), hole-filled, smoothed, and given a
thin unengraved outline gap where they meet the bars."""
import sys, math; from PIL import Image, ImageFilter; import numpy as np, potrace
from scipy import ndimage as nd
src, out = sys.argv[1], sys.argv[2]
a=np.asarray(Image.open(src).convert('RGB')).astype(int)
R,G,B=a[...,0],a[...,1],a[...,2]
H,W=G.shape; cx,cy=999.0,992.0; R_IN,R_OUT=807.0,874.0
S=2; GAP=5  # GAP in source px (~0.23 mm)
Y,X=np.mgrid[0:H,0:W]; rr=np.hypot(X-cx,Y-cy)
def blur(m,r): return np.asarray(Image.fromarray(m.astype('uint8')*255).filter(ImageFilter.GaussianBlur(r))).astype(float)
up=lambda f:np.asarray(Image.fromarray(f.astype('uint8')).resize((W*S,H*S),Image.BICUBIC)).astype(float)

# creature
green=(G-np.maximum(R,B))>25
cre=up(blur(green&(rr<790),0.7))>127

# stones
body=(np.abs(a-np.array([20,76,25])).max(-1)<22)
lab,_=nd.label(nd.binary_opening(body&(rr>740)&(rr<960),iterations=2))
st=np.zeros((H,W),bool)
for k in range(16):
    t=math.radians(k*22.5)
    for r in range(800,900,4):
        l=lab[int(cy-r*math.cos(t)),int(cx+r*math.sin(t))]
        if l: st|=lab==l; break
st=nd.binary_fill_holes(nd.binary_closing(st,iterations=4))
st=nd.binary_dilation(st,iterations=2)          # extend to the middle of the drawn outline
stS=up(blur(st,2.5))>127
gapS=up(blur(nd.binary_dilation(st,iterations=GAP),2.5))>127

Y2,X2=np.mgrid[0:H*S,0:W*S]; r2=np.hypot((X2+0.5)/S-cx,(Y2+0.5)/S-cy)
annulus=(r2>=R_IN)&(r2<=R_OUT)
m=cre|stS|(annulus&~gapS)

D=88.9; margin=3.0; k=(D/2-margin)/(910.0*S)
path=potrace.Bitmap(~m).trace(turdsize=150,alphamax=0.9,opticurve=True,opttolerance=0.2)
T=lambda p:f'{(p.x-cx*S)*k+D/2:.3f},{(p.y-cy*S)*k+D/2:.3f}'
d=[]
for c in path:
    d.append('M'+T(c.start_point))
    for s in c:
        d.append(f'L{T(s.c)}L{T(s.end_point)}' if s.is_corner else f'C{T(s.c1)} {T(s.c2)} {T(s.end_point)}')
    d.append('Z')
open(out,'w').write(''.join(d)); print(len(path),'curves')
