## TEĎ: oprava 3c „Založení věže na skále v řezu“ (master, 1. 12. 2026)

Krátký krok (~10 min). Po 3a terén v řezu věže na straně srazu klesá 2,6 m do 1,5 m od líce (na −3,4 m), ale nakreslený základ končí v −1,0 m, takže věž v řezu visí nad svahem (`result.md`, oddíl 3a, „Řez věže“).

1. V řezu věže (`maps/nastroje/etapy_vez.py`, terén `GT_LINE` ř. ~84–97) na straně srazu prodluž zdivo věže dolů na skálu: šikmý sokl (příkos) po líci věže až k terénu a pod ním základ nejméně 0,5 m pod nejnižší bod terénu do 2 m od líce. Na straně nádvoří nic neměň. Popisek „založeno na skále, příkos (návrh)“ s odkazovou čarou.
2. Hodnoty ber z terénu v generátoru (ne odhadem): zapiš hloubku základu, sklon a výšku příkosu.
3. Regeneruj v1–v3 a PNG, hashe do `result.md` (oddíl „Oprava 3c“), README neměň. Výřez řezu do `kontrola/fix-3c/rez-veze.png`.

Nic dalšího. Při nejasnosti `returned.md` a konec. Necommituj.

## Hotovo (commit 70e91b3): oprava 3b „Sraz podél věže na západě a běhu 1 k převětu“ (master, 1. 12. 2026)

Krátký krok (~10 min). Stejný princip jako 3a a 3a2, teď na západ od úhlu 150° prstence věže.

1. V `maps/nastroje/sraz.py` prodluž M (pata zdiva, funkce `masonry_foot()`) od úhlu 150° po prstenci věže k napojení běhu 1 a dál po **vnějším líci běhu 1** až k rohu u převětu. Líc běhu 1 vezmi z generátoru (`walls.py:132-160`, `etapa0._ext`), orientačně (−32,−18)→(−81,−48). CROWN = M posunutá ven o 1 j., výška `None` jako v 3a.
2. Rozšiř oblast řešení (`NORTH`, `WEST`) na sever tak, aby obsáhla pás podél běhu 1 až k převětu. Mezi zdivem a CROWN nesmí zůstat volný pás. Řeku, `SHOULDER`, `BRINK`, `FACES` 'reka', cestu ani most neměň. Pokud prodloužení vyžaduje patu (FOOT) i na západě, posuň stávající FOOT a 'sraz' 'foot' jen tolik, aby čočka zůstala platná; výšky neměň.
3. Cíl podle náčrtu `uzivatel-nacrt-sraz-u-veze.png`: vrstevnice na západě obepínají západní bok věže a běží podél vnějšího líce běhu 1 k převětu, kde se sbíhají. Končí na zdivu.
4. Regeneruj v1–v3 a PNG jako v 3a. Hashe zapiš do `result.md`, README neměň.
5. Kontrola: `kontrola/fix-3b/porovnani.png` ve stejném výřezu a měřítku jako 3a2, nás vlevo, náčrt vpravo. Do `result.md` (oddíl „Oprava 3b“): počet vrstevnic končících na běhu 1 a na západním boku věže, nejmenší rozestup (m), slité čáry (kde).

Nic dalšího neladí. Max ~10 minut práce. Při nejasnosti `returned.md` a konec. Necommituj.

## Hotovo (commit 57300d3): oprava 3a2 „Vrstevnice místo šraf na srazu u věže“ (master, 1. 12. 2026)

Krátký krok (~10 min). Oprava 3a posadila hranu srazu na zdivo, ale u zdiva kreslí šrafy skalní stěny a vrstevnice začínají až 6,8 m od zdi. Uživatelův náčrt (`uzivatel-nacrt-sraz-u-veze.png`) má místo šraf husté vrstevnice, které vycházejí přímo ze zdi věže a hradby a dole se rozestupují.

1. V `maps/nastroje/draw.py` pro plochu `FACES` s `id == 'sraz'` (a jen pro ni): nepřidávej její polygon do masky vrstevnic (ř. ~159), nekresli `rock_edge` (šrafy a vlnovku, ř. ~295) ani tenkou patu `skala-pata-sraz` (ř. ~297–301). Plochu 'reka' a skalku v zahradě nech beze změny. `sraz.py` neměň (výšky zůstávají z 3a).
2. Regeneruj v1–v3 a PNG stejně jako v 3a. Hashe zapiš, README neměň.
3. Kontrola: výřez `kontrola/fix-3a2/porovnani.png` ve stejném výřezu a měřítku jako `kontrola/fix-3a/porovnani-nas-vlevo-nacrt-vpravo.png` (nás vlevo, náčrt vpravo). Do `result.md` (oddíl „Oprava 3a2“): počet vrstevnic, které končí na zdivu věže a na hradbě k bráně; nejmenší a největší rozestup prvních tří vrstevnic pod věží (m); zda se některé vrstevnice slily do jedné čáry (pak napiš kde).

Nic dalšího neladí. Při nejasnosti `returned.md` a konec. Necommituj.

## Hotovo (commit 57300d3): oprava 3a „Sraz až ke zdivu: věž a hradba k bráně“ (master, 1. 12. 2026)

