# Výsledek briefu c2 (K4: patra předhradí)

**Výstupy:** modul `maps/nastroje/etapa4_predhradi_patro.py`; pracovní plán [c2/v4-c2.excalidraw](c2/v4-c2.excalidraw) (`E4_MODULES=jadro,predhradi,predhradi_patro`); [místo](c2/misto.txt), [měření](c2/overeni.log), [hashe](c2/hashe-v4.txt), [regrese](c2/regrese-konec.log), [import do Excalidraw](c2/native-c2.log) + [výřez](c2/native-c2.png). Nic jsem neměnil mimo tyto soubory, necommitováno.

## Co je nakresleno
Výřez pod posledním výřezem (x ≈ 460–1000 j., y ≈ 1700–1990 j.): vlevo přízemí předhradí v měřítku plánu, uprostřed patra, vpravo poznámky a 5m měřítko.
- Čítárna −2,8: hrázděná jen západní stěna (hrázdění 0,20 m, převis 0,45 m od skutečného líce zdi), ostatní zdi zděné; požární zeď až pod střechu, krb v ní; otvor schodů; okna ve východní zdi. Žádné dveře čítárna–sklad ani čítárna–strážce.
- Sklad nad stájemi −3,6: totéž (hrázděná jen západní stěna, převis 0,45 m), otvor schodů, střílnová okénka ve východní zdi.
- Byt strážce nad průjezdem brány −3,6: zdivo 0,5 m, krb v komíně východního pilíře brány, dvě okna na jih, jedno na západ, dveře na osu schodů.
- Popisky česky, „knihy“, bez tajemství DM, bez „(předpoklad)“.

## Rozměry (jednotky, zdroje)
| Prvek | Hodnota | Zdroj |
|---|---|---|
| Čítárna přízemí, světlá | 27,96 m² | geometrie b2 |
| Čítárna patro, hrubá / otvor schodů / čistá | 34,63 / 3,87 / 30,76 m² | měřeno |
| Stáje přízemí | 50,94 m² | geometrie b2 |
| Sklad patro, hrubá / otvor / čistá | 58,61 / 3,10 / 55,50 m² | měřeno |
| Byt strážce, hrubá / světlá | 18,60 / 10,00 m² | měřeno |
| Výšky podlah | čítárna přízemí −6,2; patro čítárny −2,8; strážce a sklad −3,6 m od nádvoří ±0 | brief |
| Schody čítárny | 17 × 0,20 = 3,40 m (−6,2 → −2,8) | b2 |
| Schody strážce | 16 × 0,20 = 3,20 m (−6,8 → −3,6) | b2 |
| Podhledy | čítárna −3,15; sklad a strážce −3,95 m | předpoklad A1 |
| Převis | 0,45 m; plocha čítárna 2,70, sklad S 0,83, sklad J 2,74 m² | brief |
| Světlost pod převisem nad terénem | čítárna 2,24–3,11 m; sklad S 2,42–2,79 m; sklad J 2,71–3,53 m (min ≥ 2,2 m) | měřeno |

Převis sklad J je vodorovně 0,047 m od pásu cesty 2,5 m, ale nad ním je ≥ 2,7 m volno; neprotíná ho. Průnik pater s _c1, _c2, cestou 2,5 m: 0.

## Ověření
1. Regrese v1–v3: všechny soubory OK (regrese-konec.log, 0 neshod).
2. sha256 shodné ve dvou během, samotné c2 (14dd9663…) i společně s c1 (cd86d7de…); duplicitní id žádné.
3. Rozměry a zdroje výše, předpoklady níže.
4. Nic mimo vnější líc západní zdi ani v G1/G2 (overeni.log: převis jen západně od líce).
5. Import do skutečného Excalidraw: 5931 prvků, výřez zblízka v native-c2.png.

## Známé problémy
- Úsek čítárny severně od s = −0,7 m (u vstupu) je hrázděný v rovině líce bez převisu, aby nad cestou zůstalo ≥ 2,2 m (jinak 1,95 m).
- Zbytek podlah mimo místnosti přízemí a dveřní otvory: 0,0034 m² (zaokrouhlení); podlaha strážce mimo zdi brány 0,10 m² (nepravidelné pilíře).
- Několik popisků těsně u zdí; čitelné.

## Nové předpoklady
1. Tloušťka stropu/podlahy 0,35 m (podhledy −3,15 a −3,95).
2. Hrázdění (vrstva stěny) 0,20 m.
3. Zdi bytu strážce 0,5 m.
4. Převis začíná v s = −0,7 m čítárny; severněji hrázdění v líci zdi, bez převisu.
5. Okna: čítárna ve východní zdi (3 + 2 střílnová okénka skladu), byt strážce 2 jih + 1 západ; šířky nejmenší rozumné.
6. Dveře strážce na osu schodů (16 stupňů); jediný vstup do bytu po schodech ze zadní strany průjezdu.
7. Příčky patra neznázorněny; sklad a čítárna jedna místnost každá; otvory schodů nad schodišti b2.

## Opravy po revizi review-c-1 (nálezy 2, 3, 4, 8)
- **2 (dveře strážce):** v patře doplněno dveřní křídlo s popiskem „dveře strážce (u konce schodů)“ v existujícím otvoru severní stěny bytu; otvor schodů jsem neposouval (geometrie b2). Zbývá odstup 0,7 m podesty mezi otvorem schodů a dveřmi.
- **3 (ořez):** okno výřezu rozšířeno na jih a východ; jižní zeď stájí/skladu i východní zeď jdou do rohu jako v hlavním plánu (stáje 50,94 m², sklad 55,5 m² beze změny).
- **8 (cesta):** v patře čára cesty končí před bytem strážce a popisek zní „cesta (pod patrem vede dál k bráně)“.
- **4 (plochy proti navrh § 3, rozhodnutí v DECISIONS.md na konci):**
  | Prostor | navrh § 3 | nakresleno | důvod |
  |---|---|---|---|
  | čítárna patro | asi 30 | 30,8 m² čistá | shoduje se |
  | byt strážce | asi 20 | 18,6 m² hrubá, **10,0 m² světlá** | 20 m² odpovídá půdorysu brány s tlustými zdmi; světlost po odečtení zdí 0,5 m a komína. Dva lidé: dvě lůžka 2 × 1,8 m² + krb + stůl se vejdou, ponecháno podle rozhodnutí |
  | sklad nad stájemi | asi 45 | 55,5 m² čistá | 45 m² byly stáje pod ním (50,9 m²); patro jde celé do zdí od požární zdi k pilíři brány, proto je větší než tabulka a rovná se přízemí bez otvoru schodů |
- Plán v4 s c2: 5931 prvků, duplicitní id 0; regrese v1–v3 0 neshod; import do Excalidraw ověřen.

## Oprava po revizi review-c-2 (nález 2)
Popisek dveří strážce zkrácen na „dveře strážce“ (dva řádky) a posunut o 2 j. od oblouku dveří; jeho bounding box (x 2760–2797 px) už nezasahuje do popisku „sklad −3,6 56 m²“ (x od 2840 px). Obsah plánu jinak beze změny; regrese v1–v3 0 neshod, duplicitní id 0, sha256 samotného c2 shodné ve dvou během, společně s c1 shodné ve třech (c1 modul byl během mého prvního běhu upraven jiným builderem).
