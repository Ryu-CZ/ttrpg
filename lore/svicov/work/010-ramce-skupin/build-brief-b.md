# 010b — titulky, odkazy, značky v půdorysu, měřítka (builder)

Vychází z: v4 po 010a-2 (sha `75ec0a62…3612`), z hooku `maps/nastroje/etapa4_rozlozeni.py` a z nálezů `review-2.md` (H1, M1–M3) a navrh.md 8.5–8.6.
Výstup:
- `work/010-ramce-skupin/build/c/po.excalidraw`;
- `po-nahled(-dark).png` (RS=0.6);
- výřezy RS=1.2;
- `build/c/result.md`.

Do `maps/` nic nekopíruj a necommituj.

## Pravidla (jako 009/010a)

- Měníš jen hook `etapa4_rozlozeni.py`. Když je to nutné, smíš přidat nový modul etapy 4, který hook volá. `draw.py`, `etapa0–3.py`, `etapa4_rezy_*.py` ani `etapa4_pohledy.py` neměň. Výstupy v1–v3 musí zůstat beze změny.
- Existující prvky měníš jen přes `by_id` (text, size, x/y). Jejich ID ani index neměň.
- Nové prvky přidávej **na konec** `els`, až za rámy skupin:
  - index `index + "Zb" + f"{i:03d}" + "V"` (i od 1);
  - indexy musí být vzestupné a žádný nesmí končit „0“;
  - nové prvky nesmí ovlivnit `map_boxes`, proto je přidávej až po výpočtu rámů.
- Souřadnice níže jsou finální jednotky při SC=4. V hooku je násob `scale`.
- Text tvoř přes `text_el` (font 5) a čáry přes `line_el` (barva `#1e1e1e`, černobíle, bez výplně kromě hrotů).
- Hrot je uzavřený vyplněný trojúhelník: `line_el(..., closed=True, fill="#1e1e1e", sw=1)`, stejně jako `e3-rez-A-z-hrot`.
- U textů počítej s rezervou ≥8 j.: rsvg kreslí písmena šíř než odhad 0,55×size. Když výřez ukáže dotyk s jinou kresbou, smíš text posunout nejvýše o 16 j. Posun zapiš do result.md.

## B1 Titulky (H1, M1, části 3.5)

Ve slovníku `_E4_TITLES` (size 24):

| ID | Nový text |
|---|---|
| v-titul | 2.1 Knihovna: sál v patře a pohled F zvenčí |
| c-titul | 3.3 Knihovna: pohled G z nádvoří |
| s-titul | 3.4 Věžička a severní konec patra: pohled H od hradby (náčrt) |
| w-titul | 3.7 SZ křídlo: pohled J z nádvoří |
| y-titul | 3.9 Rychta: pohled K z nádvoří |
| e4-t1-plan-title | 4.3 T1: půdorys +7,0 m a řez E–E′ |
| e4-pohled-dvur-nadpis | 4.4 Východní křídlo: pohled L z nádvoří |
| e4c-a-titul | 4.5 Předhradí: přízemí a patra |
| e4-pohled-predhradi-nadpis | 4.7 Brána a čítárna: pohled M z předhradí (od západu) |

Na úroveň detailu (size 14,4) jdou tyto texty. Kde je pozice uvedena, nastav ji; jinak pozici zachovej.

| ID | Nový text | Pozice |
|---|---|---|
| e4-t1-sec-title | Řez E–E′ (jihozápad–severovýchod) | zachovat |
| e4c-b-titul | b) Patra | (−288, 5436) |
| **nový** `e4c-a-cast` | a) Přízemí | (−888, 5436) |
| k-a-titul | a) řez osou nového otvoru: vlevo ochoz, vpravo vřeteno | zachovat |
| k-b-titul | b) půdorys v podlaze nadstavby | zachovat |
| k-c-titul | c) rozvinutý řez po výstupní čáře: z ochozu po podlahu nadstavby | zachovat |
| j-titul | d) Řez schodištěm věžičky | zachovat |
| d-staje-sub (M1) | text beze změny, jen size z 16,8 na 14,4 | zachovat |

