# 011 — vnější líc obranných zdí: návrh (designer, 7. 12. 2026)

Stav: **návrh pro mastera**, kánon se nemění. Měřeno na v4 `46c15a7c…` (shodný hash s `maps/svicov-plan-v4-etapa4.excalidraw`), terén `work/008-teren-sever/build/teren-s.excalidraw`, sondy ve scratchpadu (nic v repu).

## 1. Kde má hradba zvenku odskok

Původ: předpoklady 007-A1/A2 (zesílení paty ven na 1,9 m, ústup dvěma římsami +2,5 a +5,0, každá o polovinu rozdílu pata − koruna). Šlo o návrh výkresu, ne o precedens (007-A2 to výslovně uvádí).

### a) Obranný líc, odskoky z 007 (opravit)

| Místo ve v4 | Modul, řádek | Koruna / pata [m] | Odskok [m] | Výšky odskoků | Terén u paty |
|---|---|---|---|---|---|
| sdílený profil řezu | `etapa0.py:337–351` `curtain_section` (+ kóty `curtain_dimensions` 358–373) | — | (pata − koruna)/2 | +2,5 a `upper` | — |
| A–A knihovna (r) | `etapa3.py:421`, kóty 484 | 1,27 / 1,90 | 2 × 0,32 | +2,5, +4,5 | −2,44 |
| R1-6 za štítem (u) | `etapa3.py:658–659` | 1,26 / 1,90 | 2 × 0,32 | +2,5, +4,5 | −1,00 |
| B–B SZ křídlo (q) | `etapa3.py:1153–1155` | 1,11 / 1,90 | 2 × 0,39 | +2,5, +5,0 | −1,32 |
| řez Rychtou (x) | `etapa3.py:1505–1508` | 1,15 / 1,90 | 2 × 0,38 | +2,5, +5,0 | −0,47 |
| C–C kuchyně (K5) | `etapa4_rezy_c.py:100–106`, kóty 167–168 (vlastní kopie profilu) | 0,90 / 2,02 | 2 × 0,56 | +2,5, +5,0 | −0,33 |
| D–D vjezd | `etapa4_rezy_d.py:110–115` (vlastní kopie) | 1,10 / 1,92 | 2 × 0,41 | +2,5, +5,0 | změří builder |
| pohled věže, hradba za ní | `etapy_vez.py:84–87` | — | čáry říms | +2,5, +5,0 | — |
| pohled knihovny zvenku (p) | `etapy_zastavby.py:270–277` | — | čáry říms | +2,5, +5,0 (pod okny +4,5) | — |
| půdorys, legenda | `etapa0.py:375–404` (čárkovaný „líc koruny (nad římsami)“) | — | — | — | — |

Výška prvního odskoku nad terénem 2,8–4,9 m, tedy dosažitelná žebříkem a pro lezce pohodlná plošina 0,32–0,56 m. Námitka uživatele platí.

### b) Obranný líc, ústup pod nadezděním na koruně +7 (etapa 3)

Nadezdění knihovny a Rychty stojí na staré koruně kousek za jejím vnějším lícem; zbylý pruh (bývalé místo cimbuří) tvoří vodorovnou polici asi 7,5–9,5 m nad terénem.

| Místo | Modul, řádek | Police [m] |
|---|---|---|
| A–A, mezi pilíři | `etapa3.py:425` (`rez4b-nadezdeni` od `_uw`) | 0,42 |
| A–A, pata západního pilíře | `etapa3.py:437` | 0,10 (+7,7, už šikmo 45°) a 0,07 (+8,5) |
| R1-6 | `etapa3.py:664` (`rez16-nadezdeni` od `_r16w`) | 0,40 |
| Rychta (x) | `etapa3.py:1485, 1513` (`DZ_UN`, nadezdění 0,9 m na koruně 1,15 m) | 0,25 |

Lezci málo pomůže (je výš než ochoz), ale je to vodorovná opěra pro žebřík pod okny knihovny. Viz § 3, varianta W.

### c) Nevadí (neměnit)

