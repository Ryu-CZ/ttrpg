import os, sys, io, runpy, tempfile, math
from contextlib import redirect_stdout
from pathlib import Path
root = Path("/home/tomt/sandbox/ttrpg/lore/svicov")
os.chdir(root/"maps/nastroje"); sys.path.insert(0, ".")
os.environ["ETAPY"]="etapa4.py"; os.environ["E4_MODULES"]="jadro,predhradi,jadro_patro,predhradi_patro"
with tempfile.TemporaryDirectory() as t:
    sys.argv=["draw.py", str(root/"work/007-hradby-teren/build/teren-c.excalidraw"), t+"/p.excalidraw"]
    with redirect_stdout(io.StringIO()):
        g = runpy.run_path("draw.py", run_name="__main__")
from shapely.geometry import Point, LineString
M=g["UNIT_M"]; ch=g["curtain_height"]; MAIN=g["MAIN"]; CR=g["CURTAIN_CROWN"]
x0,y0,d,rows=g["HILL"]["curtain_ground"]; print("grid",x0,y0,d,len(rows[0]),len(rows), "x",x0,x0+d*320,"y",y0,y0+d*(len(rows)-1))
A=(199.5,-281.5);B=(232.5,-243.2)
dx,dy=B[0]-A[0],B[1]-A[1];L=math.hypot(dx,dy);u=(dx/L,dy/L);n=(u[1],-u[0])  # outward guess
for t in (.3,.5,.62,.8):
    P=(A[0]+dx*t,A[1]+dy*t)
    for s in (n,(-n[0],-n[1])):
        pt=(P[0]+s[0]*8,P[1]+s[1]*8)
        print(t,s,"inCR",CR.contains(Point(P)), "far in MAIN",MAIN.contains(Point(pt)))
