# 003 — zadání stavby přirozeného kopce a údolí

30. 11. 2026 · designer → builder · provést po dokončení oprav 001. Technické volby v tomto zadání master přijímá; další volba vkusu není otevřená.

## Záměr a vstupy

Odstranit vazbu přírodního temene a svahů na obvod hradu, zejména pravý úhel západní hradby u věže. Zdi mohou procházet různými výškami, věž má přirozené jižní rameno. Zachovat provoz, pevnou řeku a most. Současně vyřešit celý bod 5 původního zadání: severní/východní nížiny pod hladinou, podélně téměř stálou protější terasu a nízkou plochu u stájí.

Čti [proposal.md](proposal.md), [brief.md](brief.md), [master-findings.md](master-findings.md), [research.md](research.md), aktuální `work/DECISIONS.md` a konečný `work/001-potok-jih/result.md` včetně opravy 1 a review. Návrhový předpis je tento build brief spolu s proposal; původní brief rozděloval role. Neprováděj novou rešerši ani nové varianty zástavby.

**Souběh:** během návrhu se opravovaly `terrain.py` a `jih.py`. Návrhová studie není kopie konečného generátoru a její měření nejsou baseline. Začni ze skutečně dokončeného stavu 001. Pokud mezitím skončí 002, zachovej jeho způsob náhledů. S těmito úkoly nesouběžně nepřepisuj stejné mapy či README. Jde o pořadí sdílených souborů, nikoli novou žádost o schválení návrhu.

## Rozsah, ochrana a výstupy

Smíš změnit generátor pro novou volbu, přidat např. `kopec.py`, upravit dokumentaci generátoru a generované terénní vrstvy v1/v2. Preferuji kompozici konečného pole 001 s novou vrstvou kopce/údolí, společnou pro všechny výstupy. `jih.py` opravuj jen tehdy, vyžaduje-li to oddělení nového režimu; beze změny starého režimu.

**Nesmíš změnit:** původní náčrt `maps/svicov-tom-plan.excalidraw`, stavební geometrii etap 0–2, půdorys a výšky budov, otvory, podlahy, schody/ochoz, studnu a rumpál, polohu a šířku bran, XY všech cest, pevnou osu řeky a její směr/hladiny/dno po opravě 001, geometrii a výšku mostu a obou opěr, značky a popisky 001, měřítka, severku a rozvržení listu. Nesnižuj kopec u studny vůči řece. Nezaváděj další vodoteč, přístup, stavby, pole, historické události či tajemství.

**Výslovné povolené změny terénu:** horní západní skalní svah včetně dosavadního řezu y=−140 nad chráněným korytem; vnější severní/východní svahy; podélná niveleta a drobné zvlnění protější terasy; nízký povrch JV od stájí; malá výšková oprava vnitřní cesty do 0,15 kroku kvůli jejím starým protispádům. Zahrada a její skalní hrana zůstávají. Ve v2 se mění pouze terénní kresba/zemní maska v pohledu knihovny a řezu věže, aby odpovídaly novému poli; stavební obrysy a jejich výšky jsou chráněné. Neponechávej starou vodorovnou terénní čáru jako údaj nového modelu.

Přegenerování v1/v2 je povolené zpětné doplnění terénu etapy 0, stejně jako v 001; starší tagy se nemění. **Builder needituje `ARCHITECTURE.md`, `LORE.md`, `CHARACTERS.md`, `NEXT_STEPS.md`, `work/DECISIONS.md`; neprovádí commit, push ani změny refs.**

Povinné výstupy:

