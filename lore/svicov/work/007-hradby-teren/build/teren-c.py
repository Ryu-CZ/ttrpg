"""Přidej vzorkovací dlaždici k terénu b; mřížka a stávající profily musí být totožné."""
import json
from pathlib import Path
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "mereni"))
import mer

d = json.loads((HERE / "teren-b-po.excalidraw").read_text())
env = mer.terrain(old=False)
np.testing.assert_array_equal(env["grid"], np.load(HERE / "mrizka-b-po.npy"))
hill = env["HILL"]
meta = hill.data({"knihovna": env["kopec"].library_line(), "vez": env["kopec"].tower_line()})
assert {k: v for k, v in meta.items() if k != "curtain_ground"} == d["svicov_hill"]
d["svicov_hill"] = meta
(HERE / "teren-c.excalidraw").write_text(json.dumps(d, ensure_ascii=False, indent=1))
print("Mřížka b i dosavadní profily beze změny; přidána jen dlaždice pro řezy a pohledy.")
