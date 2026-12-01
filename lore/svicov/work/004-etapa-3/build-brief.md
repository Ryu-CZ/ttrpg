Builder: claude sonnet, effort high — provázaná geometrie půdorysů, podpor, řezů a průchodů

# Etapa 3 · zadání pro buildera

Začni až po dokončení 003 a 002 a předání obou voleb masterem. V [návrhu](proposal.md) je doporučena **Přijímna** a **otevřené podloubí**. Kresli jednu vybranou podobu. Červené čáry v [uživatelově skice](uzivatel-vize-etapa3.png) vymezují záměr a přibližné obrysy. Přesné napojení odvoď z výchozích těles generátoru. Rozměry níže patří do pracovního návrhu. V souřadnicích zdroje je jednotka 0,12 m, plátno Excalidraw používá čtyřnásobek. Výšky staveb jsou v metrech vůči referenci nádvoří ve výřezech výchozí mapy.

## TEĎ: jen oddíl 6 „Společná kontrola a předání“ (master, 1. 12. 2026) — oddíl 5b přijat (commit 0f91615)

Jen měř a zapisuj. Geometrii v `maps/nastroje/etapa3.py` neměň (výjimka: čistě kosmetická oprava popisku, pokud překrývá jiný text; zapiš ji). v1, v2 a `etapy_zastavby.py` beze změny. Konkrétně:
1. **Průchody ve dvoře (m, s místem), v3 proti v2:** nejužší světlá šířka na trase od vnitřní brány ke studni, kolem studny (manipulační prostor), ke vstupu do věže, ke schodům na ochoz, k Přijímně, kolem skladu a dílny, podloubím SZ křídla. Započítej otevřená dveřní křídla do dvora, pokud nějaká jsou. Tabulka: místo, v2, v3, rozdíl. Pod 1,5 m = nález.
2. **Kolize v půdorysu:** nové stavby, pilíře, podpory a zesílení proti stopě cesty, studni, průchodům obou bran a sobě navzájem (překryv polygonů, plocha m²). Překryv 0 = OK.
3. **Odtok:** podle rozhodnutí uživatele bez ověřování po terénu. Jen vyjmenuj každou střechu etap 3 a směr jejího spádu (do dvora / jinam) a zda okap míří na práh nebo dveře. Nic nekresli.
4. **Reprodukovatelnost:** vygeneruj v3 dvakrát do dočasného adresáře a porovnej sha256 (excalidraw i PNG). Ověř hashe v1, v2 a jejich PNG proti README. Ověř, že `kontrola/oddil-*/` měřicí skripty, které jdou spustit, dávají stejné hodnoty jako v `result.md`; nefunkční jen vyjmenuj (např. `oddil-5a/mereni.py`).
5. **Čitelnost:** výřezy PNG do `kontrola/oddil-6/`: celá mapa, dvůr (brána–studna–věž), všechna okénka řezů/pohledů zvlášť. Zapiš překryvy textů a čar (kde, co).
6. **Veřejnost mapy:** vypiš všechny popisky v3 a označ ty, které prozrazují DM tajemství (Ramon, zakázaný archiv) nebo neveřejné prostory. Nic nemaž, jen zapiš.
7. Do `result.md` oddíl „6. Společná kontrola“: pracovní volby (Přijímna, otevřené podloubí, most A — čeká na uživatele), příkaz generování a vstupy, hashe, tabulky z bodů 1–2, odtok, reprodukovatelnost, nálezy čitelnosti, popisky, seznam otevřených předpokladů o uložení a založení (z oddílů 4a–5b). Skonči.

Bez jemného ladění. Max ~30 minut. Při nejasnosti `returned.md` a konec. Necommituj.

## Pokyn mastera (1. 12. 2026)

- Builder dělá vždy jen jeden oddíl podle sekce **TEĎ**, kterou master připíše nahoru. Po každém oddílu skončí; master zkontroluje náhled a commitne.
- Volby uživatele zatím chybí. Oddíly 0–2 na nich nezávisí. Pro 3 a 5 platí pracovně doporučení designera (Přijímna, otevřené podloubí), dokud uživatel nerozhodne.
- Odtok jen hrubě: jedna šipka spádu a místo vyústění. Žádné ověřování po terénu 003, žádné značky pásů (uživatel, 1. 12. 2026: bez detailu odtoku).

## 0. Založení v3

Přidej režim etapy 3 do `maps/nastroje`, ideálně `ETAPY=etapa3.py` nad `etapy_vez.py`. Použij schválený terén a vstupní soubory úkolu 003 a render z 002 podle aktuálního README. Nejprve vytvoř dočasný výstup v3 s výchozí geometrií v2. Zaznamenej hodnoty nebo otisky pro v1, v2 s náhledy, vizi uživatele a vstupní terén. Pro další kontroly použij výchozí polygony hradby a věže, průchody obou bran, studnu, stopu cesty a vrstevnice. Při překrytí vrstvy stavbou lze změnit její viditelnost pod novou stopou.

