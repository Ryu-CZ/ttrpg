# Pracovní předpoklady designéra

Stav k 30. 11. 2026. **Nejde o kánon ani pokyn ke stavbě.** Rozhodnutí uživatele jsou v `DECISIONS.md`; tento soubor zapisuje pouze předpoklady a jejich důsledky. Identifikátory platí pro úkol 001.

| ID | Stav | Předpoklad | Důsledek / co jej může změnit |
|---|---|---|---|
| 001-A1 | navrženo | Pro srovnání variant použít 1 výškový krok = 1 m. Vodorovné měřítko 0,12 m/jednotku je již schválené, svislé dosud není. | Výšky mostu, sklony i převýšení terasy jsou podmíněné. Při jiném svislém měřítku vše přepočítat; nedávat metry na vrstevnice jako potvrzený údaj. |
| 001-A2 | navrženo | Jižní osa řeky naváže na dnešní poslední bod západní trasy (−74,9; 190) a projde mostem B = (131,45; 320), potom pokračuje k (420; 460). | Zachová západní rokli a kříží hřbet cesty téměř kolmo. Souřadnice jsou návrh pro jednu společnou geometrii, nikoli zaměření. |
| 001-A3 | navrženo | Západní referenční hladinu ponechat −7; na novém jižním úseku ji snižovat o 0,001 kroku na jednotku délky osy. | U mostu asi −7,26; na výstupu asi −7,58. Při A1 podélný spád asi 0,83 %. Jde o geometrickou kontrolu směru odtoku, nikoli hydraulický model. Šum nesmí tvořit hrázky v ose. |
| 001-A4 | navrženo | Varianta A: mostovka v úrovni 0,00, předběžná délka přemostění 14 m, průjezdná šířka 3 m. | Při A1 mostovka asi 7,26 m nad běžnou referenční hladinou; plocha průjezdu 42 m². Šířka navazuje na bránu 2,5 m s malou rezervou. Rozpětí, konstrukce a volná výška pod konstrukcí nejsou potvrzené ani staticky ověřené. |
| 001-A5 | navrženo | Pro srovnání nižších variant použít mostovky −2,00 a −4,50; orientační srovnávací sklon přístupové cesty 16 %. | K mostu by bylo třeba asi 36,6 m, resp. 52,3 m klesající cesty. Hodnota 16 % vychází z dosavadního pracovního odhadu v ARCHITECTURE.md, není zárukou sjízdnosti pro libovolný vůz. |
| 001-A6 | navrženo | Protější terasa u jižní opěry varianty A má úroveň 0,00. Za ní cesta mírně klesá; rovnější plocha má navržené sklony řádově 1–3 %. | Terasa leží asi 7 kroků nad běžnou hladinou, nikoli přímo v nízké nivě. Její nezaplavování bez povodňových podkladů nelze prokázat. Sklony jsou návrhové cíle, ne historicky doložená čísla. |
| 001-A7 | navrženo | Přechod od řeky k protější terase soustředit přibližně do pásu 30–50 jednotek (3,6–6 m); za hranou již nepokračovat parametrem `kfar=0.2`. | Vznikne místní strmý břeh a rovnější plocha za ním. Není tím určena šířka vodního toku. Přesný profil břehu a opěr vyžaduje kontrolní řez; nevytvářet plošnou vysokou navážku jako automatický výsledek vzorce. |
| 001-A8 | navrženo | Řeku zobrazit schematickou modrou osou; tloušťka čáry není skutečná šířka. | Most musí být čitelný i přes jedinou čáru. Úprava kresby sama nedokládá šířku řeky, povodňový průtok ani potřebné rozpětí. |
| 001-A9 | navrženo | Jižní rozsah terénu do y = 500; legenda od (−200; 565), knihovní výřez v2 posunout celý o (+252; 0). | Voda, šipka a legenda se nepotkají; výřezy v2 se nebudou tvářit jako součást krajiny. Papír bude širší a vyšší, měřítko jednotlivých pohledů zůstane stejné. Rozměry rozvržení jsou pracovní a ověří je builder v cílovém nástroji. |
| 001-A10 | navrženo | Most zatím zobrazuje existující přístup do hradu ve všech klíčových verzích. Konkrétní materiál, stáří a stavebník nejsou určeny. | Kresba nesmí sugerovat schválenou kamennou gotickou stavbu či novou historickou událost. Případná dřevěná konstrukce na kamenných opěrách je alternativa k pozdějšímu návrhu, nikoli kánon. |

