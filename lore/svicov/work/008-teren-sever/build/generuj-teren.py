"""Plný běh hill=1 a otisk skutečného výškového pole."""
from pathlib import Path
import runpy
import sys
import numpy as np

here = Path(__file__).resolve().parent
root = here.parents[2]
src = str(here / "generator/terrain.py")
sys.argv = [src, str(root / "maps/svicov-tom-plan.excalidraw"), str(here / "teren-s.excalidraw"),
            "t=0.6","gdrop=1.0","west=3","river=1","lmin=-7","kfar=0.2","kbank=0.4","south=1","hill=1"]
out = runpy.run_path(src, run_name="__main__")
before = np.load(root / "work/007-hradby-teren/build/mrizka-b-po.npy")
np.testing.assert_array_equal(out["HILL"].north_base, before)
np.save(here / "mrizka-008.npy", out["grid"])
print("Vstupní výškové pole shodné se 007 na celé síti.")
