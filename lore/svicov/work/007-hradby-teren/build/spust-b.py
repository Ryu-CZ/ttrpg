"""Vygeneruj terén a proměř pole v jednom průchodu, bez znovuspočítání priority flood."""
import hashlib
import os
from pathlib import Path
import subprocess
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
TASK = HERE.parent
ROOT = TASK.parents[1]
TOOLS = ROOT / "maps/nastroje"
sys.path[:0] = [str(TOOLS), str(TASK / "mereni")]
import mer

mode = sys.argv[1]
if mode not in ("pred", "po"):
    raise SystemExit("použij pred nebo po")
old = mode == "pred"
src = TOOLS / "terrain.py"
out = HERE / f"teren-b-{mode}.excalidraw"
sys.argv = [str(src), str(ROOT / "maps/svicov-tom-plan.excalidraw"), str(out), *mer.PARAMS.split()]
if old:
    sys.argv.append("hradby_old=1")
env = {"__file__": str(src), "__name__": "__main__"}
exec(compile(src.read_text(), str(src), "exec"), env)
np.save(HERE / f"mrizka-b-{mode}.npy", np.asarray(env["grid"]))
plan = None
digest = None
if not old:
    for stage, version in (("etapa0.py", 1), ("etapy_vez.py", 2), ("etapa3.py", 3)):
        plan = HERE / f"v{version}-b.excalidraw"
        subprocess.run([sys.executable, "-B", str(TOOLS / "draw.py"), str(out), str(plan)],
                       env={**os.environ, "ETAPY": str(TOOLS / stage), "SCALE": "4"}, check=True)
    plan = HERE / "v1-b.excalidraw"
    digest = hashlib.sha256(plan.read_bytes()).hexdigest()
    print("Měřený plán SHA-256:", digest)
mer.measure(env, HERE / ("pred-b" if old else "po"), plan, digest)
for name, p, *_ in env["kopec"].PADS:
    print("Práh:", name, *p, f'{env["HF"](p):.9f}')