**Zadrženo:** definitivní šířka koryta, výška velké vody, založení mostu, dimenze nosníků, materiál mostu, konkrétní umístění domů, rozsah polí, stáří a financování stavby. Bez těchto údajů lze rozhodnout kompozici a výškovou variantu, ne potvrdit bezpečný stavební návrh.

## 003 — přirozený kopec a údolí (30. 11. 2026)

Technické doporučení master přijímá podle zadání; nejde o nové měření ani historii. Podrobnosti a přejímání v `003-prirozeny-kopec/proposal.md` a `build-brief.md`.

| ID | Stav | Předpoklad | Důsledek / co jej může změnit |
|---|---|---|---|
| 003-A1 | pracovní, přijato pro návrh | Kopec má nezávislé protáhlé temeno v (43;−52), nižší jižní rameno; přírodní pole neodvozovat od zdí/staré věže. | Horní západní profil se smí změnit, pevné opravené koryto a stavby nikoli. Výchozí funkce N a její kalibrace jsou návrh, ne zaměření. |
| 003-A2 | pracovní | Vodorovně 0,12 m/j. platí, svisle krok≈1 m zůstává odhad. Z_REF zachovává H0 u studny. | Neměnit převýšení studny vůči řece; nové procentní sklony a zvlnění jsou podmíněné. Neurčují hloubku studny ani základů. |
| 003-A3 | pracovní, přijato pro návrh | Trasu vnitřní cesty zachovat, převzaté drobné protispády opravit výškově do 0,15 kroku. | Zachování celého starého profilu by nebylo slučitelné s cestou bez protispádu. Vnější cesta a most se nemění. |
| 003-A4 | pracovní, přijato pro návrh | Protější terasa klesá podélně alespoň pracovně 0,4 % nebo se sklonem hladiny, je-li větší; příčně základ1,5 %, drobné zvlnění do±0,05 kroku. | Výška vesnické opěry zůstane0. Odtok a celkové gradienty se měří, neodvozují jen z parametrů. |
| 003-A5 | pracovní, přijato pro návrh | Nízký JV povrch u stájí zůstane pracovní nivou0,6–1,5 kroku nad místní hladinou. | Žádné stavby/pole ani tvrzení o povodňové bezpečnosti; musí odvádět vodu a nevytvářet kapsu. |
| 003-A6 | pracovní, přijato pro návrh | Řeka je jediný výslovně modelovaný recipient celého listu, vnější suché sníženiny pod hladinou jsou chyba modelu. | Prověřit celý obor včetně lmin/ořezu, odstranit bezodtoké kapsy bez falešných výtoků přes okraje; případný přítok se nevymýšlí. |

## 004 — návrh R2: Přijímna a SZ křídlo (1. 12. 2026)

Podrobnosti jsou v `004-etapa-3/navrh-r2.md`. Nejde o kánon, čeká se na volbu uživatele.

