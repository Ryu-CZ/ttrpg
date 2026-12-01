# Řeka kolem jihu Svícova — návrh k rozhodnutí

30. 11. 2026 · designer · **návrh, bez změny kánonu**

**Doporučení:** zachovat přímý sestup od hlavní brány a vést jej na vyšší most přes jižní rokli (varianta A). Řeka pokračuje od západní paty svahu kolem jižní strany a dál na jihovýchod. Za mostem začne rovnější vyvýšená terasa a cestu doprovodí šipka „Voskovice“. Domy ani pole se nekreslí.

Vizuální podklad: [situační a výškové náčrty](design-sketches.svg). Jde o návrhové schéma, ne hotový plán ani výsledek kontroly v Excalidraw. Technické předpoklady a jejich důsledky: [ASSUMPTIONS.md](../ASSUMPTIONS.md).

## 1. Co je závazné a co zůstává návrhem

Závazné podle zadání a `work/DECISIONS.md`: **dravá řeka**, jižní obtékání s odtokem na jihovýchod, rovnější protější břeh, most, vesnice za mostem a směrový popisek. Západní sráz a tamní rokle zůstávají. Sever je nahoře, měřítko půdorysu 0,12 m/jednotku. Zdivo, vnitřní cesta, brány, věž, studna a etapy 1–2 se nepřemisťují.

Výškové kroky generátoru dosud **nejsou metry**. Pro výpočty níže používám pracovní převod 1 krok = 1 m z odhadu u studny v `ARCHITECTURE.md` (001-A1). Tabulka variant jej výslovně předpokládá. Souřadnice, most a terasa zde ještě nejsou schválený kánon.

## 2. Trasa a jediná geometrie

Souřadnice níže jsou **původní jednotky náčrtu**, před závěrečným `SCALE=4` v `draw.py`: x k východu, y k jihu. Žádné otáčení půdorysu. Zachovat dnešní trasovanou západní osu až po (−74,9; 190), včetně jejích drobných zákrutů. Odstranit pouze její dnešní západní odbočení za tímto bodem.

Nové jižní řídicí body osy:

| Bod | x | y | Úloha |
|---|---:|---:|---|
| J0 | −74,9 | 190 | Napojení na zachovanou západní rokli |
| J1 | −58 | 222 | Obrat kolem jihozápadního úpatí |
| J2 | −30 | 251 | Jihozápadní oblouk |
| J3 | 0 | 278 | Jižní úpatí |
| J4 | 60 | 301,43 | Přiblížení k hřbetu cesty |
| B | 131,45 | 320 | Křížení s cestou, střed mostu |
| J6 | 215 | 341,71 | Pokračování za mostem |
| J7 | 300 | 385 | Jihovýchodní údolí |
| J8 | 420 | 460 | Odtok ven z hlavní mapy |

J4–B–J6 leží na jedné přímce. Most kříží řeku kolmo a nevisí přes vrchol oblouku. Řídicí body jsou určeny k šetrnému zaoblení s pevným průchodem bodem B a jeho tečnou; nepoužít prosté zaoblení, které B odsune. Západní úsek znovu nevyhlazovat. Finální osou musí současně pracovat terén, kresba řeky, umístění mostu i měření — nynější druhé vyhlazení v `etapa0.py` by je rozpojilo.

Referenční hladina na zachovaném západním úseku zůstává −7. Na jižním pokračování navrhuji `z_r(s) = −7 − 0,001 s`, kde s je délka osy od J0 v jednotkách náčrtu. Na lomené řídicí ose vychází B po 255,10 jednotkách (30,61 m), tedy hladina −7,255; J8 po 578,32 jednotkách (69,40 m), hladina −7,578. Builder přeměří délky po konečném zaoblení. Výškový šum nesmí vytvořit protispád či hráz v korytě.

## 3. Most a cesta: tři výškové možnosti

Předběžná délka přemostění **14 m**, průjezdná šířka **3 m** (001-A4). Jde o rezervaci prostoru pro most, ne výsledek statického návrhu ani odvození šířky řeky. Konstrukční výška a tudíž volná výška pod mostem nejsou určeny.

Osa mostu pokračuje v dnešním směru vnější cesty, jednotkový vektor k vesnici `u = (−0,251491; +0,967860)`. Pro délku 14 m jsou konce mostovky:

- hradní konec **Aₙ = (146,12; 263,54)**;
- vesnický konec **Aᵥ = (116,78; 376,46)**;
- střed **B = (131,45; 320)**.

Hradní konec prakticky navazuje na původní konec náčrtové cesty (146; 264). Od dnešního začátku vnitřní kreslené cesty u brány G = (195,4; 74,8) je k Aₙ asi **23,41 m**. Sonda dnešního `H(G, river=False)` dává **+3,862**. Vnitřní cesta od G zůstává beze změny.

| Varianta | Úroveň mostovky | Mostovka nad referenční hladinou u B při A1 | Průměrný sestup G → Aₙ po přímé cestě | Důsledek |
|---|---:|---:|---:|---|
| **A — vyšší most, doporučeno** | 0,00 | asi **7,26 m** | asi **16,5 %** | Zachová dosavadní přímý přístup a čitelnost rokle. Rovnější terasa za mostem naváže v úrovni 0. |
| B — střední most | −2,00 | asi **5,26 m** | asi **25,0 %** | Při zachování orientačního průměru 16 % potřebuje asi **36,6 m** cesty, tedy přibližně o 13,2 m více. Přibyl by oblouk či zářez vně hradu. |
| C — nízký most | −4,50 | asi **2,76 m** | asi **35,7 %** | Pro 16 % potřebuje asi **52,3 m** cesty, tedy přibližně o 28,9 m více. Vyžaduje nový návrh serpentin, svahu a napojení na vyšší vesnickou terasu. |

**Proč A:** výškový rozdíl z brány převezme dosavadní sestup a řeku překoná most. Nevytváří další stoupání na hradní straně ani potřebu otočky těsně před mostem. Nevydávám 16,5 % za univerzálně sjízdný sklon; je blízký dosavadnímu pracovnímu odhadu, ale vůz, povrch a místní maxima dosud nejsou ověřené. Před mostovkou musí být plynulé výškové napojení bez schodu a bez lokálního výstupu.

B a C jsou skutečné odlišné zásahy do krajiny, ne pouhé jiné číslo u stejné čáry. Jejich delší cesta zatím není prostorově prověřena; bez dalšího návrhu se **nesmějí stavět na dnešní přímce**. Nižší most také potřebuje výstup na vyšší terasu na vesnické straně, nebo snížení této terasy. Samotná výška nad běžnou vodou neprokazuje bezpečnost při povodni.

Materiál mostu nyní nefixovat. V půdorysu stačí dvě hrany mostovky, naznačené koncové opěry a popisek „most“. Značka nesmí svým šrafováním předstírat schválenou stavební etapu. Kdo a kdy most zřídil a kdo jej opravuje, zůstává otevřeno; případné dřevěné přemostění s kamennými opěrami by vyžadovalo pravidelnou výměnu dřeva a kontrolu po velké vodě. Není důvod nyní vymýšlet osobu stavebníka ani nový zdroj peněz.

## 4. Terasa a fyzická logika údolí

Rovnější má být **protější strana**, tedy západně od zachované západní řeky a jižně od nového jižního úseku. Nezplošťovat hradní svah. Při variantě A navrhuji úroveň terasy u Aᵥ 0,00, přibližně sedm výškových kroků nad běžnou vodou. Za opěrou cesta pokračuje téměř rovně nebo mírně klesá k vesnici. Žádné domy, pole ani jejich přesný rozsah se nezavádějí.

Dosavadní `kfar=0.2` dává při A1 asi 167% sklon a roste bez omezení; pouhé snížení tohoto parametru by naopak nechalo široký prostor těsně u vody. Potřebujeme **oddělený břeh a horní terasu**: místní přechod od rokle v pásu zhruba 30–50 jednotek, za ním mírné sklony řádově 1–3 %. Není to umělý násep sedm metrů vysoký po celé délce; je to návrh přirozeně vyvýšené terasy. Geologický původ zůstává neurčený.

Sonda bez současného říčního zářezu ukázala např. `H(0,295)=−9,99`, `H(220,330)=−8,02`, `H(300,370)=−16,82`. Část nynějšího jižního modelu tedy leží **pod navrženou hladinou**. Při zavedení řeky nestačí `min(H, hladina + sklon × vzdálenost)`: zachovalo by to vedle řeky hlubší suché prohlubně. Je nutné přemodelovat lokální údolní dno, jižní konec hřbetu a protější terasu. Tato změna generovaného terénu není doklad historického zasypávání rokle.

