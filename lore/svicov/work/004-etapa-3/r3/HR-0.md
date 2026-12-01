# HR-0 · terén z commitu 57300d3

Hotovo 1. 12. 2026, builder-a. Generováno z čistého `git archive 57300d3 lore/svicov/maps` v dočasném adresáři (ne z hlavního repa). `maps/` se nepřepisovaly, nic necommitováno.

## Výstup

`work/004-etapa-3/teren/teren.excalidraw`

| Soubor | sha256 |
|---|---|
| terén | `9564265b84dbb96d2bf3ce8b87cf3742a06a6608d6b3009d74441ea7c98c247e` |
| vstupní náčrt `svicov-tom-plan.excalidraw` | `a99485a796457b85d5dd8d4035a4ea156c882de349a1abdf6915db202aa6b2c3` |

Příkaz podle `result.md`, oddíl 0 (213 s, Python 3.14.10):
`python3 terrain.py ../svicov-tom-plan.excalidraw <teren> t=0.6 gdrop=1.0 west=3 river=1 lmin=-7 kfar=0.2 kbank=0.4 south=1 hill=1`

## Kontrola

v3 a světlé PNG nakreslené z tohoto terénu skripty z 57300d3 jsou bajtově shodné se soubory v commitu:

- v3 `.excalidraw`: `72e90fe723190ea1706465315be647e2557a53d5e590f6e4e3ed97c1dc4a21c5`
- v3 náhled: `89050942cfcc4741d48eb83f39eb9a080b9a445034f9bab424c055234677d99a`

Terén sám se podruhé negeneroval.

## Použití (rychlé běhy ve worktree, z `maps/nastroje`)

```bash
export PYTHONDONTWRITEBYTECODE=1
T=$(mktemp -d)
ETAPY=etapa3.py ~/.venvs/svicov/bin/python draw.py /home/tomt/sandbox/ttrpg/lore/svicov/work/004-etapa-3/teren/teren.excalidraw "$T/v3.excalidraw"
RS=0.6 python3 render.py "$T/v3.excalidraw" "$T/v3.png"
rsvg-convert "$T/v3.svg" -o "$T/v3-nahled.png"
```

## Pozor

- Starý hash `1985da25…d4bd` z `result.md` patří terénu před opravou 3a; neplatí.
- Během běhu přibyl v hlavním repu commit `70e91b3` (003/3b). Podle `paralelne.md` slouží tento terén jen rychlým během ve worktree; HR-1 použije aktuální terén.