Řez E–E′ nedostává písmeno části, protože jeho identifikátorem je samo písmeno řezu. Části v 3.5 mají malá písmena, aby se nepletly s řezy a pohledy (ISO 128-33 čl. 5: velká písmena, pak čísla, pak malá písmena).

Podtitulky `e4c-a-sub` a `e4c-b-sub` posuň z y 5440 na y 5460. x zůstává.

V náhledu 4.6 se kóta „A“ přejmenuje na „h“, aby se nepletla s řezem A–A:
- `d-k-pruvlak-t` „A“ → „h“;
- `d-pole` „A: 4,02 m pod průvlakem.“ → „h: 4,02 m pod průvlakem.“

Velikost obou textů se nemění.

## B2 Odkazy v textu (M2)

Všechny odkazy mají jednotný tvar „<druh> <písmeno>, <číslo náhledu>“. Velikost textu zůstává.

| ID | Nový text |
|---|---|
| e2-vez-t | schodišťová věžička\nviz pohled J, 3.7 |
| s-t-zlab | žlab pod lávkou +8,29 → +8,09,\nchrlič do dvora, viz řez 3.2 |
| c-t-jih | jižní štít spodní lodi\ndo +14,6 před ustoupeným\npatrem (viz detail níže) |
| s-rez-vezicka-t | Dolní trasu ukazuje řez schodištěm věžičky, 3.5 d). |
| e4-c5-legenda-predpoklad | Pracovní profil: zadní zeď nad vyzdívkou; hloubka založení převzata z řezu B–B, 3.6. |
| e4-pohled-dvur-roof-t | řez C–C, 4.2: +11,28 u zadní zdi |

U `e2-vez-t` se text zkracuje ze 3 řádků na 2. Ověř, že `TEXT_FIT` přepočítá výšku.

Detail g nedostane písmeno ani stopu v kresbě: jeho rovina řezu je rovnoběžná s rovinou pohledu c. Jako odkaz stačí text (HABS 3.6.1).

## B3 Stopy řezů C–C, D–D a šipky pohledů F–M v půdorysu (mapa)

Styl přebírá stávající značky A–A a B–B v etapa3.py (ř. 538–546, 1265–1269):
- čára řezu: 36 dlouhá, sw 4;
- šipka: 28 dlouhá, sw 1,5;
- hrot: velikost 18, sw 1;
- písmeno: 24;
- číslo náhledu: 14,4 se lomítkem.

Tvar „C/4.2“ odpovídá ISO 128-33 čl. 5, příklad „B-B/24“.

Pozice čísla: x písmena + 20 (u H a M + 22), y písmena + 8. Všechny pozice v tabulce prošly kontrolou kolizí s texty a silnými čarami mapy (shapely, buffer 4).

| ID (předpona) | Čára (sw 4) | Šipka (sw 1,5) | Hrot (body, vyplněný) | Písmeno | Číslo |
|---|---|---|---|---|---|
| e4-rez-C-z | (150,−544)→(186,−544) | (150,−544)→(150,−572) | (160,−566) (150,−584) (140,−566) | „C“ (108,−598) | „/4.2“ |
| e4-rez-C-v | (876,−544)→(840,−544) | (876,−544)→(876,−572) | (886,−566) (876,−584) (866,−566) | „C“ (892,−598) | „/4.2“ |
| e4-rez-D-s | (600,−1300)→(600,−1264) | (600,−1300)→(628,−1300) | (622,−1290) (640,−1300) (622,−1310) | „D“ (568,−1344) | „/4.6“ |
| e4-rez-D-j | (600,−730)→(600,−766) | (600,−730)→(628,−730) | (622,−720) (640,−730) (622,−740) | „D“ (568,−722) | „/4.6“ |

