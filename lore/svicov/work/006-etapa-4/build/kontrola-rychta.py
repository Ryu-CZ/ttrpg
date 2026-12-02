"""Z kořene projektu: python3 work/006-etapa-4/build/kontrola-rychta.py [výchozí revize]."""
import json
import subprocess
import sys
from pathlib import Path

baseline = sys.argv[1] if len(sys.argv) > 1 else "7717a04"
v3 = Path("maps/svicov-plan-v3-etapa3.excalidraw")
v4 = Path("maps/svicov-plan-v4-etapa4.excalidraw")


def original(path):
    return subprocess.check_output(["git", "show", f"{baseline}:./{path}"])


old, new = json.loads(original(v3)), json.loads(v3.read_bytes())
before, after = old.pop("elements"), new.pop("elements")
assert old == new
assert [e["id"] for e in before] == [e["id"] for e in after]
assert [e["index"] for e in before] == [e["index"] for e in after]
assert v4.read_bytes() == original(v4)
inherited = {e["id"]: e for e in json.loads(v4.read_bytes())["elements"]}
width_ids = {"leg-etapa3-t", "x-titul", "y-titul"}
changed = set()
for a, b in zip(before, after):
    key = a["id"]
    assert a.keys() == b.keys(), key
    diff = {k for k in a if a[k] != b[k]}
    if "Přijímn" not in a.get("text", ""):
        assert not diff, (key, diff)
        continue
    changed.add(key)
    assert a["type"] == b["type"] == "text"
    fields = {"text", "originalText"}
    assert diff == (fields | {"width"} if key in width_ids else fields), (key, diff)
    for field in fields:
        assert b[field] == a[field].replace("Přijímna", "Rychta").replace("Přijímně", "Rychtě"), key
    for field in fields | {"width"}:
        assert inherited[key][field] == b[field], (key, field)
    print(key, ", ".join(sorted(diff)))
assert changed == width_ids | {"e3-prijimna-t", "leg-patro-t"}
assert all("Přijímn" not in e.get(field, "") for e in [*after, *inherited.values()]
           for field in ("text", "originalText"))
print(f"v3: {len(after)} prvků, {len(changed)} změněných popisků; v4: {len(inherited)} prvků, bajtově shodná.")
