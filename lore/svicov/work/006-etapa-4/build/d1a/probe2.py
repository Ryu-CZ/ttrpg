exec(open("/home/tomt/sandbox/ttrpg/lore/svicov/work/006-etapa-4/build/d1a/probe.py").read().split("r=lambda")[0])
H=g["HILL"]; print(list(H.keys()))
x0,y0,d,rows=H["curtain_ground"]; print("cg",x0,y0,d,len(rows[0]),len(rows))
import math
P=(165.9,-142.0); dd=(0.308,-0.951); n=(0.951,0.308)
from shapely.geometry import LineString,Point
ln=LineString([(P[0]-n[0]*100,P[1]-n[1]*100),(P[0]+n[0]*60,P[1]+n[1]*60)])
def s_of(pt): return (pt[0]-P[0])*n[0]+(pt[1]-P[1])*n[1]
for nm in ("KIT3_OUT","KIT3_IN","MAIN","CURTAIN_CROWN"):
    h=ln.intersection(g[nm]); print(nm,[(round(s_of(s.coords[0]),2),round(s_of(s.coords[-1]),2)) for s in getattr(h,"geoms",[h]) if not s.is_empty])
print("KWL",[round(s_of(c),2) for c in [ln.intersection(g["KWL"])] if c.geom_type=="Point"], "cw",[round(s_of(c),2) for c in [ln.intersection(g["_cw"])] if c.geom_type=="Point"])
xy=lambda s:(P[0]+n[0]*s,P[1]+n[1]*s)
for s in range(-70,40,5):
    try: print(s, round(g["curtain_height"](xy(s)),2), end=" | ")
    except AssertionError: print(s,"x",end=" | ")
print()
foot=g["curtain_face"](xy, 25, -10, added_only=True); print("foot s",foot)
print("Z", g.get("Z_REF"), g.get("CURTAIN_COVER_DROP"), g["H_FOOT"],g["H_WALL"])
