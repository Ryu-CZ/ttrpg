# 007d — předání plánů v1–v3

## D1 — regenerace

[Otisky před](otisky-d.txt): všech devět map a náhledů sedělo proti [otiskům a](otisky-a.txt). Kopie nahrazovaných souborů jsou v [pred-odevzdane/](pred-odevzdane/). Převzetí a–c zaznamenáno v `work/DECISIONS.md`.

Dva nezávislé běhy `terrain.py … south=1 hill=1` (6:35 a 6:30 min:s) daly stejný soubor (`b3f41435a2acddf2355ae11a6c2bbef08e6062424194a24a7991f969abfd775d`), bajtově shodný s `teren-c.excalidraw`. Z jednoho běhu se kreslilo přímo do `maps/`, z druhého do dočasného adresáře; všechny tři dvojice souhlasí bajtově ([otisky běhů](opakovani-d.log)). V režimu `hill=1` vzniká jedna nová položka `leg-teren-007`: rovný příjezd G1/K13, pracovní výklad odkopu/navážky a šest krátkých doběhů. Proti pracovním mapám c je to jediná změna v každé verzi.

`porovnej.py --vyrezy-c` proti Git HEAD z otisků a: [v1](v1-d-diff.log) **87**, [v2](v2-d-diff.log) **142**, [v3](v3-d-diff.log) **188** změněných ID; **0 mimo rozsah** ve všech třech, pořadí chráněných prvků stejné. [Geometrická kontrola](geometrie-d.log): vnitřní prstenec 0,000 j., vnitřní cesta bez překryvu (vůle 0,501 m), G1 světlost 2,00 m bez průniku; zahradní otvor v2/v3 široký 0,8388 m v kontrolním pásu bez průniku.

## D2 — náhledy a výřezy

Světlé a tmavé PNG vznikly z odevzdaných map příkazem `RS=0.6 render.py` a `rsvg-convert`. [Druhý běh všech šesti](nahledy-d.log) souhlasí bajtově. V [kontrola/](kontrola/) jsou celky v obou režimech a ve světlém režimu výřezy K05/K06, K07/K08, G1, věže, zahrady, poznámky a všech upravených řezů a vnějších pohledů (A–A, B–B, x–x, pod lávkou, věž a knihovna). Nativní Excalidraw otevřel v1/v2/v3 (494/981/5 161 prvků) na bajtově shodných kopiích, viz `v?-native.png` a logy vedle nich. `porovnej.py` po vytvoření PNG: plány beze změny, výsledky D1 stále platí.

Překryvy textu a čar ve výřezech:
- V1–v3: nový vnější líc kříží začátek popisku „zahrada“. Popisek je původní; podle rozsahu 007d se nepřesouval.
- V3: na západě vrstevnice procházejí textem „prevét (etapa 1)“; jedna se těsně dotýká značky A v půdorysu. V2 má popisek prevétu jinde.
- V ostatních kontrolovaných výřezech včetně všech upravených řezů, pohledů, G1 a nové poznámky žádný další nechtěný průnik textu a čar nenalezen.

Čtyři kopie jsou bajtově shodné: `maps/svicov-tom-plan-teren.excalidraw` s v1, `maps/navrhy/svicov-zastavba-etapa1-2.excalidraw` a oba tamní náhledy s v2.

| Verze v `maps/` | Excalidraw SHA-256 | Světlý PNG SHA-256 | Tmavý PNG SHA-256 |
|---|---|---|---|
| `svicov-plan-v1-jadro` | `19466fd7099c4a254900751d089a8b9748255a8b82773137fd71a7bb8760a0c6` | `bd17ded650aff9c560faf1624419ec0245d25a0b325cca5a81b1cb9cfb4c8535` | `c84732d6a9a4e4aecfffaf1b8d4f5b8aa2f4eafa2c33d3e68ca100c4784824fd` |
| `svicov-plan-v2-etapa1-2` | `6dc3ee4da6d1e83a4dff82c6ce8e7c7edb4c657d5a52e3bf5fe4d4d6a8e1bcb1` | `3b1d5ec8d3b8e60a053372cd9eadf35504f003d6ee6353177736effc4b7bb246` | `467523abb77a5c63465f19fd37954f6314fb802fb14f2118beac09936a52a065` |
| `svicov-plan-v3-etapa3` | `41f9d9639b8c33f5a8bef531bf3b40f57b0a8de6d463e1f433783e135c49b80a` | `3f3edd62863380d144b92f09e9021c8ca5cbefb7fbc5db11207fe630f96e6cc5` | `8a012d447580e1b7c232eec0f51c6a6b7f6794e371ad2c415e180be7cab46d0b` |

## D3 — README a regrese

`maps/nastroje/README.md` má nové otisky v1/v2, spuštění v3, popis paty, terénní vrstvy a říms, poznámku G1/K13 a všech šest výjimek s R před/po. V `overeni.sh` vyžadovaly změnu čtyři historické reference OLD s `ETAPY`: nahrazeny schválenou sadou z `pred/legacy.log` podle [answer-a.md](answer-a.md). Kontroly odevzdaných v1/v2 už porovnávají dynamicky; neměnily se.