| Cesta | Obsah |
|---|---|
| `maps/svicov-plan-v1-jadro.excalidraw` | v1 s novým terénem, ostatní obsah chráněný |
| `maps/svicov-plan-v2-etapa1-2.excalidraw` | stejný terén + stávající etapy a výřezy |
| `maps/svicov-plan-v1-jadro-nahled.png` | nový úplný náhled v přijatém stylu |
| `maps/svicov-plan-v2-etapa1-2-nahled.png` | nový úplný náhled v přijatém stylu |
| `maps/svicov-tom-plan-teren.excalidraw` | bajtová kopie v1 |
| `maps/navrhy/svicov-zastavba-etapa1-2.excalidraw` | bajtová kopie v2 |
| `maps/navrhy/svicov-zastavba-etapa1-2-nahled.png` | bajtová kopie náhledu v2 |
| `maps/nastroje/README.md` | přesné příkazy, parametry, úplné SHA-256, původ odhadů a omezení |
| `work/003-prirozeny-kopec/result.md` | kritéria po bodech, měření, důkazy a omezení |
| `work/003-prirozeny-kopec/baseline/` | konečné vstupy 001/002, manifest hashů, HEAD/refs a chráněná geometrie |
| `work/003-prirozeny-kopec/overeni/` | samostatně spustitelné kontroly, společný numerický model |
| `work/003-prirozeny-kopec/mereni/`, `rezy/`, `kontrola/` | CSV, statistiky, mapy změn a odtoku, grafy a snímky z Excalidraw |

Neupravuj zdejší zadání, návrh, rešerši, master-findings ani již uloženou studii designera. Vlastní výstupy odděl názvy/adresáři. Generované mapy se neopravují ručně.

## Výškový předpis

**Souřadnice:** náčrt před `SCALE=4`, x východ, y jih, 0,12 m/j.; výška ve vrstevnicových krocích, krok ≈1 m jen pracovní odhad. `H0` = konečné pole 001, `L(s)` referenční hladina na jeho pevné ose. U dna a povrchu vody používej odlišné veličiny. Podélné `s` počítej z konečné osy, od J0.

**Režim:** přidej opt-in `hill=1`, výchozí 0. Nový režim vyžaduje současný `south=1 river=1`; při jiné kombinaci vypiš srozumitelnou chybu. Staré výstupy se novou volbou nesmějí ovlivnit. Doporučené pořadí:

1. Beze změny spočítat geometrii a konečné pole 001, zachytit chráněná data a výšky.
2. Složit samostatný přírodní kopec, celý údolní podklad, stavební/provozní úpravy a jejich hladké přechody.
3. Ověřit a případně minimálně opravit odtok mimo pevné plochy, včetně míst pod `lmin` a mimo kreslicí ořez. Exportovat jedno konečné pole a jeho metadata pro půdorysy, profily i terén výřezů.

**Nepřetrasuj řeku podle nového kopce.** Ve čteném kódu trasování používá staré `H(..., False)` před vytvořením `South`. Nová volba se zapojí až za touto pevnou geometrií; není přípustné obcházet problém vypnutím aserce J0. Neměň náhodná semena starých režimů.

**Temeno:** použij výchozí funkci `N` z oddílu „Nové pole kopce“ v proposal. Přírodní členy se nesmějí odvozovat od polygonu `CORE`, staré kružnice věže ani hradební vzdálenosti; totéž platí pro šum. Podpora zásahu je elipsa se středem (55; −105), poloosami 250 a 340 j., plná váha do rho=0,70, doběh do 1,00. Výchozí šířka ve funkci N je 185 j., povolená kalibrace 175–200; jižní člen 0,000032, kalibrace 0,000025–0,000040. Geografická podpora nesmí být čitelná jako další umělá kruhová hradba. `S=(43; −52), H=12,6` zachovat.

**Dvůr:** chráněná elipsa u `WELL_C=(78,66667; −154,66667)`, poloosy 60 × 80 j., zachování H0 do normalizovaného rho=0,70, hladký doběh do 1,30. U studny H=H0 s tolerancí 1e−6 kroku. Její výška je společné `Z_REF` stavebních výřezů; naměřit z konečného 001, návrhově asi 11,904412. Celý hradní obvod není chráněná výšková plošina.

