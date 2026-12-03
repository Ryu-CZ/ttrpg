# Review f-1 — vnitřní schodiště Š1 (kolo 1)

Zkontrolováno: `maps/svicov-plan-v4-etapa4.excalidraw` (sha shodný s `build/f/po.excalidraw`), moduly `etapa4_jadro*.py`, `build/result-f.md`, výřezy přízemí a patra (RS 4–5). Nic neopraveno.

## Výsledek: 0 blocking, 2 hurts, 3 minor

1. [hurts] Popisek „schody z nádvoří“ (`e4-p2-t-sachta`) leží mimo budovu, v nádvoří za dvorní hrázděnou stěnou a protíná její čáry (`e4-p2-hrazda-v-7`, `e4-p2-vzpera-7-0`) — patro, x 7092–7205, y 444–460 — od otvoru šachty je ~2 m a nic neukazuje; čtenář neví, ke kterému otvoru patří. Přesunout do knih vedle otvoru (např. východně od něj, mimo zábradlí) nebo doplnit odkaz.
2. [hurts] Popisek plochy „chodba 17 m²“ a „ložnice 55 m²“ počítá plochu včetně otvoru kuchyňských schodů (chodba 17,20 hrubé, 15,94 bez otvoru), kdežto „knihy 44 m²“ jsou už bez otvoru šachty — plány se jedním číslem popisují dvěma způsoby. Sjednotit (bez otvorů) nebo uvést „vč. otvoru“.
3. [minor] Popisek „poklop“ (`e4-p2-schody-poklop-t`) kříží čárkovanou orientační linii přízemních schodů (`e4-p2-zem-schody-0-0-0`) — patro, x 7223–7265, y 600–616.
4. [minor] `result-f.md`: „po zrušení S1 se vrací 0,32 m² (46,92 → 47,24)“ — S1 stála mimo půdorys skladu, takže vysvětlení nesedí; nejspíš jde o změnu ořezu podlahy skladu při přepočtu. Doplnit skutečnou příčinu (kritérium 7 ukazuje „asi 43,7“, vychází 44,09).
5. [minor] Vyústění svodu (`OUTLET`) je ~1,9 m od dveří šachty (práh −0,25 m) a střecha tu dál padá do dvora. Dveře jsou v zahloubení vůči nádvoří není uvedeno žádné odvodnění; do result/ASSUMPTIONS přidat poznámku (spád dvora od prahu, případně žlábek). Neblokuje, ale je to otázka fyzické logiky (voda ve spodku šachty u prahu).

## Kritéria (změřeno / ověřeno)

- Regrese v1–v3 `regrese-a.sh`: exit 0 (znovu spuštěno), 9× OK.
- Duplicitní id: 0 (6 732 prvků). Zbytky S1: žádné (`e4-s1*`, `e4-svod*`, `E4_S1`, `E4_SVOD` v modulech ani v souboru; shody `…-s1` v id jsou terén/střecha, nesouvisí). Svod `e3-odtok-*` je zpět, beze změny textu.
- Šachta (přízemí, výřez zblízka): zděná, zapuštěná v koutě skladu mezi dvorní zdí a K3, zbytek zdiva nově ohraničen; vstup jen dveřmi z nádvoří (0,8 m, ven); do skladu dveře nejsou. Křídlo neprotíná odtok ani popisek. Vůle k sousedním otvorům 0,33 m a 0,255 m (hodnoty z `overeni.log`, vizuálně sedí; ≥ 0,25 splněno těsně). Strana 1,78 m (v rozmezí 1,6–1,8, zapsáno v result).
- Schodiště: 21 stupňů po 0,193 m (výška ≤ 0,20 ✓), práh −0,253, 12 stupňů/otáčku, podchod 12×0,193−0,20 = 2,12 m (≥ 2,0 ✓). Směr stoupání proti směru hodin, poslední stupeň končí u severního výstupu 0,8 m — všechny tři pohledy (značka dole, patro, výstup) sedí.
- Plochy: sklad 37,45−4,30 = 33,15 ✓; knihy 44,09 (vnitřek šachty 1,78²·sin 96,6° = 3,15 ✓).
- Patro: otvor šachty, zábradlí (dvůr, východ, dvě části sever), výstup 0,8 m; kuchyňský otvor 1,40 × 0,90 m, podchod 3,45 − (3,80 − 1,40·tan 60°) = 2,075 m ✓, poklop čárkovaně, výstup bokem. Otvory nesplývají s K3 (K3 hatching nepřerušeno).
- Za vnější líc hradby nic nevyčnívá (kontrola patra 0 z 527 vrcholů).
- Popisky česky; „(předpoklad)“ jen u `e4-sachta-t` a `e4-kuch-schody-t` (povoleno kritériem 9). Překryvy text–text: žádné.
- Nebyla provedena nezávislá kontrola v nativním Excalidraw (spoléhám na `f/native.log` builderu); preview rsvg přibližný.