[overeni.log](overeni.log): **exit 0**, běhy v1/v2, náhledy, kopie a odmítnutí chybějících přepínačů v pořádku. Původní v1 bez `ETAPY` má SHA-256 `62e0f5e0d3625287ed28fa12502a76030669a4b41247d8df48a0387540f86748`; [terén bez voleb](regrese-d-default.log) má stále `3557275474b2f2bb4b582c2aeed65d288c7fddbb082af8567a07947a95f3c868`. Generátory a výstupy starých režimů se nezměnily. Mapy po dokončení D1 nepřepisovány; `porovnej.py` nadále 0 mimo rozsah.

## D4 — měření po

`mer.py --plan maps/svicov-plan-v1-jadro.excalidraw --sha256 <otisk v1 výše> --vystup <dočasný adresář>` změřil 175 profilů na 18 úsecích přímo na odevzdané v1 ([log](mereni-d.log)). [Tabulka](../mereni/tabulka.md), [stanice](../mereni/stanice.csv) a [rohy](../mereni/rohy.csv) jsou bajtově shodné s pracovním měřením [b](po/); proti pracovním mapám z b se změnilo zakreslení říms ve výřezech v2/v3 a přibyla poznámka v legendě, nikoli měřený vnější líc nebo terén. Skript z briefu b potřeboval jedinou změnu: původní v1 pro staničení K1 teď čte ze zálohy. Metodika i kontrolní SHA-256 původní v1 zůstaly stejné. [Předchozí stav](pred/) zachován.

| Úsek, cílové stanice | První S před → po [m] | Max. plošina před → po [m] | Plošina >3 m před → po |
|---|---:|---:|---:|
| K05, 9 | 4,75–5,50 → 0,00 | 4,00 → 0,00 | 9 → 0 |
| K06, 11 | 3,50–6,25 → 0,00 | 5,50 → 0,00 | 11 → 0 |

| Roh, hladina | R před [m] | R po [m] | Poznámka |
|---|---:|---:|---|
| K05/K06, +5 | 20,34 | 21,56 | přechod SZ odkopu |
| K05/K06, +6/+7/+8 | — | 26,34 / 40,26 / 32,32 | dříve bez průsečíku na bisektoru |
| K06/K07, +10 | 25,92 | 23,96 | samostatně vyhlazené pásmo +10 |
| K07/K08, +1 až +7 | 2,13 / 1,97 / 1,87 / 1,88 / 1,88 / 1,83 / 1,90 | 12,56 / 8,31 / 6,70 / 7,12 / 7,37 / 6,66 / 6,98 | +7 je 0,27 m vně paty |
| K08/K09, +9/+10 | 4,51 / 3,30 | 4,51 / 3,30 | chráněný sráz pod věží |
| K03/K04, +10 | 0,62 | 0,62 | doběh chráněného prahu G1, styk s předhradím |
| R04/R03, +6 | 2,03 | 2,03 | provozní hrana předhradí u stájí |

Chráněná plocha `GARDEN` u K12: max. |Δ| **0,000 kroku** (limit 0,01 kroku), měřeno na mřížce v b. Vně masky rovněž 0,000 kroku; most, cesty, prahy, koryto a hladina beze změny ([kontrola b](kontrola-b.log)). Terén nové regenerace je bajtově shodný s c, kde byla shoda s mřížkou b ověřena. Lokální hodnota měřená **od nového líce K12** se může lišit kvůli poloze počátku normály, nikoli změně zahrady.

## Nové předpoklady pro designera

