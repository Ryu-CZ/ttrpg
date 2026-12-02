# 006 — etapa 4: návrh (designér, 2. 12. 2026)

**Návrh, ne kánon.** Jméno *Rychta* pro dosavadní Přijímnu je pracovní, pravopis a přejmenování v kánonu a plánech čekají na potvrzení uživatele (DECISIONS.md, konec). Vychází z rozhodnutí uživatele v `work/DECISIONS.md`, oddíl 006 (včetně upřesnění krbů z 2. 12. 2026), a z náčrtu `uzivatel-nacrt-etapa-4.png`. Předpoklady jsou v `work/ASSUMPTIONS.md` jako 006-A1 až 006-A19. Uživatel 2. 12. 2026 zvolil doporučené varianty S1, T1 a K-B (DECISIONS.md, oddíl „006 — volby u návrhu etapy 4“), shrnutí je v oddílu 10. Kreslení v4 začne až po úkolu 007 (zesílení hradeb ven a úprava terénu mění v1–v3), oddíl 11.

Souřadnice: jednotky náčrtu (1 j. = 0,12 m), sever nahoře. Výšky v metrech od nádvoří ±0 u studny (Z_REF), jeden krok vrstevnic ≈ 1 m (001-A1, 003-A2). Rozměry jsem změřil z generátoru v3 (`etapa3.py` spuštěný do scratchpadu) a terén z vrstevnic `work/004-etapa-3/teren/teren.excalidraw`, interpolací mezi sousedními vrstevnicemi (přesnost asi ±0,3 m).

## 1. Výchozí stav v3 (změřeno)

| Část | Co je ve v3 | Míry | Terén |
|---|---|---|---|
| Kuchyně se síní (etapa 1, prodloužená v etapě 3) | zděná, přizděná k východní hradbě vlastní vyzdívkou; jeden prostor kolem ohně; krb a athanor zády k sobě na jižní zdi, společný komín; dveře do dvora, do dílny, do skladu, dvířka do zahrady; 3 okna do dvora | zdi 0,78 m (WK), hloubka od líce hradby 6,6 m, uvnitř 72,6 m², šířka 5,2–6,1 m, délka podél hradby asi 13 m; dvorní líc 11,2 m + nový úsek k rohu K3_NW (112; −176) | −0,4 až 0,0 |
| Sklad (etapa 3) | nová dvorní zeď 0,78 m s dveřmi a větracím otvorem; ostatní strany jsou štít kuchyně, osamělá zeď a hradba | uvnitř 43,5 m², dvorní líc 6,4 m (K3_NW → (117; −229)), šířka uvnitř až 6,8 m | asi −1,3 |
| Osamělá zeď (sever skladu) | románská | tloušťka **0,36 m** | — |
| Vjezd (prostor za vnitřní branou, mezi skladem a severní hradbou) | volný, vede jím cesta z průchodu G2 do nádvoří | 57 m²; sever–jih 7,35–7,47 m (hradba – osamělá zeď), západ–východ 7,7–8,5 m; osa cesty 1,7–2,6 m od osamělé zdi (měření 006), vstupuje do nádvoří v (118,8; −248,4) | −1,0 až −1,3 |
| Trojúhelník u hradby = místnost vnitřní brány | průchod G1 z předhradí (zeď 0,87 m) a G2 do vjezdu (zeď 0,72 m), ohyb mezi nimi | uvnitř asi 30 m²; severní hradba 1,1 m, SV zeď 0,98 m | asi −1,05 až −1,4 |
| Hradba jádra | koruna = ochoz +7,0, cimbuří +8,0 (čárkovaně ve v3); ochoz bez střechy na koruně, jak ho v3 kreslí u SZ křídla („ochoz 1,11 m bez střechy“). **U severní a východní hradby v1–v3 výšku koruny ani ochoz výslovně neurčují** (`H_WALL` +7 je obecná výška hradby), proto je to pro etapu 4 předpoklad 006-A15 | tloušťka asi 1,0–1,1 m | — |
| Střechy kuchyně a skladu | pultové, padají od hradby do dvora, jedno vyústění v (102; −173,5) | výšky ve v3 neurčené | — |
| Stáje v předhradí | ohrada se zdmi 0,78–0,82 m; východní zeď je vnější zeď předhradí; západní zeď jen úsek y −58 až +5; mezi jejím jižním koncem a bránou otevřeno; příčná zeď u y ≈ −12 (0,6 m, ne přes celou šířku); v SZ rohu mezera asi 2 m | uvnitř asi 79 m², délka 19,3 m, šířka 4,1–4,6 m (na jihu se zužuje na 2,5 m); severní díl asi 7 × 4,4 m | sever −6,0 až −6,4, jih −7,1 až −8,3 |
| Vnější brána | dva zděné pilíře, průjezd 2,5 m | 7,2 × 3,8 m, pilíře 5,3 a 6,4 m² | asi −7,8 |
| Cesta v předhradí u stájí | — | 2,5–3 m od západní zdi stájí | −6,2 až −6,9 |
| Rychta (dosud Přijímna; etapa 3) | hlavní ubytování, kachlová kamna 1,1 × 1,1 m, samostatný komín u hradby (004-A8, navržen jako odstranitelný) | 96,5 m² na podlaží | — |
| Studna | rumpál s klikou na východ | od středu ke dvornímu líci kuchyně 3,0 m; klika asi 3,2 m od rohu K3_NW | ±0 |
| SZ křídlo (etapa 3) | patro +7 = ochoz, pultová střecha 30°, přesah 0,4 m, zadní zeď na vlastní podpoře vedle hradby | jeho východní cíp končí 2,46 m od prodloužené dvorní čáry vjezdu | — |

