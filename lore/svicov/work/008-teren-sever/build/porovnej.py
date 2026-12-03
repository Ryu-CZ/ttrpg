"""Kontrola rozsahu změn v odevzdaných plánech (podle ID a obsahu)."""
from pathlib import Path
import json

here = Path(__file__).resolve().parent
root = here.parents[2]
for out in sorted((here/"odevzdani").glob("*.excalidraw")):
    old = json.loads((root / "maps" / out.name).read_text())
    new = json.loads(out.read_text())
    before = {e["id"]:e for e in old.pop("elements")}
    elements = new.pop("elements")
    after = {e["id"]:e for e in elements}
    assert len(elements) == len(after), "duplicitní ID"
    known = lambda k: k.startswith("vrst-")
    ka, kb = [k for k in before if not known(k)], [k for k in after if not known(k)]
    print(out.name, f"{len(elements)} prvků;", f"nastavení: {[k for k in old.keys() | new.keys() if old.get(k)!=new.get(k)]};",
          "pořadí netérénních ID shodné" if ka==kb else f"přidáno {set(kb)-set(ka)} odebráno {set(ka)-set(kb)}")
    diff = before.keys() | after.keys()
    diff = [k for k in sorted(diff) if before.get(k)!=after.get(k)]
    print(f"  vrstevnice: {sum(map(known,diff))}; další změny: {[k for k in diff if not known(k)]}")