**Kontrola.** V novém režimu před přidáním staveb souhlasí polohy, půdorysy a výšky s v2. Staré režimy se stejnými vstupy dávají shodné výsledky. Výchozí generování, přečtení výchozích těles a všechny pozdější kroky lze spustit po jednotlivých částech například přes kontrolní výstup do dočasného adresáře.

## 1. Kuchyně a sklad

- Prodloužení kuchyně odvoď od `KWL`, `KIT_OUT`, `KIT_IN`, se zdí u zahrady `GW_A→GW_B`. Orientační body nového severního čela ze skici jsou `(113, -176)` na dvorní a `(165, -165)` na zahradní straně. Ponech dnešní dveře a jejich ostění včetně `GARDEN_DOOR`. Nové okno do prodloužení a dveře do skladu vyřež jen v příslušném novém zdivu.
- Sklad naváže za tímto čelem a končí u osamělé zdi u vnitřní brány. Dvorní hrana ze skici zhruba směřuje k `(117, -229)`. Severní konec určí skutečný obrys osamělé zdi, průchod od brány a stávající zahradní hradba. U konce `GW_B` se řiď obrysem a průchody výchozí mapy. Ze dvora zakresli vlastní vstup a vysoký větrací otvor. Stávající ohniště odděl od zásob pevným zdivem prodloužené kuchyně.
- Odtok obou střech ukaž jednou šipkou spádu a vyústěním na straně dvora. Drž vodu mimo střechy u hradby, prahy a průchod. Pás pod okapem zobraz značkou odtoku podle terénu 003.

**Kontrola.** Kuchyně narostla jen k severu a obslouží sklad. Vstupy z dvora, do zahrady a mezi kuchyní a skladem fungují v půdorysu včetně otevírání dveří. Stopa skladu a manipulační prostor končí před chráněným průchodem brány.

## 2. Igorova dílna

- Vycházej z `WORKSHOP` a osy `front` dřevěné čelní stěny. Tu nahraď plným kamenným zdivem s dveřmi na místě dnešního přístupu. Udrž stávající uzavíratelný spoj s kuchyní, athanor, ohniště a společný komín. Nový vysoký okenní otvor umísti do stěny k nádvoří. Přisazení k věži a hradbě ukaž stykem půdorysů, střecha stojí na vlastních nových podporách a spáduje do dvora.

**Kontrola.** Vyznač v detailu místo původního komína a cestu z obou dveří k pracovní ploše. Zeď má čitelný kamenný obrys, nové okno je ve dvorní stěně a vyústění vody leží bokem od venkovních dveří. Věž a hradba mají původní geometrii.

## 3. Vstupní dům

- Přisaď přízemní dům k líci hradby na úseku od podesty ke věži, ve směru generátorové úsečky `_ga0→_ga1` u `GALLERY`. Použij přibližnou hloubku 3 m a odvoď délku od volného místa pro podestu a oddělený poslední úsek ochozu. Zakresli schody podle `STAIR` a vstup do domu ze dvora. Dům má vlastní nosnou stěnu nebo podpory těsně u hradby. Pultovou střechu skloň do dvora a vodu vyveď k boku mimo vstup.
- Ve výškovém výřezu ověř podchod a odstup od dřevěného ochozu a od dveří hlavní věže na +7 m. Prověř zejména konec nejblíž věži a prostor pod podestou. Jestliže střecha nabízí nášlap k ochozu nebo ke dveřím, zkrať ji či přesuň začátek domu v rámci téhož úseku a znovu prověř volnou mezeru. Zobraz dům jako samostatnou nízkou stavbu, ani jeho krov, ani jeho zdivo neslouží jako podpora odnímatelného úseku.

**Kontrola.** Ve výřezu jsou čitelné dvě trasy, ze dvora do domu a po původních schodech a ochozu ke dveřím věže. Změř výškový rozdíl střechy k ochozu a vodorovný odstup domu od posledního úseku. Pohled na příchozího a přístup ke schodům, jižnímu vstupu knihovny a štítovému oknu jsou volné.

## 4. Patro a pilíře hlavní knihovny