Odkud jsou souřadnice:
- **C–C** leží na y −544 (`C5_Y`=−136 × 4) a dívá se k severu.
- **D–D** leží na x 600 a dívá se k východu.
- Jižní konec D–D je o 36 j. dál než konec řezu v 4.6 (−880), protože u −880 leží štítky `e3-vetrani-t` a `e3-sklad-t`. Rozdíl uveď v result.md.

Šipky pohledů nemají čáru řezu. Šipka (sw 1,5) vede od konce k bodu 16 j. před hrotem, pak následuje hrot velikosti 18.

| ID (předpona) | Šipka | Hrot | Písmeno | Číslo |
|---|---|---|---|---|
| e4-pohled-F | (−436,−860)→(−394,−838) | (−401,−830) (−380,−830) (−391,−847) | „F“ (−466,−894) | „/2.1“ |
| e4-pohled-H | (−306,−1090)→(−264,−1068) | (−271,−1060) (−250,−1060) (−261,−1077) | „H“ (−336,−1124) | „/3.4“ |
| e4-pohled-G | (176,−760)→(134,−782) | (141,−790) (120,−790) (131,−773) | „G“ (146,−754) | „/3.3“ |
| e4-pohled-J | (447,−1017)→(414,−1052) | (423,−1058) (403,−1064) (408,−1044) | „J“ (455,−1021) | „/3.7“ |
| e4-pohled-K | (227,−393)→(205,−350) | (197,−357) (198,−336) (215,−347) | „K“ (235,−427) | „/3.9“ |
| e4-pohled-L | (269,−470)→(315,−455) | (310,−446) (330,−450) (316,−465) | „L“ (235,−506) | „/4.4“ |
| e4-pohled-M | (868,−70)→(914,−59) | (910,−50) (930,−55) (915,−69) | „M“ (860,−110) | „/4.7“ |

Hroty jsou zadané přímo jako body. Špička je vždy prostřední ze tří bodů, polygon uzavři. Vzorec, pokud ho chceš místo bodů: hrot = konec šipky + 16·d a `_chevron` z etapa0.py se size 18. Směry pohledů d:

| Pohled | d |
|---|---|
| F, H | (0,880; 0,475) |
| G | (−0,880; −0,475) |
| J | (−0,681; −0,732) |
| K | (−0,46; 0,89) |
| L | (0,951; 0,307) |
| M | (0,972; 0,233) |

Písmeno I se vynechává. Šipky ukazují skutečný směr pohledu podle titulku.

U stávajících značek A a B se přidá jen číslo náhledu (14,4):
- `e3-rez-A-z-cislo` „/3.1“ na (−410, −713);
- `e3-rez-A-d-cislo` „/3.1“ na (16, −445);
- `e3-rez-B-z-cislo` „/3.6“ na (8, −1229);
- `e3-rez-B-d-cislo` „/3.6“ na (312, −961).

## B4 Měřítka ve 3.5 (Věžička)

Části a)–c) mají jiné měřítko než plán, část d) už „1 m“ má. Měřítko se kreslí ve stylu `u-meritko`:
- vodorovná úsečka sw 2;
- svislé koncové tahy ±5, sw 1;
- text „1 m“ size 14, na pozici (konec + 12, y − 10).

| ID | Začátek | Délka (= 1 m v dané části) |
|---|---|---|
| k-a-meritko | (3904, −2480) | 100 (měřítko 3,0× plánu, KAK) |
| k-b-meritko | (5150, −2490) | 87 (2,6×, KBK) |
| k-c-meritko | (4900, −1760) | 150 (4,5×, KCK) |

Měřítko je u každé části zvlášť, protože ISO 5455 čl. 4.2 chce měřítko u detailu, který se liší od hlavního měřítka.

## B5 Štítky v 4.5 (navrh.md 8.6)

Všechny texty uvnitř rámu e4c s velikostí pod 12,8 zvětši na 12,8. Jde o 31 textů, včetně `e4c-pozn-1…12` (11,2) a měřítka (12,0).