**Proč:** uživatel výsledek 003 odmítl. V jeho náčrtu `work/003-prirozeny-kopec/uzivatel-nacrt-sraz-u-veze.png` začínají vrstevnice přímo na vnějším líci věže a hradby: horní vrstevnice kopírují jižní oblouk věže a líc hradby od věže k bráně, mezi zdivem a srazem není žádný mírný pruh. Dnes začíná skalní hrana (`FACES` 'sraz' 'top', y≈121–126) 3–4 m jižně od paty věže (jižní bod věže y≈97,1) a `_ARC` s r=85 drží mezi nimi plochý pás. Dřívější výsledek „mezera ≤0,21 m“ neplatí.

Měň jen `maps/nastroje/sraz.py`. Jednotky jsou jednotky náčrtu (1 = 0,12 m; x na východ, y na jih). Konkrétně:

1. **Líc zdiva z generátoru, ne odhadem.** Věž: `TC=(30.9, 36.7)`, vnější poloměr `TR_O` z `etapa0.py:55-57` (≈60,4). Starší hodnoty v `terrain.py:14` (R=84) a `walls.py:179` NEPOUŽÍVEJ. Hradba běh 2 má vnější jižní líc `(112,54)→(137,48)`, roh `(140,45)` (`walls.py:132-160`). Napojení na prstenec věže vezmi z `etapa0._ext`. Brána je `GATE` v `walls.py`. Sestav lomenou čáru **M** = vnější pata zdiva: od západního napojení hradby na věž (nebo od nejzápadnějšího bodu prstence uvnitř REGION, viz bod 4) po jižním oblouku věže (body po ≤5°) k napojení běhu 2, po vnějším líci běhu 2 k rohu (140,45) a po jižním líci brány k okraji cesty (`ROAD_HALF`). Souřadnice M zapiš do `result.md`.
2. **CROWN = M posunutá ven o 1 jednotku** (0,12 m). Výška zůstává `None` (H1, jako dnes). Na úseku u brány CROWN skonči tam, kde začíná pevná cesta. Cestu neměň.
3. **FACES 'sraz' 'top' = M posunutá ven o ≤1,7 jednotky** (≤0,2 m) na jižním oblouku věže a na líci běhu 2 až k rohu (140,45). Patu čočky (`'foot'`) posuň na sever tak, aby šířka čočky (vodorovně od horní hrany k patě) zůstala na každém úseku přibližně jako dnes (dnes ≈28 j. pod jižním bodem věže). Čočka musí zůstat platná (uzavřená, bez křížení). Body `FOOT` (výšky 4,5–5,6) posuň stejně s patou čočky, výšky neměň.
4. **Oblast řešení:** v `NORTH` nahraď `_ARC` (r=85) a body `(171,67),(150,64),(137,50)` čarou M posunutou ven o 1 jednotku, aby mezi zdivem a CROWN nezůstal žádný volný pás. Západní konec napoj na `(-48,62)` a `WEST` jako dnes. Pokud západní část prstence (mezi úhlem ~150° a napojením běhu 1) leží mimo REGION, nech ji být. Řeší ji oprava 3b. Zapiš, kde M končí.
5. **Neměň:** `SHOULDER`, `BRINK`, `FACES` 'reka', řeku, cestu (`ROAD_VIA`, `ROAD_HALF`), most, `EAST`, `WEST`, `terrain.py`, `walls.py`, `etapa0.py`, `etapa3.py`, `etapy_zastavby.py` ani zástavbu.
6. **Regenerace:** postupem z `work/004-etapa-3/build-brief.md` oddíl 0 (terrain.py s parametry ze shrnutí, `ETAPY=etapa3.py … draw.py`, `RS=0.6 render.py`, `rsvg-convert`). Regeneruj v1, v2 i v3 a jejich PNG. Spusť kontrolu hashů z `maps/nastroje/README.md`. Pokud se hashe v1/v2 změní kvůli terénu, zapiš staré i nové. README NEMĚŇ, rozhodne master.
7. **Měření (tabulka do `result.md`):**
   - mezera mezi horní hranou čočky a M po 10° na oblouku věže a po ~3 m na běhu 2, v metrech (cíl ≤0,2);
   - výška terénu na M a 1,0 m a 3,0 m ven od M v týchž bodech (m);
   - počet vrstevnic mezi M a horní hranou čočky (cíl 0);
   - kde končí první vrstevnice pod korunou (vzdálenost od M, m) na jihu, JV a u brány.
8. **Výřezy** do `work/003-prirozeny-kopec/kontrola/fix-3a/`: celá věž s hradbou k bráně, jižní pata věže zblízka, napojení běhu 2 na věž, roh (140,45) a brána. K tomu jeden obrázek vedle sebe: náš výřez a uživatelův náčrt ve stejném měřítku a výřezu (`magick … +append`). Do `result.md` napiš, kde se ještě liší.

Bez jemného ladění, bez odvodnění a kaluží. Max ~30 minut. Při nejasnosti `returned.md` a konec. Necommituj. Výsledek do `result.md`, oddíl „Oprava 3a: sraz až ke zdivu“.

## Později (nedělat teď)

- (prázdné)
