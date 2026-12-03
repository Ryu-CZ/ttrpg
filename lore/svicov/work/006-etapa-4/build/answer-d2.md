# Odpověď mastera k vrácení d2 (2026-12-03)

## Kritérium 6 — dveře
Dveře T1 nesmějí ústit napříč vnějším lícem. Rozhodnutí: **ochoz prochází strážnicí podél koruny hradby**; dveře jsou v **příčných (čelních) stěnách strážnice přes trasu ochozu**, tj. kolmo k ose koruny na obou koncích strážnice, nejméně 0,8 m široké a 2,0 m vysoké, práh na +7,0 jako koruna. Strážnice leží nad trojúhelníkem a dovnitř (k dvoru) přesahuje korunu; její vnější stěna stojí v líci koruny (ne za ním). Podesta před dveřmi je samotná koruna (0,85–0,93 m) – to stačí, protože dveře se otevírají dovnitř strážnice. Tvé měření 0,052 m na stěnu platí pro osazení dveří napříč; u příčných dveří se neuplatní.
Oprav symboly dveří c1: **smíš změnit jen dva dveřní symboly a související popisek** v `maps/nastroje/etapa4_jadro_patro.py` (ostatní c1 nech); poznamenej přesně které řádky/id v `result-d2.md`. Pak nakresli K7 a změř kritérium 6 znovu.

## Kritérium 7 — výhled
- Porovnání s v3 **mezerou mezi zuby** (ne přes zub); strana k vjezdu a k vnitřní bráně: nejbližší cimbuří v3 na téže straně, stejná metoda; výhled na vjezd navíc ověř viditelností cesty.
- Terén: rekonstruuj z vrstevnic 007 (finální pole), **bez extrapolace za poslední vrstevnici**; kde pole chybí (východ x > 29 j.), použij vrstevnice přímo a zapiš to do result jako omezení.
- Limit: strážnice ≤ 0,5 m horší než v3; jinak zapiš návrh a pokračuj (nezastavuj).
