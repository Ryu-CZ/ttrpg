# 016 · Most na JZ pod věží: návrh trasy (designer, 9. 12. 2026)

Souřadnice modelu v m: X míří na východ, Y na sever, výšky se vztahují k nádvoří. Terén je 014b (`krajina.py` před `cesta_015.py`), pro okolí brány terén 015. Obrázek: `trasa.png` (půdorys a podélný profil).
## Rozpor a úleva
- **S jedním obratem se trasa nevejde.** Ověřeno výpočtem po vrstevnicích (nulová čára), ne odhadem.
- Převýšení od mostu k bráně je asi 67–73 m. Při sklonu 16 % to dá cestu dlouhou 420–460 m.
- Jižní bok kužele má sklon asi 55 % a je široký jen 110–130 m (od x ≈ −5 do x ≈ 110), nahoře pod bránou jen asi 70 m.
- Při jednom obratu leží obrat nejvýš na terase u x ≈ 110 ve výšce −54. Horní rameno odtud k bráně měří asi 120 m a nastoupá tedy jen asi 20 m, chybí asi 22 m.
- Jinde se jeden obrat vejde jen dvěma způsoby:
  - Ramena by vedla po západním srázu a obrat by byl na SZ, asi 160 m severně od věže. To porušuje „po jižním boku“ a obrat by na srázu potřeboval zeď vysokou ~14 m.
  - Nebo by se musel uměle zvýšit východní hřbet o 16–25 m.
- **Uživatel 9. 12. dovolil zvednout most nebo přidat serpentiny.** Použity jsou obě úlevy:
  - Mostovka −74 místo −80 až −83. Je asi 15 m nad hladinou (≈ −89); úleva 6–9 m.
  - **3 obraty místo 1.** Jde o nejmenší počet, se kterým se trasa vejde na jižní bok s náspem do 6 m. Při 2 obratech by poslední rameno muselo mít asi 70 %.
- Ostatní meze platí: sklon 16 %, žádná smyčka ani křížení, násyp nejvýš ~6 m, jádro hradu, nádvoří a řeka beze změny.

## Trasa (lomové body; výšky jsou nivelety)
| Úsek | Body (x, y) → výška | Délka | Sklon |
|---|---|---|---|
| Most | (−86,−66) −74 → (−16,−68) −74 | 70 m | 0 |
| R1 na V, spodní lavice pod věží | (−16,−68) −74 · (10,−80) −69,4 · (50,−97) −62,4 · (90,−96) −56,0 · (106,−88) −53,1 | 130 m | 16 % |
| O1 (terasa JV) | střed ≈ (108,−81), r 7 | 22 m | 5 % |
| R2 na Z | (104,−74) −52,0 · (80,−69) −48,0 · (40,−55) −41,2 · (12,−47) −36,5 · (−4,−42) −33,8 | 113 m | 16 % |
| O2 (skalní roh JZ pod věží) | střed ≈ (−9,−36), r 7 | 22 m | 5 % |
| R3 na V, horní lavice pod věží | (−8,−30) −32,7 · (20,−36) −28,1 · (45,−34) −24,1 · (65,−30) −20,8 · (74,−26) −19,2 | 84 m | 16 % |
| O3 (výběžek V pod předhradím) | střed ≈ (75,−19), r 7 | 22 m | 5 % |
| R4 na Z podél předhradí | (70,−13) −18,1 · (50,−15) −14,9 · (35,−18) −12,4 · F (17,9,−24,0) −9,5 | 54 m | 16 % |
| Osa brány na SSV | F → GM (23,8,−6,9) −7,00 | 18 m | 14 % |

- **Celkem 526 m** včetně mostu, převýšení 67,0 m. Z toho ramena měří 380 m.
- Ohyb v bodě F má asi 110° a není to vratný oblouk; r ≥ 8 m.
- Nejmenší odstup sousedních ramen je 11–21 m. Svah mezi rameny má 27–49°. Mezi R3 a R4 je skalní stupeň asi 19 m na 11 m (60°): tesaná stěna, ne násyp.

## Zemní práce (výpočet podle terénu 014b, mřížka ≈ 1 m)
- **Tesání:**
  - Předmostí: opěra je zaříznutá do skály, výkop asi 10 m.
  - R1 v místech (10,−80) až (50,−97): výkop až 15 m. Jsou to skalní lavice, osa leží 2–5 m za hranou.
  - R3 u O2 a pod věží: výkop až 10,5 m.
- **Přisypání:**
  - R1 u (90,−96): násyp do 6,3 m. Builder osu posune o 2–3 m do svahu, aby násyp nepřesáhl 6 m.
  - R2 do 6,2 m, se stejnou opravou.
  - R4 a osa brány: 5,1 m, jako opěrná zeď předhradí (015 měla 3,9 m).
- **Řeka a údolí:** beze změny, osa i hladina zůstávají jako v `krajina.py`.
- **Západní břeh:** stoupá k výšce −74 u x ≈ −88, takže most na západě nasedne na terén bez náspu. Napojení cesty od Voskovic leží mimo zadání.
- **Starý JV most a cesta 015 zanikají** (rozhodnutí 005). Násypy 015 na JV se vrátí na terén 014b.

## Jak by to lidé stavěli
- **Most:** kamenný most o 4–5 obloucích, asi 70 m dlouhý, mostovka asi 15 m nad vodou. Je to ODHAD podle běžných gotických mostů, rozměry konkrétního mostu nejsou doložené.
- **Lavice:** vytesané v místní skále, šířka 3,5–4 m, na vnější straně nízká zídka. Vytěžený kámen jde na most a na opěrné zídky. To je ODHAD; šetří to dovoz kamene.
- **Obraty:** O1 leží na přirozené terase. O2 leží na skalním rohu, kde se úzký ostroh vytesá a doplní krátkou opěrkou (≤ 3 m). O3 leží na výběžku pod předhradím. V žlabu mezi R2 a R3 u (25,−45) může být dřevěný můstek, je to volitelná varianta.
- **Obrana:**
  - R1–R3 jsou pod věží a jižní hradbou, nejvýš 110 m od nich, tedy v dostřelu kuše i luku (ODHAD).
  - R4 vede těsně pod zdí předhradí.
  - Útočník má hrad na R1 a R3 po levici (štít), na R2 a R4 po pravici.

## Otevřené pro mastera
1. Uživatel má potvrdit 3 obraty a mostovku −74. V `DECISIONS.md` je to zatím jen jako vzkaz uživatele uprostřed práce.
2. Slovo „na východ po lavici pod věží, pak na SV k bráně“ platí pro R3, ale poslední je krátké rameno R4 na západ a ohyb 110°.
   - Bez R4 by R3 potřebovalo asi 70 % sklonu.
   - Alternativa: varianta po západním srázu s 1 obratem, ale se zdí ~14 m.
