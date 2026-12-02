# Revize 007a, kolo 2 (reviewer: claude-sonnet-5-5)

Vlastní měření (shapely, render SV rohu a legendy) nad `build/v1-a`, `v2-a`, `v3-a`; `result-a.md` čten až potom.

1. **Nález 1 opraven.** Pata ∩ RET (`zdivo-operna-lic-*`) i ∩ brána/vstup/stáje = 0,0000 m² ve v1, v2, v3. Klínový kus 0,31 m² zmizel (zbývá jen 1,52 m² kus u G1). Render SV rohu: pata končí na líci RET, nic nepřečnívá, šrafy nekřížené.
2. **Nález 2 opraven.** `leg-koruna` x −800, `leg-koruna-t` x −688; řádkování +48 pod „směr toku řeky“ (v1 2652/2670, v2 2796/2814, v3 3132/3150). Render legendy v1: položka ve sloupci, nepřekrývá měřítko.
3. **Nález 3 opraven.** Ve všech verzích 4 `zdivo-lic` (původní počet), úlomky `lic-2-1/2-2` a vlásečnice pryč; viditelná tělesa bez změny (prstenec hradby: rozdíl vnitřku 0,02 px² ≈ 0).
4. **Nález 5** zapsán v `result-a.md` (Výjimky: rohy 2,07–2,08 m).
5. **Regrese:** pata → osa vnitřní cesty 1,496 m (okraj pásu ≥ 0,50 m); G1 vzdálenost zdiva k ose 0,986/0,999 m shodně s odevzdanou; dvířka a tloušťka paty nezměněny (jiné prvky než SV roh a legenda se neměnily). `git status maps/*.excalidraw`: jen nesledovaný `svicov-plan-etapa3-vize.excalidraw` (nesouvisí), odevzdané plány beze změny.
6. **Nové:** měřítko (`m-meritko*`, 15 prvků) se posunulo o 48 px dolů kvůli místu pro řádek legendy; není to hradba/legenda v užším smyslu, ale je to důsledek opravy 2 a nic nepřekrývá. **Drobné:** zapsat to do `result-a.md`.

Výsledek: žádné blokující ani opravné nálezy, 1 drobný (posun měřítka bez zápisu). Hotovo.
