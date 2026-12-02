# 007a — vráceno po Z0, před úpravou hradby

1. **Vůle k cestě u jižního ostění G1 (K13).** Na st. **3,471 m** od A (cca 0,50 m před koncem měřeného líce K13) dává pata tlustá **1,90 m** bod ve vzdálenosti **1,427 m od osy** dnešní cesty a jen **0,431 m od plně modelovaného pásu** (`ROAD_BAND[0] = 8,3 j. = 0,996 m` od osy). Ani minimum **1,80 m** nepomůže: **0,463 m** k pásu, pod stop-limitem 0,50 m. Brief neříká, zda se vůle počítá od osy, od skutečného okraje cesty, či zda je předpolí ostění výjimka; osa sama nestačí pro kritérium nulové plochy překryvu. Viz [měření](pred/lic.txt), z odevzdaného v1 beze změny osy. Rozhodnout: buď definovat šířku a výslovnou výjimku u návaznosti G1 při zachování světlosti průchodu, nebo měřit vůli od daného okraje a povolit u jižního ostění lokální náběh pod 1,80 m. Nehýbat cestou ani zdí.
2. **Starší referenční hashe neplatí už před stavbou.** Spuštěny přesné varianty `OLD` a `OLD south=1` z `overeni/overeni.sh` (bez `hill=1`). Očekáváno → naměřeno na nezměněném HEAD:

   | Režim | v1 | v2 |
   |---|---|---|
   | OLD | `5fa2cb8d…` → `182c1701…` | `cbf448f3…` → `939a23c7…` |
   | OLD south=1 | `b7ddb754…` → `3fe38bcd…` | `1da82cedc…` → `663aa3f4…` |

   U v1 se proti souborům z `207ae83` a `59a84bf` mění jen titul legendy, s `south=1` navíc poloha popisku stájí; žádné ID nepřibylo ani neubylo. **Bez ETAPY** se očekávaný hash reprodukuje. Úplné otisky jsou v [legacy.log](pred/legacy.log). Doporučení: pro izolaci briefu a schválit regrese proti zaznamenanému HEAD; případné obnovení historických bajtů řešit zvlášť. Neopravoval jsem nic ve starých režimech.

Z0 doloženo v [result-a.md](result-a.md). Z1–Z3 nezahájeny.