Mění se: kuchyně, sklad, vjezd, trojúhelník, stáje a vnější brána (nová patra a střechy) a Rychta (kamna pryč, knihy). Beze změny zůstávají věž, dílna, knihovna, SZ křídlo, studna, cesta a terén.

## 2. Dějiny etapy (proč teď, kdo, z čeho)

- **Proč:** řád už nějakou dobu funguje, knihy přibývají a počet členů se ustálil (kánon: obvykle 7 lidí, nejvýš 12). Místa ubývá pro knihy, ne pro lidi. Ubytování se proto stáhne k jedinému ohni nad kuchyní a uvolní Rychtu pro knihy. Návštěvníků s právem čtení může přibývat (bydlí v hostinci ve Voskovicích, LORE), a proto vzniká čítárna mimo jádro, aby nikdo cizí nemusel projít vnitřní branou.
- **Kdo a z čeho:** stavebníkem je řád. Zdroj peněz kánon neurčuje a nechávám ho otevřený. Dřevo pochází z okolních lesů, kterých je podle kánonu hodně. Hrázděné patro je lehčí než zděné a nezatíží staré zdi a hradbu tolik jako kámen (006-A1). Kámen jde jen na nové nosné části: pilíře ve vjezdu, přizdívky, příčnou zeď, komíny a průčelí brány.
- **Doba:** odpovídá kroku 4 pracovního modelu v ARCHITECTURE.md („Renesanční adaptace: … předsazená patra, lávky a kryté průchody zmenšují plochu nádvoří“) a zásadě „předsazené hrázděné konstrukce do nádvoří, anglický jettying“. Letopočty nezavádím.
- **Co se změní jinde:**
  - *Zásobování:* zásilky knih dál přijíždějí vozem do předhradí a do jádra se nosí branou G1–G2. Severní pole vjezdu (asi 2,3 × 7,8 m, kryté, mimo cestu) může sloužit jako kryté místo pro složení a třídění zásilek pod knihovními místnostmi. To je jen návrh užití.
  - *Provoz:* do čítárny nosí knihy členové řádu z jádra přes G2, G1 a předhradí, asi 25 m (odhad z plánu). Návštěvník vejde hlavní branou, strážce ho zkontroluje a pustí do čítárny přímo z předhradí.
  - *Oheň:* otevřený oheň zůstává v kuchyni (krb), v dílně (athanor) a ve věži. Nově přibudou tři krby: čítárna v přízemí, čítárna v patře a strážce. Kamna v Rychtě zaniknou (oddíl 6).
  - *Hlídání:* strážce vnější brány bydlí u brány. Hlídač v trojúhelníku hlídá vnitřní bránu i knihy (oddíl 4). Ochoz jádra zůstává souvislý.
  - *Každodenní život:* všichni obyvatelé spí nad kuchyní a jedí v ní. Kuchyně tím ještě víc ztělesňuje kánonové „místo setkávání u jediného ohně“.
  - *Údržba:* hrázdění potřebuje průběžně opravovat výplně a nátěry. Pultové střechy odvádějí vodu do dvora a do předhradí, nikdy na ochoz ani přes hradbu.
  - *Voda a hygiena:* vodu nosí obyvatelé ze studny, která je 3 m od kuchyňských dveří. V patře je jen voda v džbánech. Prevét na východní hradbě nenavrhuji, protože by přesahoval přes hradbu. Ubytovaní používají nádoby v noci a stávající prevéty (na západní hradbě z etapy 1 a v Rychtě, 004-A9). Ten v Rychtě zůstane přístupný z ochozu, ne z knihovních místností. Strážce a čítárna potřebují vodu a prevét v předhradí. **To je zatím neřešené a otevřené**, uživateli to nepředkládám jako otázku.

## 3. Konstrukce 2. patra (východní křídlo jádra)

Jedno souvislé patro nad kuchyní, skladem, vjezdem a trojúhelníkem, **podlaha +3,8**. Je to stejná úroveň jako sál knihovny, mezipatro Rychty a mezipatro SZ křídla, takže budoucí propojení nebude potřebovat schody (006-A2).