**Provoz:** zahradní plocha a skalní hrana i provozní předhradí beze změny. Místní prahy a pata schodů navazují na dosavadní podlahy. Ochrana se týká konkrétní plochy/napojení, nesmí obnovit přirozený podstavec celé zdi. Místní změny do 0,15 kroku na vnitřní cestě jsou dovolené pro odstranění původních protispádů; jinak výšky provozních napojení zachovat. Větší nutnou výjimku dolož, neměň ji potichu.

**Cesta:** měřit skutečnou `ROAD_PTS`, nikoli jen `PATH`. Jediný monotónní profil od hlavní brány k vnitřnímu konci s minimální opravou převzatých poklesů; předpis a limit v proposal. Plné provázání terénu v přibližně ±1 m, doběh do ±2,5 m, v průchodech podle jejich šířky. Profil vyhladit bez změny XY. Vnější cestu od brány přes most a za opěru zachovat výškově dle 001. Most je samostatný povrch; nevkládat jeho výšku do terénu rokle.

**Západní sráz:** zůstane strmý, mění se jeho horní tvar. Opravené koryto 001 a jeho napojení se nemění. Přesný numerický pás ochrany koryta přebrat z finálního 001 a **před změnou vypsat jeho hranici a maximální šířku**. Nezaměnit jej za dosud neurčenou skutečnou šířku řeky. Rozšíření tohoto pásu k legalizaci dalších podvodních nížin je nepřípustné. Nad ním hladký přechod ke skále, výchozí rozmezí 3–7 kroků nad místní hladinou; uprav kalibraci, pokud by zůstával starý kout, bez porušení ochrany koryta.

**Sever/východ:** zvednout staré neviditelné nížiny. Výchozí údolní obálka `L_local+0,5+0,018*d` mimo koryto, podrobně v proposal. Hladce navázat; nekopírovat jen hranici obdélníku. Poté kontrola odtoku a případná minimální oprava sníženin, např. priority-flood pouze k říčním výtokům. V opravovaných volných svazích minimální návrhový spád 0,1 %. Pro rovnoběžné rovinné komponenty u staveb stačí odtok bez stoupání po rovině k jejímu nižšímu okraji. Nezaměňovat přírodní maximum za prohlubeň.

**Protější terasa:** nahradit její podélný profil předpisem `m(s)=max(0,00048,−dL/ds)`, `T_long(s)=−integral_sB^s m(q)dq`, příčně −0,0018*(d−dAv), s hladkými přechody. Zvlnění a limity v proposal: nejvýše ±0,05 kroku, nesmí přehlušit odtok. Pin Aᵥ=0, utlumit u mostu/cesty/břehu. Podélná souřadnice mimo osu musí být spojitá i u meandrů. Horní plocha přibližně 0,5–3 %, krátký strmý břeh posuzovat zvlášť. Geometrie, dno a hladiny řeky beze změny.

**Nízká niva u stájí:** na hradní straně v okolí kontrolního okna x=260–420, y=180–340 zachovat nízký povrch asi 0,6–1,5 kroku nad místní hladinou, s odtokem k řece. Oblé vymezení podle krajiny; okno není maska. Nad ním směrem ke stájím přechod do svahu. Nahradit zde vyšší pomocnou údolní obálku, bez uzavřené kapsy či vodorovné desky −6. Nic nového zde nekreslit a neprohlašovat nezaplavování.

## Pohledy a značení

V1/v2 používají stejné konečné pole, stejný interval vrstevnic a styl. Neopravuj nepřirozený terén samotným Chaikinem, maskou, vynecháním některých úrovní nebo přidáním náhodného šumu. Kresba smí zjednodušovat, musí však respektovat skutečné pole.

V1 ukazuje etapu 0, v2 stávající etapy 1–2. Ve v2 aktualizuj zemní profil knihovního pohledu ze vzorků venkovního líce a zeminu v řezu věže z osy vstupu `TC + RD*x`. Obě zobrazení odečítají stejné `Z_REF`, stavební geometrie zůstává přesně stejná. Zemní čáru nevést skrz vzduch; zakryj zdivo pod povrchem v pohledu, v řezu ukaž zeminu mimo konstrukci. Nové vrstvy půdy nesmějí změnit podlahy nebo zakrýt popisky. Zachovat obě měřítka výřezů, umístění a natočení.

