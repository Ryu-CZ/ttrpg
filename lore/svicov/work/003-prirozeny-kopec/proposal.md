# 003 — přirozený kopec a odvodněné údolí

30. 11. 2026 · designer · doporučení přijaté masterem v rozsahu technického návrhu, nikoli nová historie ani zaměření.

## Rozhodnutí

Doporučuji **jedno protáhlé, mírně asymetrické temeno s jižním ramenem pod věží**, nezávislé na obvodu hradu. Zachovat provozní dvůr u studny a skutečnou trasu cesty, místně upravené vstupy a zahradu. Západní skalní svah zůstane nejprudší, jeho horní obrys se však smí změnit: jinak nelze odstranit kout věž–hradba. Koryto, osa a referenční hladiny řeky i most z dokončeného 001 jsou pevné.

Podle doplnění [master-findings.md](master-findings.md) zahrnuji celý výškový obor listu: opravit východní a severní sníženiny, protější terasu vést se spádem údolí a jihovýchodně od stájí **ponechat nízký nezastavěný údolní povrch**. Nezakládat přítok, pole ani další stavby. Ten nízký povrch je pracovní niva; její skutečnou záplavovou bezpečnost nemáme doloženou.

Zadání neobsahuje další nevyřešenou volbu vkusu. Nenabízím uměle několik tvarů téhož kopce. Výrazně členitý skalní hrad podle Kalichu/Štarkova by vyžadoval nové provozní terasy a schodiště; pravidelná plošina podle zdiva by zachovala původní chybu. Ani jedno nedoporučuji.

## Východisko a předobrazy

V krajině byl nejdřív skalní kopec a údolí. Původní stavitelé využili jeho vyvýšeniny a spojili je zdivem; upravili plochy nutné pro pohyb a stavby. Etapy 1–2 se vešly do existujícího obvodu. Toto je modelová posloupnost pro návrh, **nikoli doplnění stavebníků, dat, financování či rozsahu historických výkopů do kánonu**. Dnešní oprava odstraňuje chybu generátoru, nepředstavuje novou navážku krajiny v příběhu.

Z hotové [rešerše](research.md) přebírám vztahy, ne cizí rozměry:

- **Hamrštejn**, NPÚ 2014, PDF s. 1 „Zaměření“, s. 2 historie: více výšin a sedlo v jednom hradebním obvodu. Dlouhá zeď nemusí být vrstevnicí.
- **Kalich**, Veselý 2014, s. 91 / PDF 92, obr. 76: samostatná geometrie skal a zdí; výškopis po 1 m. Vizuální dolní mez pěti křížení jednoho úseku není normou pro Svícov.
- **Sion**, stejná publikace s. 92, obr. 77; atlas s. 123–127: nižší opevněná plošina. **Rychleby**, atlas s. 146–147: terasovitý parkán. Upravovat provozní plochy místně, nesrovnávat celý kopec podle obvodu.
- **Litice**, atlas s. 209: pravoúhlý skalní příkop může být záměrný lidský zásah. U svícovského koutu ale žádný příkop schválený není; nelze jím chybu dodatečně vysvětlit.

Původ, přesné odkazy a licence jsou v rešerši. Místní obrazy Hamrštejna a Kalichu jsem také prohlédl. Výškopis dnešní zříceniny nedokládá původní základovou spáru ani hloubku studny. Žádné zdejší návrhové číslo se nevydává za měření těchto hradů.

## Co ukázalo čtení generátoru

Čteny `terrain.py`, nový `jih.py`, `etapa0.py`, související části `draw.py`, `etapy_zastavby.py`, `etapy_vez.py` a README během běžící opravy 001. **Kód jsem neupravoval.** Tento čtený stav není přejímací baseline: builder ji pořídí až po uzavření oprav 001; rovněž zohlední případný mezitím dokončený úkol 002.