| Prvek | Návrh | Původ čísla |
|---|---|---|
| Podlaha patra | +3,8; trámy 0,30 m + prkna → podhled +3,45 | 006-A2 |
| Světlé výšky dole | kuchyně asi 3,4 m; sklad asi 4,7 m; vjezd pod trámy 4,45–4,75 m, pod průvlakem (spodek +3,10) 4,1–4,4 m; trojúhelník asi 4,5 m | změřený terén − podhled |
| Světlá výška patra | 3,0 m → koruna stěn +6,8, vazný trám +7,05 | jako SZ křídlo (LQ_CR, v3) |
| Dvorní stěna patra | hrázděná (sloupky, paždíky, vzpěry, omítnuté výplně), asi 0,2 m, na zděném přízemí | 006-A3 |
| **Převis do nádvoří** | **0,45 m**: stropní trámy kolmo na dvorní líc vyčnívají přes zděnou korunu přízemí a nesou práh hrázděné stěny. Pod hlavními sloupky jsou krátké šikmé vzpěry (konzoly) opřené o zeď. Rozteč polí asi 2,4 m | 006-A3, 006-A4; reference uživatele |
| Kde je převis | dvorní líc kuchyně, skladu a vjezdu, rovnoběžně s líci přízemí | výklad náčrtu, viz níže |
| Kde převis není | hradba, SV zeď, zeď G1 a vnější zdi předhradí: **nic nepřesahuje přes hradbu** | DECISIONS |
| Zadní stěna patra | zděná 0,5 m. Stojí na vlastní vyzdívce kuchyně u hradby; u skladu a vjezdu na nové vnitřní podpoře 0,5 m vedle hradby, jako SZ křídlo. Nad +7 pokračuje jako zadní zeď střechy | jako SZ křídlo (LW_SUP, LQ zadní zeď) |
| **Ochoz** | **zůstává na koruně hradby +7,0**, bez střechy, 1,0–1,1 m, cimbuří +8,0. Patro ani střecha na něj nesahají. Výhled přes cimbuří na vnější patu zdi je volný | 006-A15 (jako v3 u SZ křídla); výšku a šířku koruny změří nejdřív krok K1a ve v3 po úkolu 007 |
| Střecha | pultová 30°, padá do dvora, přesah 0,4 m přes převis; okap asi +6,8; horní hrana u vnitřního líce zadní zdi asi +11,1 nad kuchyní a asi +11,2 nad skladem (změřeno, `mereni.md`; na vnějším líci zadní zdi o 0,3 m výš). Šindel jako ve v2/v3 | 006-A5; sklon jako SZ křídlo |
| Voda | střecha → žlab na okapu → svody do dvora. Vyústění z v3 (102; −173,5) se přesune k věžičce, pokud vznikne (oddíl 7). Ochoz se odvodňuje jako dosud chrliči ven | — |
| Výška hradby proti patru | (platí, pokud K1a potvrdí korunu +7,0) koruna +7,0 leží 0,2 m pod korunou stěn patra (+6,8 → vazný trám +7,05). Střecha začíná na zadní zdi uvnitř a nad ochozem stoupá asi o 4,1–4,5 m. Zvenku je vidět nad cimbuřím asi 3,1–3,5 m | výpočet |

**Výklad náčrtu (designér rozhodl, k informaci):** v náčrtu jsou na západě dvě červené čáry. Vnitřní sleduje líce přízemí, vnější je jedna přímka od severní hradby k dílně. Kdyby čelo patra leželo na vnější přímce, převis by u rohu K3_NW měřil asi 1,75 m a u ohybu kuchyně asi 1,2 m. To už není „malý přesah s mírně vystupujícími trámy“, ale arkýř na sloupech. Proto beru vnější čáru jako značku převisu a čelo patra vedu rovnoběžně s líci přízemí ve stálé vzdálenosti 0,45 m. Lom mezi kuchyní a skladem se na čele patra opakuje.

**Jižní konec patra** stojí na stávající zdi mezi kuchyní a dílnou. Pult kuchyně tam končí zděným štítem, kterým prochází komín kuchyně a athanoru. Střecha dílny ani věž se nemění.

**Statika:** neověřena. Těžké knihy mají podle ARCHITECTURE.md stát „na pevných konstrukcích; předsazená patra spíše pro lehčí studovny a lůžka“. V knihovních místnostech proto stojí regály u zadní zděné stěny a nad průvlaky. Pás převisu (0,45 m + 1 m) slouží ke čtení u oken a regály v něm nestojí (006-A6).

### Nosná cesta po úsecích

- **Kuchyně:** trámy kolmo na dvorní líc přes rozpětí asi 6,1 m. Na straně hradby leží na vyzdívce kuchyně, na straně dvora na koruně dvorní zdi, odkud vyčnívají jako převis. Zatížení nad kuchyní jsou lůžka, ne knihy.
- **Sklad:** trámy také kolmo na dvorní líc, rozpětí až 6,8 m, s knihovním zatížením. Na straně hradby leží na nové vnitřní podpoře 0,5 m (sklad ztratí asi 3,3 m²). Osamělá zeď (0,36 m) trámy nenese, je to jen příčka. Pokud trámy vycházejí příliš silné, přidá se jeden podélný průvlak na dvou sloupcích uprostřed skladu (rozhodne řez, 006-A7).
- **Vjezd:** viz oddíl 4.
- **Štít kuchyně a skladu** (dnešní příčná zeď K3, 0,78 m) pokračuje patrem až pod střechu jako **požární zeď** mezi ubytováním (komín) a knihami. Prochází jí jedny dveře.