Nemění se legenda řeky/mostu/Voskovic ani stavebních etap. Pokud přidáš rozlišení terénu, řezu, podkladu nebo směru odtoku v **kontrolních přílohách**, vysvětli je přímo v jejich legendě. Nepřidávej šipky odtoku a návrhové kontrolní značky do čistých hráčských plánů. Nápis temene nesmí ukazovat k jinému vrcholu než model; při S beze změny postačí dosavadní poloha, ověř ji v Excalidraw.

## Číslovaná přejímací kritéria

1. **Baseline a ochrana.** Před implementací uložen konečný stav 001/002, příkazy, úplné hashe, geometrie a relevantní vzorky výšek. Zdrojový náčrt, kánon a Git refs stejné po stavbě. Seznam změn nepřekračuje povolené soubory. Starší neuzavřený stav 001 se nevydává za baseline.

2. **Samostatný přírodní model.** V novém režimu není přírodní temeno/bok/šum funkcí vzdálenosti k `CORE`, obrysu zdí nebo kruhu věže. Provozní úpravy jsou výslovně oddělené. Kopec bez vykresleného zdiva tvoří srozumitelný celek. Doložit funkce a parametry; pouhé vyhlazení výstupu nevyhovuje.

3. **Zmizel kout věž–západní zeď.** Na výřezu x=−140…70, y=−120…130 prohlédnout všechny vykreslované výškové čáry i surové neclipované pole. Sousední vrstevnice neopakují pravoúhlý výstupek podle styku u (−81;−48) a dále k věži; nevznikl jen posunutý kout nebo ostrá hrana masky. Doložit před/po, půdorys bez zdí, pohled se zdmi a tři příčné řezy y=−80, −48, 0. Současně zkontrolovat severní a severozápadní lomy hradeb: problém se nesmí jen přestěhovat.

4. **Různé úrovně podél zdiva.** Profil horní západní hradby po nejvýše 0,24 m protne souhrnně alespoň dvě odlišné celočíselné výškové úrovně na úseku (−98;−142) → (−81;−48) → napojení věže B. Uvést stanice, křížené hladiny, min/max a body na obou stranách zdi. Není dovoleno kvůli počtu vytvářet vlnky. Věž nemusí stát přesně o předepsaný rozdíl níž; rozhoduje přirozené rameno a soulad s pevným zdivem.

5. **Temeno, studna a dvůr.** S má H=12,6 (1e−6 kroku), studna H=H0 a stejné XY. Z_REF i její převýšení vůči stejnému úseku řeky se nemění. V chráněné vnitřní elipse u studny odchylka H od H0 nejvýše 1e−6, kromě případného překryvu úzce vymezené opravy cesty do 0,15. U studny samotné výjimka neplatí. Uvést plochu použitelného volného dvora a sklony min/medián/95. percentil/max, odlišit svah, stavby a cestu; nevydávat celou plochu uvnitř hradeb za vodorovnou.

6. **Průchodná cesta bez protispádu.** Samostatně vzorkovat skutečnou kreslenou cestu od Aᵥ přes most ke G a dále přes obě vnitřní brány k jejímu konci, krok ≤0,12 m, zahrnout všechny uzly a spoje. Směrem do hradu žádný pokles nad 1e−6 kroku; mostovka vyhodnocena odděleně od H dna. XY cesty shodné s baseline; vnější výškový profil shodný s 001 (1e−6). Vnitřní změna ≤0,15 kroku, bez schodů, a stejné koncové výšky. Uvést i převzaté protispády před opravou a maximální/průměrný sklon s pracovním svislým převodem. Nepoužít úspěch starého testu `PATH` jako důkaz.