Terénní úprava musí být prostorově omezená: přechod od zachovaného západního modelu u J0, nová jižní rokle, protější břeh. Zachovat výškové pole u zdiva, zahrady, studny, bran a vnitřní cesty i strmost západní hradní stěny. Řeka smí protínat modelový hřbet **pod mostem**; mostovka je samostatná výška nad terénem, ne zemní hráz vytvořená tím, že se `H()` v ose cesty zvedne k vozovce.

Kontrolní řezy: západní rokle u y = −140; jižní břeh u J3; osa přístupu G–Aₙ–B–Aᵥ a cesta za mostem; příčný profil terasy. Hladinu, dno, mostovku a povrch terasy v měřeních nezaměňovat. Výška rozhraní modelu není záruka nezaplavování.

## 5. Zákres řeky, mostu a Voskovic

Pro tento hradní plán volím **jednu modrou osu**, jak uživatel připustil. Je to vědomé schematické zjednodušení; v přesné situaci se známou šířkou by dávala smysl dvojice břehů (prameny a jejich meze v oddílu 10). Zachovat barvu `#1971c2` a dosavadní nominální tloušťku řeky; v legendě napsat **„dravá řeka — schematická osa, šířka nezobrazena“**, na mapě **„dravá řeka“**. Vložit drobný směr odtoku na jihovýchodním pokračování. Nezavádět jméno řeky. Dvojici břehů lze později použít v samostatné situaci širšího okolí, až bude rozhodnuta skutečná šířka.

Most kreslit dvěma rovnoběžnými tmavými čarami vzdálenými 25 jednotek (3 m), dlouhými 116,67 jednotky (14 m). Naznačit konce/opěry a přerušit značku řeky jen pod mostovkou; po obou stranách musí zůstat zřejmé, že řeka pokračuje. Zelená osa cesty přechází středem mostu. Nové značky mostu a směru odtoku vysvětlit v legendě. Nepřidávat do plánů podzemí ani tajemství.

Šipka **„Voskovice“** patří za Aᵥ. Navržená vnější cesta pokračuje k (98; 448), šipka vede po jejím směru přibližně od (109; 406) k (98; 448). Nápis vlevo od ní kolem (28; 424), stejný font jako ostatní popisky, velikost asi 7 před `SCALE`, zelená `#2f9e44`, jednoduchý otevřený hrot. Není to nový dopravní ukazatel ve světě ani šipka toku. Vesnice začíná za mostem; šipka pouze ukazuje pokračování cesty do ní.

Vnější cesta z původního náčrtu dosud přežívá jako samostatný element `JyG4CKFoosnM7-KCvsXS0`, zatímco `ROAD` v `etapa0.py` začíná až u brány. Budoucí builder musí tuto vnější část zahrnout do společné geometrie cesty, případně starý element vynechat; nesmí vzniknout dvě překryté cesty ani se změnit vnitřní `ROAD`.

## 6. Rozvržení listu

- **Terén:** ponechat nynější severní a západní rozsah; rozšířit jižní mřížku z y = 340 na **500**. Nestačí změnit mřížku, dnešní elipsa končí u y = 340: její jižní část je nutné rozšířit nebo doplnit jižním lalokem. U zachovaných částí neměnit ořez. Řeku vést až k J8 a ponechat kolem ní souvislý kontext břehů.
- **Legenda v1 i v2:** společná kotva **LX = −200, LY = 565**, nadpis na y = 537. Všechny položky, řádky z etap i hlavní měřítko odvozovat od této kotvy; `FINISH_PLAN()` dnes obsahuje vlastní natvrdo zapsané x i y. Nejnižší část hlavní mapy končí do y = 500, proto zůstane nejméně 37 jednotek k nadpisu. Legenda se prodlouží o značku mostu a směr toku; místo pro ni rezervovat do y ≈ 730 a přeměřit textové obálky.
- **Knihovní výřez v2:** přeložit celý o **(+252; 0)**. Rám se přesune z (213; 112)–(590; 382) na **(465; 112)–(842; 382)**. Překládat zároveň půdorys patra, pohled zvenčí, rámy, texty i vlastní měřítko. Neotáčet a neměnit jejich vzájemnou geometrii. Dnešní rám by zakryl řeku od x ≈ 215.
- **Výřez věže v2:** ponechat (410; −472)–(676; 100). Knihovní rám začíná pod ním, s dosavadní mezerou 12 jednotek. Knihovní výřez bude dále vpravo než věž; je to cena za zachování čitelné hlavní situace. Severku ani hlavní hrad nepřemisťovat.
- **Měřítka:** hlavní 10m měřítko pod novou legendou; obě 5m měřítka výřezů patří k příslušným výřezům. Neměnit `SCALE=4` ani poměr 0,12 m/jednotku, rozšiřuje se list.