### Plochy a kapacita (odhad z půdorysu, 006-A17; builder změří v K3)

| Místnost (patro) | Plocha | Užití |
|---|---|---|
| nad kuchyní | asi 86 m² (72,6 dole + převis a tenčí stěny − komín) | jizba u komína asi 10 m², vnitřní schody do kuchyně asi 3 m², chodba asi 10 m², ložnice asi 63 m² → 12 lůžek × 5 m² (004-A2) = 60 m²; kánon: obvykle 7, nejvýš 12 lidí |
| nad skladem | asi 45 m² | knihy |
| nad vjezdem | asi 56 m² | knihy |
| trojúhelník +3,8 | asi 30 m² | knihy (strážnice T1 nad nimi na +7) |
| Rychta (dosud Přijímna) | 96,5 m² na podlaží | knihy, bez ohně |
| čítárna | asi 30 + 30 m² | čtení, knihy jen dočasně |
| strážce nad branou + sklad nad stájemi (předhradí, K-B) | asi 20 + 45 m² | byt strážce s krbem; sklad mezi strážcem a čítárnou |

## 4. Vnitřní brána (vjezd a trojúhelník)

**Vjezd zůstává otevřený.** Patro ho přemosťuje dřevěným stropem na jednom průvlaku. Klenbu nenavrhuji: osamělá zeď (0,36 m) neunese její tlak a sklad by kvůli novému opěrnému zdivu ztratil asi 6 m² (006-A7).

| Prvek | Návrh |
|---|---|
| Průvlak | západ–východ, osa **4,6 m** od osamělé zdi, dub asi 0,30 × 0,35 m, délka asi 8 m. Leží na zděném pilíři v dvorní čáře (0,6 × 0,6 m), na jednom středním pilíři (0,6 × 0,6 m) a na zdi G2. Bez středního pilíře by měl rozpětí 8 m s knihami, což je pro dubový trám příliš (006-A7) |
| Stropní trámy | sever–jih: jižní pole 4,6 m (od přizdívky osamělé zdi k průvlaku), severní pole asi 2,3 m (od průvlaku k nové podpoře 0,5 m u severní hradby; 4,6 + 2,3 + 0,5 ≈ 7,4 m = šířka vjezdu) |
| Osamělá zeď | přizdívka 0,4 m na straně skladu → 0,76 m, nese jižní konce trámů vjezdu (sklad ztratí asi 2,7 m²) |
| Cesta | jižní pole 4,6 m, cesta 2 m. Okraj cesty je 0,69 m od středního pilíře (x ≈ 150) a 1,34 m od dvorního pilíře (x ≈ 121); požadavek ≥ 0,5 m splněn (změřeno, `mereni.md`) |
| Světlá výška průjezdu | 4,45–4,75 m pod trámy, 4,1–4,4 m pod průvlakem (spodek +3,10; terén −1,0 až −1,3). Požadavek ≥ 4,0 m (006-A7) |
| Převis vjezdu do dvora | 0,45 m na výložných trámech nad dvorním pilířem, nad koncem osamělé zdi a nad severní podporou. Práh převisu má pole 4,6 a 2,3 m |
| Odstup od SZ křídla | čelo patra vjezdu (s převisem) zůstane asi 2,0 m od východního cípu SZ křídla. Spojení obou křídel nenavrhuji |
| Střecha vjezdu | pokračuje pultem kuchyně a skladu (padá na západ). Severní konec je zděný štít na podpoře 0,5 m vedle hradby. Ochoz na koruně (1,0–1,1 m) vede podél něj mezi cimbuřím a štítem. Štít kryje římsa se spádem do dvora, takže voda nejde na ochoz |

**Trojúhelník (místnost brány):** patro +3,8 navazuje bez schodu přes zeď G2 (dveře) na knihy nad vjezdem. Je to knihovní místnost asi 30 m². Ochoz tu běží po třech korunách (severní hradba, SV zeď, zeď G1) a uvnitř tohoto kruhu nejde postavit pultovou střechu, aniž by voda tekla na ochoz nebo střecha stoupla nad +15. Proto vznikne **malá strážní věž (T1, zvolena uživatelem):** zdi trojúhelníku se zvednou v kameni nad korunu do asi +10 (006-A16). Strážnice hlídače je na úrovni ochozu +7,0 a ochoz jí prochází dveřmi ze severu a z jihu, jak to bývá u věží na obvodu hradeb. Má okna na příchod k G1 z předhradí a do vjezdu. Střecha je stanová s hřebenem asi +13 (006-A16), takže přečnívá sousední pult (+11,2). Okap nepřesahuje vnější líc. Vodu odvádějí chrliče, které jako jediné vyčnívají (jako ve v3). Na třech krátkých úsecích tím zanikne cimbuří +8. Obranu a výhled tam přebírají okna a střílny strážnice v každé stěně a ochoz prochází volnými dveřmi. Knihy zůstávají o patro níž (+3,8). Podmínka uživatele: výhled a průchodnost ochozu musí zůstat. Ověří je řez K7 (oddíl 11).