7. **Stavby a provozní napojení.** Všechny stavební obrysy, podlahy, otvory, schody a ochoz stejné. Prahy a pata schodů navazují bez schodu či zasypání. Zahrada, skalní hrana a její převýšení nad cestou/stájemi zachovány. Doložit výšky u každého prahu a obou stran věžového pláště; nejsou odhalené mezery pod spodní nakreslenou hranou staveb. Nevyžadovat rovnou základovou spáru po celém obvodu a neodvozovat její skutečnou hloubku ze samotného H.

8. **Řeka, koryto a most.** Osa, J0, B, všechny uložené referenční hladiny a profil opraveného dna 001 beze změny (data přesně, numerické H v chráněném pásu 1e−6). Dno nadále nikde nestoupá po proudu a neleží nad hladinou. Ověřit napojení z obou stran po celé ose; rozdíl při posunu ±1e−5 j. nejvýše 0,01 kroku. Most 14×3 m, mostovka0, opěry0 a vnější cesta nezměněny; pod mostem nevznikla hráz. Výchozí ochranný pás koryta zdokumentován a nešířen pro zakrytí problémů.

9. **Západní skála.** Profil y=−140 před/po s osou řeky, břehem a hradem: opravené koryto a protější břeh mají své stanovené vazby, horní hradní skála smí změnit tvar. Pod hradem zůstává výrazný prudký skalní bok; jeho výškový spád a min/medián/max sklon měřit odděleně od vrcholového ramene a dna. Bez nové široké plošiny pod západní zdí, bez šumových hrázek. Oproti 001 se nepožaduje totožný celý horní profil — tím by se chránila právě opravovaná chyba.

10. **Suchý terén nad hladinou na celém listu.** Kontrolovat obor x=−230…430, y=−460…500 bez ohledu na ořez a lmin; základní krok ≤2 j., doplňkově posunutá mřížka o polovinu kroku a zahuštění kolem nalezených minim. Mimo předem pevně definované úzké koryto žádný vzorek pod místní referenční hladinou s tolerancí 1e−6 kroku. Uvést počet selhání, nejnižší rezervu a polohu; zvlášť sever (např. −20;−460), východ a SV (x≥260, y≤140). Nejbližší hladinu nesmí určovat libovolný vzdálený nižší segment. Zachovat rozsah listu a spodní interval vrstevnic; žádná oprava jen skrytím.

11. **Odtok bez skrytých prohlubní.** Nezávislá topologická kontrola konečného H pro celý obor: každý suchý vzorek/rovinná komponenta dosáhne pevného koryta bez stoupání; žádný vnitřní bezodtoký sink. Doložit algoritmus (8 sousedů + kontrola proti diagonálnímu úniku přes vyšší hrany), mapu směrů/povodí a počet zbylých depresí =0. Falešné výtoky přes vnější okraj neplatí. Skutečné pokračování řeky na hranici platí. Ověření zopakovat na jemnějším rozlišení vybraných spojů a minim; bez toho jemné kapsy pod D neprohlašovat za vyloučené. Spojitost, nikoli jen bezodtokost mřížky, ověřit na hranách a spojích.

12. **Protější terasa sleduje údolí.** Aᵥ stále0 (1e−6). Na západním i jižním vzorku horní plochy prokázat podélný sestup; cílový základní spád nejméně0,4 % nebo spád hladiny, je-li větší. Příčné zvlnění malé, bez protispádové uzavřené kapsy; výška/gradient mají nenulovou, omezenou variaci, nikoli náhodný šum. Vypsat plochu, min/medián/95. percentil/max skutečných gradientů a podélných sklonů, zvlášť mimo banku a přechody. Horní plocha přibližně0,5–3 %, banka posouzená zvlášť; případné lokální odchylky vyčíslit a zdůvodnit.

13. **Nízká niva u stájí je logická.** Vymezit skutečný nepravoúhlý polygon pracovní nízké plochy uvnitř kontrolního okna, doložit odtok a výšky cca0,6–1,5 kroku nad L mimo břeh. Okraje plynule stoupají k hradu a klesají k řece, není zde rovinná deska −6 ani nová mísa. Bez nových staveb/polí a bez tvrzení o povodňové bezpečnosti. Uvést velikost oblasti a odchylky na přechodech.