- Pracuj v knihovním systému `P(u,v)`. Nástavbu odsaď od líce spodní konstrukce na obou stranách i od jižního štítu. Začni s ústupem přibližně 0,7 m od dvorního líce a 0,4 m od západního líce, v obou případech směrem dovnitř. Navrhni tloušťku horní zdi v mezích průběžného uložení. Výchozí podlaha +8,6 m, spodek podlahy a trámová kapsa mimo hrot dnešních oken na +7,9 m. V sále pod nástavbou zobraz stávající okna, v novém patře samostatnou řadu menších lomených oken mezi pilíři.
- Dvorní pilíře umísti nad `BAYS[1:-1]`. Západní osy vytyč v plných meziokenních úsecích `WIN_U` s první pracovní osou u `u=34`. Paty dvorních pilířů ulož na stávající korunu knihovní zdi, západní na stávající korunu ve snížení hradby. Každé patě zakresli příložku nebo rozšíření nosné stěny bezprostředně pod ní a sleduj plný svislý průřez pod ní k založení. Západní patu vyznač od nižší koruny až k horní stěně. Pro mezilehlé části zdi ukaž průběžné uložení. Příložku i trámové uložení drž mimo prořezané špalety, dveře a vrchol klenby.
- V půdorysu zakresli stopu zesílení v dotčené úrovni. Ve výřezu nástavby vyznač ustoupený plášť, osy pilířů, okna a vstup z věžičky. Příčným řezem ukaž obě paty, bezprostřední zesílení, uložení pláště i výšky a připoj venkovní pohled s návazností střechy na věžičku. Západní spád sedlové střechy zachyť a veď podél styku ven na ověřený spád dvora.

**Kontrola.** Zapiš souřadnice a rozteče po stranách a u každé osy dolož plnou šířku uložení paty a odstup od nejbližšího otvoru včetně vnitřní špalety. Porovnej všechny úrovně v půdorysu, výřezu, řezu a pohledu. Jestliže osa vychází nad otvor, posuň ji uvnitř plného pole a uprav i příložku. Tam, kde chybí podklad o založení nebo šířce nosné koruny, popiš přesnou podmínku k ověření. Před změnou hradby, starého ostění nebo klenby předej kolizi masterovi.

## 5. Severozápadní křídlo

- Od `TUR_C` sleduj líc hradby ve směru `NWD` až ke krajnímu severozápadnímu cípu označenému ve vizi. Vnitřní obrys směrem k nádvoří odvoď z červené linie přibližně mezi `(22, -216)` a `(102, -298)`, skutečný konec z výchozího lomu hradby a vize. Podlaha je pracovně kolem +7 m. Spoj ji krátkou podestou se schodišťovou věžičkou a zakresli uzamykatelný vstup z nové strany. Ochoz hradby ponech jako souvislou obrannou trasu. Pokud koruna nemá místo na jeho šířku a uložení křídla, použij podle návrhu souvislou vnitřní podporu vedle ní s vlastním založením.
- Pod křídlem zakresli vybranou variantu přízemí. U podloubí ukaž skutečné půdorysné patky pilířů, volná pole a arkády v pohledu. U plného spodku zakresli procházející otvor u věžičky s volným výstupem do dvora. Stejnou logiku uložení a napojení zobraz v řezu. Střechu spáduj k nádvoří a odtok veď mimo otvor a studnu.

**Kontrola.** Křídlo končí v určeném cípu a navazuje na stejnou věžičku, která obslouží sál, horní patro i ochoz. V obou úrovních zakresli směry průchodů a změř nejužší místa. Ověř spojitost ochozu, přístup ke studni a volnou trasu z brány. Porovnej geometrii hradby včetně koruny, studny a cesty s výchozí mapou.

## 6. Společná kontrola a předání

- Porovnej nové stavební obrysy, dveřní křídla, podpory a vyústění střech se stopou cesty od vnitřní brány, přístupem ke studni a manipulačním prostorem u ní i s přístupem ke věži. Dolož světlé šířky v kritických místech proti výchozí v2. Pro odtok ověř směr na terénu 003 od každého okapu po nejbližší volný pás mimo prahy, cestu a studnu.
- Vygeneruj dvakrát ze stejných vstupů a porovnej výstupy. Ve skutečném zobrazení Excalidraw zkontroluj čitelnost celku i výřezů, zákryty v pohledech a soulad výškových kót s půdorysem. Světlý PNG náhled vykresli postupem z README. Výstupy jsou `maps/svicov-plan-v3-etapa3.excalidraw` a `maps/svicov-plan-v3-etapa3-nahled.png`. Zachovej otisky souborů z bodu 0 a kánon. Ve veřejné mapě uváděj pouze běžně viditelné prostory a jejich funkce.
- Do `work/004-etapa-3/result.md` zapiš schválenou dvojici voleb, příkazy a vstupní parametry, otisky, naměřené rozměry a výsledky po jednotlivých bodech. Uveď otevřené předpoklady o uložení a založení k prověření. Master předá v3 s důkazy nezávislému reviewerovi.
