import os, sys, io, runpy, tempfile, math
from contextlib import redirect_stdout
from pathlib import Path
root = Path("/home/tomt/sandbox/ttrpg/lore/svicov")
os.chdir(root/"maps/nastroje"); sys.path.insert(0, "."); sys.path.insert(0, str(root/"work/006-etapa-4/build/d2"))
os.environ["ETAPY"]="etapa4.py"; os.environ["E4_MODULES"]="jadro,predhradi,jadro_patro,predhradi_patro"
with tempfile.TemporaryDirectory() as t:
    sys.argv=["draw.py", str(root/"work/007-hradby-teren/build/teren-c.excalidraw"), t+"/p.excalidraw"]
    with redirect_stdout(io.StringIO()):
        g = runpy.run_path("draw.py", run_name="__main__")
from shapely.geometry import LineString, Point
from profil import profile
MAIN=g["MAIN"]; CR=g["CURTAIN_CROWN"]; M=.12
A=(199.5,-281.5);B=(232.5,-243.2); L=math.dist(A,B);u=((B[0]-A[0])/L,(B[1]-A[1])/L);n=(u[1],-u[0])
for t in (0.4,0.62,0.8):
    P=(A[0]+(B[0]-A[0])*t, A[1]+(B[1]-A[1])*t)
    ray=LineString([P,(P[0]+n[0]*60,P[1]+n[1]*60)])
    def far(geom):
        h=ray.intersection(geom); 
        return max(math.dist(P,c) for gg in getattr(h,"geoms",(h,)) for c in gg.coords)*M if not h.is_empty else None
    print(t, "crown outer", far(CR), "MAIN outer", far(MAIN), "crown+MAIN", far(CR.union(MAIN)))
    print([(round(d*M,2),round(z,1)) for d,z in profile(P,n)][:4])