- Odskoky v základech pod terénem: `footing_step` v `etapa4_rezy_c.py:102–103`, `founded` v D–D a v `curtain_section`. Jsou pod zemí; odsazené základy zvenku jsou běžné (Bratislava, viz § 2).
- Věž: už má příkos 75° od +1,0 k terénu (`etapy_vez.py:52–64`, oprava 3c). Je to vzor pro tento návrh.
- Opěráky a příložky knihovny a SZ křídla, rozšíření koruny dovnitř (`rez4b-koruna`), vše na dvorní straně.
- Stupňovité štíty a štítové římsy v předhradí (`etapa4_pohledy.py:274–281`), štítová římsa D–D (`etapa4_rezy_d.py:131`), okapní římsy `c-rimsa` v etapa3: nad střechou nebo uvnitř, nejsou obranným lícem.
- T1, řez E–E′ (`etapa4_t1.py`): kreslí se až od +3,8, rovnoběžně s hradbou; vnější profil nezobrazuje. Pata pod T1 je stejná jako jinde a změní se s ní.
- Předhradí, brána, stáje, opěrná zeď: 007-A1 je nezesiluje, líc je svislý.
- K8 pohledy (`etapa4_pohledy.py`): dvorní líce.

## 2. Precedens (románská a gotická praxe)

