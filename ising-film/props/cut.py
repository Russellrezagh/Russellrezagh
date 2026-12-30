"""Scissors and ink: turns studio renders into printed, snipped cut-outs, and makes the paper stock.
usage: python cut.py PROPS_DIR OUT_DIR"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd
from skimage.measure import find_contours, approximate_polygon
SRC, OUT = sys.argv[1:3]; rng = np.random.default_rng(3)
INKS = dict(bw=((22,21,22),(243,241,236)), pink=((38,16,30),(232,150,196)), blue=((20,26,52),(160,186,240)), green=((14,34,18),(150,208,140)), yellow=((52,40,14),(255,246,190)))

def snip(alpha, margin, tol):
    """straight scissor cuts around a silhouette"""
    m = nd.binary_dilation(nd.binary_fill_holes(alpha>.5), iterations=margin); im = Image.new('L', alpha.shape[::-1], 0); d = ImageDraw.Draw(im)
    for c in find_contours(np.pad(m,2).astype(float), .5):
        if len(c) > 80: d.polygon([(x-2,y-2) for y,x in approximate_polygon(c, tol)], fill=255)
    return np.asarray(im.filter(ImageFilter.GaussianBlur(.7)))/255.

def cutout(name, ink, margin=15, tol=10, edge=(214,212,214), hole=False, gamma=1., tag=None):
    a = np.asarray(Image.open(f'{SRC}/{name}.png').convert('RGBA')).astype(float)/255; A = a[...,3]; g = a[...,:3].mean(-1)
    p = np.percentile(g[A>.9], (1,99)); g = np.clip((g-p[0])/(p[1]-p[0]),0,1)**gamma; g = g*g*(3-2*g)*.6+g*.4
    g += rng.normal(0,.045,g.shape) + nd.gaussian_filter(rng.normal(0,1,g.shape),(.6,5))*.10             # film grain, press streaks
    y,x = np.mgrid[:g.shape[0],:g.shape[1]]; u,v = (x+y)*.7071,(x-y)*.7071
    g += (np.cos(u*2*np.pi/4.6)*np.cos(v*2*np.pi/4.6))*.085*(1-abs(2*np.clip(g,0,1)-1)*.6)                # letterpress dot screen
    lo,hi = (np.array(c,float) for c in INKS[ink]); rgb = lo+(hi-lo)*np.clip(g,0,1)[...,None]
    paper = np.array(edge,float)+rng.normal(0,3,g.shape)[...,None]; rgb = paper*(1-A[...,None])+rgb*A[...,None]
    M = snip(A, margin, tol)
    if hole: M = M*(1-nd.gaussian_filter((nd.binary_erosion(nd.binary_fill_holes(A>.5)&(A<.5),iterations=max(1,margin-7))).astype(float),.7))
    im = Image.fromarray(np.dstack([np.clip(rgb,0,255),M*255]).astype('uint8')); im = im.crop(im.getbbox()); im.save(f'{OUT}/{tag or name}.png'); print(tag or name, im.size)

def stock(name, base, rules=False, size=(1080,1920)):
    w,h = size; n = np.zeros((h,w))
    for s in (1,3,40,160):
        z = 8 if s>9 else 1; q = nd.zoom(nd.gaussian_filter(rng.normal(0,1,(h//z,w//z)),s/z),z,order=1); n += q/q.std()*{1:2.6,3:1.7,40:1.3,160:2.6}[s]
    q = nd.gaussian_filter(rng.normal(0,1,(h,w)),(.8,5)); n += q/q.std()*.9                                # fibres
    im = np.array(base,float)[None,None]+n[...,None]*np.array([1,1.02,1.1])
    y,x = np.mgrid[:h,:w]; e = np.minimum.reduce([x,y,w-x,h-y])/170.; im -= (np.exp(-e)*13)[...,None]*np.array([.7,1,1.5])
    if rules:
        for yy in range(150,h,74): im[yy:yy+2] -= np.array([20,14,6])*(.45+.25*nd.gaussian_filter(rng.normal(0,1,w),20)[None,:,None]*6).clip(.1,.8)
    p = Image.fromarray(np.clip(im,0,255).astype('uint8')); d = ImageDraw.Draw(p,'RGBA')
    for _ in range(46): X,Y,r = rng.integers(w),rng.integers(h),rng.uniform(.6,2.4); d.ellipse((X-r,Y-r*.7,X+r,Y+r*.7),fill=(50,42,36,int(rng.uniform(70,200))))
    for _ in range(7):
        X,Y,a = rng.integers(w),rng.integers(h),rng.uniform(0,6.3); d.line([(X+i*2.2*np.cos(a+i*.12),Y+i*2.2*np.sin(a+i*.12)) for i in range(6)],fill=(50,42,36,120),width=1)
    p.save(f'{OUT}/{name}.jpg', quality=93)

for t,b,r in (('stock_grey',(221,213,200),0),('stock_cream',(236,227,209),0),('stock_book',(229,219,198),1),('stock_white',(240,238,233),0)): stock(t,b,bool(r))
g = np.zeros((1024,1024))                                                                                 # tint for coloured papers
for s,k in ((1,9),(3,7)): q = nd.gaussian_filter(rng.normal(0,1,g.shape),s,mode='wrap'); g += q/q.std()*k*.62
q = nd.gaussian_filter(rng.normal(0,1,g.shape),(.8,5),mode='wrap'); g += q/q.std()*2.5
Image.fromarray(np.clip(238+g,0,255).astype('uint8')).save(f'{OUT}/grain.png')
cutout('magnet','pink',gamma=.55); cutout('magnet','bw',gamma=.8,tag='magnet_cold'); cutout('clip','bw',margin=7,tol=4); cutout('cupcake','pink',gamma=.9); cutout('kettle','bw',hole=True)
cutout('kettle','blue',hole=True,tag='kettle_blue'); cutout('glass','bw',hole=True,margin=8,tol=4); cutout('stamp','bw'); cutout('line','bw',tol=6); cutout('sheet','bw'); cutout('cube','bw'); cutout('cube','blue',tag='cube_blue'); cutout('cube','pink',tag='cube_pink')
c = Image.open(f'{OUT}/cupcake.png'); w,h = c.size; f = np.asarray(c).copy(); cut = int(h*.545)              # the frosting alone, for a very bad syllogism
X = np.arange(w); line = cut+np.interp(X,[0,w*.2,w*.4,w*.6,w*.8,w],[-14,10,-6,12,-4,-18]); f[...,3] = np.where(np.arange(h)[:,None]<line[None],f[...,3],0); im = Image.fromarray(f); im.crop(im.getbbox()).save(f'{OUT}/icing.png')
cutout('beam','bw',margin=9,tol=5); cutout('post','bw'); cutout('pan','bw',margin=8,tol=6); cutout('knot','bw',margin=12,tol=7,hole=True); cutout('knot','pink',margin=12,tol=7,hole=True,tag='knot_pink')      # props for the long cut
