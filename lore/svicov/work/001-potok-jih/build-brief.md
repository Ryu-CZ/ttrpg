# 001 — stavební zadání: jižní řeka, vyšší most a terasa

30. 11. 2026 · designer → builder · **varianta A určená masterem**

## 1. Cíl a pravomoc

Regeneruj plány v1 a v2 s řekou obtékající Svícov z jihu a odtékající na jihovýchod, vyšším mostem na přímé cestě, rovnějším protějším břehem a šipkou „Voskovice“. Doplň související legendu, přesuň knihovní výřez a aktualizuj náhledy, pracovní kopie a dokumentaci generátoru.

**Přejímacím zadáním pro stavbu i review je tento `build-brief.md`.** Původní `brief.md` zadával návrhovou fázi; jeho varianty nyní uzavírá rozhodnutí mastera.

Platí poslední rozhodnutí v [DECISIONS.md](../DECISIONS.md): **varianta A, mostovka 0,00; výškový krok přibližně 1 m zůstává pracovní odhad**. Ostatní řešení podle [proposal.md](proposal.md), názorně [design-sketches.svg](design-sketches.svg). [research.md](research.md) poskytuje analogie a konvence; žádná z nich nedokládá přesnou výšku svícovského mostu. [ASSUMPTIONS.md](../ASSUMPTIONS.md) obsahuje původní předpoklady; volba A je nyní pokyn ke stavbě návrhu, nikoli potvrzení všech čísel jako kánonu. Varianty B/C nestavět.

Přečti projektové `AGENTS.md`, `README.md`, `LORE.md`, `CHARACTERS.md`, `ARCHITECTURE.md` a `maps/nastroje/README.md`. Při starším označení „potok“ se řiď novějším rozhodnutím o **dravé řece**.

**Výslovná výjimka pro v1/v2:** master povolil zpětné doplnění této společné situace do obou klíčových verzí. Toto zadání tedy opravňuje jejich regeneraci i přes obecné pravidlo buildera o zmrazených verzích. Uchovej původní stav a tagy; povolení se nevztahuje na jiné historické varianty.

**Builder neupravuje `ARCHITECTURE.md`, `LORE.md`, `NEXT_STEPS.md`, `CHARACTERS.md`, `work/DECISIONS.md` ani původní náčrt. Nedělá commit, push ani změny tagů.** Změny kánonu a verzování převezme master. Tmavé PNG náhledy jsou samostatný úkol 002; zde zachovej dosavadní styl náhledů.

## 2. Rozsah editací a výstupy

Povoleny jsou potřebné změny generátoru v `maps/nastroje/`, jeho README, níže vyjmenovaných výstupů a vlastní pracovní podklady v této složce. Doplň společnou geometrii či ověřovací skript, pokud je potřeba pro reprodukovatelnost. Výstupy neupravuj ručně.

Povinné cílové soubory od kořene projektu:

| Výstup | Obsah / vztah |
|---|---|
| `maps/svicov-plan-v1-jadro.excalidraw` | V1, etapa 0, nová společná situace |
| `maps/svicov-plan-v2-etapa1-2.excalidraw` | V2, včetně zachovaných etap 1–2 a obou výřezů |
| `maps/svicov-plan-v1-jadro-nahled.png` | Aktualizovaný náhled v1 |
| `maps/svicov-plan-v2-etapa1-2-nahled.png` | Aktualizovaný náhled v2 |
| `maps/svicov-tom-plan-teren.excalidraw` | Bajtově přesná kopie nové v1 |
| `maps/navrhy/svicov-zastavba-etapa1-2.excalidraw` | Bajtově přesná kopie nové v2 |
| `maps/navrhy/svicov-zastavba-etapa1-2-nahled.png` | Kopie nového náhledu v2 |
| `maps/nastroje/README.md` | Skutečné příkazy, nové parametry, popis situace a **úplné sha256** nových v1/v2 |
| `work/001-potok-jih/result.md` | Předání s výsledkem každého očíslovaného kritéria |

