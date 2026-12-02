exec(open("/home/tomt/sandbox/ttrpg/lore/svicov/work/006-etapa-4/build/d1a/probe2.py").read().split("xy=lambda")[0])
import numpy as np
G=np.load("/home/tomt/sandbox/ttrpg/lore/svicov/work/007-hradby-teren/build/mrizka-b-po.npy"); zr=g["HILL"]["z_ref"]
def Z(p):
    x=(p[0]+230)/2; y=(p[1]+460)/2; i=int(x); j=int(y); r=x-i; s=y-j
    return (1-s)*((1-r)*G[j,i]+r*G[j,i+1])+s*((1-r)*G[j+1,i]+r*G[j+1,i+1])-zr
xy=lambda s:(P[0]+n[0]*s,P[1]+n[1]*s)
print([ (s,round(Z(xy(s)),2)) for s in range(-70,41,5)])
# KWL extended
from shapely.geometry import LineString
kw=list(g["KWL"].coords); ext=LineString(kw+[(kw[-1][0]+g["GD"][0]*60, kw[-1][1]+g["GD"][1]*60)])
print("GD",g["GD"]); 
pt=ln.intersection(ext); print("KWL ext at",pt, s_of((pt.x,pt.y)) if pt.geom_type=="Point" else None)
cw=list(g["_cw"].coords); cwx=LineString(cw+[(cw[-1][0]-g["GD"][0]*10*0,cw[-1][1])])
print("cw ext", ln.intersection(LineString([cw[-2],(cw[-1][0]+(cw[-1][0]-cw[-2][0])*2,cw[-1][1]+(cw[-1][1]-cw[-2][1])*2)])))
print("OUT west s -61.78; CROWN", g["CURTAIN_CROWN"].bounds)
