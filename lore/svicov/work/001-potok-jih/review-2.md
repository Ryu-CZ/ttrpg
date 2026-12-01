# 001 — nezávislé review, kolo 2

## Nálezy, od nejzávažnějšího

1. **[blocking] Oprava dna zasahuje do výslovně chráněného západního protějšího břehu mimo úzké koryto.** Místo: `maps/nastroje/jih.py:160–169` (`fill`, `far_height`), oba výsledné plány; `result.md`, oddíl „Oprava 1“. `fix-1.md`, bod 1, dovoluje upravit pouze úzké koryto do začátku dnešního břehu; bod 5 přikazuje přijatý protější břeh neměnit. Nový model ale dorovnává prohlubně i za `CH_W = 8`, prostřednictvím `CH_FILL = (36, 44)`. Nezávislé porovnání se stavem `pred-opravou-1/maps/nastroje` našlo na protější straně při y ≥ −430 **82 změněných bodů celočíselné mřížky mimo pás d < 8**. Například v bodě **(−111; −243)**, vzdáleném **8,067083 j. od osy**, vzrostl povrch z **−7,633594869** na **−7,104305993**, tedy o **0,529288876 kroku**. Bod leží uvnitř zobrazovaného ořezu; nejde jen o změnu mimo list. `result.md` toto zvýšení i širší severní zásah přiznává mezi odchylkami, ale úvod oddílu současně tvrdí, že bod 5 byl dodržen. Horní terasa od d ≥ 45 skutečně zůstává stejná, což však nesplňuje zákaz změny břehu. Původní hydraulické vady jsou opravené, ochrana rozsahu nikoli. **Nepřejímat kritéria 1/6 jako splněná:** omezit zásah na schválenou oblast, nebo vrátit konkrétní konflikt masterovi podle závěru `build-brief.md`; přiznaná odchylka sama není schválením.

2. **[minor] Podmíněná oprava popisků bran zůstala nedokončená.** Místo: oba plány, popisky „brána“ a „vnitřní brána“; `kontrola/v1-popisek-brana.png`, `v1-popisek-vnitrni-brana.png` a odpovídající snímky v2; `result.md`, „Oprava 1“, bod 3. Zvětšené cílové snímky ukazují hnědé vrstevnice procházející písmeny: např. koncovým „a“ v „brána“, u vnitřní brány přes „i“ a dále „n“ druhého řádku. Černé tahy textu jsou nad vrstevnicí, ale průnik je vidět uvnitř písmen i těsně kolem tahů. Nejde pouze o překryv obdélníků textu. Popisky jsou čitelné, proto jen `minor`; bod 3 v `fix-1.md` však výslovně ukládá při skutečném průniku čáry popisky posunout. Tvrzení „čára písmeny neprochází“ v předání neodpovídá vlastním snímkům. Dokončit drobný povolený posun a opravit stav kritéria 9. Stavební kresbu neměnit.

## Vypořádání review 1 a fix-1

| Požadavek opravy | Výsledek druhého kola |
|---|---|
| 1 — západní dno bez protispádu a nadhladinových míst, úzký rozsah | Hydraulická část opravena; rozsah nevyhovuje, nález 1 výše. |
| 2 — spojitost celé osy | Opraveno. Vlastní sken celé osy po nejvýše 0,5 j. (0,06 m), 2 738 stanic, čtyři posuny ±10⁻⁵ j. v souřadnicových směrech: největší rozdíl **3,874·10⁻⁶ kroku**, pod limitem 0,01. Prošel jsem také dodaný jemnější sken po 0,1 j. včetně vrcholů v 16 směrech; jeho postup odpovídá požadavku. |
| 3 — popisky výřezů a bran | `p-nadezd-t` je viditelný nad střechou, `t-p4-t` mimo čáru schodů. Tyto dvě původní vady opraveny. Brány: nález 2 výše. |
| 4 — zalomení řezu D bez změny měřítka | Opraveno. Podtitul i spodní vysvětlivky jsou celé viditelné; rozměry a měřítko grafu zůstaly zachované. |
| 5 — protější západní břeh neměnit | Nesplněno, nález 1. Nezaměňovat zachování horní terasy za zachování celého břehu. |

Vlastní sken zároveň dal maximální vzestup dna po proudu **4,44·10⁻¹⁵ kroku** a největší přesah povrchu osy nad referenční hladinu **2,31·10⁻¹⁴ kroku**: obojí pouze numerický šum. Dvě původní blokující hydraulické závady tedy neopakuji jako neopravené.