Aby se poznámky vešly, rám e4c se rozšíří:
- `_E4_FRAME_SIZE["e4c-ramec"]` = (1736, 1063);
- v `_E4_LAYOUT` se d posune na x 880 a předhradí na x 2219;
- pravý okraj řady 2 bude 3639;
- rám skupiny 4 se přepočítá sám.

Při 12,8 vzniknou nové kolize. Oprava:

| ID | Úprava |
|---|---|
| e4c-a-schody-c | x −700 |
| e4c-b-cesta-t | x −236 |
| e4c-b-previs2 | x −232 |
| e4c-b-strazce | x −240 |
| e4c-b-okna | x 230 |
| e4c-b-pozarni | text „požární zeď až pod\nstřechu, bez dveří\nčítárna – sklad“, pozice (28, 5868) |

Každý štítek ověř výřezem RS=1.2.

## B6 (volitelné, oddělitelné) Rejstřík náhledů

Prázdná místa pod Knihovnou a Věžičkou v etapě 3 **zůstávají prázdná** (rozhodnutí M3):
- HABS 5.4.2 tam čeká detaily ke skutečnému řezu, které zatím nejsou;
- výplň, která není kresbou, by uvnitř rámu skupiny rozbila seskupení.

Místo toho přibude rejstřík na úrovni listu, ve volné ploše nad půdorysem, mimo rámy skupin: x 384…2000, y −3100…−2600.
- Nadpis `e4-rejstrik-t` „Rejstřík náhledů“, size 24, na (384, −3100).
- 18 řádků `e4-rejstrik-01…18`, size 16, x 384, y = −3052 + 26·(i−1).
- Bez rámu.
- Rozestup od rámu skupiny 2 (−3248) je ≥128.

Řádky:

| Č. | Text |
|---|---|
| 01 | 0.1 Věž: řez a vstupní podlaží |
| 02 | 2.1 Knihovna: sál v patře a pohled F zvenčí · v půdorysu F |
| 03 | 3.1 Knihovna: příčný řez A–A · v půdorysu A–A |
| 04 | 3.2 Knihovna: řez za severním štítem |
| 05 | 3.3 Knihovna: pohled G z nádvoří · v půdorysu G |
| 06 | 3.4 Věžička a severní konec patra: pohled H · v půdorysu H |
| 07 | 3.5 Věžička: z ochozu do knihovny |
| 08 | 3.6 SZ křídlo: příčný řez B–B · v půdorysu B–B |
| 09 | 3.7 SZ křídlo: pohled J z nádvoří · v půdorysu J |
| 10 | 3.8 Rychta: příčný řez |
| 11 | 3.9 Rychta: pohled K z nádvoří · v půdorysu K |
| 12 | 4.1 2. patro +3,8 nad jádrem (výřez) |
| 13 | 4.2 Kuchyně: příčný řez C–C · v půdorysu C–C |
| 14 | 4.3 T1: půdorys +7,0 m a řez E–E′ |
| 15 | 4.4 Východní křídlo: pohled L z nádvoří · v půdorysu L |
| 16 | 4.5 Předhradí: přízemí a patra |
| 17 | 4.6 Vjezd: řez D–D · v půdorysu D–D |
| 18 | 4.7 Brána a čítárna: pohled M z předhradí · v půdorysu M |

Klíč ke čtení se nedělá, přidal by jen šum. Pokud B6 rozbije kontrolu rámů nebo by se B1–B5 nevešly do jednoho kroku, B6 vynech a napiš to do result.md.

## Mimo 010b (návrh 010c, neprovádět)

- **Zrcadlení pohledů 4.4 a 4.7 vůči jejich titulku.**
  - 4.4 je „z nádvoří“: divák hledí k východu, sever má být vlevo. Kresba má „Jih vlevo“.
  - 4.7 je „od západu“: sever (čítárna) má být vlevo. Kresba má „Jih vlevo“, strážce vlevo.
  - Oprava je v `etapa4_pohledy.py`, tedy mimo hook. Šipky L a M v B3 už ukazují skutečný směr.
- Stopy řezů 0.1, 3.2 a 3.8, které zatím nemají písmeno.
- Varianta A2.