Pod `work/001-potok-jih/` ulož také měření, kontrolní řezy, přehled změněných oblastí a důkazy vizuální kontroly; jejich přesné cesty uveď v `result.md`. Zálohy vstupního stavu ukládej do projektu (např. vlastní `baseline/`) nebo je jednoznačně zajisti existujícím Gitem. Dočasné výstupy při generování mohou být v `/tmp`; **jediná záloha původního stavu tam být nesmí**. Nepřepisuj návrh ani soubory researchera.

## 3. Souřadnice, měřítko a společná data

Veškeré hodnoty níže jsou v **původních souřadnicích náčrtu před `SCALE=4`**. X roste k východu, Y k jihu, sever zůstává nahoře. Vodorovně 1 jednotka = **0,12 m**, svisle 1 krok ≈ **1 m pouze pro pracovní výpočty**. Číslo 0 mostovky je relativní úroveň modelu, nikoli nadmořská výška.

Terén, řeka, most a vnější cesta musí sdílet jednu číselnou geometrii. Ulož finální říční osu a potřebné hodnoty tak, aby je `etapa0.py` načetla z téhož zdroje, který použil terén; nevytvářej druhou souřadnicovou verzi pro kresbu. Řez a měření musí používat stejnou geometrii jako plány. V2 dále vychází z etapy 0, nikoli z ručně upravené v1.

Nový jižní režim odliš explicitní volbou generátoru, například `south=1`, s výchozím vypnutým stavem. Název a konečné příkazy zapiš do README. **Režim bez nové volby má zachovat dosavadní výsledky**, včetně původního výchozího režimu bez `ETAPY`. Novou legendu a přesun výřezu proto nezaváděj bezpodmínečně do všech historických režimů.

### Řeka

Zachovej dnešní trasovanou západní osu, včetně zákrutů, až po **J0 = (−74,9; 190)**. Zruš pouze pokračování odtud na západ. Při jiných parametrech nenutně nezaměňuj trasování západní paty svahu za pevný seznam; tento číselný návrh platí pro současné parametry plánu.

| Bod | X | Y |
|---|---:|---:|
| J0 | −74,9 | 190 |
| J1 | −58 | 222 |
| J2 | −30 | 251 |
| J3 | 0 | 278 |
| J4 | 60 | 301,43456 |
| B | 131,44882 | 320 |
| J6 | 215 | 341,71015 |
| J7 | 300 | 385 |
| J8 | 420 | 460 |

Jižní oblouky šetrně zaobli; **B zůstane pevný** a tečna u B bude ve směru J4–J6. Západní osu znovu nevyhlazuj. Finální osu použij i pro vzdálenostní model a kresbu; odstraň její nezávislé druhé vyhlazení v `etapa0.py`. Případný rozdíl proti starému čistě grafickému vyhlazení západní čáry dolož, nikoli změnou západní rokle.

Západní referenční hladina zůstává **−7**. Na novém úseku `z_r(s) = −7 − 0,001 s`, kde s je délka **finální** osy od J0 v jednotkách náčrtu. Orientační kontrola před zaoblením: u B asi −7,255, u J8 −7,578. Použij skutečně přeměřenou délku, ne natvrdo zapsané orientační výsledky. Šum terénu nesmí zdvihnout osu koryta do protispádu. Neztotožňuj referenční hladinu s doloženým povodňovým stavem ani s přesně navrženým dnem.

### Most a vnější cesta — pouze A