1. `core_term()` počítá vzdálenost k polygonu `CORE` a původnímu kruhu věže o poloměru **84 j.** Jejich sjednocení je přímo podkladem kopce. Dnešní věž B má přitom v kresbě poloměr asi **60,42 j.** Zkreslený podstavec není jen chyba vyhlazení vrstevnic.
2. Také `noise_term()` vypíná šum podle `CORE` a starého kruhu. Pouhá výměna `core_term()` by ponechala další vazbu přírody na zdivo. Ve volbě 003 musí být přírodní šum potlačen či definován nezávisle na těchto obrysech.
3. Západní `RIVER` se před vznikem `South` **znovu trasuje podle `H(..., False)`**. Změnit toto pole před trasováním by posunulo řeku a mohlo rozbít pevné J0. Nový kopec proto patří až za výpočet a uložení geometrie 001, případně do oddělené větve se stejně pevnou osou. Nesmí přetrasovat řeku podle nového svahu.
4. Kontrola `downhill steps on path` měří starou lomenou `PATH`, nikoli skutečně kreslenou `etapa0.ROAD_PTS`. Na 336 vrcholech vyexportované vnitřní cesty ([odečet a hashe vstupů](design-road-probe.json)) jsem našel i původní sestup při chůzi k hradu: největší mezi sousedními vrcholy asi **0,10717 kroku** poblíž hlavní brány. Není to nové poškození z 003. Zachovat každý starý vzorek by odporovalo požadavku „bez protispádu“. Povolím drobnou opravu **výšky**, trasa zůstane přesná.
5. Masterův popis dokonale rovné terasy vystihuje dojem a nedostatečný podélný spád. Čtený `jih.py` již má příčný spád `TERRACE_G=0.0018` (pracovně 1,5 %) a malý západní vzestup 0,12 kroku. Není tedy doslova všude vodorovný. Oprava má řešit především vztah k podélnému sklonu údolí a stálou úroveň většiny západní terasy.
6. `lmin=-7` pouze vynechává spodní vrstevnice. Neopravuje výškové pole. Hydrologická kontrola musí zahrnout **celou mřížku**, také neviditelné a oříznuté oblasti.

## Souřadnice, výšky a pevné vazby

Vše před `SCALE=4`: x na východ, y na jih, sever nahoře. Vodorovně 1 j. = **0,12 m**, svisle 1 krok ≈ **1 m pouze pracovně**. Procenta závisejí na tomto převodu. Výška terénu není výška podlahy ani koruny zdi.

`H0` označuje dokončené pole 001 včetně oprav; `L(s)` jeho referenční hladinu, `s` obloukovou vzdálenost po pevné ose od J0. Nezaměnit hladinu s nižším dnem. Hlavní společný výškový údaj pro starší stavební výřezy je `Z_REF = H0(WELL_C)`. Zachovat jej; u čteného stavu **11,904412**. U studny je tedy převýšení vůči západní referenční hladině −7 asi **18,904 kroku**, podmíněně 18,9 m. To neurčuje skutečnou hloubku ani napájení studny.

Pevné: temeno **S=(43; −52), H=12,6**; studna **(78,66667; −154,66667)**; její okolí; poloha bran, vnitřní i vnější cesty; zahradní plocha a skalní hrana; stavby a jejich podlahy. Most má stále mostovku **0**, 14 × 3 m, střed **(131,44882; 320)**; nepřevádět stavební ±0 nádvoří na nulu mostovky.

## Nové pole kopce

Doporučená jednoduchá výchozí funkce, bez zdí a bez původní kružnice věže:

```text
dy = y + 52
c(y) = 43 − 0.09 dy
u = (x − c(y)) / 185
N(x,y) = 12.6
         − 0.0064 (sqrt((x−43)^2 + (y+52)^2 + 8^2) − 8)
         − 0.4 u^2 − 4 u^4
         − 0.000032 max(0,dy)^2
```

