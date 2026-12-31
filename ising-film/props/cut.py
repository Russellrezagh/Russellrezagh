"""The Ising film's cut-outs.
usage: python cut.py PROPS_DIR OUT_DIR"""
import sys, os, numpy as np
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../paper-studio'))
import scissors; from scissors import cutout, papers
scissors.SRC, scissors.OUT = sys.argv[1:3]; OUT = scissors.OUT
papers()
cutout('magnet','pink',gamma=.55); cutout('magnet','bw',gamma=.8,tag='magnet_cold'); cutout('clip','bw',margin=7,tol=4); cutout('cupcake','pink',gamma=.9); cutout('kettle','bw',hole=True)
cutout('kettle','blue',hole=True,tag='kettle_blue'); cutout('glass','bw',hole=True,margin=8,tol=4); cutout('stamp','bw'); cutout('line','bw',tol=6); cutout('sheet','bw'); cutout('cube','bw'); cutout('cube','blue',tag='cube_blue'); cutout('cube','pink',tag='cube_pink')
c = Image.open(f'{OUT}/cupcake.png'); w,h = c.size; f = np.asarray(c).copy(); cut = int(h*.545)              # the frosting alone, for a very bad syllogism
X = np.arange(w); line = cut+np.interp(X,[0,w*.2,w*.4,w*.6,w*.8,w],[-14,10,-6,12,-4,-18]); f[...,3] = np.where(np.arange(h)[:,None]<line[None],f[...,3],0); im = Image.fromarray(f); im.crop(im.getbbox()).save(f'{OUT}/icing.png')
cutout('beam','bw',margin=9,tol=5); cutout('post','bw'); cutout('pan','bw',margin=8,tol=6); cutout('knot','bw',margin=12,tol=7,hole=True); cutout('knot','pink',margin=12,tol=7,hole=True,tag='knot_pink')      # props for the long cut