**Spojení obou bloků ve 2. patře:** jedno patro +3,8 bez schodů: ubytování → (dveře v požární zdi) → knihy nad skladem → knihy nad vjezdem → (dveře ve zdi G2) → knihy v trojúhelníku → (schody 3,2 m) → strážnice +7 a ochoz.

## 5. Vnější brána, stáje, čítárna

Podle upřesnění uživatele má **čítárna dvě podlaží**: přízemí je dnešní severní díl stájí, nad ním je patro. Stáje se tím zmenší na jižní díl (asi 45 m²). Je to důsledek uživatelova zadání a nepovažuji ho za otevřenou otázku.

| Část | Podlaží | Úroveň | Plocha (uvnitř, odhad) |
|---|---|---|---|
| Čítárna, přízemí | dnešní severní díl stájí | −6,2 (srovnaná podlaha, terén −6,0 až −6,4) | asi 30 m² |
| Čítárna, patro | nad ní | −2,8 (3,4 m nad přízemím) | asi 30 m² + převis |
| Strážce a sklad, patro | nad jižním dílem stájí a nad branou | −3,6 | asi 45 m² nad stájemi + asi 20 m² nad branou |
| Stáje | jižní díl | −7,1 až −8,3 (beze změny) | asi 45 m² |

- **Výšky:** patro nad branou −3,6, podhled −3,95. Světlá výška průjezdu je asi 3,85 m nad prahem (−7,8), pod stájemi 3,1–4,4 m (006-A8). Výšku oblouku brány v3 neurčuje, builder ji v pohledu neuvede níž než podhled.
- **Nové zdivo:** (1) západní zeď 0,78 m od jižního konce stávající západní zdi k bráně, se dveřmi do stájí (asi 1,4 × 2,4 m, 006-A9) a se samostatnými dveřmi ke schodům strážce; (2) příčná zeď přestavěná přes celou šířku na 0,78 m a vytažená do střechy jako **požární zeď** mezi čítárnou a strážcem; (3) komíny (oddíl 6).
- **Stěny patra:** k předhradí (západ) hrázděná s převisem 0,45 m. Podhled převisu je asi 2,3–3,0 m nad cestou u strážce (cesta klesá k bráně) a asi 3,0 m u čítárny; cesta vede 2,5–3 m od zdi. Na východ a k příchodu (jižní čelo brány) je stěna **zděná**, protože je to vnější strana a hrází se obrana proti ohni. Nic nepřesahuje vnější líc. Východní zeď stájí je ale v kánonu „tenká opěrná zeď“, která nekryje obránce. Patro na ní mění její roli a statika není ověřená: zeď se zesílí, nebo patro ponesou vlastní sloupy u zdi (006-A10). Po schválení se to zapíše do ARCHITECTURE.
- **Výhled:** předhradí nemá ve v1–v3 ochoz a nenavrhuji ho (006-A10). Výhled na patu vnější zdi zajišťují okna a střílnová okénka patra ve východní zdi. Proti dnešku je výhled lepší, protože dnes je za zdí jen střecha stájí.
- **Střechy:** pultové 30°, padají do předhradí, horní hrana na východní zdi bez přesahu ven. Čítárna je o 0,8 m výš než blok strážce. Požární zeď mezi nimi přečnívá střechy.
- **Čítárna:** vstup z předhradí mezerou v SZ rohu, rozšířenou na dveře. Návštěvník projde jen hlavní branou a předhradím, do jádra se nedostane. Uvnitř vedou dřevěné schody podél západní zdi od vstupu k jihu (rozdíl 3,4 m, 17 stupňů po 0,20 m, asi 4,3 m dlouhé, šířka 0,9 m; 006-A18). Mezi čítárnou a strážcem nejsou dveře, takže návštěvník nemá cestu k bráně zevnitř.
- **Strážce a sklad:** vlastní dřevěné schody v jižním dílu stájí u nové západní zdi, se samostatnými dveřmi z předhradí. Výška schodů je asi 3,5–3,9 m, tedy asi 19 stupňů po 0,20 m (006-A18). Strážce je tak u průjezdu za několik vteřin a do stáje nemusí. **Rozdělení (K-B, zvoleno):** strážce bydlí nad průjezdem brány a krb má v komíně ve východním pilíři brány (006-A19). Sklad leží nad stájemi mezi strážcem a čítárnou, takže strážce s čítárnou nesousedí a vidí na příchod k bráně.

## 6. Oheň a knihy

