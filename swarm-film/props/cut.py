"""The swarm film's cut-outs.
usage: python cut.py PROPS_DIR OUT_DIR"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../paper-studio'))
import scissors; from scissors import cutout, papers
scissors.SRC, scissors.OUT = sys.argv[1:3]
papers()
cutout('typewriter','bw',gamma=.8); cutout('typewriter','pink',gamma=.75,tag='typewriter_pink'); cutout('typewriter','blue',gamma=.75,tag='typewriter_blue')
cutout('hat','bw',gamma=.8); cutout('telephone','bw',gamma=.8); cutout('frame','bw',margin=8,tol=6,hole=True); cutout('coins','bw',margin=9,tol=6); cutout('stopwatch','bw',margin=9,tol=6); cutout('lamp','bw',margin=9,tol=5)
cutout('typewriter','green',gamma=.75,tag='typewriter_green'); cutout('hat','pink',gamma=.7,tag='hat_pink'); cutout('engine','bw',gamma=.8); cutout('wheel','bw',margin=8,tol=5,hole=True); cutout('cog','bw',margin=10,tol=5); cutout('lens','bw',margin=9,tol=5,hole=True)
cutout('pin','pink',margin=8,tol=5,gamma=.8); cutout('scissors','bw',margin=8,tol=5,hole=True); cutout('books','bw',gamma=.85)
