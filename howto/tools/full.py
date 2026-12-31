# full.py TOPIC en hi te kn : runs every moment of the film without drawing (motion, camera, sounds) in each language
import sys,os; sys.path[:0]=[*(lambda h:[str(h),str(h.parent/'ramayana')])(__import__('pathlib').Path(__file__).resolve().parent.parent)]
import look,json,importlib,effects,numpy as np,math
k=sys.argv.pop(1); film=importlib.import_module(importlib.import_module("story_"+k).MODEL); st=importlib.import_module("story_"+k)
from bpy import context
T0=json.load(open('build/how/timeline.json')); look.reset(108,192,1); m=film.Movie(*(T0,st)[:1+hasattr(st,"scene")])
for l in sys.argv[1:]:
    T=json.load(open(f'L_{l}/build/how/timeline.json')) if l!='en' else T0
    m.tl={x["id"]:x for x in T["lines"]}; m.end=T["dur"]; m.__dict__.pop("K",None)
    if hasattr(m,"T"): m.T=np.arange(int(m.end/m.dt)+2)*m.dt
    m.motion(); pv=None; big=0
    for i in range(0,int(T["dur"]*30),3):
        m.pose(i/30); c=context.scene.camera.location.copy()
        assert all(map(math.isfinite,c)); 
        if pv: 
            d=(c-pv[0]).length; big=max(big,d)
        pv=(c,)
    b=np.zeros(int(T["dur"]*48000)); s=st.sounds(T); assert all(np.isfinite(a).all() for _,a,_ in s); print(l,round(T["dur"],1),'ok; fastest camera',round(big*10,1),'per s; sounds',len(s))