| Oheň | Kde | Komín | Nejbližší knihy |
|---|---|---|---|
| Kuchyňský krb + athanor | jižní zeď kuchyně (beze změny) | společný; prochází patrem v jižní místnosti ubytování a ústí asi 1 m nad horní hranou střechy, asi +12,1 (006-A11) | za požární zdí K3, asi 13 m |
| Teplo ubytování | **bez vlastního ohně** (uživatel): ubytování ohřívá komínové těleso a strop nad kuchyní. Jižní místnost u komína je denní jizba (asi 10 m²), ložnice leží severněji | — | žádné |
| Čítárna přízemí a patro | krb na požární příčné zdi, ústí na sever do čítárny | jeden komín se dvěma průduchy v příčné zdi | knihy se přinášejí dočasně a leží na stolech u oken v severní polovině, **≥ 3 m od ohniště** (006-A12) |
| Strážce | krb nad průjezdem brány (K-B) | vlastní komín ve východním pilíři brány (006-A19) | žádné; od čítárny ho dělí sklad |
| Rychta | **kamna se odstraní** a s nimi celý samostatný komín u hradby (004-A8 ho navrhl jako odstranitelný bez zásahu do hradby). Rychta je bez ohně a slouží knihám | — | — |

Knihy nikde nesousedí s ohněm. Mezi ubytováním a knihami je zděná požární zeď K3. Čítárna má oheň v jižní a knihy v severní polovině. V knihovních místnostech jádra (sklad, vjezd, trojúhelník) oheň není. Svícovské svíce mají chladný plamen a jsou jediné světlo mezi knihami (kánon).

## 7. Komunikace

- **Ubytovaní:** z jizby u komína **vnitřními schody přímo do kuchyně** (asi 3 m² v kuchyni u požární zdi, 006-A18), takže k jídlu a k ohni nechodí přes nádvoří. Do nádvoří vedou kuchyňské dveře nebo věžička S1.
- **Knihovníci:** do knih +3,8 věžičkou S1, nebo z ubytování dveřmi v požární zdi. Dál bez schodů přes sklad, vjezd a trojúhelník. Do strážnice a na ochoz +7 vedou vnitřní dřevěné schody v trojúhelníku (3,2 m). Ochoz vede od trojúhelníku po severní hradbě k SZ křídlu a na jih podél východní hradby za patrem až k dílně, kde končí slepě. Kolem věže nevede (ARCHITECTURE), takže je to řetěz, ne okruh. Věžička S1 končí na +3,8.
- **Návštěvníci:** hlavní brána → kontrola u strážce → předhradí → čítárna. Branou G1 neprocházejí. Knihy jim nosí členové řádu.
- **Strážce:** vlastní schody u brány. Na ochoz jádra nemá přístup (předhradí ochoz nemá).
- **Schodiště S1 (zvoleno uživatelem):** renesanční **schodišťová věžička** ve vnitřním rohu K3_NW, kde se láme dvorní líc kuchyně a skladu. Má točité (vřetenové) schody, vnější poloměr asi 1,25 m, zeď 0,4 m, vnitřní průměr asi 1,7 m (006-A13), a vede z nádvoří do +3,8. Do ubytování a do knih má samostatné dveře, každé na jedné straně požární zdi. Věžička je zděná a obě dveře jsou plné, okované, aby oheň z ubytování neprošel přes schodiště ke knihám. Profil workshopu ji doporučuje: „stair turret in the corner of two wings“. Ve dvoře zabere asi 5 m². Od kliky rumpálu zůstane 1,67 m volno a od obruby studny 1,42 m (změřeno; s poloměrem 1,6 m by to bylo jen 1,33 a 0,89 m, proto je věžička menší). Vyústění svodu z v3 se přesune vedle ní.

## 8. Renesanční nádech (bez nových osob, čísel a dějin)

- Hrázdění s pravidelným rytmem polí a jednotnou výškou oken v patře. Okna jsou obdélná, dřevěná, s pevným rámem a příčlí (křížová okna). Pod převisem jsou zdobně tvarované vzpěry.
- Zděné části mají omítku, nároží jsou zvýrazněná a rámy oken a portálů jsou kamenné. Sgrafito je možné na omítnutém přízemí kuchyně a na průčelí brány. Jako česká renesanční technika je **ověřeno** (Adršpach, *Památky* 2024, `research.md` 9); motiv je jen návrh.
- Schodišťová věžička (S1) má osmibokou nebo válcovou šachtu, malou bání se šindelem a kamenný portál.
- Vnější brána dostane na jižním čele **zděný štít s renesančním obrysem** (stupňovitý nebo s volutami), který zakrývá pultovou střechu. Podobný, menší štít má čítárna na severním konci. Tvar štítu se navrhne až v pohledu.
- Podloubí nenavrhuji. Vjezd už je krytý průjezd a další sloupy by zúžily nádvoří u studny.

## 9. Precedenty

