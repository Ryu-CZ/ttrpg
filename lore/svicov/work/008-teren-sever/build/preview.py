"""Rychlý náhled z uložené mřížky 007b (bez přepočtu metadat řezů)."""
from pathlib import Path
import math, json, os, sys
import numpy as np
from shapely.geometry import LineString, Point

here = Path(__file__).resolve().parent
root = here.parents[2]
sys.path.insert(0,str(root/"maps/nastroje"))
import sraz, jih
src = root/"maps/nastroje/terrain.py"
text = src.read_text()
grid = np.load(here/"mrizka-pokus.npy")
X0,Y0,D = -230,-460,2
ny,nx = grid.shape
CX,CY,RX,RY=110,-60,330,400
sketch=root/"maps/svicov-tom-plan.excalidraw"
raw=json.loads((root/"work/007-hradby-teren/build/teren-c.excalidraw").read_text())
SOUTH=type("South",(),{"clip_extra":lambda self,x,y: jih.South.clip_extra(self,x,y)})()
SOUTH.axis = raw["svicov_south"]["axis"]
_axis = LineString(SOUTH.axis)
SOUTH.nearest = lambda p: (_axis.distance(Point(p)),)
fname=here/"preview-terrain.excalidraw"
SRC,OUT=str(sketch),str(fname)
def par(k,default):
    return {"lmin":-7}.get(k,default)
def seg_proj(p,a,b):
    seg=LineString([a,b])
    return 0,seg.distance(Point(p))
G3=12.6
exec(text[text.index("def in_clip("):text.index("# --- path profile check ---")])
exec(text[text.index("lo = math.floor"):text.index("if par('river', 0): d['svicov_river']")])
raw["elements"]=[e for e in new]+[e for e in raw["elements"] if not e["id"].startswith("vrst-")]
fname.write_text(json.dumps(raw, ensure_ascii=False,indent=1))