| Tvrzení | Zdroj | Stav |
|---|---|---|
| Vnější šikmá pata (battered base) na hradbě vnitřního hradu Dover; věže totéž, otvory skoro jen střílny. | Kent HER, MKE111520 ([odkaz](https://heritage.kent.gov.uk/Monument/MKE111520)) | ověřeno (záznam HER, výtah z vyhledávání) |
| Dvě věže York Castle mají šikmé paty. | Historic England, list entry 1259329 ([odkaz](https://historicengland.org.uk/listing/the-list/list-entry/1259329)) | ověřeno (výtah) |
| „Talus“ se častěji užíval k zesílení paty zdí proti podkopání. | článek v digilib.phil.muni.cz (Archaeologia historica), zachycený jen ve výtahu vyhledávání | sekundární; konkrétní soubor a stránku jsem neurčil, doplní researcher |
| Bratislavský hrad: vnitřní líc hradby mírně kónický dovnitř, vnější líc „stupňovitě založený směrem ven“, tedy v základech. | S. Matejka, Archeologický ústav SAV ([PDF](https://archeol.sav.sk/files/16_Samuel_Matejka.pdf)) | sekundární (výtah) |
| Talus ztěžuje přistavení obléhací věže, kameny shozené z hradby se na něm tříští a odrážejí na útočníky. Krak des Chevaliers jako příklad. | Wikipedia „Talus (fortification)“; odborně A. Boas, *Archaeology of the Military Orders* (2006), P. Deschamps | sekundární; Boas a Deschamps nenalezeny v textu |
| Románské věže (Rochester aj.) ztenčují zeď uvnitř po patrech a trámy leží na ústupu. | EH popis Rochesteru uvádí jen galerii ve zdi, ne ústupy | **nenalezeno**, nepoužívat jako fakt |
| Česká terminologie (skarpa, šikmý sokl) u Durdíka | Ilustrovaná encyklopedie českých hradů | nenalezeno v textu |

Výklad (můj, ne fakt): na obranném líci se hradba nezužuje vodorovnými policemi. Silnější spodek se dělá šikmou patou (talus), která končí na svislém líci. Pokud se zeď nahoře ztenčuje, ustupuje na vnitřní straně, kde nese ochoz nebo trámy. Odsazené základy pod terénem jsou v pořádku. Ústup dovnitř tu ale nejde: rozhodnutí 007 drží vnitřní líc a vnitřní plány beze změny.

## 3. Varianty

| | Profil | Zachovaná hmota zesílení nad terénem proti 007 | Mrtvý pás u paty | Rozpor |
|---|---|---|---|---|
| **A (doporučeno)** | příkos od paty v terénu po **+2,50**, nad ním svislý líc koruny | asi 35–40 % | **0** (z oka nad lícem koruny je šikmá plocha i pata vidět) | žádný; okna knihovny (+4,5 a výš) jsou nad příkosem |
| B | příkos od paty po +5,0 | asi 60–65 % | 0 | v pohledu knihovny by okna (parapet +4,8) ležela v šikmině; horní hrana by se musela lomit na +4,5 |
| C | svislá pata 1,9 m do +2,5, šikmý pás +2,5 → +4,5/+5,0 | 100 % (trojúhelník = polovina obdélníku) | zůstává (pás zakrývá patu) | historicky méně typické, obranně slabší |
| (D) | svislý líc 1,9 m po celé výšce | víc než 007 | jako dřív | porušuje rozhodnutí 007 (tenká koruna); mění ochoz, cimbuří i čárkovanou čáru plánu |
| (E) | ústup na vnitřní stranu | — | — | porušuje 007 (vnitřní líc a plány beze změny) |

Doporučuji **A**. Je to klasický talus ze srovnání (Dover, York, Krak), odpovídá příkosu věže z opravy 3c, ruší mrtvý pás a hodí se k okenním parapetům. Úbytek hmoty je jen nad terénem a pata v terénu má dál 1,9 m. **Statika není ověřená** (stejně jako 007).

Spočtené sklony pro A (Δ = pata − koruna; H = 2,50 − terén u paty; α = atan(H/Δ)):

| Řez | Δ [m] | terén [m] | H [m] | α |
|---|---|---|---|---|
| A–A | 0,63 | −2,44 | 4,94 | ≈ 83° |
| R1-6 | 0,64 | −1,00 | 3,50 | ≈ 80° |
| B–B | 0,79 | −1,32 | 3,82 | ≈ 78° |
| Rychta x | 0,75 | −0,47 | 2,97 | ≈ 76° |
| C–C | 1,12 | −0,33 | 2,83 | ≈ 68° |
| D–D | 0,82 | builder | — | — |

Terén podél celé vnější hrany paty (vzorek po 2 j., 201 bodů v dosahu výškového pole): −3,76 až +0,05 m. Horní hrana +2,5 je tedy všude nejméně 2,4 m nad terénem.

Varianta **W** pro police na +7 (§ 1b): na pruh koruny se doplní šikmé krytí se spádem ven 60° od vnějšího líce koruny k líci nadezdění (výška 0,73 m u A–A, 0,69 m u R1-6, 0,43 m u Rychty). Tloušťky, podlahy ani střechy se nemění. Patu pilíře A–A (≤ 0,10 m, už šikmá) nechat. Alternativa: předsadit nadezdění do líce koruny, ale to mění tloušťky (Rychta 0,9 → 1,15 m) a okapy, nedoporučuji. W je samostatný malý krok (011b), master ho může vypustit.

## 4. Dopad

- **Půdorys v4:** geometrie beze změny (pata v terénu zůstává na čáře 1,9 m, čárkovaná čára = horní hrana příkosu = líc nad ním). Mění se jen text legendy.
- **Terén `teren-s`:** beze změny (pata se neposouvá; zlom svahu u paty podle 007 platí).
- **Tloušťky, plochy místností, vnitřní líc, ochoz, cimbuří:** beze změny. Kóta paty (1,90 / 2,02 m) zůstává; kóty říms (+2,5, +4,5, +5,0) nahradí jedna kóta „+2,50 horní hrana příkosu“ a sklon α.
- **Kánon:** README, LORE, ARCHITECTURE římsy nezmiňují. Mění se jen pracovní předpoklad 007-A2: pro v4 ho nahrazuje 011-A1. Zápis do DECISIONS dělá master.
- **v1–v3:** zmrazené, kreslí dál římsy. Výkresy se tak rozcházejí v profilu zdi z etapy 0. Návrh: ve v4 do legendy poznámka „profil paty opraven v 011 (příkos); v1–v3 ukazují starší kresbu s římsami“. Zpětná oprava v1–v3 by potřebovala výslovný souhlas uživatele (jako výjimka 30. 11.). **Otázka pro mastera.**

## 5. Technické provedení bez změny v1–v3

v4 spouští `etapa4.py`, který nejdřív `exec`-uje `etapa3.py` → `etapy_vez.py` → `etapy_zastavby.py` → `etapa0.py`, vše v jednom prostoru jmen. Řezy v3 jsou tedy nakreslené dřív, než se dostane ke slovu kód v4. Proto:

1. V `etapa4.py` **před** `exec(... "etapa3.py")` nastavit `CURTAIN_PROFILE = "prikos"`.
2. V `etapa0.py` u `CURTAIN_VIEWS` přidat `CURTAIN_PROFILE = globals().get("CURTAIN_PROFILE", "rimsy")` a `TALUS_TOP = 2.5`. Výchozí hodnota zachová dnešní kresbu bajt po bajtu.
3. Jednu pomocnou funkci v `etapa0.py`, např. `curtain_outer(co, foot, founded, z_toe, upper)`, která vrátí vnější část profilu: pro „rimsy“ dnešní body, pro „prikos“ `(foot, founded) → (foot, z_toe) → (co, TALUS_TOP)`. Použije ji `curtain_section` i oba moduly v4 (`etapa4_rezy_c.py`, `etapa4_rezy_d.py`), jejichž kopie profilu se nahradí voláním.
4. `curtain_dimensions`, `etapy_vez.py:84–87`, `etapy_zastavby.py:270–277`, legenda v `etapa0.py:404` a případně W v `etapa3.py`: větvit podle `CURTAIN_PROFILE`, větev „rimsy“ beze změny.
5. Důkaz: `bash work/006-etapa-4/build/regrese-a.sh` (v1–v3, světlé i tmavé PNG, `cmp` a otisky) musí projít beze změny otisků.

Zamítnutá cesta: dodatečně v `etapa4.py` mazat prvky v3 podle id a kreslit znovu. Je křehká (id, NEW_BODIES, šrafy) a hůř se reviduje.

## 6. Pravidla pro buildera

- Builder: claude sonnet, effort medium — změna generátoru se sdíleným přepínačem a měřením. Reviewer: codex.
- Rozdělit: **011a** = varianta A (řezy A–A, R1-6, B–B, x, C–C, D–D; pohledy věže a knihovny; legenda plánu). **011b** = W (police +7), jen pokud ji master schválí.
- Příkos je jedna rovná šikmá čára od bodu (pata, terén u paty) po (vnější líc koruny, +2,50). Pod terénem svisle k založení. **Žádná vodorovná plocha, římsa ani vystupující krytí** na vnějším líci mezi terénem a cimbuřím.
- Horní hranu příkosu kreslit jen čarou (bez předsazené římsy), stejně jako u věže.
- V pohledech (věž, knihovna zvenku) jedna plná čára +2,50 přes celou délku, bez čar krytí −0,08 a bez čar +4,5/+5,0. Popisek „příkos do +2,50“.
- V řezech kóta „+2,50 horní hrana příkosu“ a sklon „≈ NN°“. Kóta paty zůstává.
- Texty: v legendě C–C nebo plánu doplnit „příkos: tvar je návrh, statika neověřena“.
- Legenda plánu v4: „líc hradby nad příkosem (horní hrana příkosu)“ místo „líc koruny hradby (nad římsami)“ + poznámka k v1–v3 (§ 4, pokud master schválí).
- Neměnit: v1–v3, terén, půdorysnou geometrii, vnitřní líc, korunu, ochoz, cimbuří, T1.

## 7. Kontrolní seznam (kritéria přijetí 011a)

1. `regrese-a.sh` projde: v1–v3 `.excalidraw` i světlé a tmavé PNG shodné, otisky beze změny.
2. Ve v4 nemá žádný z řezů A–A, R1-6, B–B, x, C–C, D–D na vnějším líci vodorovný úsek mezi terénem u paty a korunou (kontrola vrcholů profilu: mezi `z_toe` a `H_WALL` jen body (foot, z_toe), (co, 2,5), (co, H_WALL)).
3. Tabulka v `result.md`: pro každý řez Δ, terén u paty, H, α. Shoda s § 3 do ±0,05 m a ±1°; α v rozmezí 60–86°. D–D doplnit.
4. Pohledy věže a knihovny: jedna čára +2,50, žádné čáry říms; popisek.
5. `grep` textů v4 na „říms“: zůstanou jen štítová a okapní římsa (D–D sever, `c-rimsa`, předhradí). Výčet v `result.md`.
6. Půdorys v4: souřadnice prvků zdiva (`zdivo-*`, hlavní obrys) shodné s dnešní v4; liší se jen text legendy.
7. Mrtvý pás u paty metodou 007c (oko +8,60 nad vnějším lícem koruny) pro A–A, B–B, C–C: před (římsy) / po (příkos). Očekávám 0 m po.
8. Zblízka vyrenderované výřezy všech změněných řezů a obou pohledů, světlý i tmavý PNG; kontrola v Excalidraw (ne jen náhled).
9. Nový hash v4 v README a v `result.md`.

## 8. Otevřené otázky pro mastera

1. Varianta A (doporučeno) / B / C.
2. Udělat W (police +7 pod nadezděním)? Doporučuji ano, jako 011b.
3. v1–v3: nechat římsy s poznámkou ve v4 (doporučeno, bez zásahu do zmrazených verzí), nebo požádat uživatele o zpětnou opravu.
