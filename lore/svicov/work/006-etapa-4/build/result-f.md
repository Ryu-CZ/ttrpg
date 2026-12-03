# 006 f — vnitřní schodiště do knih

- F0: výchozí půdorys a seznam ID v `f/pred.excalidraw` a `f/pred-id.txt`, terén `teren-s`; žádná rušená jména mimo oba povolené moduly. Otisk v1–v3: ano (9/9).
- F1: S1 a přeložený svod odstraněny, původní svod a kuchyňské schody zachovány. Otisk v1–v3: ano (9/9).
- F2: šachta Š1, nový průraz a značka schodů v přízemí. Otisk v1–v3: ano (9/9).
- F3: v patře oba otvory, zábradlí a poklop; výchozí dispoziční příčky zůstaly. Otisk v1–v3: ano (9/9).
- F4: finální [půdorys](f/po.excalidraw), [detail přízemí](f/detail-prizemi.png) a [detail patra](f/detail-patro.png); Excalidraw načetl všech 6 732 prvků ([log](f/native.log)). Otisk v1–v3: ano (9/9, [exit 0](f/regrese-F4.log)).

## Měření

| Kontrola | Výsledek |
|---|---|
| Š1 | JZ roh z průsečíku líců SK_IN (118,440; −174,849) j.; světlé strany 1,78 × 1,78 m, nové zdi 0,30 m v ose protější strany (kolmo 0,298 m). |
| K sousedním otvorům | 0,334 m k dvorním dveřím skladu a 0,255 m k dveřím v K3, mezi skutečnými otvory ve zdivu a vnějším lícem šachty. Průnik s MAIN, G1, G2, kuchyňskými schody: 0 m². Kontrola patra: 0 z 527 vrcholů za hradbou. |
| Dveře Š1 | 0,80 m, ven. Celý sektor otevírání je 3,60 m od kliky a 3,66 m od nominální obruby; bez průniku s odtokem včetně popisku. |
| Práh a podchod Š1 | −0,2529 m od Z_REF, odběr těsně před prahem (112,579; −182,849) j. Terén `teren-s.excalidraw`: bod leží mimo severní dlaždici 008, takže jako u D–D platí bilineární odečet z `work/007-hradby-teren/build/mrizka-b-po.npy` vztažený k Z_REF = 11,9044 m z terénu 008. 21 výšek po 0,1930 m; po 12 výškách 2,316 m, po odečtu 0,20 m na konstrukci 2,116 m světlých. |
| Sklad | 37,45 − 4,30 = **33,15 m²**. |
| Knihy nad skladem | **44,09 m²** bez plného otvoru 3,15 m². Základ před odečtením je 47,24 m²: po zrušení S1 se vrací 0,32 m² oproti původním 46,92 m². |
| Chodba a ložnice | Chodba 17,20 m² hrubé / **15,94 m²** bez otvoru; ložnice **54,66 m²**. |
| Kuchyňský otvor | **1,40 × 0,90 m**, 1,26 m². Od líce K3: podchod konzervativně 3,45 − (3,80 − 1,40 × tan 60°) = **2,075 m**. |

[Měření a kompletní rozdíl ID](f/overeni.log): 81 odebraných, 54 nových, 34 upravených mimo indexy. Mimo vyjmenované rodiny ID jen automatické dělení líce a přečíslování šraf těla `etapa3-sklad` v důsledku průrazu (jeden líc navíc, jedna šrafa méně), zkrácení názvů místností na „knihy“ a posun popisku požární zdi mimo nový otvor. Čtyři obnovené prvky svodu shodné s v3 mimo pořadové indexy. Běhy `jadro`, `jadro,jadro_patro` i výchozí sestava bez duplicit. Dva plné běhy shodné po bajtech ([SHA-256](f/sha256.txt)).

## Nové předpoklady

- Strana 1,78 m je nejmenší nutné zmenšení na celé centimetry: při 1,80 m vychází u dveří K3 jen 0,235 m. Závěs na severním ostění 0,25 m za vnějším lícem ponechá průraz ve středu a uvolní popisek svodu; plné okované dveře jsou v půdorysu běžným symbolem křídla.
- Pro kontrolu podchodu Š1 se uvažuje tloušťka stupně/jeho nosné části 0,20 m; návrh snese nejvýš 0,316 m. Dolní kresba ukazuje jednu otáčku bez překreslení paprsků, horní posledních šest. Historický vzor pro tuto vnitřní šachtu není ověřený.
- Kuchyňský poklop je zavěšený na západní straně, boční výstup šířky 0,80 m je na východě u hlavice.

## Návaznosti mimo f

- **C–C** a **D–D**: moduly nemají přímý odkaz na rušená jména. Výšky podlahy a podhledu zůstávají; řezy v jejich současných rovinách šachtou neprocházejí. Případné doplnění nového přístupu patří do samostatného řezu.
- **T1**: napojení z knih na +7,0, jeho schody a dveřní geometrie zůstaly; změnil se přístup z nádvoří na +3,8.
- **K8b**, pohled z nádvoří: místo původně předpokládané věžičky patří do pohledu dveře ve fasádě skladu a původní vyústění svodu. K9 má odstranit pracovní poznámky. Tyto výřezy ani publikovaný v4 nebyly přepisovány; bez commitu.
