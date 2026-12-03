# 010 — rámečky skupin náhledů ve v4 (návrh designéra)

Návrh, ne kánon. Výchozí stav: v4 po 009 (varianta A), sha `dd2b4d55f35b…`. Všechny souřadnice jsou v konečných jednotkách (SC = 4), stejně jako v 009.

## 1. Zdroje

### Ověřené (text jsem přečetl)

| # | Zdroj | Co v něm je |
|---|---|---|
| V1 | ISO 5457:1980 *Technical drawings — Sizes and layout of drawing sheets*, ukázka: https://cdn.standards.iteh.ai/samples/11505/a39b0eed90574bcc810a1a83d974e3e6/ISO-5457-1980.pdf | Čl. 6.3: rám vymezující kreslicí plochu má být „continuous lines of 0,5 mm minimum thickness“. Čl. 10: síť souřadnic „to permit easy location on the drawing of details“. Rám je tu rám **listu**, ne skupiny. |
| V2 | ISO 128-24:1999 *Lines on mechanical engineering drawings*, ukázka: https://cdn.standards.iteh.ai/samples/29095/b2e50c3f669649ae9387373c7a73346d/ISO-128-24-1999.pdf | Tab. 1: čára 01.1 (plná tenká) má použití .12 „framing of details“. Čára 05.1 (tenká čerchovaná se dvěma tečkami) má použití .8 „framing of particular fields/areas“. Čára 02.1 (čárkovaná tenká) má použití .1 „hidden edges“. Čl. 5: dvě tloušťky čar „should be 1:2“. Poznámka a: „use only one type of line on one drawing“. |
| Z1–Z4 | Zdroje z návrhu 009 (ISO 5456-2, NPÚ 2004, Castle Campbell, Crichton Castle) | Rámeček kolem skupiny pohledů v nich **není**. Ani jeden nemá nadpis vsazený do čáry. Skotské zprávy dávají každý obrázek na zvláštní stranu. |

### Nenalezeno

- **Nadpis přerušující čáru** (fieldset, „––––Etapa 4––––“) jsem v žádném ověřeném výkresovém zdroji nenašel. Je to zvyk z formulářů a webu (HTML `<fieldset>`/`<legend>`), ne z výkresových norem.
- **US NCS / UDS, Modul 2 (Sheet Organization):** dělí kreslicí plochu na moduly. K dispozici byly jen sekundární výtahy, primární text ne, proto se o něj neopírám.

### Co z toho vyvozuji (vlastní výklad)

1. **Rám náhledu a rám skupiny se musí lišit.** Náhledy už mají plnou tenkou čáru, což odpovídá 01.1.12 „framing of details“. Norma má pro orámování oblasti jinou čáru (05.1.8).
2. **Čáru 05.1 v Excalidraw udělat nejde.** Umí jen `solid`, `dashed` a `dotted`. Čárkovaná je podle V2 skrytá hrana a mapa ji tak používá (přes 130 čárkovaných čar, např. původní koruna). Tečkovaně se kreslí vyvýšený vstup (etapa 0, README nástrojů). Obojí by se pletlo.
3. **Proto plná čára, odlišená tónem a tloušťkou:** šedá #868e96 tloušťky 2 proti černé #1e1e1e tloušťky 1 u náhledů. Poměr tlouštěk 1 : 2 je podle V2 čl. 5. Šedou plnou čáru tloušťky 2 mapa nepoužívá.
4. **Nadpis v čáře** je volba uživatele a žádný zdroj mu neodporuje. Ušetří pruh nad skupinou a nadpis se nedá přiřadit špatné skupině. Doporučuji ho, i když norma pro něj žádný doklad nedává.

## 2. Zhodnocení variant

| Varianta | Verdikt | Důvod |
|---|---|---|
| **A. Plný rám #868e96, tl. 2, nadpis v horní čáře** | **doporučuji** | Liší se od rámů náhledů a od čar mapy. Nadpis je pevně u skupiny. Do 1 prvku čáry + přesunutý nadpis. |
| B. Čárkovaný rám | ne | Čárkovaná čára je v ISO 128-24 i v mapě skrytá hrana (V2 02.1). |
| C. Jen podklad #f8f9fa | ne | Zdroj jsem nenašel. Při černobílém tisku zmizí nebo udělá šedý pruh. Hlavně by musel ležet **pod** obsahem: nový prvek s indexem za `bQNVVVVZ` se kreslí navrch a zakryl by náhledy. Vložení na začátek pole by porušilo pravidlo indexů z 009. |
| D. Plný rám, nadpis nad rámem (bez přerušení) | záložní | Funguje, ale stojí další pruh asi 96 j. na skupinu a nadpis vypadá jako titulek prvního náhledu. |

## 3. Styl (varianta A)

