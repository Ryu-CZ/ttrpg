# Revize 007a, kolo 1 (reviewer: claude-sonnet-5-5)

Zkontrolováno: `build/v1-a`, `v2-a`, `v3-a` proti odevzdaným v1–v3 (vlastní skripty, shapely; přiblížené rendery G1, napojení věže, SZ roh, zahrada, JV roh, dvířka, prevét). Builderovy úvahy nečteny.

## Měření (moje)
- Vnitřní líc: prstenec hradby v pracovní v1 má 0,09 px² (≈ 0,0001 m²) rozdílu proti odevzdané; část původního obrysu, která v novém chybí, leží celá na korunové čáře. Vnitřní stavby a ID mimo hradbu/vrstevnice/legendu beze změny (v1: 32 změněných, 2 odebrané, 17 nových; vše `vrst-*`, `zdivo-lic-*`, `zdivo-koruna-*`, `leg*`). V2/v3 stejně (prstenec 0,09 px²).
- Tloušťka paty: 31 vzorků po obvodu, 20 z nich **1,90 m** (1,85–1,90), rohy 2,07 a 2,08 m, ostatní styky (RET, věž, ENTR, náběhy G1) 0,0–1,15 m. Odpovídá result-a (1,827–1,993 m).
- Průchod G1: vzdálenost zdiva od osy cesty podél G1 identická s odevzdanou (v1, v2, v3), min. 0,99 m (světlost ≈ 2,0 m). Pata → osa vnitřní cesty min. 1,496 m (≈ 0,50 m od okraje pásu 1,0 m) ✔. Pata → vnější cesta 6,25 m (builder 4,93 m z pásu 1,32 m ✔).
- Překryv paty s věží, GATEB/brána, ENTR, STAB, stájemi: 0 m². S RET (`zdivo-operna`) a s drobnými úlomky zdiva viz nález 1.
- Dvířka do zahrady (v2/v3): otvor prochází celou patou, viz render.
- Prevét (v2): čelo přesahuje líc paty ≈ 0,38 m (odhad z renderu, builder 0,377 m) ✔; nic nevisí do průchodu.

## Nálezy

### blokující
Žádné.

### opravit (hurts)
1. **Klín paty přečnívá za čelo RET v severovýchodním rohu** — v1/v2/v3, kolem x 966–988, y −964…−925 (plátno): samostatný kus paty 0,31 m² leží vně východního líce RET (šrafovaného zdiva), jeho hrana kříží čáru líce RET a šrafy a korunová čára končí uvnitř klínu. V rendru vypadá jako rozbité napojení (pata pokračuje za cizí těleso). Pata měla končit na líci RET (brief Z2: napojení bez mezery a překryvu).
2. **Položka legendy „líc koruny hradby (nad římsami)“ je mimo sloupec** — `leg-koruna`, `leg-koruna-t` ležící na x −352/−240, y 2652, kdežto ostatní položky mají x −800/−688; sedí vedle měřítka a vypadá jako omylem umístěný prvek. Má být ve sloupci legendy se stejným řádkováním (platí pro v1, v2, v3 podle ID).

### drobné
3. Úlomky: `zdivo-lic-2-1` (7×7 px, 0,014 m², plocha 4 body u RET, v1 i v2/v3) a `zdivo-lic-2-2` (5×5 px, plocha 0) jsou zbytkové polygony; vlásečnice 0,01 m² paty u (561, 132–164) u styku s hradbou brány. Neviditelné, ale zbytečné prvky v souboru.
4. Jižní ostění G1 (K13): náběh se v rendru jeví jako zářez – stará čelní hrana končí na líci (1050,445 v mém výřezu), pata začíná couvlým 45° úkosem a plná tloušťka je hned u konce ostění, takže tvoří ostrý vtok místo plynulého zeslabení ke konci. Průchod to nezužuje; kosmetika.
5. Rohy hradby mají tloušťku 2,07–2,08 m (> 2,0 m), vznikají zalomením odsazení; stačí zapsat jako výjimku (v result-a výjimky začínají jen u styků).
6. Pata u západního srázu (K07/K08) leží ≈ 0,26 m od tučné vrstevnice zlomu a vrstevnice se v ořezu u jižního ostění G1 ztratila (původní tučná vrstevnice je celá uvnitř paty). Terén řeší brief b; pozor, ať zlom zůstane u paty.

## Ověřeno bez nálezu
Napojení na věž (bez mezery/překryvu), jižní napojení brány (pata končí na šrafě brány), SZ roh K07/K08 (bez zlomů), zahrada (pata končí na skalní hraně, nic nevisí nad řekou), ostění G1 (světlost 2,0 m jako původně), dvířka do zahrady, prevét; číslování a pořadí `index` přepsané beze změn mimo dotčené prvky.

Počet nálezů: 2 opravit + 4 drobné, 0 blokujících. Kolo 2 po opravě.