To je doporučené rozvržení, nikoli uživatelsky závazná sazba. Pokud se při cílové kontrole nevejdou texty, posouvat anotace/list, nikoli řeku zpět na západ nebo hradní zdivo.

## 7. Dopady na dokumenty a verze

**Studna:** poloha i kresba beze změny. Západní hladina −7 a nádvoří kolem 11–12 zůstávají, takže přibližné převýšení asi 19 kroků se zásadně nemění. Změna slova potok na řeku nezpřesňuje podzemní vodu; dosavadní hloubka studny 20–25 m zůstává nepotvrzený odhad. Ani vyšší terasa neurčuje hladinu ve studni.

**ARCHITECTURE.md:** po rozhodnutí upraví master zejména úvodní označení toku a větu „není to velká řeka“, jižní směr a přístup přes most; dále terminologii u studny a prevétu. U Voskovic rozlišit vyšší terasu od nízké nivy a zachovat malé množství zemědělské půdy. Tento návrh tyto soubory nemění a nepřidává konkrétní pole, domy, obyvatele ani novou historii.

**Etapy a rozpočty:** přirozený terén je společným podkladem. Historické stáří a materiál mostu nejsou rozhodnuty. Pokud je most zobrazen už ve v1, jde zatím o předpoklad existujícího přístupu; nedatovat stavbu do Ramonových oprav bez rozhodnutí. Zřizovatele, placení řemeslníků a rozdělení údržby mezi tvrz a vesnici lze navrhnout až s konstrukcí mostu. Zásobování bude při poruše mostu přerušené; je to skutečný důsledek jediného kresleného přístupu.

**Generátor a hashe:** až po rozhodnutí mastera vznikne `build-brief.md`. Před stavbou zaznamenat úplné sha256 dnešních v1/v2 a všech chráněných vstupů. Zpětné doplnění terénu do v1 i v2 je výslovně povoleno v `DECISIONS.md`; jejich nové hashe se proto mají změnit, ne se porovnávat s původním výsledkem jako shodné. Staré stavy a tagy zůstávají. Ověřit nezměněnou geometrii chráněných částí, reprodukovatelnost starého výchozího režimu bez nových voleb a po zavedení změny deterministickou regeneraci nových v1/v2. Aktualizaci README, kopií plánů, náhledů, commit a push řídí master/builder, nikoli tento návrh.

Výchozí sha256 ověřené při návrhu (před stavbou zkontrolovat případný souběžný posun):

```text
v1:     5fa2cb8d463c62f68bcc9c0a0f839f1636c56763a2bc5fe6fe1d4370bcc6b5dc
v2:     cbf448f3ccbc8948d0381ec2379ad9c999994d05a66a907902ad6a0e591b728a
náčrt:  a99485a796457b85d5dd8d4035a4ea156c882de349a1abdf6915db202aa6b2c3
```

## 8. Kontroly pro budoucí build brief

1. Finální osa navazuje na původní západní rokli, protéká B a odchází k jihovýchodu; model hladiny nikde nestoupá.
2. Průsečík cesty a finální řeky odpovídá středu mostu; most má změřenou délku, šířku, výšku mostovky a výslovně neznámou konstrukční výšku.
3. Výškový profil **skutečně kreslené** vnější cesty od brány k mostu neklesá směrem do hradu, při cestě od brány nikde znovu nestoupá. Most posuzovat podle mostovky, ne podle `H()` pod ní. Vypsat průměrný i maximální sklon a délku.
4. Protější terasa je rovnější; reportovat rozsah měřeného vzorku, sklony a převýšení nad referenční vodou. Zkontrolovat suché prohlubně pod hladinou a spojitost u J0. Řezy uvedené v oddílu 4 zahrnout do výsledku.
5. Souřadnice zdiva, věže, studny, bran, vnitřní cesty a staveb etap 1–2 zůstávají shodné; mění se terén, anotace a poloha celého knihovního výřezu. Západní hradní profil beze změny mimo nutné lokální napojení na jihu.
6. Žádný nový prvek hlavní mapy není zakryt legendou ani výřezem. „Voskovice“ je za mostem, „dravá řeka“ na mapě i v legendě. Šířka čáry není vydávána za šířku toku.
7. Půdorys a všechny výřezy mají správné vlastní měřítko; přeložený výřez zachová strany i rozměry. Prohlédnout celek a zvětšené změněné oblasti přímo v Excalidraw, nejen pomocí přibližného rendereru.
8. V1 i v2 vzniknou ze stejné finální geometrie; staré tagy a uživatelský náčrt zůstanou nedotčené. Každý bod doložit v `result.md`, následně dvě nezávislá review kola podle workshopu.

