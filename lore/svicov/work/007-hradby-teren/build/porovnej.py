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


def allowed(key, views=False):
    if key.startswith(("vrst-", "leg-", "m-meritko", "zdivo-koruna-")) or re.fullmatch(r"zdivo-lic-\d+-\d+", key):
        return True
    if not views:
        return False
    return key in {
        "r-t-hradba", "r-t-teren", "r-zaklad-zapad", "r-teren-zapad",
        "q-teren-vne", "q-pozn", "q-zaklad-hradba", "x-teren-vne", "x-pozn", "x-zaklad-h",
        "x-t-hradba", "x-odkaz-hradba", "p-teren", "t-teren", "p-sever-t", "p-jih-t",
    } or bool(re.fullmatch(
        r"(pohled|rez(4b|5b|6|16)?)-hradba-lic-\d+-\d+|[pqrtux]-rimsa-[a-z0-9-]+|"
        r"[qrx]-pata-(kota(-[01])?|popis)|[pt]-teren-s\d+|r-teren-z-s[0-4]", key
    ))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pred", type=Path)
    parser.add_argument("po", type=Path)
    parser.add_argument("--vyrezy-c", action="store_true", help="povol dotčené prvky hradby a terénu ve výřezech 007c")
    parser.add_argument("--popisky-d1", action="store_true", help="povol pouze tři upravené textové prvky 007d-1")
    args = parser.parse_args()
    popisky_d1 = {"popis-zahrada", "e1-prevet-t", "leg-teren-007"}
    permit = lambda key: key in popisky_d1 if args.popisky_d1 else allowed(key, args.vyrezy_c)
    before, after = elements(args.pred), elements(args.po)
    n = unexpected = 0
    for key in sorted(before.keys() | after.keys()):
        a, b = before.get(key), after.get(key)
        fields = sorted(f for f in (a or {}).keys() | (b or {}).keys()
                        if f != "index" and (a or {}).get(f) != (b or {}).get(f))
        if a is not None and b is not None and not fields:
            continue
        n += 1
        ok = permit(key)
        unexpected += not ok
        status = "přidáno" if a is None else "odebráno" if b is None else ", ".join(fields)
        print(f"{'OK' if ok else 'MIMO ROZSAH'} {key}: {status}")
    # Výsledné indexy se mohou přečíslovat, ale chráněné prvky nesmějí změnit vzájemné pořadí.
    common = {k for k in before.keys() & after.keys() if not permit(k)}
    if [k for k in before if k in common] != [k for k in after if k in common]:
        print("MIMO ROZSAH: pořadí chráněných prvků")
        unexpected += 1
    print(f"Změny podle id: {n}; mimo rozsah: {unexpected}")
    return int(bool(unexpected))


if __name__ == "__main__":
    raise SystemExit(main())