Podélně protáhlé temeno pomalu klesá k severu, k jihu získává nižší rameno. Čtvrtá mocnina vytváří zaoblené rameno a strmější bok, nikoli ostrou hranu podle hradeb. Všechny koeficienty jsou **návrhové předpoklady**, ne geologie potvrzená měřením. Není třeba přidávat náhodné skalky. Builder smí kalibrovat šířku 175–200 j. a jižní člen 0,000025–0,000040 podle číselných a vizuálních kritérií; polohu temene a ochranné vazby nemění.

Rozsah přechodu ke krajině určit hladkou elipsou `rho = hypot((x−55)/250, (y+105)/340)`: plná váha nového tvaru do 0,70, plynulý přechod k údolnímu podkladu do 1,00. Použít alespoň C1 přechod, doporučeně `smooth5(t)=6t^5−15t^4+10t^3`. **Tato elipsa je podpora zásahu, ne výsledný obrys kopce ani neměnný prstenec vrstevnic.** Nová oprava údolí se uplatní i mimo ni.

Do `N` nesmí vstupovat vzdálenost od `CORE`, obvod hradeb nebo věžový poloměr. Smí do něj vstupovat poloha chráněných provozních ploch až v samostatné vrstvě úprav:

- **Dvůr u studny:** hladce zachovat `H0` v elipse kolem studny s poloosami 60 × 80 j.; plná ochrana do normalizovaného poloměru 0,70, doběh do 1,30. Celý areál se tím nezploští. Studna ani její výškový údaj se neposunou.
- **Cesta:** plný společný výškový profil v pruhu přibližně ±1 m, doběh úpravy do ±2,5 m. V branách šířku přizpůsobit jejich průchodu, nevytvářet rozšíření cesty ani další konstrukci. Profil popisuje oddíl níže.
- **Brány, stavební prahy, pata dřevěných schodů:** místní plochy průchodů, nikoli maska celého hradebního obvodu. Zachovat návaznost na podlahy. Nezakládat samostatný kruhový val kolem každých dveří.
- **Předhradí, zahrada:** zachovat jejich původní provozní plochy a schválenou skalní hranu. Vnější svah plynule navazuje; zahrada nad cestou a stájemi zůstane vysoko. Zde je vztah k opěrné zdi oprávněnou stavební úpravou.
- **Západní skála:** zachovat úzké opravené koryto 001 a jeho napojení z obou stran. Horní skalní svah se mění. Rozhraní určovat výškou nad hladinou a krajinou, ne odstupem od zdi. Výchozí přechod staré/nové skály 3–7 kroků nad místní hladinou se smí upravit, pokud by zachovával starý kout; nesmí zasáhnout chráněné koryto.

Lokální numerická zkouška v [design-study.svg](design-study.svg), skript [design-probe.py](design-probe.py), odečty [design-probe.txt](design-probe.txt): s původním zdivem v1 mizí horní pravoúhlý podstavec, západní zeď kříží více výškových úrovní, u věže vzniká nižší rameno. Jde o **zkoušku tvaru před celkovou opravou údolí a všech provozních návazností**. Záměrně ukazuje surové vrstevnice i pod stavbami. Nenahrazuje finální plán, kontrolu založení ani kontrolu v Excalidraw. Úzký hustý pás u řeky a místní přechody u bran ještě vyžadují doladění v celém modelu. Ve zkoušce zůstalo H(S)=12,6 a H(studna)=11,904412; v ose věže vyšlo 11,820511, v řešeném zlomu (−81;−48) 10,878352 oproti původním 11,805986. To jsou odečty konkrétní lokální zkoušky, nikoli závazné výšky všech základů.

## Cesta, dvůr, zdi a výřezy

Výšku měřit po skutečné `ROAD_PTS` a celé vnější cestě, včetně společných konců. Při chůzi od mostu do hradu má profil neklesat. Doporučená oprava starých drobností je plynulá monotónní obálka starého profilu: minimální zvýšení lokálních poklesů, nejvýše **0,15 kroku**, bez změny koncových výšek. Vodorovná část je dovolena; schod či ostrá ploška před branou nikoli. Vnější cesta, most a povrch za mostem se výškově zachovají podle 001. Pokud by k opravě vnitřní cesty nestačilo 0,15, doložit konkrétní místo a neskrývat změnu pod „vyhlazení“.

