import os, sys, io, runpy, math
from contextlib import redirect_stdout
from pathlib import Path
import numpy as np
from shapely.geometry import LineString, Point
root = Path("/home/tomt/sandbox/ttrpg/lore/svicov")
os.chdir(root/"maps/nastroje"); sys.path.insert(0, ".")
os.environ["ETAPY"]="etapa4.py"; os.environ["E4_MODULES"]="jadro,predhradi,jadro_patro,predhradi_patro"
sys.argv=["draw.py", str(root/"work/007-hradby-teren/build/teren-c.excalidraw"), "/tmp/claude-1000/-home-tomt-sandbox-ttrpg-lore-svicov/9356fae9-d3ac-4df8-b63d-2e3a589cc82b/scratchpad/p.excalidraw"]
with redirect_stdout(io.StringIO()):
    g = runpy.run_path("draw.py", run_name="__main__")
m=g["UNIT_M"]; MAIN=g["MAIN"]
grid=np.load(root/"work/007-hradby-teren/build/mrizka-b-po.npy"); zr=g["HILL"]["z_ref"]
def gr(x,y):
    X,Y=(x+230)/2,(y+460)/2; i,j=int(X),int(Y); r,s=X-i,Y-j
    return (1-s)*((1-r)*grid[j,i]+r*grid[j,i+1])+s*((1-r)*grid[j+1,i]+r*grid[j+1,i+1])-zr
ch=g["curtain_height"]
for x in (121,135,150,165):
    ln=LineString([(x,-330),(x,-200)]); h=ln.intersection(MAIN)
    segs=[(round(b[1],2),round(b[3],2)) for b in [p.bounds for p in getattr(h,'geoms',[h])]]
    print("x",x,"MAIN segs y",segs)
    for y in range(-300,-225,6):
        try: c=round(ch((x,y)),2)
        except Exception as e: c=None
        print("  y",y,"grid",round(gr(x,y),2),"curt",c)
print("pilire",g["E4_PIER_CENTRES"])
rd=LineString(g["ROAD_PTS"]); print("road near", [tuple(round(v,1) for v in p) for p in g["ROAD_PTS"] if 100<p[0]<200 and -280<p[1]<-215])
print("LONE",g["E4_LONE_A"],g["E4_LONE_B"])
print("H_WALL",g["H_WALL"],g["H_FOOT"])
