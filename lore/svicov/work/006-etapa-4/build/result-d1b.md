# Vráceno: K6 — řez D–D vjezdem

**Kritérium 4 nelze splnit při zachování přijaté geometrie a výšek.** Řez ani modul jsem nevytvořil. Rovina a rezervace plátna jsou v [d1b/misto.txt](d1b/misto.txt).

## Měření

Výšky od nádvoří (Z_REF = 11,904412), bilineární interpolace mřížky 007 `mrizka-b-po.npy` jako v b2, půdorys z `ROAD_PTS`, `E4_PIER_CENTRES`, `MAIN`, `CURTAIN_CROWN`, `E4_NORTH` a `E4_LINING`; 1 j. = 0,12 m.

| V řezu x = 150 j. | Místo a výsledek |
|---|---|
| Pod trámy nad cestou šířky 2 m | Osa y = −251,951 j. (povrch −0,753 m). V pásu y = −260,344…−243,547 j. je maximum **−0,751 m** u y ≈ −259,99 j. Podhled +3,45 m dává minimum **4,201 m**, o **0,199 m** méně než požadavek 4,40 m. U dvorního pilíře (x = 121 j.) je v příčném profilu pásu jen **4,094 m**. Posunutí řezu problém neřeší: kontrolní profily x = 118,5 až 180 j. mají 4,080–4,232 m. |
| Pod průvlakem | Pás průvlaku 0,30 m dle 006-A7, přímka přes oba pilíře: y = −270,113…−267,597 j.; cesta začíná až v y = −260,344 j. V tomto řezu je mezi nimi **0,870 m** volného půdorysu. Nad cestou tedy průvlak není. Nad terénem v samotné stopě průvlaku v řezu vychází **4,016 m** u jižní hrany (y = −267,597 j., z = −0,916 m); to není světlost nad cestou. |
| Hradba a podepření | Vnější pata y = −308,054 j., vnější líc koruny −301,211 j., vnitřní líc −292,028 j.; koruna **1,102 m**, pata **1,923 m** měřeno sever–jih (K1a měří kolmo ke zdi). Severní podpora končí v y = −287,816 j.; osamělá zeď a přizdívka v y = −230,522…−224,150 j. |
| Stáje, detail schodů | Minimum b2 reprodukováno: u severní hrany stájových dveří, s = 3,92 m, t = 0,39 m v rámu `E4B_GUARD_XY`, tj. (228,082; 37,622) j. Podlaha podle terénu **−7,274 m**, spodní hrana se schodnicí 0,15 m **−4,550 m**, světlost **2,724 m ≥ 2,40 m**. Rozdíl proti b2 žádný (stejná mřížka a konzervativní odečet pod předchozím stupněm). Podlaha patra skladu/strážce z c2 **−3,60 m** se stájovým prahem nezaměňovat. |

Návrhový terén −1,0 až −1,3 m (§ 4) uprostřed vjezdu neodpovídá povrchu přijatého terénu 007. Při podhledu +3,45 m by cesta pro splnění 4,40 m nesměla být výše než −0,95 m. Podlaha patra **+3,80 m** podle c1 má zůstat bez schodů vůči sousedním prostorům.

## Rozhodnutí pro mastera

1. **Doporučuji** zachovat přijaté výšky a přijmout nový limit podle terénu 007; průvlak ověřovat samostatně nad terénem v jeho stopě, nikoli nad cestou.
2. Pokud je 4,40 m závazných, zadat lokální snížení pásu cesty nebo revizi skladby stropu a návaznosti patra. Už v řezu x = 150 j. by bylo třeba snížení o 0,20 m nebo podhled nejméně +3,649 m; u dvorního pilíře je rozdíl přibližně 0,31 m. To přesahuje oprávnění d1b.

**Kritéria:** 1 splněno (9/9, [regrese](d1b/regrese-pred.log), [otisk](d1b/otisky-d1b.txt)); 4 nesplněno; 5 a 8 nehodnoceny bez kresby. Doplněk stájí změřen. Bez změn generátorů a odevzdaných plánů.
