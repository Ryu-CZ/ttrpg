# Vráceno: brief d2 (K7, věž T1)

## Kritérium 6 — dveře nenavazují na ochoz

Převzaté dveře c1 (0,90 m) jsou po obou stranách umístěné **napříč vnějším lícem** obvodové hradby. Nejsou v příčných stěnách přes trasu ochozu. Podle schváleného návrhu se zdi trojúhelníku zvednou z koruny; pokud zde zvednu celou korunu, budou oba prahy ústit z vnějšího líce do volného prostoru, nikoli na ochoz.

| Dveře c1 | Osa v náčrtu [j.] | Šířka koruny v ose [m] | Rozpětí koruny od ostění k ostění [m] |
|---|---|---:|---:|
| severní | (205,375; −274,682) | 0,928 | 0,928–0,959 |
| jižní | (224,072; −236,378) | 0,852 | 0,836–0,860 |

Měřeno kolmo na dveře v ose a na obou koncích otvoru proti `CURTAIN_CROWN` (ne rozšířená pata). V žádném z šesti profilů neleží bod 0,30 ani 0,80 m za vnějším lícem na koruně. Odsazení věžní stěny jen v rámci této koruny by v ose jižních dveří po ponechání 0,80 m pro podestu nechalo **0,052 m na stěnu**, a to ještě bez cimbuří. Vysunutí podesty ven je zakázané. [Měření](overeni-dveri.log), [skript](overeni-dveri.py).

**Doporučení:** nechat mastera přeložit oba otvory do příčných uzávěrů **přes trasu ochozu** v místech napojení na věž a současně opravit symboly c1. Před kreslením znovu přeměřit 0,80 m v ostěních a trasu vůči otvoru schodů. Alternativa: odsazená podesta dovnitř obrysu hradby; designer musí určit novou polohu stěn a jejich podporu nad knihami. Nejde o drobný předpoklad.

## Kritérium 7 — upřesnění před dalším během

Pro stejné měření na všech stranách potvrdit, že se v3 měří **mezerou mezi zuby**, nebo **přes zub** (omezující výška +7,0 místo +8,0 m; jiný výsledek), a určit srovnávací úseky pro strany do vjezdu a k vnitřní bráně, kde návrh žádný ekvivalentní sousední profil cimbuří neurčuje. Doporučení: venkovní stěny porovnat přes mezeru s měřeným sousedním úsekem na stejné straně; výhled na vjezd ověřit zvlášť proti viditelnosti cesty. Na východě končí výšková dlaždice `curtain_ground` na x = 29 j., zatímco dveře leží na x > 200 j.; pro T1 použít terén 007 rekonstruovaný z vrstevnic nebo export stejného finálního pole pro tuto oblast, bez extrapolace za poslední vrstevnici.