- Střed **B = (131,44882; 320)**, směr mostu k vesnici `u = (−0,2514910813; +0,9678596159)`.
- Mostovka: **14 m × 3 m** = délka 116,66667 jednotky, šířka 25 jednotek; úroveň **0,00**. Obdélník odvoď z B, u a kolmého vektoru.
- Hradní konec **Aₙ = (146,11913; 263,54152)**, vesnický konec **Aᵥ = (116,77851; 376,45848)**. Most kříží řeku kolmo.
- Hradní přístup: přímá osa od **G = (195,4; 74,8)** k Aₙ. Vnitřní `ROAD` od G směrem do hradu zachovej. Vnější úsek z náčrtu `JyG4CKFoosnM7-KCvsXS0` vynech z výstupu, pokud jej nahrazuje nová společná kresba, aby cesta nebyla zdvojená. Zdrojový náčrt neměň.
- Výšku vozovky napoj z dosavadní výšky u G, orientačně +3,862, na mostovku 0,00: souvisle, bez schodu a bez lokálního výstupu směrem od brány. Délka G–Aₙ je asi **23,408 m**, průměrný sestup při pracovním svislém převodu asi **16,5 %**. Místní sklon změř; toto číslo není zárukou sjízdnosti libovolným vozem.
- Za Aᵥ pokračuj k **(98; 448)**. Terasa u opěry má úroveň **0,00**, navazující cesta je rovná nebo mírně klesá směrem do vesnice.
- Mostovka je **samostatná výška nad roklí**. Nevytvářej v řece zemní hráz zvednutím `H()` na výšku vozovky. Dno pod mostem musí zůstat průchozí pro tok.
- 14 × 3 m jsou rozměry návrhu kresby; materiál, stáří, založení, nosníky a jejich výška jsou neurčené. Nezaváděj bez zadání konstrukční detail ani novou historii.

## 4. Terén

Nový terén upravuje jižní konec hřbetu, jižní údolní dno a **protější břeh**: západně od západní řeky a jižně od jižního oblouku. Na protější straně odděl místní strmý břeh a rovnější vyvýšenou terasu. Návrhový přechod k terase je přibližně **30–50 jednotek** od osy; skutečná šířka vody tím není určena. U horní plochy mířit na malé sklony řádově **1–3 %** při pracovním svislém převodu; rovné části jsou přípustné. V této ploše potlač takový šum, který by znovu vytvořil husté nepravidelné vrstevnice a velké lokální sklony. Přesný hladký přechod je implementační volba v těchto mezích; nepřidávej pole ani domy.

Původní neomezené `kfar=0.2` není profil horní terasy. Současný model má navíc jižní místa pod budoucí hladinou, např. bez říčního zářezu `H(0,295) ≈ −9,99`, `H(300,370) ≈ −16,82`. Samotné seříznutí pomocí `min(H, profil_břehu)` nestačí. Přemodeluj místní dno a břehy tak, aby vedle vody nevznikaly nevysvětlené suché jámy pod hladinou. Přechody nesmějí vytvořit zlom/švovou hráz. Jde o opravu modelu krajiny, nikoli údaj o historické navážce.

Zachovej dosavadní `H()` u hradu, studny, bran, zahrady a vnitřní cesty, stejně jako západní hradní sráz a tamní rokli. Protější západní břeh se naopak měnit má. Oblast zásahu vymez explicitně a zaznamenej ji do měření; změny na hradní straně omez na nutné jižní napojení a vnější přístup. Kontroluj zachovaný západní profil na **y = −140** proti baseline, nikoli jen podle vzhledu vrstevnic.

Severní a západní rozsah mřížky zachovej, jižní rozšiř do **Y1 = 500**. Doplň jižní část ořezu vrstevnic; stará elipsa končí na y = 340. Zachovej ořez nezměněných severních a západních částí a ponech viditelný terén kolem J8. Při potřebě jiného nejnižšího vykreslovaného levelu jej zapiš do příkazů a README; nepřepočítávej měřítko hradu.

## 5. Kresba a rozvržení

**Řeka:** jedna modrá osa `#1971c2`, dosavadní nominální tloušťka 3 před závěrečným `SCALE`. Odstraň starý obdélníkový ořez v `etapa0.py`, který omezuje řeku na x ≤ 60 a y ≤ 229. Na mapě přesný text **„dravá řeka“**; v legendě **„dravá řeka — schematická osa, šířka nezobrazena“**. Přidej drobnou šipku odtoku na jihovýchodním pokračování a její vysvětlení. Řeka nemá vlastní nové jméno.

**Most:** dvě tmavé podélné hrany mostovky, naznačené konce/opěry a popisek **„most“**. Voda pod mostovkou je graficky maskovaná, po obou stranách musí zůstat zřejmé pokračování. Zelená osa cesty prochází středem mostu. Značku mostu doplň do legendy; nepoužívej fázové šrafování, které by naznačovalo neurčený materiál nebo stavební etapu.

