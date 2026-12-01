# 002 — tmavé PNG náhledy, výsledek kroku 2 (1. 12. 2026)

Hotovo, necommitováno.

## Změny a výstupy

- `maps/nastroje/render.py`: volba `--dark` (sha256 `5bf2090f…b574`). Převod barev podle `colors.ts` z commitu `4a12effe` (invert 93 % → zaokrouhlit → matice hue-rotate 180° → ořez, `floor(x+0.5)`), jednou při zápisu SVG. Pozadí z `viewBackgroundColor` (výchozí `#ffffff`), `transparent` bez obdélníku.
- `maps/nastroje/README.md`: postup pro tmavý náhled.
- `maps/svicov-plan-v1-jadro-nahled-dark.png` (`0f13e194…55c8`)
- `maps/svicov-plan-v2-etapa1-2-nahled-dark.png` (`2ace499f…bb5e`)
- `maps/navrhy/svicov-zastavba-etapa1-2-nahled-dark.png` (kopie v2)

## Příkazy

Z `maps/nastroje`, `$T` = dočasný adresář; pro `v1-jadro` a `v2-etapa1-2`:

```bash
# světlá kontrola před úpravou i po ní
RS=0.6 python3 render.py ../svicov-plan-$v.excalidraw $T/$v.png && rsvg-convert $T/$v.svg -o $T/$v.png
# tmavý náhled
RS=0.6 python3 render.py ../svicov-plan-$v.excalidraw $T/$v-dark.png --dark
rsvg-convert $T/$v-dark.svg -o ../svicov-plan-$v-nahled-dark.png
cp ../svicov-plan-v2-etapa1-2-nahled-dark.png ../navrhy/svicov-zastavba-etapa1-2-nahled-dark.png
```

Dále `cmp`, `sha256sum -c`, `file`, `magick` (pixely a výřezy).

## Barvy v tmavém SVG

| Světlá | Tmavá | Kde |
|---|---|---|
| `#ffffff` | `#121212` | pozadí, bílé výplně (v2) |
| `#1e1e1e` | `#d3d3d3` | inkoust |
| `#9c6644` | `#b48668` | vrstevnice, „vrchol“ |
| `#1971c2` | `#56a2e8` | voda |
| `#2f9e44` | `#39994b` | cesta |
| `#868e96` | `#6e757c` | výplň knihovny (v2) |
| `#e9ecef` | `#202325` | světle šedá výplň (v2) |
| `#000` | `#ededed` | malý vstup |

Všechny dvojice z kritéria 1 sedí. U obou map se tmavé SVG liší od světlého jen hodnotami `fill` a `stroke`.

Malý dočasný vstup (3 varianty pozadí):

- neprůhledné `#9c6644` → obdélník `#b48668`; `transparent` → bez obdélníku, roh PNG má alfu 0; bez klíče → `#121212`;
- šrafy: `#1971c2` → `#56a2e8`, `#2f9e44` → `#39994b`, odkazy `url(#…)` zachované;
- alfa: `#2f9e4480` → `#39994b80`, `#9c664480` → `#b4866880`; v PNG je správně složená (na `#121212` pixel 99,76,61, na průhledném alfa 0,502); `opacity` 0,6 a `none` zachované;
- `--dark` funguje i před vstupním souborem, prázdný seznam ID projde.

## Porovnání

- Světlé SVG i PNG obou map po úpravě: bajtově shodné s výstupy před úpravou (`cmp`). Kontrolní PNG před úpravou se shodovaly i s uloženými náhledy.
- Všech 8 `.excalidraw` a 4 dosavadní PNG: `sha256sum -c` OK. v1 `1f89ce5b750e1b1b…`, v2 `c90013b5ccaed848…`.
- Rozměry tmavý = světlý: v1 1616 × 2761, v2 2604 × 2881.
- Kopie v `navrhy/` = tmavý PNG v2 (`cmp`).

## Čitelnost

Prohlédnuty oba celé náhledy a výřezy v2 (věž, spodek knihovny, jádro plánu). Text, šrafy zdiva, skalní hrany, voda a cesta jsou čitelné. Tenké vrstevnice (opacity 55) jsou nevýrazné, ale rozeznatelné. Nejmenší popisky vyžadují přiblížení.

## Omezení

- Neporovnáno se skutečným exportem z Excalidraw; ověřen je převod barev, ne pixelová shoda (písmo, geometrie).
- `--dark` přijímá jen hex barvy (`#rgb`, `#rgba`, `#rrggbb`, `#rrggbbaa`) a `transparent`; jinak skončí chybou. Obě mapy jiné nemají.
- Dřívější chování rendereru, neměněno: vzor šraf se rozlišuje jen podle tloušťky (dvě barvy se stejnou tloušťkou by sdílely první); text nedostává `opacity`; seznam ID se načte, ale nefiltruje. Obě mapy vestavěné šrafy nepoužívají.
