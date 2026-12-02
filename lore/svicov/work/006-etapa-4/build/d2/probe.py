import os, sys, io, runpy, tempfile
from contextlib import redirect_stdout
from pathlib import Path
root = Path("/home/tomt/sandbox/ttrpg/lore/svicov")
os.chdir(root/"maps/nastroje"); sys.path.insert(0, ".")
os.environ["ETAPY"]="etapa4.py"; os.environ["E4_MODULES"]="jadro,predhradi,jadro_patro,predhradi_patro"
with tempfile.TemporaryDirectory() as t:
    sys.argv=["draw.py", str(root/"work/007-hradby-teren/build/teren-c.excalidraw"), t+"/p.excalidraw"]
    with redirect_stdout(io.StringIO()):
        g = runpy.run_path("draw.py", run_name="__main__")
C1=g["_p2ring_of"]((194.5,-285.6)); C2=g["_p2ring_of"]((117.3,-234.4)); sq=g["_p2seq"]
sv_in = sq(C1,(199.5,-281.5),(232.5,-243.2)) + sq(C1,(231.1,-242.0),(217.6,-231.2))
g2u_e = sq(C1,(188.2,-250.1),(199.5,-281.5)); g2l_e=sq(C2,(180.6,-202.9),(182.6,-234.4)); band_n=sq(C2,(203.3,-220.0),(180.7,-201.9))
from shapely.geometry import Polygon
tri = Polygon(sv_in+[(204.5,-220.9)]+band_n+g2l_e+[(188.2,-250.1)]+g2u_e).buffer(0)
print("tri", [tuple(round(v,1) for v in c) for c in tri.exterior.coords]); print(tri.area*g["UNIT_M"]**2)
print("sv_in",[tuple(round(v,1) for v in c) for c in sv_in])
print("band_n",[tuple(round(v,1) for v in c) for c in band_n]); print("g2l_e",g2l_e); print("g2u_e",g2u_e)
ch=g["curtain_height"]
for p in [(215,-262),(228,-247),(236,-240),(222,-285),(205,-295)]:
    try: print(p, ch(p))
    except Exception as e: print(p,"ERR")
print([k for k in g if "SCALE" in k or "M1"==k or "UNIT" in k])