**Voskovice:** zelená `#2f9e44`, stejný font jako ostatní popisky. Otevřený hrot po cestě přibližně **(109; 406) → (98; 448)**; nápis **„Voskovice“** přibližně **(28; 424)**, velikost 7 před `SCALE`. Nápis můžeš drobně posunout kvůli čitelnosti, význam a poloha za mostem se nemění. Odliš směrovku vesnice od modré šipky toku. Nevkládej do světa fyzický silniční ukazatel.

**Legenda v obou verzích:** společná kotva **(LX; LY) = (−200; 565)**, nadpis y = 537. Hlavní měřítko 10 m pod posledním řádkem. Celou legendu, řádky `EXTRA_LEGEND` i `FINISH_PLAN()` odvoď od jedné kotvy; odstraň jejich vzájemně nezávislé pevné souřadnice pro nový režim. Počítej s obálkou přibližně do y = 730; texty nesmějí být oříznuté ani se překrývat. Neuváděj výškový krok v metrech jako potvrzený údaj.

**V2, knihovní výřez:** celý přesun o **(+252; 0)**; rám z (213; 112)–(590; 382) na **(465; 112)–(842; 382)**. Totéž posunutí patří půdorysu patra, zdivu ve výřezu, pohledu zvenčí, rámu, textům i jeho 5m měřítku a ořezové masce `FOOTPRINT`. Nejde pouze o přesun rámečku. Vnitřní geometrii, natočení 28°, strany a měřítko zachovej. Výřez věže zůstává na **(410; −472)–(676; 100)** včetně svého měřítka. Hlavní půdorys i severka zůstávají na místě. V1 neobdrží stavby ani výřezy v2.

## 6. Chráněné části a baseline

Před editací ulož manifest úplných hashů a potřebné výchozí soubory. Návrh zjistil tyto hashe; případnou souběžnou odchylku nejprve rozliš od vlastní změny a zachovej cizí práci:

```text
maps/svicov-plan-v1-jadro.excalidraw
5fa2cb8d463c62f68bcc9c0a0f839f1636c56763a2bc5fe6fe1d4370bcc6b5dc
maps/svicov-plan-v2-etapa1-2.excalidraw
cbf448f3ccbc8948d0381ec2379ad9c999994d05a66a907902ad6a0e591b728a
maps/svicov-tom-plan.excalidraw
a99485a796457b85d5dd8d4035a4ea156c882de349a1abdf6915db202aa6b2c3
```

Chráněná geometrie: veškeré zdivo a jeho fáze, průchody bran, věž B, studna, zahrada a její skalní hrana, stáje, vnitřní cesta, kuchyně, dílna, knihovna, věžička, schody, ochoz, rumpál a prevét. Geometricky zachovej také oba výřezy v2; jediná výjimka je popsaný **celkový posun knihovního výřezu**. U hlavního plánu není povolena změna polohy, rozměrů ani proporcí těchto prvků kvůli tomu, aby se vešly anotace. Zachovej stávající dveře, okna, klenby, druhy výplní a popis stavebních etap.

Původní `maps/svicov-tom-plan.excalidraw`, historické varianty, PDF, výzkumné podklady a tagy jsou chráněné celé. Aktualizované výstupy v1/v2 mohou mít jiné indexy elementů; to samo není změna zdiva. Porovnej skutečnou geometrii, styly a relevantní texty, ne jen pořadí elementů či počet vrstevnic.

Před úpravou zaznamenej také plný hash výstupu **dosavadního výchozího generování bez nové jižní volby a bez `ETAPY`**, který README nyní zkracuje na `62e0f5e0…`. Po úpravě musí vyjít stejně. Vedle toho zachovej a ověř dosavadní režimy současných v1/v2 bez jižní volby. Na nové varianty se vztahuje povolená změna hashů.

## 7. Přejímací kritéria

