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
r=lambda c:[(round(a,1),round(b,1)) for a,b in c]
print("KIT3_OUT",r(g["KIT3_OUT"].exterior.coords)); print("KIT3_IN",r(g["KIT3_IN"].exterior.coords))
print("WK",g["WK"],"M1",g["M1"], "NA",g.get("_NA"),"K3_NW",g["K3_NW"],"K3_NE",g["K3_NE"])
print([k for k in g if k.startswith(("KIT","K3","D1","LQ_FL","LQ_CR","TERR","HILL")) or "terrain" in k.lower()][:40])
from shapely.geometry import LineString, Point
print("KWL",r(g["KWL"].coords)); print("_cw",r(g["_cw"].coords))
for Y in (-110,-125,-142):
    ln=LineString([(60,Y),(220,Y)])
    for nm in ("MAIN","KIT3_OUT","KIT3_IN","CURTAIN_CROWN"):
        h=ln.intersection(g[nm]); 
        segs=[ (round(s.coords[0][0],1),round(s.coords[-1][0],1)) for s in getattr(h,"geoms",[h]) if not s.is_empty]
        print(Y,nm,segs)
    print(Y,"KWL x",[round(c[0],1) for c in [ln.intersection(g["KWL"])] if False])

ch=g["curtain_height"]
print("terrain y=-142:",[(x,(lambda f:f)(round(ch((x,-142)),2))) for x in range(100,200,5)])
print("foot curtain", g["H_FOOT"], g["Z_REF"] if "Z_REF" in g else "")
print([k for k in g if k.startswith(("CURTAIN","_CURT"))])
