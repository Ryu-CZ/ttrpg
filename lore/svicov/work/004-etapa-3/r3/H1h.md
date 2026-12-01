# H1h · popisky domu a legenda

Hotovo 1. 12. 2026, builder-a. Commit `fc269b3`, patch `patches/H1h.patch` (za H1f).

## Změna

- Popisky: „Přijímna (etapa 3)“ (v přístavku, v síni se nevejde), „síň“, „jizba“, „kamna“, „lávka do věže +7“ a „dveře do sálu +3,8“ (oba s krátkou odkazovou čarou). Nic neveřejného.
- Odstraněn neplatný popisek „vstup do věže … z dřevěného ochozu“.
- „prevét z ochozu“ → „prevét (etapa 1)“, přesunut na západ před prevét (leží přes 7 vrstevnic, čitelný).
- Legenda: nový řádek „Přijímna, úroveň +7 m: chodba, pavlač, lávka“; řádek dřeva → „etapa 1: dřevo (prevét, rumpál)“.
- Úvodní popis souboru k oddílu 3.

## Kontrola

- Nové popisky a řádky legendy se nedotýkají žádné čáry ani jiného textu (kromě vrstevnic u prevétu).
- Prvky: 3402 → 3411.
- Řetěz patchů H1a → H1b → H1c → H1d → H1g → H1f → H1h jde aplikovat na `etapa3.py` z hlavního repa (`bcedb70`) a dává soubor shodný s worktree; `H1e` a `H2a` šly aplikovat navrch (jen aplikace, bez nakreslení).

## Kolize a otevřené (pro mastera, neopraveno)

1. **„vrchol ▲“ leží přes novou čelní zeď** (písmena „vrch“) a cestu. Posun by hnul i značkou vrcholu, proto nechávám rozhodnout.
2. **Odtok dílny** (`e3-odtok-dilna-*`) končí uvnitř přístavku; `H1e.patch` ho nemění.
3. Okénko sálu má dál popisek „okno ve štítu“, v půdorysu etapy 3 jsou tam dveře +3,8 (geometrii okénka žádný krok H1 nemění).
4. Jizba: čistá plocha 12,0 m² (s kamny 13,2). „Asi 18 m²“ v `navrh-r2.md` 5.3 odpovídá hrubé ploše po osách včetně čelní zdi (18,7). Síň s klínem 43,3 m² včetně schodiště, přístavek 33,1 m².

Výřezy: `kontrola/r3-H1h/pred.png`, `po.png`, `legenda.png`.