Do `result.md` zkopíruj tento seznam s čísly a označ každý bod **splněno / nesplněno / neověřeno**, s odkazem na konkrétní důkaz. Nesplněný bod nepřeznačuj na hotový jen proto, že vypadá správně náhled. Tolerance níže slouží numerické kontrole exportu, nejsou další kánon.

1. **Rozsah a ochrana.** Dolož před/po hashe chráněných zdrojových a textových souborů a srovnání geometrie/stylů chráněných prvků obou verzí. Vnitřní cesta a průchody bran jsou průchozí. Žádné tajemství, pole, dům ani nová osobnost/historie nebyly přidány; nevznikl commit, push nebo změna tagu.
2. **Společná osa řeky.** Dolož zachovaný západní seznam bodů do J0 a novou finální osu s jižním obtékáním a výstupem k J8. B leží na ose do **0,02 jednotky**. Terén, kresba, most a měření vycházejí ze stejných dat, bez druhého nezávislého vyhlazení. Výstup v1/v2 má shodnou společnou říční geometrii.
3. **Hladina a dno.** Vyreportuj délku jižní osy v jednotkách i metrech, hladinu u J0/B/J8 a podélný profil. Referenční hladina nikde nestoupá, model osy netvoří šumové hrázky a pod mostem není zemní výplň k úrovni mostovky. Výšku mostovky nad referenční vodou označ jako pracovní odhad; neurčenou konstrukční výšku nebo povodňovou rezervu nenahrazuj odhadem z fotografie.
4. **Most.** Změř střed, konce, kolmost k řece, rozměry 14 × 3 m a úroveň 0,00; souřadnicová odchylka nejvýše **0,02 jednotky**, rozměry do **0,01 m** po exportu. Reportuj pracovní výšku mostovka–hladina u B (očekávaně přibližně 7,26 m). Obě opěry navazují na terén/cestu; průjezdná osa se neláme ani nekončí v mezeře.
5. **Skutečně kreslená cesta.** Změř délku, výškový rozdíl, průměrný a maximální lokální sklon G–Aₙ a výškový profil přes most až za Aᵥ. Použij vzorkování nejvýše po **0,5 m** a zvlášť všechny spoje; ukaž, kde bylo lokální maximum počítáno. Při postupu od brány není lokální výstup a na napojeních není výškový schod; numerický šum do **10⁻⁶ kroku** je přípustný. Nad mostem použij výšku vozovky, nikoli terén pod ní. Průměr očekávej asi 16,5 %, ne automatické splnění podle starého `PATH`.
6. **Terasa a zachovaný svah.** Reportuj vymezení upraveného území, výšku u Aᵥ, plošný rozsah zkontrolované souvislé horní terasy a její sklony (min/medián/max, s uvedeným krokem měření). Horní plocha má malé sklony cílené na 1–3 %, rovné úseky jsou přípustné; přechodový břeh vykazuj zvlášť. Překročení cíle na horní ploše vysvětli a oprav, pokud popírá rovnější terén. Západní hradní profil na y = −140 a výšky u chráněného areálu porovnej s baseline; odchylka mimo povolenou oblast nejvýše **10⁻⁶ kroku**. Zkontroluj jižní suché prohlubně pod hladinou a spojitost u J0.
7. **Kontrolní řezy.** Ulož číselné profily a čitelné obrázky pro západní rokli y = −140, jižní břeh u J3, osu cesty G–Aₙ–B–Aᵥ–pokračování a příčný profil horní terasy. Označ polohu řezů a odliš povrch, referenční hladinu a mostovku. Dno/konstrukci, které model skutečně neurčuje, nepředstírej jako změřené. Svislé metry jsou výslovně podmíněné pracovním převodem.
8. **Texty a značky.** V obou cílových plánech jsou „dravá řeka“, úplná nová legenda vody, „most“, šipka odtoku a šipka „Voskovice“ za mostem. Nezůstalo staré označení „dravý potok“ na mapě ani v legendě. Most je čitelně nad vodou a nové značky vysvětluje legenda. Materiál ani stáří mostu nejsou přidány.
9. **Rozvržení a shoda pohledů.** Ověř nové rozměry mřížky a jižního ořezu, kotvu legendy (−200; 565), volný prostor kolem řeky/cesty a úplný posun knihovního výřezu (+252; 0). Po odečtení posunu je jeho geometrie i popis shodný s baseline; věžový výřez je geometricky beze změny. Nikde není nový obsah zakryt maskou nebo rámem, žádná popiska nekoliduje s obsahem. Hlavní 10m a obě 5m měřítka odpovídají 0,12 m/jednotku a `SCALE=4`; natočení a strany pohledů zůstaly zachované.
10. **Formát Excalidraw.** Oba JSON soubory lze načíst, IDs jsou unikátní, indexy seřazené a platné bez koncového `0`. Šrafy jsou skutečné segmenty; nevznikají chybné výplně s dírami. Zachovány jsou potřebné skupiny a editovatelnost; výstup není vložený rastrový obraz.
11. **Zpětná kompatibilita a determinismus.** Původní výchozí režim i dosavadní režimy v1/v2 bez nové volby reprodukují zaznamenanou baseline. Poté regeneruj nové v1/v2 **dvakrát** do samostatných cest; příslušné úplné sha256 se navzájem shodují a odpovídají odevzdaným souborům. Toto je kontrola nové reprodukovatelnosti; nové hashe nemusí odpovídat starým povoleně změněným v1/v2.
12. **Výstupy a README.** Všechny soubory z oddílu 2 existují. Pracovní Excalidraw kopie jsou bajtově shodné s příslušnou novou verzí a PNG kopie v `maps/navrhy/` s náhledem v2. README má úplné nové hashe v1/v2, funkční konečné příkazy, popis nové řeky/mostu/terasy, přesunu legendy a výřezu a meze výškového odhadu. Uveď skutečně použité prostředí a parametry; tagy zůstaly beze změny.
13. **Vizuální a cílová kontrola.** Otevři oba nové plány přímo v **Excalidraw** a prohlédni celý list i detaily J0, jižního oblouku, mostu a obou opěr, cesty za mostem, šipky Voskovic, legendy/měřítek a přesunutého výřezu. Porovnej nové PNG s cílovým zobrazením; `render.py` je přibližný. Ulož doklad kontroly s uvedením nástroje a oblastí. Při nedostupnosti cílového nástroje označ tento bod **neověřeno** a předej masterovi k dokončení; samotný SVG render není splnění této podmínky.
14. **Předání.** `result.md` uvádí změněné a výstupní cesty, konečné příkazy, skutečná měření s jednotkami, hashe, výsledek všech bodů, známé problémy a případné odchylky vyžadující rozhodnutí designéra/mastera. Výsledek předej ke dvěma kolům nezávislého review podle workshopu. Review nezastupuje vlastní kontrolu buildera; nedeklaruj je jako dokončené bez příslušných `review-K.md`.

## 8. Doporučený postup

1. Zachyť baseline včetně plných hashů a původních příkazů. Ověř, že původní režimy vůbec reprodukují uložené verze, než jejich případný rozpor připíšeš své změně.
2. Zaveď nový režim a jednu společnou geometrii. Nejprve proveď terén, most, vnější cestu a legendu na v1. Prohlédni celek a zvětšené změněné oblasti a zkontroluj profily.
3. Teprve potom generuj v2, přesuň celý knihovní výřez a proveď ochranné porovnání. Neřeš kolize přesunem hradu nebo změnou rozměrů staveb.
4. Dokonči regresi, cílovou kontrolu, náhledy a kopie. Aktualizuj README až podle skutečných finálních výstupů, ověř jejich determinismus a napiš `result.md`.

Při běžné implementační volbě použij nejjednodušší řešení splňující tento brief. Pokud k dosažení výsledku potřebuješ změnit určenou trasu, výšku mostu, chráněnou geometrii či rozvržení nad rámec drobného posunu popisků, zaznamenej konkrétní rozpor a vrať jej designérovi/masterovi; nevymýšlej další variantu ani nežádej uživatele o již udělené povolení.