## Kritéria

- Počet prvků: 7026 + počet nových prvků. Přesný počet uveď v result.md.
- ID jsou unikátní a indexy vzestupné.
- Žádný jiný stávající prvek nezměnil polohu, kromě:
  - B1 (`e4c-*-sub`, `e4c-b-titul`);
  - B5 (posun d a předhradí, štítky e4c).

  Dokaž to diffem prvků proti v4 (`overeni.py` z build/b rozšiř).
- Regrese: `bash work/006-etapa-4/build/regrese-a.sh` vrátí rc 0. v1–v3 mají stejný sha.
- Dvakrát spuštěné generování dá stejný sha256.
- Mezery mezi rámy jsou jako v 010a-2: skupiny ≥128, podskupiny 112, náhledy 56. Řada 2 etapy 4 má po rozšíření e4c stále mezery 56.
- Výřezy RS=1.2 ukládej do `build/c/vyrez-*.png`:
  - půdorys s C, D, F, G, H, J, K, L, M a čísly u A a B (2 výřezy);
  - 3.5 se všemi čtyřmi měřítky;
  - 4.3 titulky;
  - 4.5 celá;
  - 4.6 kóta h a detail stájí;
  - rejstřík.

## Zdroje

- ISO 128-33:2018, čl. 4 (šipka u pohledu, stopa řezu se šipkami), čl. 5 (pořadí označení: velká písmena, čísla, malá písmena; „B-B/24“) a čl. 7 (titul skupiny vlevo nahoře, označení odlišit velikostí). Ukázka: https://cdn.standards.iteh.ai/samples/63795/bb71f176a33e488785e061f28cf53d5e/ISO-128-33-2018.pdf
- ISO 128-40:2001, odst. o označení: řez má dvakrát stejné velké písmeno, u každé šipky jednou, čitelné zdola. Ukázka: https://cdn.standards.iteh.ai/samples/30692/7f9c546839bf412797e169e47cbfd613/ISO-128-40-2001.pdf
- ISO 128-30, čl. 4: písmeno u šipky pohledu (navrh.md 8.1, S2).
- HABS Guidelines 3.6.1, 5.2.8, 5.4.2, 5.7.1 (navrh.md 8.1, S3).
- ISO 5455 čl. 4.2: měřítko u detailu (S1).

Odkazy na ISO jsou ukázky norem, ne celé texty. Ustanovení, která tam nejsou, se neověřovala.

## Checklist pro reviewera

1. Neliší se žádný titulek size 24 od tvaru „číslo náhledu + název“? Druhé hlavní titulky (4.3, 4.5) jsou 14,4.
2. Jsou části v 3.5 a) až d) a v 4.5 a), b)? Nekoliduje žádné velké písmeno části s písmenem řezu či pohledu? Je kóta v 4.6 „h“?
3. Má každý odkaz v textu tvar „druh písmeno, číslo“ a vede na existující náhled?
4. Má každá značka v půdorysu písmeno i „/číslo“? Ukazuje šipka pohledu skutečný směr podle titulku? C–C je na y −544 s pohledem k severu, D–D na x 600 s pohledem k východu?
5. Nepřekrývají značky text, zdi ani silné čáry? Je odstup ≥8 j. ve výřezu RS=1.2?
6. Odpovídá každé měřítko ve 3.5 1 m v dané části (výšky +7,0/+8,3 v a) a c))?
7. Jsou všechny texty v 4.5 ≥12,8 a uvnitř rámu s okrajem ≥24? Nekolidují?
8. Mezery mezi rámy: skupiny ≥128, podskupiny 112, náhledy 56? Je mapa beze změny?
9. Regrese rc 0, v1–v3 beze změny, dvakrát stejný sha, indexy vzestupné bez koncové „0“?
10. Leží rejstřík (pokud vznikl) mimo všechny rámy a je pravdivý (18 řádků, značky)?
11. Zapsal builder do result.md všechny odchylky (posuny ≤16, konec D–D, vynechané B6)?
