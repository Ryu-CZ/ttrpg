"""Porovnání obsahu prvků dvou plánů podle ID (ne pořadí klíčů Z-indexu)."""
import argparse
import json
import re
from pathlib import Path


def elements(path):
    result = {}
    for element in json.loads(path.read_text())["elements"]:
        key = element["id"]
        if key in result:
            raise ValueError(f"{path}: duplicitní id {key}")
        result[key] = element
    return result


def allowed(key):
    return key.startswith(("vrst-", "leg-", "m-meritko", "zdivo-koruna-")) or bool(
        re.fullmatch(r"zdivo-lic-\d+-\d+", key)
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pred", type=Path)
    parser.add_argument("po", type=Path)
    args = parser.parse_args()
    before, after = elements(args.pred), elements(args.po)
    n = unexpected = 0
    for key in sorted(before.keys() | after.keys()):
        a, b = before.get(key), after.get(key)
        fields = sorted(f for f in (a or {}).keys() | (b or {}).keys()
                        if f != "index" and (a or {}).get(f) != (b or {}).get(f))
        if a is not None and b is not None and not fields:
            continue
        n += 1
        ok = allowed(key)
        unexpected += not ok
        status = "přidáno" if a is None else "odebráno" if b is None else ", ".join(fields)
        print(f"{'OK' if ok else 'MIMO ROZSAH'} {key}: {status}")
    # Výsledné indexy se mohou přečíslovat, ale chráněné prvky nesmějí změnit vzájemné pořadí.
    common = {k for k in before.keys() & after.keys() if not allowed(k)}
    if [k for k in before if k in common] != [k for k in after if k in common]:
        print("MIMO ROZSAH: pořadí chráněných prvků")
        unexpected += 1
    print(f"Změny podle id: {n}; mimo rozsah: {unexpected}")
    return int(bool(unexpected))


if __name__ == "__main__":
    raise SystemExit(main())