## 9. Otázky pro mastera k předložení uživateli

1. **Jak vysoko má most překonávat rokli?** A: vyšší most, asi 7 m nad běžnou vodou a dnešní přímá cesta (**doporučeno**); B: asi 5 m a delší přístup ve svahu; C: asi 3 m a zásadně přepracovaná cesta. Výšky jsou při pracovním převodu 1 krok = 1 m; odkaz na řezy v náčrtu.
2. **Potvrdit pro tento návrh výškový krok přibližně 1 m?** Doporučení: zatím **ponechat pracovní odhad**, rozhodnout prostorový charakter mostu a v plánu uvádět vodorovné měřítko; přesné výšky a povodňovou rezervu nefixovat jako kánon.

Přesnou jižní trasu a rozvržení listu rozhoduje podle zadání designer. Další potvrzování již schválené řeky, mostu ani existence Voskovic není potřebné.

## 10. Historické prameny

Zapracována dokončená [rešerše 001](research.md). Při návrhu jsem průběžně využil také její uložené podklady v `research-sources/`, prohlédl výřezy Křivoklátu, Okoře a značek vodstva a přečetl příslušné pasáže IVS a Unionbau. Přímé webové prameny k mostům Saint-Maurice a Taufers byly také otevřeny. Rešerše **u žádného příkladu nedoložila přesnou výšku nad určenou hladinou**, proto ji neodvozuji z fotografií. Přehled odděluje doložené údaje od použití pro Svícov:

| Předobraz | Doložené údaje | Co z něj přebírám a co ne |
|---|---|---|
| **Heinfels, Punbrugge přes Villgratenbach** | Rešerše cituje obecní popis krytého dřevěného mostu z roku 1781, s kamennými opěrami a dvěma podpěrami, celková délka 66 m. Hradní muzeum popisuje dnešní pěší trasu od mostu vzhůru k hradu. Výška nad vodou není doložená. | Příklad přístupu sestupujícího od hradu k mostu v údolí. Jde o novověký most a dnešní pěší trasu; nedokládá středověkou vozovou cestu ani náš sklon 16 %. Délka 66 m není šířka řeky. [Obec Heinfels](https://www.heinfels.at/punbrugge.html), [Burg Heinfels](https://www.burg-heinfels.com/aktuelles/7-heinfelser-turmlauf-bei-bilderbuchwetter-hinauf-zur-burgspitze.html?page_n175=9). |
| **Saint-Maurice, most přes Rhônu u château des Gouverneurs** | Federální inventář IVS, VS 17.2 (2003), s. 3: kamenný oblouk; mostovka dlouhá 42,8 m, vozovka široká 4,3 m, podélný sklon 3 % k hradu. Mostovka leží 14 m nad říčními valouny. Popisek uvádí stavbu oblouku roku 1491 a opravu 1523. | Přímý historický příklad vyššího přemostění alpské řeky u hradu. **14 m je nad valouny, nikoli doložená výška nad běžnou hladinou.** Doložená 3 % patří mostovce, ne celé cestě do hradu. Nepřenáším velikost mostu, datum ani materiál na Svícov. [IVS, PDF](https://data.geo.admin.ch/ch.astra.ivs-nat/PDF/VS00170200.pdf#page=3). |
| **Schlossbrücke / Herrensteg v Sand in Taufers přes Ahr** | Zpráva samotného zhotovitele Unionbau (2008), s. 4–5 a 9, popisuje novou modřínovou krytou dřevěnou stavbu z roku 2007: délka 22 m, celková šířka 4,80 m. Výšku nad hladinou ani sklon přístupové cesty nedokládá. | Příklad dřevěného přemostění dravé alpské řeky. **Moderní stavba**, proto nedokládá středověkou konstrukci, únosnost pro povozy ani správnost našich 14 m. Zpráva odlišuje nový krytý most od starého nekrytého a uvádí jeho uzavření kvůli stavu dřeva: užitečná analogie údržby. [Unionbau Magazin 2008, PDF](https://www.unionbau.it/wp-content/uploads/2020/04/unionbau-magazin-2008-de.pdf). |

**Závěr pro varianty:** vyšší přechod přes řeku je historicky doložená možnost. Vlastní výšky 7,26 / 5,26 / 2,76 m a rozměry 14 × 3 m jsou však **návrhové předpoklady**, ne čísla vypůjčená z analogie. Nízkou a střední variantu nelze ze zde doložených mostů vydávat za ověřený standard. Doporučení A stojí především na místní geometrii a zachování přístupu.

**Stavební půdorys versus situace:** výřez [Okoře (Razím 2024, s. 255)](https://zpp.npu.cz/pdfs/zpp/2024/03/02.pdf#page=9) ukazuje podrobné stavební zaměření velké věže; [situace Křivoklátska (Durdík 1999, obr. 1, s. 264; kresba Marie Záleské)](https://digilib.phil.muni.cz/sites/default/files/pdf/AH_24_1999_18.pdf#page=3) naopak zobrazuje krajinu s vrstevnicemi a oba břehy toků. Je to vizuálně ověřený příklad konkrétních různých účelů map, nikoli důkaz jedné univerzální kastelologické značky. Lokální kopie: [Okoř](research-sources/view-okor-plans-razim-2024.png), [Křivoklátsko](research-sources/view-krivoklat-fig1-durdik-zaleska-1999.png).

Rešerše navíc dokládá jednu modrou čáru s názvem v [archeologické přístupové mapě hradu Lopata (PDF s. 2)](https://www.archeologickyatlas.cz/cs/lokace/stahlavy_pm_naucna_stezka_f_x_france.pdf#page=2). Je to přímá analogie generalizované vody v mapě okolí hradu; zdejší potoky však neurčují skutečnou šířku svícovské řeky. Na téže mapě je vyznačen brod, proto samotné křížení vody a cesty nestačí jako značka našeho mostu.

Současný [Značkový klíč ZTM ČR](https://geoportal.cuzk.gov.cz/Dokumenty/Znackovy_klic_ZTM_CR.pdf), oddíl Vodstvo, značka 302, v podrobných topografických mapách rozlišuje čárové malé toky a širší toky s břehy a plochou; v menších měřítkách generalizuje i širší toky do čáry. **Není to závazný klíč pro stavebněhistorický hradní plán.** Naše jediná osa vychází z výslovného svolení uživatele a neznámé šířky řeky, nikoli z tvrzení, že tak mají být řeky pod hrady vždy kreslené. Podrobnější situační verze by měla šířku řeky vyjádřit.

Převzaté obrazy nebyly vloženy do návrhového SVG; to obsahuje pouze vlastní schéma a geometrii uživatelského projektu. Licence, přesná místa a meze dostupnosti pramenů jsou v oddílu 4 `research.md`. Společná závazná norma Durdíka, Plačka a Menclové doložena nebyla.

## 11. Předání designéra

- [x] Trasa řeky, most a rovnější protější terasa mají společný souřadnicový návrh.
- [x] Tři výškové možnosti jsou porovnány výpočtem; doporučení A zachovává přímý přístup. Historické analogie a jejich chybějící údaje jsou oddělené od vlastních čísel.
- [x] Rozvržení listu řeší jižní rozsah, legendu, hlavní měřítko a kolizi knihovního výřezu v2.
- [x] Šipka Voskovic má polohu za mostem i určený směr a styl.
- [x] Předpoklady, dopady na studnu a dokumenty, hashové výjimky a dvě otázky pro mastera jsou zapsané.

Návrhové SVG bylo otevřeno jako render, zkontrolován celek i popisky a opraven překryv anotace mostu. XML je syntakticky platné. Kontrolní hashe v1, v2 a uživatelského náčrtu zůstaly shodné s výchozími. Návrh neprošel stavebním review ani cílovou kontrolou hotových plánů v Excalidraw; ty patří až k následné stavbě. **Build brief vznikne po rozhodnutí mastera.**