| ID | Stav | Předpoklad | Důsledek / co jej může změnit |
|---|---|---|---|
| 004-A1 | navrženo | Průčelí Přijímny leží v rovině jižního štítu knihovny u = E_GABLE. Červená čára vize se od ní odchyluje nejvýš o 0,6 m. | Plocha domu je hrubě 107 m², 96,5 m² na podlaží. Dům končí na lící dílny, takže se dveře dílny musí posunout asi o 1 m. |
| 004-A2 | navrženo | Odhad lůžek počítá s 5 m² na lůžko včetně truhly a uličky. Číslo není doložené. | V1 7–8, V2 14–16, V3 19–21 lůžek. Při 4 m² na lůžko asi o čtvrtinu víc. |
| 004-A3 | navrženo (R2b) | Výšky podlaží: +3,8 jako sál knihovny, +7,0 jako ochoz a vstup do věže. Nižší obal N2: okap +9,1 (nadezdívka 2,1 m), sedlo 50°, hřeben ≈+13,8, polovalba u věže se štítem do +11,0. | Při jiném svislém měřítku (001-A1) se přepočítají všechny výšky. |
| 004-A4 | navrženo | Čelní zeď domu je 0,78 m (WK), hradba se nadezdí z +7,0 na +10,0. | Pro tři podlaží je zeď na spodní hranici. Mokřice měla zdivo 1,2–1,4 m. Statika neověřena. |
| 004-A5 | navrženo | Odnímatelná lávka k věži je dlouhá asi 2 m a přístavek za ní má střechu nejvýš +5,5. | Věž zůstane samostatně uzavíratelná. Okno věže na +12,2 zůstane volné jen při valbě na východním konci domu. |
| 004-A6 | navrženo | Opěráky SZ křídla mají tvar knihovny v3 a do dvora sahají 1,56 m. | Nejužší průchod ke studni a skladu klesne z 6,64 na 5,08 m, ke dveřím věžička–dvůr na 2,09 m. |
| 004-A7 | navrženo | Nižší podloubí: oblouk 2,0/3,3, klenba do +3,4, podlaha +3,8. | Pod patkou oblouku je průchod 2,0 m. Klenby dávají opěrákům konstrukční důvod. |
| 004-A8 | navrženo (R2b) | Kachlová kamna 1,1 × 1,1 m v jizbě, přikládání ze síně. Samostatný komín 0,75 × 0,6 m u hradby s hlavou ≈+14,4. | Komín jde odstranit bez zásahu do hradby. Při severozápadním větru může kouř táhnout k oknu věže +13,6 (5,4 m od komína). Pak komín posunout na v ≈ 70. |
| 004-A9 | navrženo (R2b) | Dveře prevétu v nadezdění mají 0,7 × 1,8 m, tedy pod cílem 2,0 m. | Platí jen pro latrínu. Pro 2,05 m by byl potřeba vikýř nebo okap ≥ +9,35. |
| 006-A1 | navrženo | Horní patra etapy 4 do nádvoří a předhradí jsou hrázděná na zděném přízemí, zděné jsou jen zadní stěny, požární zdi, komíny a vnější líce. | Patro je lehčí a staré zdi i hradba nesou méně. Hrázdění potřebuje údržbu výplní a nátěrů. |
| 006-A2 | navrženo | Patro východního křídla má podlahu +3,8 (jako knihovna, Přijímna a SZ křídlo), stropní trámy 0,30 m a s prkny podhled +3,45. Světlá výška patra 3,0 m, koruna stěn +6,8, vazný trám +7,05. | Patro bez schodů navazuje na ostatní křídla. Kuchyně má dole asi 3,4 m. |
| 006-A3 | navrženo | Převis (jetty) dvorních stěn je 0,45 m (záměrně menší než anglický typ 0,53–0,61 m; `006-etapa-4/research.md`), rovnoběžně s líci přízemí. Hrázděná stěna je asi 0,2 m tlustá. Vnější čára v náčrtu uživatele je jen značka převisu. | Do nádvoří ubude asi 0,45 m podél kuchyně, skladu a vjezdu. Nic nepřesahuje přes hradbu. |
| 006-A4 | navrženo | Pole hrázdění mají asi 2,4 m. Pod hlavními sloupky jsou krátké šikmé vzpěry (konzoly) opřené o zeď přízemí. | Určuje rytmus oken a pohled z nádvoří. |
| 006-A5 | navrženo | Pultová střecha 30° padá do dvora s přesahem 0,4 m a okapem asi +6,8. Horní hrana u vnitřního líce zadní zdi je asi +11,1 nad kuchyní a +11,2 nad skladem (změřeno v 006). Nad ochozem není přesah. | Nad cimbuřím je zvenku vidět asi 3,1–3,5 m střechy. |
| 006-A6 | navrženo | Těžké regály stojí u zadní zděné stěny a nad průvlaky. V pásu převisu (0,45 + asi 1 m) se jen čte u oken. Statika není ověřená. | Zátěž knih jde do zdiva, ne do konzol. |
| 006-A7 | navrženo | Vjezd má strop na dubovém průvlaku asi 0,30 × 0,35 m, osa 4,6 m od osamělé zdi. Průvlak leží na dvorním a středním pilíři 0,6 × 0,6 m a na zdi G2, s poli asi 3,5 a 3,2 m. Spodek průvlaku je +3,10, světlá výška pod ním 4,1–4,4 m, požadavek ≥ 4,0 m. Osamělá zeď má na straně skladu přizdívku 0,4 m, u hradby je podpora 0,5 m. Sklad může potřebovat průvlak na dvou sloupcích. | Cesta zůstane 0,69–1,34 m od pilířů (změřeno). Sklad ztratí asi 6 m² (na 37,6 m², změřeno). Varianta s klenbou ani rozpětí 8 m nejsou zvolené. |
| 006-A8 | navrženo | V předhradí je podlaha patra nad branou a stájemi −3,6, přízemí čítárny −6,2 a patro čítárny −2,8. Patro předhradí má světlou výšku 2,8 m. | Průjezd brány má asi 3,85 m, stáje 3,1–4,4 m. Podhled převisu je asi 2,3–3,0 m nad cestou u strážce a asi 3,0 m u čítárny. |
| 006-A9 | navrženo | Nová západní zeď stájí má 0,78 m s dveřmi asi 1,4 × 2,4 m a samostatnými dveřmi ke schodům strážce. Příčná zeď se přestaví přes celou šířku na 0,78 m jako požární zeď. | Stáje se uzavřou a zmenší se na jižní díl, asi 45 m². |
| 006-A10 | navrženo | Vnější zeď předhradí nemá ochoz (ve v1–v3 není nakreslený). Výhled zajišťují okna a okénka ve zděné východní stěně patra. | Patro předhradí smí stát až k vnějšímu líci zevnitř, bez přesahu. Zeď je v kánonu tenká opěrná, která nekryje obránce. Patro mění její roli a statika není ověřená (zesílení nebo vlastní sloupy). |
| 006-A11 | navrženo | Hlava kuchyňského komína je asi +12,1, tedy asi 1 m nad horní hranou střechy. | Ubytování nad kuchyní ohřívá komínové těleso. Ve 2. patře nemá vlastní oheň. |
| 006-A12 | navrženo | Knihy v čítárně leží jen v severní polovině u oken, nejméně 3 m od ohniště. Krb stojí na požární příčné zdi. | Platí zásada „žádné knihy u ohně“ (rozhodnutí 006). |
| 006-A13 | navrženo | Schodišťová věžička S1 v rohu K3_NW má vnější poloměr asi 1,25 m, zeď 0,4 m a vnitřní průměr asi 1,7 m. Průměr historicky ověřen není. | Zabere asi 5 m² nádvoří. Od kliky rumpálu zůstane 1,67 m a od obruby studny 1,42 m (změřeno). |
| 006-A14 | navrženo | Výšky terénu pro etapu 4 jsou interpolované z vrstevnic `004-etapa-3/teren/teren.excalidraw` s přesností ±0,3 m. Kuchyně −0,4 až 0, sklad −1,3, vjezd −1,0 až −1,3, trojúhelník −1,05 až −1,4, stáje −6,0 až −8,3, brána −7,8. | Ovlivňuje světlé výšky v přízemí. Builder je přepočítá z generátoru. |
| 006-A15 | navrženo | Severní a východní hradba jádra (i SV zeď a zeď G1 u trojúhelníku) má korunu +7,0, cimbuří +8 a ochoz 1,0–1,1 m bez střechy jako SZ hradba ve v3. V1–v3 to u těchto úseků výslovně neurčují. | Na tom stojí výškové kontroly patra, střechy a T1. Pokud je koruna jinde, přepočítá se řez K5. |
| 006-A16 | navrženo | Strážní věž T1 má zdi do asi +10 a stanovou střechu s hřebenem asi +13. Na třech úsecích nahrazuje cimbuří a strážnice má v každé stěně okno nebo střílnu. | Věž přečnívá sousední pult (+11,2). Ochoz prochází dveřmi. |
| 006-A17 | navrženo | Plochy pater jsou odhad z půdorysu: nad kuchyní asi 86 m² (jizba asi 10, vnitřní schody asi 3, chodba asi 10, ložnice asi 63 m²), nad skladem asi 45, nad vjezdem asi 56, trojúhelník asi 30, čítárna 30 + 30, strážce a sklad 45 + 20 m². | 12 lůžek × 5 m² (004-A2) se vejde. Builder změří v K3. |
| 006-A18 | navrženo | Stupně jsou 0,20 m. Čítárna má 17 stupňů (asi 4,3 m dlouhé rameno, šířka 0,9 m), strážce asi 19 stupňů na výšku 3,5–3,9 m. Vnitřní schody z kuchyně do jizby zaberou asi 3 m². | Ubytovaní chodí do kuchyně bez nádvoří. |
