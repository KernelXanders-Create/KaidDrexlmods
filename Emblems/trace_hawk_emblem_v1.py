from PIL import Image, ImageFilter; import numpy as np, potrace
im=Image.open('src.png').convert('RGB'); a=np.asarray(im).astype(float)
g=a[:,:,1]-(a[:,:,0]+a[:,:,2])/2
ys,xs=np.nonzero(g>15); cx=(xs.min()+xs.max()+1)/2; cy=(ys.min()+ys.max()+1)/2
R=(xs.max()-xs.min()+1+ys.max()-ys.min()+1)/4
print('center',cx,cy,'R',R)
S=24
gi=Image.fromarray(np.clip(g*3,0,255).astype('uint8')).resize((a.shape[1]*S,a.shape[0]*S),Image.BICUBIC).filter(ImageFilter.GaussianBlur(S*0.45))
m=np.asarray(gi).astype(float)
Y,X=np.mgrid[0:m.shape[0],0:m.shape[1]]
d=np.hypot((X+0.5)/S-cx,(Y+0.5)/S-cy)
bird=(m>75)&(d<R-3.2)
Image.fromarray((bird*255).astype('uint8')).save('birdmask.png')
bm=potrace.Bitmap(~bird); path=bm.trace(turdsize=200,alphamax=1.2,opticurve=True,opttolerance=0.4)
# map to 512 viewbox: circle outer R -> 240, centered 256
k=240/(R*S); 
def T(p): return ((p.x-cx*S)*k+256,(p.y-cy*S)*k+256)
out=[]
for c in path:
  s=T(c.start_point); out.append(f'M{s[0]:.1f},{s[1]:.1f}')
  for seg in c:
    if seg.is_corner:
      p1=T(seg.c);p2=T(seg.end_point); out.append(f'L{p1[0]:.1f},{p1[1]:.1f}L{p2[0]:.1f},{p2[1]:.1f}')
    else:
      p1=T(seg.c1);p2=T(seg.c2);p3=T(seg.end_point); out.append(f'C{p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} {p3[0]:.1f},{p3[1]:.1f}')
  out.append('Z')
open('bird_d.txt','w').write(''.join(out)); print(len(path),'curves')