| Téma | Příklad | Stav |
|---|---|---|
| Převis (jettying): trámy stropu vyčnívají přes nižší stěnu a nesou práh horního patra | REFERENCES.md: lookingatbuildings.org.uk (The jetty); Briscoe et al. 2018 (UCL) | **ověřeno** (`research.md` 1): Stell & Tait 2016 uvádějí u anglických městských domů 15. stol. převis 0,53–0,61 m (1′9″–2′). Naše 0,45 m je záměrně menší („přesah je malý“) |
| Hrázděná horní patra na kamenném přízemí kolem malého dvora hradu | Burg Eltz (půdorysy Bock 1875 v `reference/goticke/`) | **ověřeno částečně** (`research.md` 3): správa hradu Eltz uvádí hrázděné konstrukce; styk se zdivem nedoložen |
| Průjezd stavebním křídlem | Křivoklát | ověřeno v `work/004-etapa-3/research.md` (bez rozměrů) |
| Patrová komunikace do nádvoří | Zvíkov, arkádový ochoz | ověřeno v 004 research.md (Památky 1/2022) |
| Místnost vrátného u brány | Deal Castle, Restormel (plány English Heritage) | **ověřeno** u brány (`research.md` 4); místnost *nad* průjezdem zůstává kandidát |
| Ochoz procházející věží dveřmi | Tower of London, Wall Walk (HRP) | **ověřeno částečně** (`research.md` 5): dnešní trasa, původní stav nedoložen |
| Vřetenové schodiště v koutě dvou křídel | Hrubý Rohozec, Nové Dvory (NPÚ) | **ověřeno částečně** (`research.md` 6): dispozice doložena, průměr ne |
| Více kouřovodů v jednom komínovém tělese; krb a pec zády k sobě | Svícov kánon (kuchyně + athanor); obecně | kánon / kandidát |
| Čítárna s dozorem, knihy se přinášejí | Clark, *The Care of Books* (1901), řetězové knihovny (Hereford v `reference/goticke/`) | zdroj v projektu; konkrétní provoz je kandidát |
| Zatížení knihovní podlahy, rozpětí dubových trámů | Hereford 2021: 7,5 kN/m² (moderní knihovní podlaha) | **ověřeno částečně** (`research.md` 7): rozpětí dubových trámů nedoloženo, statika zůstává předpoklad 006-A6/A7 |

Výška komína +1 m nad střechou **nenalezena** v historickém pramenu (`research.md` 8), zůstává předpoklad 006-A11. Rozteč polí 2,4 m nebyla ověřena (`research.md` 2), zůstává 006-A4. Zakřivené konzoly pod převisem jsou doložené.

## 10. Volby uživatele (rozhodnuto 2. 12. 2026)

Uživatel přijal všechna tři doporučení („použiju tvoje doporučení“, DECISIONS.md). Alternativy S2, T2 a K-A se nekreslí.

1. **Schodiště S1:** renesanční schodišťová věžička v koutě kuchyně a skladu (006-A13) a malé vnitřní schody z kuchyně do jizby ubytování (006-A18). Oddíl 7.
2. **Trojúhelník T1:** malá strážní věž do asi +10 se strážnicí na úrovni ochozu +7, knihy pod ní na +3,8 (006-A16). Hradba se na třech úsecích zvedne nad cimbuří. Výhled a průchodnost ochozu musí zůstat; ověří je řez K7. Oddíl 4.
3. **Komíny K-B:** strážce bydlí nad průjezdem brány a krb má v komíně ve východním pilíři brány. Sklad leží mezi strážcem a čítárnou. Čítárna má komín na požární příčné zdi se dvěma průduchy (006-A12, 006-A19). Oddíly 5 a 6.

Pravopis jména Rychta dál čeká na potvrzení uživatele. Otevřené zůstávají i tyto body, ale uživateli je jako otázky nepředkládám: koruna a ochoz severní a východní hradby (006-A15, nejdřív je změří K1a), voda a prevét pro strážce a čítárnu, statika knihovních podlah a východní zdi předhradí.

## 11. Co se nakreslí (verze v4, kroky ≤ 10 min)

**Pořadí úkolů:** nejdřív se dokončí úkol 007 (`work/007-hradby-teren`): hradby zesílí ven, terén se upraví a v1–v3 se tím zpětně změní, včetně otisků v README. Kreslení v4 začne až potom. Vnitřní líce hradeb a vnitřní budovy se podle rozhodnutí 007 nemění, takže míry z oddílů 1–7 platí dál. Vnější líc a pata zdi se ale posunou ven a kontrola „nic za vnějším lícem hradby“ se měří proti v3 po úkolu 007.

Nový `maps/nastroje/etapa4.py` (spouští `etapa3.py`) → `maps/svicov-plan-v4-etapa4.excalidraw`. V1–v3 se kreslením v4 nemění. **Regrese:** na začátku každého briefu builder vygeneruje v1–v3 příkazy z `maps/nastroje/README.md` platnými v tu chvíli, ověří shodu s odevzdanými soubory v `maps/` a jejich sha256 zapíše jako **otisk v1–v3 v době zahájení** (`work/006-etapa-4/build/otisky-<brief>.txt`). Po každém kroku musí v1–v3 dát stejný otisk. Pevné hashe z 2. 12. 2026 se nepoužívají, protože je úkol 007 změní.

Patra a řezy jdou do samostatných výřezů, ne čárkovaně přes plán (profil). Výřezy mají měřítko plánu, neotočené, sever nahoře. Nové zdivo etapy 4 dostane vlastní výplň, odlišnou od etap 0–3 (builder zvolí šrafu, např. křížovou), a položku v legendě. Hrázdění má vlastní značku: dvojitá tenká čára se šikmými vzpěrami, zapsaná do legendy.

