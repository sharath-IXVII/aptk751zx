# FILM_LANG=hi caps.py TOPIC : every caption line fits in the picture width, in each language
import sys,os,json; sys.path[:0]=[*(lambda h:[str(h),str(h.parent/'ramayana')])(__import__('pathlib').Path(__file__).resolve().parent.parent)]
import numpy as np,studio,importlib; st=importlib.import_module('story_'+sys.argv[1])
l=os.environ['FILM_LANG']; T=json.load(open(f'L_{l}/build/how/timeline.json')); c=studio.Captions(T,st,(1080,1920)); worst=(1e9,'')
for g in c.g:
    c.c.clear(); x=c.lay(np.zeros((1920,1080,3),np.float32),g[-1][1]); cols=np.flatnonzero((x.max(2)>60).any(0)); rows=np.flatnonzero((x.max(2)>60).any(1)); m=min(cols[0],1079-cols[-1]); worst=min(worst,(m,' '.join(w[0] for w in g),rows[-1]-rows[0]))
print(l,len(c.g),'captions, smallest side margin',worst)
