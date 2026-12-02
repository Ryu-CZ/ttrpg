# 006 b2 — předhradí, K2a a K2b

Výstup: `maps/nastroje/etapa4_predhradi.py`. Pracovní [v4 jen s předhradím](b2/v4-b2.excalidraw) a [kontrolní běh obou modulů](b2/spolecne-1.excalidraw) jsou pouze v `build/b2/`. Chráněné soubory v `maps/` a generátory v1–v3 jsem nepřepisoval; bez commitu.

## K2a — zdi a dveře

- Nová západní zeď stájí **0,78 m**, ke stávajícímu východnímu pilíři; stájové dveře **1,40 m**, samostatný vstup strážce. Šikmou příčku nahradila souvislá požární zeď **0,78 m** na **y = −12 j.** (006-A9, návrh § 5). Dveře čítárny v rozšířené SZ mezeře. Severní a východní obvod zůstávají.
- Světlá plocha před odečty **27,965 m²** v čítárně a **50,943 m²** ve stájích; podél západní zdi je po odečtu vstupu strážce a nízké části schodů pro stáje **47,855 m²** (návrh § 5: asi 30 a 45 m²). Zdi i otevřená křídla mají překryv s cestou širokou 2,50 m **0 m²**; nejmenší vůle **0,237 m** od křídla, **0,500 m** od nového západního zdiva.
- Regrese v1–v3 [po K2a](b2/K2a-regrese.log): **9/9**.

## K2b — schody, krb a komíny

- **Čítárna:** rameno **4,30 × 0,90 m**, **17 × 0,20 m** k jihu, vodorovný nášlap **0,269 m** (4,30 m mezi první a poslední hranou); zadané rozměry z 006-A18 a návrhu § 5. Krb se otevírá na sever do čítárny; společné těleso má dva samostatné průduchy (006-A12 a A19, návrh § 6).
- **Strážce:** rameno stoupá přímo k bráně, **16 × 0,20 m = 3,20 m**, od **−6,80 m** do **−3,60 m**, čistá šířka **0,90 m**. Volba podle [odpovědi mastera](answer-b2.md) a mřížky terénu 007. Samostatný vstup vede na nástup, dveře do stájí ústí pod horní část ramene a podestu. Minimální modelová světlá výška v celé šířce dveří a v průchodu pod schody **2,724 m ≥ 2,40 m** (vzorkování 150 × 20 a konzervativní odečet pod předchozím stupněm). Výstup má celou šířku **0,90 m** nad východním pilířem; jeho podesta leží v půdorysu zčásti nad pilířem (**0,589 m²**), ale je až v patře. K4 má navázat podlahu strážnice; K2b neřeší skladbu podesty ani statiku.
- **Komín strážce:** východní pilíř, průduch **0,40 × 0,40 m**, těleso **1,00 × 1,00 m**, kolem průduchu **0,30 m** zdiva. Těleso je celé v pilíři, od něho zbývá k průjezdu **0,812 m** (limit **0,50 m**), k nejbližšímu okraji pilíře **0,382 m**. Zdroj: 006-A19 a společný brief b, kritérium 5.
- V modulu vyhlazen **zub severní podpory u G2**: ořez po pokračování vnitřního líce od x = 188 j., spoj s ostěním zůstal. [Před](b2/detail-G2-pred.png) / [po](b2/detail-G2-po.png).
- Regrese v1–v3 [po K2b](b2/K2b-regrese.log): **9/9**. [Měření](b2/overeni.log): všechny nové půdorysné stopy mimo G1, G2, vnější průjezd i cestu a uvnitř obálky předhradí (**0 m²** průniku). Žádný průnik ramen nebo podesty čítárny se zdmi či komíny.

## Nové předpoklady

- Čítárna: světlost dveří **2,00 m**, dvě křídla po **1,00 m**, proti zhruba **1,73 m** staré mezeře na ose. Křídla se otevírají do předhradí mimo cestu. Horní podesta **0,90 × 0,90 m**; rameno je odsazeno od nominální osy nepravidelné západní zdi **0,46 m**, aby nezasáhlo do jejího líce.
- Stáje: dvě křídla po **0,70 m** ven. Dveře strážce **0,90 m** dovnitř na podestu **0,90 m**. Nášlap **0,23 m** (15 nášlapů, rameno mezi první a poslední hranou **3,45 m**), horní podesta **1,78 × 0,90 m**. Pro světlou výšku u stájových dveří počítá model s konstrukcí **0,15 m** pod hranou nášlapu a s terénem 007 jako podlahou; pro řez ověřit finální práh, schodnici a podlahu.
- Krb čítárny: těleso **1,50 × 0,90 m**, dva průduchy po **0,30 × 0,30 m** s **0,30 m** zdiva mezi nimi i okolo, ohniště **0,90 × 0,45 m**. Průduchy jsou v půdorysu značky tělesa nad řezem, ne zemní otvory.

## Reprodukce a kontrola

- [Vstupní otisk](b2/otisky-b2.txt) proti platnému dodatku po přejmenování Rychta; po obou krocích 9/9 včetně světlých a tmavých náhledů.
- [SHA-256](b2/hashe-v4.txt): dvakrát shodný běh jen s předhradím, dvakrát shodný běh s oběma moduly. [Excalidraw import](b2/native-b2.log) a [detail předhradí v Excalidraw](b2/native-detail-b2.png); české popisky a blízké napojení viz také [detail K2b](b2/detail-K2b.png).
- Z kořene: `~/.venvs/svicov/bin/python -B work/006-etapa-4/build/b2/overeni.py`, regrese `bash work/006-etapa-4/build/regrese-a.sh`.
- Generování z `maps/nastroje/`: `ETAPY=etapa4.py E4_MODULES=predhradi ~/.venvs/svicov/bin/python -B draw.py ../../work/007-hradby-teren/build/teren-c.excalidraw ../../work/006-etapa-4/build/b2/v4-b2.excalidraw`. Pro kontrolu obou modulů `E4_MODULES=jadro,predhradi` a jiný výstup v témže adresáři.

## Poznámky mastera po revizi b-1/b-2 (2. 12. 2026)
- Světlá výška stáje pod ramenem: builder 2,724 m, reviewer z vrstevnic ≥ ~2,4 m (rozdíl v odhadu podlahy ±0,3 m). Přijato, v K6 (řez D–D) a K2 detailu zapsat použitou kótu podlahy stáje a tloušťku schodnice (0,15 m).
- Střední pilíř vjezdu 0,44 m od okraje cesty: pilíř je ze v3 a z briefu a (míra 0,69 m u x ≈ 150 byla schválena v návrhu); není to nová chyba.
- Zub u G2: zbývá schod ≈ 0,1 m na styku podpory s pilířem; přijato jako vyhlazené.