14. **Jedna geometrie pro všechny pohledy.** V1/v2 mají stejné společné H a geometrii řeky. Knihovní pohled a věžový řez mají terén z téhož H a společné Z_REF; porovnat alespoň pět výškových bodů každého profilu s půdorysem/CSV. Stavební tvary, výškové kóty, rotace, měřítka a rozmístění výřezů stejné. Změny zemních čar a maskování vypsat jmenovitě; žádná automatická změna podlaží podle nové místní paty věže.

15. **Důkazy a zobrazení.** Uložit půdorys před/po bez zdí i se zdmi, mapu delta-H a polohy kontrolních řezů. Řezy minimálně: západ y=−140; kout y=−80/−48/0; sever–jih přes temeno; studna–západní řeka; celá skutečná cesta; dva podélné a dva příčné profily protější terasy; severní a východní stará nížina; niva u stájí; oba stavební výřezy. CSV stanice/XY/H0/H/hladina/povrch cesty, PNG nebo SVG s jednotkami, shodným poměrem měřítek nebo výslovným svislým převýšením, čitelnými legendami a bez uříznutých textů. Odlišit hladinu, dno, mostovku a stavební datum.

16. **Regrese a reprodukovatelnost.** Staré režimy bez hill=1 stále dávají plné referenční hashe: původní default bez ETAPY, předjižní v1/v2, konečné jižní v1/v2 z001. Nové v1/v2 vygenerovat dvakrát z čistých dočasných výstupů, plné SHA-256 shodné navzájem i s odevzdanými soubory. Ověření chráněné stavební geometrie porovnává body/styly/texty nezávisle na nových contour ID/indexech; novou terénní masku hlásí zvlášť. Formát JSON validní, unikátní ID/indexy, indexy seřazené a nekončící0, vše editovatelné bez vloženého rastru.

17. **Cílový nástroj a balíček.** Otevřít oba konečné soubory v Excalidraw, uložit snímky celku a zvětšeně všech změněných oblastí, hlavně kout, severní stěnu, prahy, zahradu, západní banku, most a oba stavební výřezy. Ověřit plnost textů, maskování a nekolidující popisky i shodu s PNG. `render.py` je aproximace, samotný nestačí. Není-li Excalidraw dostupný, uvést konkrétně „neověřeno“, neoznačit tento bod splněný. Všechny povinné kopie bajtově souhlasí; README obsahuje konečné příkazy a úplné nové hashe. Styl náhledu odpovídá poslednímu dokončenému002, pokud existuje.

18. **Poctivé předání a review.** `result.md` uvádí stav každého bodu1–18, změřené hodnoty s jednotkami, příkazy, hashe, cesty k důkazům a známé meze. Výslovně vypořádá všechny čtyři nálezy mastera (1→body10/11, 2→12, 3→13, 4→2/3/4) i starý protispád cesty. Neoznačovat návrhovou studii za ověření finálního modelu. Po stavbě následují nejméně dvě nezávislá kola review; builder je sám neprohlašuje za provedená. Bez změny kánonu a bez commitu/pushe.

## Doporučené pořadí práce

Nejprve baseline a staré reprodukční příkazy. Potom nová volba, pevná geometrie řeky, přirozené temeno a provozní napojení. Ještě před čistopisem zkontrolovat západní kout **bez zdí** a skutečný profil cesty. Dále dokončit celé údolí/terasu/nivu a plošný odtok, následně provázat terén výřezů. Teprve poté generovat finální v1/v2, prohlédnout je, vytvořit náhledy/kopie, přepočítat README hashe a připravit result.

Výpočty a modelové opravy musí být součástí reprodukovatelného generování nebo jeho explicitního přípravného kroku. Nesmí existovat ručně opravená mapa s jiným polem než kontrolní CSV. Běžnou kalibraci v uvedených mezích proveď samostatně. Pokud se pevné podmínky skutečně vylučují, odevzdej konkrétní místo a měření; nerozšiřuj zadání o stavby či změnu řeky.