Nevynucovat, aby celá věž stála na jedné vrstevnici nebo aby celá hradba ležela na stejném stupni. Na západním lomeném úseku očekávám průchod alespoň dvěma celočíselnými úrovněmi souhrnně, ne uměle předepsaný počet na každém segmentu. Opakované pravoúhlé ohyby sousedních vrstevnic ve stejném koutě nesmějí zůstat ani se jen přesunout o pár jednotek.

Stavební podlahy, +7 m vstup a ochoz zůstávají vztažené k dosavadnímu společnému stavebnímu datu. **Nižší přírodní terén pod věží neposouvá její podlaží.** V půdorysu vykreslit vrstvy i přes myšlený průběh základů a přerušit je pouze skutečnou kresbou zdiva. U základů měřit terén na obou stranách. Nenavrhovat nové opěrné konstrukce nebo základové stupně jen jako domnělou historickou jistotu.

Ve v2 jsou i odhadované pohledy: aktualizovat **jen jejich terénní čáry/zemní maskování** ze stejného pole. V knihovním pohledu vzorkovat terén po venkovním líci hradby; v řezu věží po radiálním směru vstupu přes `TC`. Odečítat `Z_REF`, nikoli `H(TC)` nebo nulu mostovky. Stavební geometrie, výšky, výřezy, jejich rotace a rozmístění se nemění. Podzemní zdivo v pohledu skrýt terénní maskou, v řezu odlišit zeminu mimo konstrukci. Nepublikovat závěr o hloubce základů: model ukazuje povrch, nikoli průzkum podloží. Pokud stávající nakreslená spodní hrana stavby zůstane nad novým povrchem, kalibrovat místní rameno v povolených mezích; neponechat stavbu levitovat.

## Celé údolí — vypořádání masterových nálezů 1–3

### Sever a východ: žádný skrytý druhý odtok

Pevná osa řeky je jediným údolním recipientem. Opravit neviditelné nížiny severně a východně; nezkrátit mřížku a nezamaskovat je `lmin`. Výchozí krajinná obálka mimo koryto je `L_local + 0.5 + 0.018 d`, kde `d` je vzdálenost k pevné ose v jednotkách náčrtu. Je to pomocný plynulý svah (pracovně 15 %), **ne nový všude platný břeh**. Slouží jako spodní návrhový podklad vzdálenějšího severního/východního úbočí, pod vyšším kopcem se neuplatní. Připojit plynule k existujícím břehům, provozním plochám a nízké nivě; neudělat ostrý val podle hranice elipsy nebo obdélníku.

Samotné `max(H, obálka)` není dostatečné: může založit mělké uzavřené kapsy. Po složení krajiny provést kontrolu a potřebnou minimální modelovou opravu bezodtokých sníženin, např. **priority-flood s výtoky pouze do pevného koryta** a minimálním spádem 0,1 % tam, kde nejde o chráněnou provozní rovinu. Nezpevňovat a nesnižovat náhodné okraje mřížky jako falešné výtoky. Výtok koryta na severním či jihovýchodním okraji je legitimní pokračování řeky; vnitřní říční síť musí dál odtékat po proudu podle 001.

Požadavek je fyzikální výsledek: z každé suché souvislé plochy existuje cesta do koryta bez stoupání, žádné izolované minimum a žádná suchá plocha pod místní hladinou. Uměle vyhloubená studna se tím neřeší. Při změnách mimo plochy 001 nejde o porušení jejich ochrany; při kolizi s pevnými výškami je nutno najít místní plynulé napojení, nikoli vymazat ochranu.

### Protější terasa: podélný spád a malé zvlnění