- **Rám skupiny:** jedna čára `line`, `strokeColor` #868e96, `strokeWidth` 2, `strokeStyle` solid, `roughness` 0, `backgroundColor` transparent. Otevřený lomený tvar o 6 bodech, mezera v horní hraně je pro nadpis:
  `(xT + wT + 16, top) → (right, top) → (right, bottom) → (left, bottom) → (left, top) → (xT − 16, top)`.
- **Nadpis:** stávající texty `e4-skupina-{01,2,3,4}-t` (size 40, fontFamily 5, #1e1e1e, zarovnání vlevo) se **přesunou**, ne nahradí.
  - Svisle: střed výšky leží na horní čáře, tedy `y = top − h/2` (h = 50, takže `top − 25`).
  - Vodorovně: `xT = left + 48`.
  - Samostatné nadpisy nad skupinou tím zanikají.
- **Přerušení čáry dělá geometrie** (mezera 16 j. na každé straně textu), ne bílé pozadí textu. Na vykreslení pozadí textu v exportu nespoléhat.
- **Šířka textu `wT`:** builder ji vezme z prvku, který vrací `text_el`. Ve v4 je „Etapa 0–1“ 198 j., „Etapa 2/3/4“ 154 j.

## 4. Mapa jako pátá skupina: ano, „Půdorys“

- **Proč rámovat:** bez rámu by mapa byla jediné pole bez hranice a mezery by se měřily jednou k rámu, jednou k obalu čar.
- **Rám:** stejný styl a stejný odstup od obalu mapy jako u ostatních skupin.
- **Nadpis:** v čáře „Půdorys“, text `e4-skupina-m-t`. Vnitřní titulek `leg-titul` a legenda zůstávají beze změny.
- **Mapa se nehýbe.** Rám jen obalí obal mapy (−912, −1832)–(1720, 3524).

## 5. Odsazení a nové polohy

### Pravidla

- **P = 64**: vnitřní okraj, od obalu rámečků náhledů (u mapy od obalu všech jejích prvků) k čáře skupiny. Nadpis zasahuje 25 j. dovnitř a od obsahu zbývá 39 j.
- **G = 112**: mezera mezi čarami skupin, včetně rámu mapy. Nadpis vyčnívá 25 j. nad čáru, takže od nadpisu k sousednímu rámu zbývá nejméně 87 j. (≥ 80).
- **Posun skupin:** každá skupina se posouvá jedním vektorem vůči cílům 009. Uvnitř skupiny se nic nemění.

### Vektory skupin

| Skupina | Vektor (dx, dy) | Rám skupiny (čára) | Nadpis (x, y) |
|---|---|---|---|
| 0–1 | (0, −184) | (−976, −4424)–(216, −2008) | (−928, −4449) |
| 2 | (+184, −184) | (328, −4424)–(1964, −3216) | (376, −4449) |
| 3 | (+364, −184) | (2076, −4424)–(6840, 1992) | (2124, −4449) |
| 4 | (0, +88) | (−976, 3700)–(6280, 6884) | (−928, 3675) |
| Půdorys | (0, 0) | (−976, −1896)–(1784, 3588) | (−928, −1921) |

### Nové levé horní rohy rámečků náhledů

Vznikly jako cíl 009 + vektor skupiny.

| Rámeček | Skupina | Cíl 009 | Nový cíl |
|---|---|---|---|
| t-ramec | 0–1 | (−912, −4176) | (−912, −4360) |
| v-ramec | 2 | (208, −4176) | (392, −4360) |
| r-ramec | 3 | (1776, −4176) | (2140, −4360) |
| u-ramec | 3 | (1776, −3120) | (2140, −3304) |
| c-ramec | 3 | (1776, −1984) | (2140, −2168) |
| g-ramec | 3 | (1776, −688) | (2140, −872) |
| s-ramec | 3 | (3340, −4176) | (3704, −4360) |
| k-ramec | 3 | (3340, −3020) | (3704, −3204) |
| j-ramec | 3 | (3340, −1244) | (3704, −1428) |
| q-ramec | 3 | (4904, −4176) | (5268, −4360) |
| w-ramec | 3 | (4904, −2560) | (5268, −2744) |
| x-ramec | 3 | (4904, −1144) | (5268, −1328) |
| y-ramec | 3 | (4904, 952) | (5268, 768) |
| e4-p2-ramec | 4 | (−912, 3676) | (−912, 3764) |
| e4-c5-ramec | 4 | (224, 3676) | (224, 3764) |
| e4-t1-frame | 4 | (1600, 3676) | (1600, 3764) |
| e4-pohled-dvur-ramec | 4 | (3896, 3676) | (3896, 3764) |
| e4c-ramec | 4 | (−912, 5172) | (−912, 5260) |
| d-ramec | 4 | (783, 5172) | (783, 5260) |
| e4-pohled-predhradi-ramec | 4 | (2279, 5172) | (2279, 5260) |

### Kontrola (skriptem nad v4)

- **Mezery mezi rámy skupin:**
  - 0–1/2, 0–1/Půdorys, 2/3 a 4/Půdorys mají přesně 112.
  - 3/Půdorys má 292.
  - Ostatní dvojice mají přes 1000.
- **Nadpisy:** nejmenší odstup nadpisu od cizího rámu je 87 (nadpisy 4 a Půdorys).
- **Prvky mimo pole:** mimo mapu a mimo rámečky náhledů není žádný prvek kromě nadpisů skupin.
- **Obal plátna:**
  - Bude (−976, −4449)–(6840, 6884), tj. 7816 × 11 333 j., poměr 1,45.
  - Po 009 je (−912, −4272)–(6412, 6732), tj. 7324 × 11 004.
  - Šířka roste o 492 j. kvůli rámu skupiny 2 a mezeře u skupiny 3.

## 6. Pravidla pro buildera

1. **Rozsah změn:**
   - Měnit jen `maps/nastroje/etapa4_rozlozeni.py` (hák `POST_LAYOUT`). `draw.py` už hák volá.
   - Soubory v1–v3 a jejich sha se nemění. Výkres se nekreslí ručně.
2. **Posun:**
   - Přidej `_E4_GROUP_SHIFT = {"01": (0, -184), "2": (184, -184), "3": (364, -184), "4": (0, 88)}`.
   - V `POST_LAYOUT` přičti vektor k cíli 009 (`tx + dx`, `ty + dy`, obojí × `scale`) při výpočtu `regions` i při umístění `e4c-ramec`.
   - Čísla v `_E4_LAYOUT` nech, jak jsou, ať jde 009 dohledat.
   - Přiřazení prvků k rámečkům zůstává podle skutečného obalu bodů (009, oddíl 8).
3. **Nadpisy:**
   - Čtyři stávající `e4-skupina-*-t` dostanou polohu podle oddílu 3.
   - `y` je horní čára rámu − 25, ne cíl − 96.
4. **Nové prvky:**
   - Přidej 5 rámů `e4-skupina-{01,2,3,4,m}-ramec` jako `line` podle oddílu 3.
   - Přidej 1 text `e4-skupina-m-t` „Půdorys“.
   - Rám se počítá z obalu cílových rámečků skupiny ± 64. U mapy je obal (−912, −1832)–(1720, 3524) ± 64.
5. **Indexy:**
   - Nové prvky přidávej až na konec, za stávající texty skupin.
   - Pořadí `e4c-ramec` = poslední + „V“, texty „W–Z“ zůstávají. Pak `e4-skupina-m-t`, pět rámů, s příponami navazujícími nad „Z“ (např. „ZV“, „ZW“, …).
   - Indexy musí zůstat vzestupně seřazené, assert v `draw.py` musí projít.
   - Nic nevkládej na začátek pole.
6. **Hotový výstup:**
   - Prvků bude 7022 + 6 = 7028.
   - Znovu vyrenderuj PNG v4 a aktualizuj sha v4 v `maps/nastroje/README.md`.
7. **Kontrola:**
   - Skriptem ověř mezery ≥ 112 mezi rámy skupin a ≥ 80 od nadpisů k cizím rámům.
   - Ověř, že žádný rámeček náhledu není blíž než 64 k čáře své skupiny.

## 7. Kontrolní seznam pro reviewera

- [ ] v1–v3 a jejich sha beze změny. Změna jen v `etapa4_rozlozeni.py` (+ README sha, PNG v4).
- [ ] Mapa (−912, −1832)–(1720, 3524) se nepohnula, `leg-titul` a legenda na místě.
- [ ] 20 rámečků náhledů na nových cílech z tabulky v oddíle 5, obsah každého se posunul s ním (počty prvků jako v 009, oddíl 8).
- [ ] 5 rámů skupin: #868e96, tl. 2, plné, roughness 0, průhledné. Přerušení v horní čáře sedí na šířku textu ± 16.
- [ ] Nadpisy „Etapa 0–1“, „Etapa 2“, „Etapa 3“, „Etapa 4“, „Půdorys“: size 40, fontFamily 5, #1e1e1e. Na čáře svého rámu, 48 j. od levého rohu.
- [ ] Mezery mezi rámy skupin ≥ 112 (≥ 80 v každém případě), nadpis k cizímu rámu ≥ 80, nic se nepřekrývá.
- [ ] Obal plátna (−976, −4449)–(6840, 6884), ± zaokrouhlení.
- [ ] Indexy vzestupné, 7028 prvků, žádný nový prvek pod obsahem ani přes obsah.
- [ ] V PNG je rám skupiny na první pohled jiný než rám náhledu. Rozhodne oko, ne norma.

## Otevřené otázky

1. **Odstín rámu:** stačí šedá #868e96, nebo černá #1e1e1e tl. 2? Černá by splývala se zdmi mapy (tl. 2–3).
2. **Nadpis mapy:** stačí „Půdorys“, nebo zvolit delší „Půdorys a legenda“?
3. Pokud se nadpis v čáře v PNG neosvědčí, záložní je varianta D. Ta stojí asi 96 j. výšky na každou řadu skupin.
