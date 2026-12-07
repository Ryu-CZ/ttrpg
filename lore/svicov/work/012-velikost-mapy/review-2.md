# Review 012-2 — rejstřík nahoře, popis měřítka, vzorky šraf

Stav HEAD (`9d236a9`), v4 `b7f01574…3959`, základ HEAD~1 (`4dbe953`, v4 `617f0b3f…ce5c`). Souhrn: **0 blocking, 0 hurts, 4 minor.**

## Blocking

Žádné.

## Hurts

Žádné. H1, H2, M1 a M6 z review-1 jsou vyřešené.

## Minor

- **m1. „půdorys ≙ 1 : 100“ platí jen poměrně.** Podle 012-A1 jde o dvojici 66,7 j./m (≙ 1 : 100) proti 33,3 (≙ 1 : 200). Dokument nemá formát papíru. Doslovné 1 : 100 vyjde jen tehdy, když 66,7 j. = 10 mm; při 96 dpi je to asi 1 : 57. Dílčí půdorysy (0.1, 2.1, 4.1, 4.3, 4.5) navíc nejsou „řezy a pohledy“ a mají jiné měřítko než mapa. Tuto formulaci jsem sám navrhl v review-1 a tehdy jsem ji takto neprověřil. Možná náprava: „(měřítko viz úsečka; náhledy mají vlastní)“.
- **m2. Vzorek „etapa 1: kuchyně“ nevypadá jako šrafa.** V obdélníku zbyly dvě čáry blízko horní a dolní hrany a působí jako dvojitý rám. Rozteč 16,8 s mapou souhlasí.
- **m3. README:** ve větě „náhledy mají vlastní měřítka (terén oříznutý)“ se závorka čte u náhledů, patří k půdorysu.
- **m4. Celý list na 1920 × 1080:** řádky rejstříku mají asi 4 px a legenda je také nečitelná. Po přiblížení zhruba na dvojnásobek se rejstřík čte. Rozměry odpovídají zadání (24+/40).

## Ověřeno v pořádku

- **H1:** nový titul legendy, nadpis „Půdorys“, mezera v rámu odpovídá nové šířce (16 j.). Tvrzení „2× větší“ v titulu, nadpisu ani README nezůstalo.
- **H2:** rozteč vzorků = rozteč mapy: mladší zdivo, etapa 1 a etapa 3 16,8, etapa 4 14,4. Vzorky nepřetékají. Mladší zdivo (silný uzavřený obdélník, rozteč 16,8) se od hrázdění (dvě tenké linky bez boků, rozteč 21,2) po přiblížení rozezná ve světlém i tmavém režimu. Směr čar zůstává stejný. Hrázdění se v hlavní mapě nekreslí, jen v náhledech.
- **M1:** `vrst--3-10-0` je pryč, na jeho místě nic nezůstalo.
- **M6:** věta „mapa se nehýbe … dole etapa 4“ je pryč, rozpor jsem nenašel.
- **Rejstřík:** 18 řádků = 18 titulků náhledů, čísla souhlasí; některé názvy jsou zkrácené (bez „náčrt“, „sever nahoře“, „od západu“). Odkazy „v půdorysu“ A–D, F–M souhlasí se značkami /n.n v mapě; řádky bez odkazu značku v hlavní mapě nemají. Má vlastní šedý rám (2160…3560 × −4488…−3358), mezera 132 od etapy 2 a 136 od etapy 3, text je uvnitř, titul 40 v mezeře čáry, řádky 40, etapy oddělené mezerou. Bez kolizí.
- **Diff:** 7142 → 7120 = −23 +1. Odebráno 22 čar vzorků šraf (`leg-mladsi-s*` 5, `leg-etapa1-srafa-*` 1, `leg-etapa3-srafa-*` 10, `leg-e4-zdivo-srafa-*` 6) a útržek `vrst--3-10-0`, nic jiného. Přidán jen `e4-rejstrik-ramec`. Mimo indexy a verze se změnily texty `leg-titul` a `e4-skupina-m-t`, body rámu mapy a poloha a velikost 19 textů rejstříku.
- **Náhledy a mapa:** beze změny (plyne z diffu).
- **Prvky:** ID unikátní, indexy vzestupné, žádný nekončí „0“.
- **Regrese a determinismus:** `regrese-a.sh` rc 0; dvě regenerace daly `b7f01574…3959`; světlý PNG `81650ea2…` a tmavý `aab50135…` mi vyšly shodně.
- **Celek:** pořadí 0–1 → 2 → rejstřík → 3 → 4 a mapa pod prvními třemi jsou srozumitelné, rejstřík je nově u začátku čtení. Kromě m4 jsem nenašel nic, co by orientaci bránilo. Prázdné plochy z review-1 (M5) zčásti trvají.

## Neověřeno

Excalidraw jsem neotevřel. Zrak vychází z `render.py` (jiné písmo). Nativní snímek `build/vyrezy/native-leg-titul.png` je ze starého stavu (starý titul i rejstřík), pro 012-2 nic nedokládá.