Změnu dosavadní terasy nyní výslovně opravňuje masterův bod 5. Zachovat její rovnější charakter, břeh, most a výšku u vesnické opěry **Aᵥ = 0**. Podélný spád má sledovat údolí, nejméně pracovně **0,4 %**, nebo větší místní spád referenční hladiny. Pro návrhové jednotky:

```text
m(s) = max(0.00048, −dL/ds)          # alespoň 0,4 % při pracovním svislém měřítku
T_long(s) = −integrál od sB do s m(q) dq
T(s,d) = T_long(s) − 0.0018 (d − dAv) + zvlnění
```

Na jižní řece se starým spádem hladiny 0,001 vychází podélně asi 0,83 %. Na západě i při téměř vodorovné referenční hladině alespoň 0,4 %. Přechod derivací vyhladit. `dAv` a `sB` odečíst z konečné geometrie, u opěry obvykle `dAv≈58,33 j.`. Jednoduchá vzdálenost/nejbližší segment nesmí tvořit švy mezi meandry: podélnou souřadnici na horní terase hladce pokračovat, při ose zachovat skutečné `s` a hladiny.

Drobné zvlnění nejvýše ±0,05 kroku; doporučeně podélná složka amplitudy 0,04 s vlnovou délkou nejméně 700 j. a příčná amplitudy 0,025 / nejméně 180 j. Zvolit hladkou fázi, odečíst hodnotu u Aᵥ a utlumit u mostu, cesty a břehu. Tyto malé amplitudy chrání slabý podélný spád; náhodný šum 0,35 kroku sem nepatří. Výsledný gradient musí být ověřen, nikoli odvozen jen z koeficientů. Požadovat přibližně **0,5–3 %** v horní ploše mimo banku a napojení; důležitější je odtok a plynulost než dosažení dekorativního zvlnění.

### Jihovýchodně od stájí: zachovat nízký povrch

Oblast přibližně x 260–420, y 180–340 na hradní straně řeky ponechat jako **nízkou část údolí uvnitř oblouku**, ne druhou vysokou terasu. Tvar vymezit oblými přechody a skutečnou vzdáleností k řece; obdélník je pouze kontrolní okno. Cíl mimo vlastní břeh: asi **0,6–1,5 kroku nad místní referenční hladinou**, mírný příčný/podélný odtok, žádná přesně vodorovná deska −6. K severu a ke stájím plynule roste do kopce, k řece klesá. Podkladovou obálku z předchozího oddílu zde nahradit touto nižší obálkou. Nevytvořit novou prohlubeň mezi dvěma vysokými lemy.

Nekreslit domy, pole ani další cesty. Nízká niva může být při velké vodě zaplavovaná; nemáme průtoky ani povodňovou hladinu, takže ji neoznačovat jako bezpečnou stavební parcelu. V mapě není nutný nový trvalý nápis „niva“; vysvětlení a řez patří do dokumentace návrhu.

## Kontroly a předání

Závazná čísla, výstupy a měřitelné přejímací body jsou v [build-brief.md](build-brief.md). Builder začíná až po dokončení 001, z jeho konečného stavu. Novou volbu `hill=1` přidá jako opt-in s výchozím vypnutím; staré režimy včetně `south=1` musí zůstat reprodukovatelné. Znovu vzniknou v1 i v2, jejich náhledy a kopie a úplné hashe v README. Styl náhledu převezme z posledního dokončeného stavu 002, pokud již bude hotov; neimplementuje jej podruhé.

Pro návrh byly čteny podklady, prohlédnuty reference a oba místní srovnávací stavy a provedena lokální numerická zkouška. Celková hydrologie, definitivní založení, finální profily a cílové zobrazení jsou **dosud neověřené kroky stavby a dvou nezávislých kol review**, nikoli hotový výsledek. Kánon, zdrojový náčrt, generátor ani klíčové mapy jsem neměnil. Builder neprovádí commit ani push; dokumenty kánonu aktualizuje master.