Reprodukce konkrétního bodu nálezu 1 z kořene projektu v prostředí `/home/tomt/.venvs/svicov/bin/python`:

```python
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, 'work/001-potok-jih/overeni')
from model import load, PREV
_, current, _ = load()
_, previous, _ = load(PREV + '/maps/nastroje')
p = (-111, -243)
print(current.nearest(p)[0], previous.H(p), current.H(p))
```

## Opětovná kontrola celého výsledku

Posuzoval jsem znovu `brief.md`, všech 14 kritérií `build-brief.md`, `review-1.md`, `fix-1.md` a celé předání včetně „Opravy 1“. Kontrola zahrnovala kód, aktuální JSON, původní baseline i stav před opravou, výsledné náhledy, řezy a dodané snímky cílového Excalidraw. Návrh ani generátor jsem neopravoval.

- **Ochrana a geometrie (1/2/4/5/6/9):** vlastní porovnání všech nete­rénních elementů proti stavu před opravou našlo ve v1 nulové změny; ve v2 pouze povolené změny y u `p-nadezd-t` a x u `t-p4-t`. Proti původní baseline je všech 177 prvků knihovního výřezu posunuto o +252 j.; výjimkou je povolený dodatečný posun jeho popisku o −3,25 j. po exportním zaokrouhlení. Věžová geometrie zůstává shodná, její popisek se posunul o +10 j. Původní dispozice, vnitřní cesta, most a jižní říční kresba nebyly opravou změněny. Dříve nezávisle naměřené rozměry mostu **13,999173 × 3,000490 m**, cesta G–Aₙ **23,408 m**, průměrný sklon **16,50 %** a maximum **20,63 %** proto mají stále stejnou geometrii; nejsou zde vydávány za nové měření. Nové vyhodnocení modelu neodhalilo jižní protispád. Rozsah západní opravy má nález 1.
- **Terén a řezy (3/6/7):** znovu zkontrolovány podélná návaznost, změny u západní osy, profil y = −140, oddělení terénu pod mostem od vozovky a doklady A–E. Horní terasa a jižní část od s = 16 se proti prvnímu kolu nemění; rozdíly v opravě se týkají západního dna a jeho okolí. Dno je nyní na západě vodorovné −7,104306, pod hladinou −7. Řezy označují pracovní výškový převod a nepředstírají známou konstrukci dna či mostu. Přiznané velké jihovýchodní dorovnání a vzdálené východní prohlubně zůstávají otevřenými modelovými volbami předání; oprava 1 je nově neschválila.
- **Texty, rozvržení a vizuály (8/9/13):** dravá řeka, úplná legenda osy, most, odtok a směrovka Voskovic jsou v obou verzích. Most i opěry, cesta, legenda a měřítka jsou čitelné. Snímky výřezů potvrzují opravu dvou původních vad; brány mají nález 2. Prohlédnuté cílové snímky a uložené kontrolní záznamy odpovídají aktuálním plánům. Vlastní novou relaci Excalidraw jsem nespouštěl; vizuální posouzení používá doložené cílové snímky i PNG, nikoli pouze přibližný render.
- **Formát (10):** aktuální JSON mají **445 / 931** prvků, unikátní ID, seřazené indexy bez koncové `0`, žádný vložený rastr; kresba a texty zůstávají editovatelné.
- **Regenerace a výstupy (11/12):** znovu skutečně spuštěno `bash work/001-potok-jih/overeni/overeni.sh`, návratový kód **0**. Původní tři režimy odpovídají baseline, nové v1/v2 regenerované dvakrát odpovídají odevzdaným. Vlastní bajtové porovnání potvrdilo obě pracovní Excalidraw kopie i PNG kopii v2. README uvádí aktuální úplné hashe: v1 `1931724783d373bc1c6666840d3bcf7f8c214b93adbb310fd02d8b04ad6efda5`, v2 `6e4cfa2b89aca52e3386d3de54ba00e961e4b87f36d10ba61ba31af84f803bdb`.
- **Předání (14):** druhé kolo je tímto doloženo, výsledek však není bez nálezů. Rozpor mezi označením ochrany za splněnou a přiznaným zásahem musí být vypořádán spolu s nálezem 1. Pouhé uvedení odchylky mezi „dočasnými volbami“ nenahrazuje rozhodnutí mastera.

Svislé metry a procenta sklonu používají pouze pracovní převod 1 výškový krok ≈ 1 m. Žádné nové historické, stavební ani kanonické vlastnosti toto review nezavádí.