- **a, pata a cesty:** přibližně 45° náběhy u volných konců G1, případně oříznuté podle bezpečné vzdálenosti od pásu cesty. Tloušťka ≥1,80 m dosažena 0,98/0,95 m od ostění K01/K13; ≥1,89 m po 1,21/1,08 m. Geometrická rezerva 1 mm, pro kontrolu vnější cesty plná pološířka 1,32 m (`sraz.ROAD_HALF`).
- **b, výpočet terénu:** počátek 7,1 j. ven na K05, 6,7 j. na K06, stanice se promítají na skutečnou patu. Západní vodorovná deformace nejvýš 3 j. (0,36 m), na bisektoru a mimo vnější masku nulová. Sklon S v prvním metrovém okně se vykazuje od 0,00 m. Odkop a navážka ≈ −1,3 až +1,5 m jako zemní práce huti při stavbě paty jsou pracovní výklad, ne kánon. Přijaté výjimky G1/K13 a kritéria 7 viz [výsledky b](result-b.md#výjimky).
- **c, římsy a řezy:** vnější rozdíl pata–koruna se dělí napůl. Pod knihovními okny horní římsa +4,5 místo +5,0 m, mezi římsami tedy strmější líc; 0,30 m pod parapetem. Krycí kámen má převýšení 0,08 m a kótu na horním okraji. Výšková dlaždice po 0,06 m, jen pro řezy a pohledy. Pata v řezu aspoň 0,20 m pod zemní čarou, pokud původní základ neležel níž; není to statický posudek. Mrtvý pás c 0,36–0,63 m pro konkrétní oko nad korunou, ne obecný rozhled.
- **d:** žádné nové geometrické ani světové předpoklady.

Známá omezení: zůstávají výjimky b a překryvy z D2. PNG používají jiné písmo než Excalidraw. Kánon, skica, zástavba uvnitř hradeb ani `work/006-etapa-4/` se neměnily. Bez commitu.

## Kritéria přijetí d

1. **Splněno:** v1–v3 ze dvou nezávislých terénů bajtově stejné; otisky v tabulce a v README pro v1/v2.
2. **Splněno:** původní v1 bez `ETAPY` má nezměněný hash `62e0f5e0…6748`.
3. **Splněno:** `overeni.sh` skončil 0; výstup v [overeni.log](overeni.log).
4. **Splněno:** `porovnej.py` z původního Git stavu → 87/142/188 změněných ID, ve všech verzích 0 mimo rozsah; po D4 stejný výsledek.
5. **Splněno:** b 2–4 potvrzeny — 20 cílových stanic S od paty bez plošiny, K07/K08 R ≥ 6,66 m, zahrada 0,000 kroku. Všechny tři měřicí soubory shodné s b.
6. **Splněno:** obě varianty PNG pro každou verzi, otisky, výřezy i seznam překryvů v D2.
7. **Splněno:** čtyři kopie bajtově identické.
8. **Splněno:** [git status](status-d-po.txt) jen v povolených cestách; předem přítomný nesledovaný `maps/svicov-plan-etapa3-vize.excalidraw` ponechán.

## Opravy po revizi d-1

- [Záloha](pred-odevzdane-d1/) obsahuje všech 9 odevzdaných map a náhledů a 4 kopie přímo z commitu `9001791`.
- **Zahrada:** posun z x = 160 na 168 j. Ve vymezeném pásu se text v náhledu při původní velikosti 5,5 j. nevešel bez průniku; při 4,9 j. je mezi hradbou a skalní hranou celý. Ověřeno ve všech třech verzích v SVG i v Excalidraw, viz [výřezy](kontrola-d1/).
- **Prevét (v3):** posun z x = −116,4 na −113,2 j., značka A beze změny. Popisek je čitelný, i když některé vrstevnice text stále kříží a konec druhého řádku těsně míjí líc nebo se ho podle písma dotýká. Viz [výřez v3](kontrola-d1/v3-K07-K08.png) a [Excalidraw](kontrola-d1/v3-native-prevet.png).
- **Terénní poznámka:** zkrácená na tři řádky s výjimkou u G1 a odkazem na 007; měření a pracovní vysvětlení zůstaly v podkladech. Nové hodnoty popisků platí jen s `hill=1`; `draw.py` pro zahradu čte volitelnou hodnotu z `etapa0.py` a jinak zachovává původní výchozí hodnotu.
- **Rozsah:** `porovnej.py --popisky-d1` proti záloze: [v1](v1-d1-diff.log) 2, [v2](v2-d1-diff.log) 2 a [v3](v3-d1-diff.log) 3 změněné prvky, vždy **0 mimo rozsah**. Přísná kontrola JSON potvrdila stejné indexy, pořadí, ostatní prvky a nastavení. Kopie v1 a všechny tři kopie v2 jsou bajtově shodné. Kánon a geometrie nedotčeny.
- **Regrese:** [`overeni.sh`](overeni-d1.log) skončil s kódem **0**; původní v1 bez `ETAPY` má nadále `62e0f5e0d3625287ed28fa12502a76030669a4b41247d8df48a0387540f86748`. Dva čerstvé běhy terénu reprodukovaly odevzdanou v1/v2 a [v3](opakovani-v3-d1.log) bajtově. Opakovaná konverze všech šesti PNG se také shoduje. Bez commitu.

### Aktuální SHA-256

Stejné otisky uvádí [README generátoru](../../../maps/nastroje/README.md).

| Verze v `maps/` | Excalidraw SHA-256 | Světlý PNG SHA-256 | Tmavý PNG SHA-256 |
|---|---|---|---|
| `svicov-plan-v1-jadro` | `612072f14a60812fdde5289e868e8a18527fd2006cb64086b9b8644a4f479ab5` | `68c8587d04aa0350b627da263cbd354c5fac6239232584dbab6864a4796ae07b` | `7c0b5d22ecf3942d6aa25860c4c01e3109e3748587f7e28a10710a6e9bc42c40` |
| `svicov-plan-v2-etapa1-2` | `dfb2eb70dfb0f8af23e76226ff7f9d23c71a03692edf6ded45acab65efe2e701` | `a773222d99e6cc7e08c76740ce7fc51af4b9bcd15e10e24a91b0e635abd89ef9` | `154ac212ef60fb8479a68f46c651bd58825722c42abdc630394f61b92927cccd` |
| `svicov-plan-v3-etapa3` | `e39304c6f6f4713fe37dd977f002600e6c6af9d62d66bdf20c03fbdb66f82cac` | `bd787daaaf35d5043a2cf91db7b03696a2c0437c891e4bd79a6d399d89994c3b` | `dd90c51884f826c89c504fd9104e088ecd3a04f69c5153cc206599f1aa97ca3c` |