Kreslí se zvolené varianty S1, T1 a K-B, bez popisku „k potvrzení“.

| Krok | Obsah | Kontrola |
|---|---|---|
| K0 | kostra `etapa4.py`, titul v4, legenda etapy 4 (výplň, značka hrázdění) | v1–v3 se stejným otiskem jako v době zahájení |
| K1a | **měření, nic se nekreslí:** koruna a ochoz severní a východní hradby, SV zdi a zdi G1 ve v3 po 007 (výška, šířka, vnitřní a vnější líc); míry vjezdu a skladu z oddílu 1 | proti 006-A15 a oddílu 1; odchylka nad 0,2 m → stop a zpráva |
| K1b | vjezd: dvorní a střední pilíř, přizdívka osamělé zdi, podpora u severní hradby | cesta ≥ 0,5 m od pilířů |
| K1c | podpora 0,5 m u hradby ve skladu | plocha skladu 37,6 m² (± 2 m²) |
| K1d | věžička S1, vnitřní schody z kuchyně, přesunuté vyústění svodu | od obruby studny ≥ 1,4 m, od kliky rumpálu ≥ 1,6 m |
| K2a | předhradí: nová západní zeď s dveřmi, příčná zeď přes celou šířku | průjezd brány a cesta volné |
| K2b | komíny K-B (východní pilíř brány; příčná zeď se dvěma průduchy), schody čítárny a strážce | schody se vejdou; nic nezužuje průjezd |
| K3a | výřez 2. patra +3,8: obrys s převisem 0,45 | nic za vnějším lícem hradby (v3 po 007) |
| K3b | hrázděné a zděné stěny, požární zeď, komín kuchyně | — |
| K3c | místnosti, dveře, plochy v m², ochoz na koruně, obrys T1 | plochy proti tabulce v oddílu 3 |
| K4 | výřez pater předhradí −3,6 / −2,8 (strážce nad branou, sklad, čítárna) | podhled převisu nad cestou ≥ 2,2 m |
| K5 | řez C–C kuchyní (hradba, ochoz z K1a, zadní zeď, pult 30°, převis se vzpěrou) | okap nesahá na ochoz; výšky z oddílu 3 |
| K6 | řez D–D vjezdem sever–jih (průvlak, pilíř, cesta) | světlá výška pod průvlakem ≥ 4,0 m |
| K7 | věž T1: půdorys +7 a řez | ochoz průchozí; výhled na vnější patu zdi ne horší než přes cimbuří |
| K8a | pohled z nádvoří: obrys a rytmus polí východního křídla | — |
| K8b | pohled z nádvoří: okna, vzpěry, věžička | — |
| K8c | pohled z předhradí: blok brány a čítárny se štíty (výšky štítů se zapíší jako předpoklad) | — |
| K9 | popisky, otisky, světlý a tmavý náhled, README | otisky v1–v3 jako v době zahájení |

**Briefy pro buildera** (pořadí a → e, každý začne až po převzetí předchozího masterem):

| Brief | Kroky |
|---|---|
| `build-brief-a.md` | K0, K1a, K1b, K1c |
| `build-brief-b.md` | K1d, K2a, K2b |
| `build-brief-c.md` | K3a, K3b, K3c, K4 |
| `build-brief-d.md` | K5, K6, K7 |
| `build-brief-e.md` | K8a, K8b, K8c, K9 |

Builder: pi `openai-codex/gpt-6.2-sol`, thinking medium. Reviewer: jiná rodina, než má builder.

## 12. Pomocníci použití pro tento návrh

Spuštěni s povolením uživatele z 2. 12. 2026, každý na jeden úkol a potom ukončen.

- **Researcher**: codex `gpt-6.1-terra` s webem v panelu wA:p7 (`research-brief.md` → `research.md`). Ověřil precedenty v oddíle 9, protože návrh potřeboval zdroje k číslům a vzorům. Výsledek: 8 témat ověřeno aspoň částečně, 0 vyvráceno, 1 nenalezeno (výška komína).
- **Builder**: pi `openai-codex/gpt-6.2-sol` v panelu wA:pA (`mereni-brief.md` → `mereni.md`, skripty v `mereni/`). Nezávisle změřil v generátoru v3, nic v `maps/` nezměnil. Výsledek: šířka vjezdu a plocha skladu sedí; opravil jsem podle něj osu cesty, horní hranu střechy (+11,1/+11,2 místo +10,7/+11,3) a velikost věžičky S1 (původní poloměr 1,6 m byl 0,89 m od obruby studny).
- **Reviewer**: pi `claude-bridge/claude-sonnet-5-5`, tedy jiná rodina než builder (`review-brief.md` → `review.md`). Verdikt: přijmout po opravách (1 blokující, 10 opravit, 8 drobností). Zapracoval jsem všechny nálezy: ochoz východní hradby jako předpoklad, řetěz místo okruhu, T1 a cimbuří, podhledy v předhradí, schody z kuchyně, vodu a prevéty, plochy, kratší kroky kreslení a opravená čísla.

Pro zapracování voleb a build-briefy (2. 12. 2026) jsem pomocníky nespouštěl.
