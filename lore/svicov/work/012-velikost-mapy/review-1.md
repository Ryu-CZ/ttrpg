# Review 012-1 — Půdorys 2×, rozložení L1

Stav HEAD (`8cfce11`), v4 `617f0b3f…ce5c`, základ HEAD~1 `a01b7aac…4428`. Souhrn: **0 blocking, 2 hurts, 6 minor.**

## Blocking

Žádné.

## Hurts

**H1. „2× větší než u řezů a pohledů“ neplatí.** Text je v titulu legendy; stejné tvrzení nese nadpis „Půdorys (2× větší měřítko)“ a README („2× větší než náhledy“). Mapa má 66,7 j./m. Změřená měřítka náhledů:

| j./m | náhledy | mapa vůči nim |
|---|---|---|
| 33,3 | 0.1, 2.1, 3.1, 4.1–4.7 | 2× větší |
| 46,7 / 50 | 3.8, 3.9 / 3.3, 3.7 | 1,43× / 1,33× |
| 66,7 | 3.2, 3.4, 3.6 | **stejné** |
| 87–150 | 3.5 (133 i detail ve 4.3) | **menší** |

Kdo titulu uvěří a odměřuje z 3.2, 3.4 nebo 3.6 podle mapy, splete se dvakrát. Builder text převzal přesně z návrhu § 4.3, chyba je v zadání. Návrh: např. „(≙ 1 : 100; řezy a pohledy mají vlastní měřítka)“.

**H2. Šrafa mladšího zdiva v mapě neodpovídá vzorku v legendě.** Rozteč v mapě je 16,8, ve vzorku 8,4. Vzorek „hrázdění“ má řídké šikmé čáry stejného směru (rozteč ≈ 21) mezi dvěma linkami. Stáje, čítárna, brána a opěrná zeď tak vypadají spíš jako hrázdění než jako „mladší zdivo“. Ostatní šrafy (etapa 1: 16,8 / 8,4; etapa 3: 16,8 / 8,4; etapa 4: 14,4 / 7,2) mají také poloviční hustotu, ale směrem se nepletou. Odpovídá návrhu § 4.2, jeho předpoklad rozlišitelnosti u této dvojice neplatí. Návrh: vzorky šraf zdiva v legendě ve 2× rozteči.

## Minor

- **M1. Útržek vrstevnice u horního okraje.** `vrst--3-10-0` (první úsek, x 2051…2235, y −1832…−1808, délka 198 j.) je mělká „vanička“ visící z hrany ořezu. Vypadá jako chyba; smazat.
- **M2. Čísla měřítka jsou pod dílky**, návrh § 4.3 říká „nad“. Builder to přiznal; kolizi nahoře jsem ověřil (řádek „líc hradby“ končí na y 5851, popisek by začínal ≈ 5843). Doporučuji přijmout.
- **M3. „brána“ a „vnitřní brána“ nejsou přesně 2×.** Levá kotva sedí, ale šířka textu se přepočítala (105,9 → 226,8 místo 211,8; 181,8 → 433,4 místo 363,7), střed je proto o 7,5 a 35 j. vpravo. Ve vlastním renderu bez kolize.
- **M4. Vazba popisků (stejná jako v základu, jen zvětšená).** U A–A je „/3.1“ nahoře odsazené nad písmeno a dole stojí s širokou mezerou vpravo; B je „/3.6“ jako horní index. Ke svému písmeni patří, jiné písmeno poblíž není, ale zápis se liší od ostatních značek. „studna“ stojí dál od studny a těsně nad „L /4.4“.
- **M5. Celek.** Nadpisy skupin mají při celém listu na 1920 × 1080 asi 6 px: čitelné s námahou, prakticky jako dřív (0,095 → 0,099 px/j.). Rejstřík (písmo 16, titul 24) a legenda jsou při tomto zobrazení nečitelné a rejstřík je nově až dole pod mapou, daleko od začátku čtení. Prázdné plochy: vpravo od etapy 2, vpravo od rejstříku (≈ 2400 × 1400 j.), vpravo v řadách B a C etapy 4; pravé okraje etap 3 a 4 se liší o 140 j. Vše plyne z § 4.
- **M6. README nástrojů si odporuje.** V oddílu „Etapa 4: moduly generátoru“ zůstalo „mapa se nehýbe, nahoře etapy 0–3, dole etapa 4“, o dvě věty dál platí nové rozložení.

## Ověřeno v pořádku

- **Mapa 2×:** čáry bod po bodu `2·X+848, 2·Y+1608` (mimo ořezané), texty 2× velikost, „věž“ 128, tloušťky čar beze změny u všech prvků. Zdivo −18,6…3257,7 × −986,2…2399,6. Měřítko 666,64 j. na 10 m.
- **Náhledy:** všechny prvky každého rámu posunuté stejně, jiná pole beze změny (mimo `index`/verze). Totéž legenda (−112, +2492; změněn jen text titulu) a rejstřík (+176, +7740).
- **Rámy:** podle § 4.4, mezery skupin ≥ 128, v řadě 56, mezi řadami 112, bez překryvů. Plátno 9596 × 10 920.
- **Prvky:** 7139 → 7142 (−2 smazané, +5 úseků), ID unikátní, indexy vzestupné, žádný nekončí „0“. Seznam ID v result.md souhlasí.
- **Regenerace:** dvakrát `617f0b3f…ce5c`; světlý i tmavý PNG shodné s odevzdanými. `regrese-a.sh` rc 0.
- **Ořez:** nic z mapy nepřesahuje okno. Hrad, most, cesta, popisky, severka, šipka Voskovice i šipka toku jsou celé. Oříznuté čáry leží na původní geometrii (odchylka < 0,01 j.) a zachovávají vše uvnitř okna; zůstává 53–100 % jejich délky. `vrst--4-7-0` a `vrst-2-20-0` ležely celé venku. Spodní a pravý okraj působí jako záměrný ořez (mimo M1). Schodovité konce vlevo nahoře jsou už v základu.
- **Kolize:** 121 textů mapy, legendy a rejstříku bez vzájemných průniků (s natočením). Zrakem po částech RS 1,2 jsem nenašel novou kolizi textů ani značek A–M.
- **Čtení 0–1 → 2 → 3 → 4:** pořadí je srozumitelné z čísel a polohy. Tmavý režim bez zvláštních závad.

## Neověřeno

Excalidraw jsem sám neotevřel. Zrak vychází z `render.py` (jiné písmo); z nativních snímků buildera jsem viděl jen celek a rám mapy v malém zvětšení, kde kolize textů nejde posoudit.
