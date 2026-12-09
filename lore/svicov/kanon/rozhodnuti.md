# Rozhodnutí a otevřené body (píše jen master)

Kánon je v `ARCHITECTURE.md`, `LORE.md`, `NEXT_STEPS.md`; tady jen rozhodnutí pro běžící úkoly workshopu.

## Rozhodnutí uživatele

- 30. 11. 2026: potok na jihu neodtéká na západ (vlevo z náčrtu). Obtéká Svícov z jihu a teče dál na jihovýchod.
- 30. 11. 2026: na břehu za potokem (směrem od hradu) je terén rovnější. Pravděpodobně tam budou pole, ta ale nejsou součástí tohoto projektu a nekreslí se.
- 30. 11. 2026: přes potok vede most; za mostem začíná vesnice. Na cestu přidat šipku s nápisem „Voskovice“.
- 30. 11. 2026: pod hradem teče **dravá řeka**, ne potok (mění dřívější „dravý horský potok, není to velká řeka“). Kánon v ARCHITECTURE.md upraví master po dokončení úkolu 001. Šířka jedné čáry je na skutečnou řeku málo; na plánu hradu, kde řeka není hlavní, to stačí. Uživatel neví, jak se řeka v plánech hradů běžně zaznamenává: zjistí researcher, designer navrhne.
- 30. 11. 2026 (dřívější, platí): klíčové verze se nepřepisují, kromě zpětného doplnění věcí z dřívější etapy. Terén a potok patří do etapy 0, takže se doplní do v1 i v2 a v README se aktualizují hashe.
- 30. 11. 2026: commit a push po každém logickém celku (repo ttrpg, main). Tagy nemazat ani nepřesouvat.
- 30. 11. 2026: PNG náhledy v tmavém režimu jako v Excalidraw (úkol 002, ve frontě po 001).
- 30. 11. 2026: terén nemá kopírovat lomy hradby (hlavně napojení věže na zeď); zdi obepínají přirozený kopec, mohou protínat víc vrstevnic, věž může stát níž. Podle reálných vzorů (úkol 003, po 001).
- 30. 11. 2026 (po náhledu 001): rovnější má být i protější (západní) břeh zachované západní rokle, nejen jižní terasa. Pokračovat bez ptaní, dokud výsledek neodpovídá zadání.
- 30. 11. 2026: terén pořád kopíruje pravý úhel mezi věží a zdí; řeší úkol 003 hned po 001 (výslovně i tento kout).

## Otevřené (kdo rozhoduje)

- (vyřešeno masterem 30. 11. 2026 podle pokynu uživatele „pokračujte“, bez dalších otázek): most varianta A z `001-potok-jih/proposal.md` (mostovka v úrovni 0, asi 7 m nad vodou, přímá cesta od brány). Výškový krok zůstává pracovní odhad asi 1 m, nefixovat jako kánon. Uživatel to uvidí v náhledu a může změnit.
- Trasa, terasa, rozvržení listu: podle návrhu designera.
- 30. 11. 2026 (master, review-2 nález 1): dorovnání uzavřených prohlubní na západním protějším břehu za úzkým korytem (pás d 8–44, `CH_FILL`) se **přijímá** jako odchylka od fix-1 bod 5. Důvod: zvedá jen místa pod nebo u hladiny vedle koryta, což odpovídá požadavku uživatele na rovnější protější břeh; horní terasa (d ≥ 45) zůstává beze změny. Uživatel to uvidí v náhledu.

## 003 — kontrola odtoku vynechána (uživatel, 30. 11. 2026, 23:35)

Uživatel: „kontrolu louží může přeskočit.“ Kritérium 11 build-brief (nezávislá topologická kontrola odtoku, mapa směrů) se neprovádí a review ho nevyžaduje. Krok 3 jen bez dokládání; případná existující oprava sníženin může zůstat. Ostatní kritéria (12, 13 včetně „bez protispádové kapsy“ jako vizuální úsudek) platí.

Upřesnění (uživatel, 30. 11. 2026): „proveď pouze vizuální kontrolu a pokračuj, nebo to vrať; muselo by vznikat v kopci jezero, aby to bylo kritické.“ Odtok se kontroluje jen vizuálně na náhledech. Kritická vada je pouze uzavřená prohlubeň na kopci, kde by stála voda (jezírko). Rozpracovanou úpravu odtoku v kopec.py buď dokončit, nebo vrátit.

## 003 — strmější sráz pod věží (uživatel, 1. 12. 2026)

Uživatel poslal náčrt `work/003-prirozeny-kopec/uzivatel-nacrt-sraz-u-veze.png`: sráz u věže výrazně strmější, vrstevnice napojené jen u brány, na západě končí. Přijato jako bod 6 briefu 003. Konce vrstevnic jen se značkou skalní stěny. Řeka, most a břeh z 001 a sklon cesty se nemění. Builder dostane bod 6 ve fix-1 spolu s nálezy review 1; běžící práci master nepřerušuje.

## 003 — fix-1: pás koryta a sklon cesty (master, 1. 12. 2026)

- **Pás koryta (varianta A).** Do d < 8 přesně H0. Za hranicí d = 8 plynulý náběh zpět nad hladinu. Výjimka z kritéria 10 build-brief: v úzkém pásu za d = 8 smí terén ležet pod místní hladinou nejvýš o 0,105 kroku, jen tam, kde už H0 na hranici d = 8 leží pod hladinou (builder naměřil 660 vzorků, min −0,1043). Důvod: přijatý břeh z 001 je chráněný; mělký pás u koryta odpovídá břehové čáře. Zamítnuto: B (porušuje nález 1), C (skok terénu).
- **Sklon 20,63 %** platí pro příchod od mostu k bráně (Aₙ–G). Vnitřní cesta: bez protispádu, změna nejvýš ±0,15 kroku proti H0. Strmé místo u G1 (113 % v H0) je původní stav; zdokumentovat, neskrývat.
- **Malé úkoly.** fix-1 se dělí na fix-1a až fix-1d; každý projde review před dalším.

## 003 — míra detailu a posun řeky (uživatel, 1. 12. 2026)

Uživatel: „Dávej pozor, ať kopec neřeší až moc detailně, pouze zjevné problémy. Řeku můžete na jihu přimknout blíž k věži a tím možná posunout nebo natočit most.“

- Kopec: opravovat jen zjevné vady viditelné v náhledu (kout podle zdí, jezírko, terén pod vodou, protispád cesty, rozbitý popisek). Číselná kritéria build-brief slouží jako vodítko; review je neblokuje, pokud náhled vypadá přirozeně.
- Řeka na jihu se smí přiblížit k věži; most se smí posunout nebo natočit. Tím se uvolňuje ochrana „řeka, most a břeh z 001 beze změny“ pro jižní úsek. Severní a východní tok a protější břeh zůstávají. Řeší se spolu se srázem (fix-1d).

## 004 — etapa 3, zadání (uživatel, 1. 12. 2026)

Uživatel zadal etapu 3 náčrtem a vizí `maps/svicov-plan-etapa3-vize.excalidraw`, „pokud zbude čas do 6 ráno“. Pořadí: 003 → 002 → stavba 004. Rešerše a návrh 004 běží souběžně s 003, protože nesahají na stejné soubory. Zadání a otevřené otázky: `work/004-etapa-3/brief.md`. Do schválení uživatelem nejde o kánon.

- Pilíře knihovny (uživatel, 1. 12. 2026): horní patro je o něco menší; horní pilíře stojí na spodní zdi knihovny, u obranné zdi na ní v jejím propadu; pod každým pilířem se nosná zeď v patře níž zpevní/rozšíří.

## 003 — od velkého k malému (uživatel, 1. 12. 2026)

- Builder nesmí pálit čas na detailech vrstevnic. Nejdřív velký tvar kopce, náhled, kontrola masterem; detaily až potom a jen zjevné.
- Pořadí oprav: 1a (dokončit bez ladění tolerancí) → 1d (hrubý tvar srázu a řeky, náhled, stop) → 1c → 1b.
- Odchylky řádu 1e−5 kroku a menší se neřeší.
- Zaseknutí agenti (uživatel, 1. 12. 2026): master smí ukončit session agenta, který dlouho pálí tokeny na drobnosti nepotřebné pro plán. Potom zreviduje jeho zadání (důležité body nahoru, drobnosti vyřadit) a spustí čerstvého.

## 003 — dokončit před etapou 3; most pod věží (uživatel, 1. 12. 2026)
- Úkol 003 se dokončí dřív, než začne návrh a stavba etapy 3 (004). Rešerše 004, která už běží, smí doběhnout; designer na 004 začne až po 003.
- Odtok z kopce a tvorbu kaluží/jezírek neřešit do detailu. Vypadá z oprav: spád terasy (nález 4) a hledání jezírek. Zůstává jen to, co je zjevně vidět v náhledu.
- Hlavní cíl zbytku 003: **most pod věží** lehce bránitelný, realistický, pokud možno panoramaticky nad srázem řeky. Návrh polohy dělá designer (`most.md`), builder ho provede v opravě 1d.

## 003 — uzavřeno (master, 1. 12. 2026)

- Oprava 2 hotová a ověřená vizuálně i otisky, commit c5b3c7f. Otisky: v1 1f89ce5b750e1b1b, v2 c90013b5ccaed848 (plné v `maps/nastroje/README.md`).
- Přijaté výhrady: sráz ~62°, pás +0,31 u cesty, mezera ≤0,21 m u paty zdi, popisek prevétu bez odkazové čáry. Výstup nebyl kontrolován přímo v Excalidraw, jen v PNG náhledu.
- K potvrzení uživatelem: most varianta A a přeložení příchodu podle `003-prirozeny-kopec/most.md` (ohyb cesty pod hradbou podle Vitruvia 1.5.2, obdoba Loket).

## 004 — otevřené volby (rozhoduje uživatel)

- Jméno vstupního domu: doporučeno **Přijímna** (alternativy Vstupnice, Podvěží, Dům u Schodů). Pracovně se kreslí Přijímna.
- Přízemí SZ křídla: doporučeno **otevřené podloubí** (alternativa zděný spodek s průchodem). Pracovně se kreslí podloubí.

## 003 — sraz až ke zdivu (uživatel, 1. 12. 2026)
- Sráz začíná přímo na patě věže a hradby a ostře kopíruje jejich líc. Vrstevnice končí na zdivu, mezi zdivem a srazem není mírný pás (náčrt `003-prirozeny-kopec/uzivatel-nacrt-sraz-u-veze.png`). Dřívější přijetí „mezera ≤0,21 m“ neplatí. Oprava fix-3a (věž a hradba k bráně), fix-3b (běh 1 k převětu).

## 004 — vstupní dům a SZ křídlo (uživatel, 1. 12. 2026)
- **Vstupní dům (pracovně Přijímna) vyplňuje celé průčelí** podle vize: trojúhelník mezi JZ hradbou, severním obloukem věže a čarou od jižního konce knihovny ke vstupu do věže. V etapě 3 je to **hlavní ubytování**, dokud knihy nezačnou zabírat další prostory mimo knihovnu. Dosavadní malá místnost v v3 je chyba návrhu.
- **SZ křídlo:** otevřené podloubí zůstává variantou. Pokud se použije, dostane křídlo **vnější nosné pilíře (opěráky) do dvora** jako hlavní těleso knihovny.
- **SZ křídlo, doplněk:** navrhnout nižší variantu podloubí, která stylem kopíruje hlavní loď knihovny.
- Otevřené: jméno vstupního domu (Přijímna se pracovně drží; uživatel nenamítl).

## 004 — Přijímna, SZ křídlo, topení (uživatel, 1. 12. 2026)
- **Přijímna: V2, tři podlaží, ale nižší** (návrh `004-etapa-3/navrh-r2.md`). Budova zároveň slouží jako **schodiště na ochoz a ke vstupu do věže** (nahrazuje dřevěné schody z etapy 1). Výklad mastera k „nižší“ (k potvrzení): úrovně ±0 / +3,8 / +7,0 zůstávají (sál knihovny, ochoz, vstup do věže), nižší je obal: horní podlaží částečně v krovu, okap níž než +10,0.
- **SZ křídlo: varianta 2a-A** – nižší klenuté podloubí do +3,4, mezipatro +3,8, patro +7,0, vnější opěráky jako knihovna.
- **Topení Přijímny:** v etapě 3 kamna; v další etapě, až se sem rozšíří knihovna, se odstraní.
- Důsledek pro kánon: hlavní ubytování od etapy 3 je Přijímna (LORE.md dosud uvádí kuchyni jako budoucí hlavní ubikace) – upravit LORE.

## 005 — most pod věží na JZ (uživatel, 1. 12. 2026)

- Náčrt `005-most-pod-vezi/uzivatel-nacrt-most-pod-vezi.png`. Plošina pod srázem věže zůstává a nese cestu. Nahrazuje variantu A z `003-prirozeny-kopec/most.md` (most na JV a příchod po východním rameni).
- Most přes řeku jihozápadně pod věží, v místě kde řeka teče nejblíž pod srázem. Cesta od něj vede na východ po plošině pod věží a pak stoupá k severovýchodu k bráně.
- Důvod uživatele: útočníci jsou po celé cestě pod palbou z věže a hradby; méně místa pro obléhací stroje před první branou.
- Místo starého mostu na JV: most odstraněn, svah upraven na sráz (bílé vrstevnice v náčrtu). Stará cesta od mostu k bráně zaniká.
- **Platí od etapy 1** (cesta vedla pod věží vždy). Mění se v1, v2 i v3; otisky v README se aktualizují.
- Poznámka mastera: příchozí od mostu má hrad po levici (krytý štítem), opak pravidla Vitruvia 1.5.2. Uživatel rozhoduje podle palby a prostoru u brány; nechává se.
- **Hotovo (master, 1. 12. 2026):** kroky K1–K8 podle `005-most-pod-vezi/navrh.md` a `kroky.md`; revize 1 (Sonnet) bez blokujících nálezů, nálezy 1–3 opraveny (K7, L1). Přijato: dlouhá rovná mostovka s nájezdem na plošině (revize 1, nález 4).

## LORE — studna (uživatel, 1. 12. 2026)

- Veřejně se ví, že Ramon studnu prohloubil, protože výkopové práce někdo viděl. Tajné (DM) je, že v ní našel jeskyni. Nahrazuje „o výkopu nikdo nevěděl“. Upraveno `LORE.md` (oddíl DM ONLY) a `ARCHITECTURE.md` (zmínka o jeskyni přesunuta jen do DM poznámek).

## 006 — etapa 4 (uživatel, 2. 12. 2026)

Náčrt: `006-etapa-4/uzivatel-nacrt-etapa-4.png` (červeně přes v3). Reference přesahu: `006-etapa-4/uzivatel-reference-presah-hrazdeni.png`.
- Řád písařů už nějakou dobu funguje, hromadí knihy a počet členů se stabilizuje.
- **Spojité 2. patro** nad kuchyní, skladem, vnitřní bránou (vjezd/průjezd zůstává otevřený) a severovýchodním trojúhelníkem. **Také nad vnější bránou a stájemi** na JV. Potvrzeno: „vjezd“ = vnitřní brána na severu, „brána“ = vnější brána se stájemi.
- Budovy mají **renesanční nádech**. Částečně přesahují do vnitřních prostor hradu, **nikdy přes hradbu**: ochozu hradby a výhledu na případné nepřátele pod vnější stranou zdi nesmí být bráněno.
- **Využití 2. patra:** nad kuchyní ubytovny; nad skladem a nad vnitřní bránou knihy; trojúhelník u hradby knihy a hlídač; nad vnější bránou a stájemi sklad a ubytování strážce brány, na JV konci čítárna pro návštěvníky s právem čtení.
- **Veškeré ubytování se přesouvá do kuchyně a nad ni.** Přijímna přechází na knihy (potvrzeno). Zbytek je pro knihy. **Knihy nejsou u ohně.**
- **Čítárna:** knihy se do ní nosí jen dočasně. Do obou pater čítárny a ubytování strážce vnější brány se přidají **krby** (potvrzeno uživatelem 2. 12. 2026; přesné umístění krbů a komínů určí návrh). Ubytovny nad kuchyní mají teplo z kuchyňského komína.
- **Přesah je malý, v anglickém stylu** (vložené trámy mírně vystupují ven, případně trojúhelníková konzola/vzpěra o zeď trámy drží). Reference: hrázděný dům s převisem nad ulicí, ale **u nás jen jedno patro**.
- Důsledek pro kánon: LORE.md uvádí Přijímnu jako hlavní ubytování; po schválení návrhu upravit.

## Jméno Přijímny a vrstevnice (uživatel, 2. 12. 2026)
- Uživatel navrhl jméno **Rychta** (psal „richta“) pro dosavadní Přijímnu: Svícov technicky rychtáře neměl, ale bydlel zde správce, pokud nějaký byl. Master doporučuje moderní pravopis **Rychta** (skloňování: v Rychtě, z Rychty). Pravopis k potvrzení; do potvrzení se jméno v kánonu ani v plánech nemění, návrh 006 ho používá jako „Rychta (Přijímna)“.
- **Vrstevnice** jsou finální: legenda v plánech zůstává „vrstevnice (stejný výškový krok, silnější každá pátá)“.

## 007 — hradby a vrstevnice (uživatel, 2. 12. 2026)
- Souhlas s návrhem mastera: tenká hradba na korunách, **zesílení směrem ven** (vnitřní líc a plán vnitřních budov se nemění). Cílová tloušťka je návrh (asi 1,8–2,0 m na patě podle precedentu: Rabí asi 2 m, Praha 1,8–2,4 m), upřesní designer.
- **Terén se upravuje, hradby se nepřesouvají.** Zlom svahu má ležet u paty hradby, ne odsazen od ní (jinak má útočník rovnou plošinu u zdi). Vrstevnice nemají ostře kopírovat lomy hradby; mají být přirozeně zaoblené.
- Zasahuje etapu 0, tedy i v1–v3 (zpětné doplnění, výjimka z 30. 11. 2026); hashe v README se aktualizují.
- Bašty/rondely a příkop na mírných stranách: **neřešit teď**, patří k rozhodnutím etapy 4 (otevřené).

## 006 — volby u návrhu etapy 4 (uživatel, 2. 12. 2026: „použiju tvoje doporučení“)
- **Schodiště:** S1, renesanční schodišťová věžička v koutě kuchyně a skladu + malé vnitřní schody z kuchyně do ubytovny.
- **Trojúhelník u hradby:** T1, malá strážní věž do asi +10 se strážnicí na úrovni ochozu +7. Hradba se na třech úsecích zvedne nad cimbuří; výhled a průchodnost ochozu musí zůstat (podmínka z rozhodnutí 006, bude ověřena v řezu K7).
- **Krby a komíny v předhradí:** K-B, strážce bydlí nad průjezdem brány, krb v komíně ve východním pilíři brány; sklad mezi strážcem a čítárnou; čítárna má komín na požární příčné zdi (dva průduchy).
- Koruna a ochoz východní hradby (+7,0) zůstávají předpokladem etapy 4 (ASSUMPTIONS), dokud se nezměří.
- Pořadí: nejdřív 007 (úprava hradeb a terénu, mění v1–v3), potom kreslení v4 (K0–K9). Pravopis „Rychta“ zatím čeká na potvrzení.

## 007 — odpověď na returned-a (master, 2. 12. 2026)
- Vůle cesty u G1 se měří od okraje pásu cesty (≥ 0,50 m); zesílení hradby se u ostění G1 zužuje náběhem, tloušťka patky 1,8–2,0 m platí jinde. Detail v `work/007-hradby-teren/build/answer-a.md`.
- Regrese pro 007 proti zaznamenanému HEAD; historické hashe OLD (v1/v2 s `ETAPY`) neplatí od popisků z 2. 12. 2026 a staršího posunu popisku stájí; README to uvede.

## 007 — brief a přijat (master, 2. 12. 2026)
Zesílení hradby ven v pracovních v1–v3 (`work/007-hradby-teren/build/v?-a.excalidraw`) přijato po revizích a-1 a a-2. Odevzdané plány v `maps/` zatím beze změny; přepíšou se v briefu d. Následuje brief b (terén).

## 007 — odpověď na returned-b (master, 2. 12. 2026)
Doběh paty schodů (6–38 j.) u K07/K08 se smí měnit jen vně nové paty hradby; plná plocha paty schodů (6 j.) a vnitřek hradby zůstávají. Detail v `work/007-hradby-teren/build/answer-b.md`.

## Pauza (master, 2. 12. 2026 15:00)
Práce pozastavena do 20:00 kvůli dražšímu usage. Builder b zapíše stav do result-b.md. Po 20:00: dokončit b, revize, pak c (R0,R2,R3) a d.

## Modely workerů: bez claude-bridge (uživatel, 2. 12. 2026)
`claude-bridge/*` v pi se nepoužívá (drahé, uživatel bridge odinstaluje). Reviewer (musí být jiná rodina než builder gpt-6.2-sol): nativní Claude harness `herdr agent start reviewer --kind claude --pane wA:p7 -- --model sonnet --effort medium`; alternativně codex `gpt-6.1-terra`. Builder zůstává pi `openai-codex/gpt-6.2-sol`.

## 007 — odpověď na returned-b2 (master, 2. 12. 2026)
G1/K13: předhradí a práh G1 se nemění; zlom svahu u paty se tam nevynucuje (výjimka; příjezd k bráně má být rovný). Detail `build/answer-b2.md`.

## 007 — odpověď na returned-b3 (master, 2. 12. 2026)
Jedna další iterace horní +10 K05/K06; přijetí kritéria 7 s výjimkami, pokud R ≥ 3,0 m a nejsou souvislé; jinak zapsat a hotovo. `build/answer-b3.md`.

## 007 — brief b přijat (master, 2. 12. 2026)
Terén u paty přijat po revizích b-1 a b-2 (0 nálezů v kole 2). Výjimky: G1/K13, kritérium 7 (R ≥ 3,0 m, izolované). Pracovní výstupy v `work/007-hradby-teren/build/`; odevzdané plány v `maps/` zatím beze změny (přepíše brief d). Následuje brief c (R0, R2, R3).

## 007 — brief c přijat (master, 2. 12. 2026)
Římsy v řezech a pohledech přijaty po revizi c-1 (3 drobné nálezy, bez změn výkresů). Mrtvý pás u paty po úpravě 0,36–0,63 m (před 0). Následuje brief d (regenerace v1–v3).

## 007 — brief d přijat, úkol 007 uzavřen (master, 2. 12. 2026)
Regenerované v1–v3 (zesílená pata ven, upravený terén, ustupující římsy) přijaty po revizích d-1 a d-2 (kosmetické minory: popisek „zahrada“ písmo 19,6 a dotyk paty, „prevét“ dotyk vrstevnice). Nové hashe v README generátoru a v `build/result-d.md`. Výjimky: G1/K13, kritérium 7 (b). Následuje etapa 4 (`work/006-etapa-4/build-brief-a..e.md`).

## Jméno vstupního domu: Rychta (uživatel, 2. 12. 2026)
Oficiální název je **Rychta** (dříve pracovně Přijímna). Hotovo: `LORE.md`. Starší záznamy v `DECISIONS.md`, `work/004-etapa-3/` a `ASSUMPTIONS.md` zůstávají s pracovním jménem (historie). Zbývá: popisky v `etapa3.py` a regenerace v3 (po přijetí briefu a etapy 4, aby se nerozbila regrese „otisk v3 při zahájení“), v4 už pod názvem Rychta. Poznámka v `ASSUMPTIONS.md`: Přijímna = Rychta.

## Rychta ve v3 přijata (master, 2. 12. 2026)
Přejmenování Přijímna → Rychta ve v3 (jen texty a šířky 3 rámečků) přijato po revizi (0 nálezů). Nové hashe v README a `work/006-etapa-4/build/result-rychta.md`; v4 beze změny. Brief a etapy 4 přijat po revizi a-1.

## 006 b2: schody strážce (master, 2. 12. 2026)
Schody strážce k bráně 16–17 stupňů (ne 19): měřený terén 007 má přednost před odhadem 006-A18. `work/006-etapa-4/build/answer-b2.md`. Designer opraví 006-A18 v ASSUMPTIONS.md při dalším úkolu.

## 006 — brief b přijat (master, 2. 12. 2026)
b1 (věžička S1, schody z kuchyně 60°, svod) a b2 (předhradí, schody čítárny 17×0,20 a strážce 16×0,20, komíny, krb) sloučeny do `maps/svicov-plan-v4-etapa4.excalidraw`, přijato po revizích b-1 a b-2 (0 blokujících). Popisky „(předpoklad)“ odstranit v K9. Následuje brief c (K3a–c jádro, K4 předhradí), rozdělený na c1 a c2.

## Buildery na Claude Code (uživatel navrhl, 2. 12. 2026 22:30)
Codex (pi gpt-6.2-sol) narazil na usage limit. Buildery c1, c2 a další jedou dočasně v nativním Claude Code (`--kind claude --model sonnet`). Reviewer musí být jiná rodina než builder: Codex terra má stejný limit, proto dočasně reviewer = Claude `opus` (jiný model, čerstvý kontext) a výjimku zapsat do revizí. Až se Codex obnoví, vrátit builder = pi gpt-6.2-sol, reviewer = Claude.

## 006 brief c, revize 1 (2026-12-02)
c1+c2 sloučeny do v4 (commit), review-c-1: 8 nálezů (2 blocking). Rozhodnutí k nálezu 4 (plochy): odchylky od tabulky navrh § 3 jsou přípustné, builder je v `result` zdůvodní (ložnice 10–11 lůžek vyhovuje kánonu „obvykle 7, nejvýš 12“); strážce 10 m² ponechat, pokud dva lidé + krb; jinak zvětšit. Nálezy 1,5,6,7 → c1; 2,3,4,8 → c2.

## 006 brief c přijat (2026-12-02)
review-c-3: 0 nálezů (kola 1–3: 8 → 2 → 0). v4 sha256 cd86d7de…, v1–v3 beze změny. Reviewer: Claude (builder Claude – dočasná výjimka). Dál brief d.

## 006 brief d1 vrácen → d1a/d1b (2026-12-02)
d1 vrácen (kritérium 3, chybějící vstupy, velikost). Rozhodnutí: ochoz K5 světlá šířka ≥ 0,7 m (koruna 0,865 m u K12; cimbuří 0,3 m předpoklad; při méně zapsat a navrhnout, nezastavovat); roviny řezů volí builder a měří z geometrie. Rozděleno na d1a (K5, modul rezy_c) a d1b (K6, modul rezy_d); d2 (T1) běží.

## Věžička S1 odpadá, jen vnitřní schodiště (2026-12-02, uživatel)
Uživatel: uvnitř nemusí být věžičky, stačí vnitřní schodiště v budovách; věž má smysl jen na hradbě (T1 zůstává). Dosavadní volba S1 (006-A13) se ruší. Kuchyňské schody do jizby zůstávají (006-A18). Je třeba navrhnout vnitřní přístup do knih +3,8 (nad skladem/vjezdem) odděleně od ubytování (požární oddělení K3, knihy ne u ohně), případně dvorní vstup do zděného schodiště v rohu skladu. Svod ze v3 se vrátí/přesune podle návrhu. Postup: designer → brief f (úprava modulů jadro + jadro_patro) → builder → revize. Referenční výzkum věžiček (research-vezicka.md) se už nepoužije pro S1.

## Pauza práce do obnovení Codex limitu (2026-12-02 23:05, uživatel)
Všichni agenti pozastaveni (designer, builder-d1a, d1b, d2 přerušeni Escape; researcher zastaven). Codex sol limit: obnova 3. 12. 2026 1:10. Časovač 1:17 obnoví práci a provede evaluaci a rozdělení práce i na ChatGPT modely v pi (pokyn uživatele). Rozpracované: brief d1a/d1b/d2 (moduly rezy_c, rezy_d, t1), brief f (vnitřní schody místo S1) u designera.

## Codex zpět, evaluace a rozdělení práce (2026-12-03 01:17)
Codex sol funguje (probe ok), cron 5dda9276 smazán. Evaluace: Claude buildery d1a/d1b/d2 byly přerušeny před zápisem čehokoli (git čistý) → nahrazeny třemi paralelními pi buildery `openai-codex/gpt-6.2-sol --thinking medium` (každý vlastní modul rezy_c / rezy_d / t1). Designer (brief f) zůstává Claude – návrh a prosa. Reviewer zůstává nativní Claude (jiná rodina než builder; výjimka pro Claude buildery končí). Brief f půjde pi builderovi. Výzkum referencí: jen na vyžádání, Claude sonnet subagent, ne haiku (slabé výsledky). Pozor na spotřebu: 3 sol paralelně; při opětovném limitu zpět na Claude buildery.

## 006 d1b: světlost pod trámy ve vjezdu (2026-12-03)
Podle terénu 007 vychází pod trámy 4,08–4,23 m (min 4,094 m u dvorního pilíře) místo 4,40 m; průvlak je mimo pás cesty, ve stopě nad terénem 4,016 m. Rozhodnutí: kritérium sníženo na ≥ 4,0 m (vůz s nákladem ≈ 3,5–3,8 m); výšky a podlaha +3,80 beze změny. Viz build/answer-d1b.md.

## 006 d1a: světlá šířka ochozu u kuchyně (2026-12-03)
Řez C–C: koruna 0,86–0,90 m, po cimbuří 0,30 m zbývá 0,56–0,59 m (kritérium ≥ 0,7 nesplněno). Rozhodnutí: **výjimka** – v úseku, kde na hradbu navazuje kuchyně, je ochoz průchod (řetěz k T1), ne bojová plošina; 0,56 m se přijímá a v README/legendě uvede jako úzké místo; půdorys c1 a poloha zadní zdi se nemění. Alternativa (lávka rozšířená dovnitř o ≥ 0,15 m) zůstává možná, pokud ji uživatel bude chtít.

## 2026-12-03 – stav k uzavření sezení
- 008 (terén sever): builder vrátil `work/008-teren-sever/returned.md` – pás bez vrstevnic je ve výškovém poli (mělké rameno kopce +10), ne v ořezu. Čeká rozhodnutí: doběh 15 m ve vnějším svahu a stočit od G1 (doporučeno), nebo kratší na východě. Mapy nezměněny.
- review-d-1: reviewer brief nepochopil (nic nezkontroloval) → spustit znovu po `/clear`.
- Brief f (vnitřní schodiště Š1) a brief e (K8–K9) čekají na d a 008. v4 hash d84ee8a5da66, regrese v1–v3 9× OK.

## 2026-12-03 – 008 přijat a sloučen
- Rozhodnutí (answer.md): doběh 15 m ve vnějším svahu, na východě stočený od G1; G1/K13/cesty beze změny. Příčina pásu: výškové pole (rameno kopce +10), ne ořez vrstevnic.
- Oprava jen v `hill=1` (`sever.py`, `kopec.py`, `terrain.py`, `etapa4_rezy_d.py`). Master ověřil vizuálně před/po (RS 1,4) a reprodukcí v1, v3, v4 z `teren-s.excalidraw` (shodné hashe).
- Měření etapy 4 beze změny (D–D 4,016 m, stáje 2,724 m, c2 2,243 m; T1 JV 2,588→2,616 m). Nové v1–v4 + náhledy v `maps/`, README a `otisky-a.txt` aktualizovány; regrese-a.sh používá teren-s.
- Nový terén je jediný platný; v4 se tím mění → review-d-1 poběží nad ním.

## 2026-12-03 – d3 přijat
Řez E–E′ vedený po delší ose, kosmetika; změny jen v etapa4_t1/rezy_c/rezy_d. Nález 7 review-d-1 (podlaha kuchyně −0,20 m pod dvorem +0,13, odvod) předán designerovi jako otevřená otázka.

## 2026-12-03 – d4 přijat
Řez T1: popisky bez překryvů, celé schody, detail JV/JZ, nativní kontrola. Kolo 3 revize d.

## 2026-12-03 – d přijato
review-d-3: 0 blocking/hurts, 4 minor (úhel 56° vs 58° schodů, vynášecí čára 2,21 m prochází zdí, štítek 0,50 m, nová osa schodu v půdorysu) – zapracovat při finishi (brief e). Spuštěn brief f.

## 2026-12-03 – f sloučeno
Š1 (zděná šachta, vřetenové schody) místo S1 ve v4; regrese 9/9; kolo 1 revize f.

## 2026-12-03 – f2 přijato
Opravy review-f-1 (popisky, plochy bez otvorů, odvodnění Š1 žlábek – návrh záznamu pro ASSUMPTIONS v result-f2.md). Kolo 2 revize f.

## 2026-12-03 – f3 přijato
Odvodnění nádvoří u Š1: návrh krytého odtoku G2→G1 (předpoklad, ASSUMPTIONS 006-A? – zapíše designer, text v result-f3.md). Kolo 3 revize f.

## 2026-12-03 – f4 přijato
Vpust odsazena od zdi, popisky opraveny. Kolo 4 revize f.

## 3. 12. 2026 — f přijato (review-f-4: 0 blocking, 0 hurts, 3 minor)
Brief f (Š1 místo S1) je přijat po 4 kolech. Minory f-4 a d-3 přesunuty do briefu e (doplněk mastera). Designer: zapsat předpoklad krytého odtoku G2→G1 a otázku podlahy kuchyně −0,20 m vs nádvoří +0,13 m (odvodnění).

## 3. 12. 2026 — e sloučeno do v4 (hash a883f571…), review e-1 spuštěna

## 3. 12. 2026 — review-e-1: 0 blocking, 2 hurts, 6 minor → brief e2 (builder-e2, pane wA:p1C)

## 3. 12. 2026 — e2 sloučeno do v4 (b9bf628d…), review e-2 spuštěna

## 3. 12. 2026 — e přijato (review-e-2: 0/0/3 minor); README opraveno. Etapa 4 (a,b1,b2,c,d,f,e + 008) uzavřena.

## 3. 12. 2026 — uživatel: pohledy K8a/K8c mají držet jednotný černobílý styl. Barvy v etapa4_pohledy.py nahrazeny neutrálními (bílá, #e9ecef, #868e96, černé čáry); nový hash v4 f64f760224efcc36fed36fa2f7d2e5d4fa7cbe3ef49cd2549a09fec251900e42.

## 3. 12. 2026 — uživatel chce rozmístění vložených náhledů: mapa uprostřed, kolem skupiny po etapách (po směru hodinových ručiček nebo čtení A4), inspirace skutečnou dokumentací hradů/zámků → úkol 009 (designer navrhne, builder implementuje jen pro v4, v1–v3 beze změny). Prototyp jen etapy 4: work/009-rozlozeni-nahledu/prototyp-etapa4.diff.

## 3. 12. 2026 — 009: zvolena varianta A (prstenec po směru hodin), builder-009 v panelu wA:p1D. Alternativa A+ (skupina 0–1 vlevo od mapy, mapa víc ve středu) nabídnuta uživateli.

## 3. 12. 2026 — 009 (rozložení náhledů, varianta A) sloučeno do v4; nový hash dd2b4d55f35b74c822cac054165eddf616fe7380ed40675baf8967831e049c80. Čeká review (2 kola); uživateli nabídnuto A+ (mapa víc uprostřed).

## 3. 12. 2026 — 009 přijato (review-1: 0/0/4 minor, review-2: 0/0/2 minor). Čeká se na uživatele: A+ ano/ne.

## 3. 12. 2026 — uživatel: zůstává varianta A (A+ se nezadává). 009 uzavřeno.

## 4. 12. 2026 — uživatel deleguje rozhodnutí na master (nejlepší čitelnost a orientace). 010a schváleno (rámy #868e96 tl.2, nadpisy 64, číslování 0.1–4.7, g→c, j→k, zmenšené rámy; A2 se nedělá), 010b se zadá po 010a.

## 4. 12. 2026 — 010a sloučeno do v4, nový hash a16d8bee2d549fca4712ffa58f0cae8b47115ca0e7e7c6f50ab0bd5b1bb8e563; čeká review (2 kola), pak 010b.

## 4. 12. 2026 — 010a-2 (opravy review-1: D místo druhého C, mezery podskupin 112 v etapě 3, detail stájí 14,4, README) sloučeno, nový hash 75ec0a62dc51fcdfc484b256b9f9a6fcbd9f54999817fe296c7032074bb93612; čeká review-2, pak 010b.

## 4. 12. 2026 — 010a-2 přijato (review-2: 0/1/3; H1 a M1–M3 přecházejí do 010b). Designer píše build-brief-b.

## 4. 12. 2026 — builder-010b spuštěn podle build-brief-b.md (titulky, odkazy, stopy řezů, šipky pohledů F–M). Nález designera pro 010c: pohledy 4.4 a 4.7 zrcadlově vůči titulku (Jih vlevo), oprava v etapa4_pohledy.py.

## 4. 12. 2026 — uživatel (úkol až po 010b): v řezech jsou obranné zdi z vnější strany stupňovité (odsazené), což je z obranného hlediska chyba (útočníci by lezli). Vnější líc má být svislý nebo zkosený (úkos/talus); dohledat románskou praxi a opravit. = úkol 011, zadat po dokončení 010b (a 010c).

## 4. 12. 2026 — 010b sloučeno do v4 (7110 prvků), hash 44636bb0e5f9f065fc6bb06b21be3b967a2e91c2871b0f391920d46b97f62771; review 010b (2 kola), pak 010c a 011.

## 4. 12. 2026 — uživatel: do fronty k rozložení: nemá být mapa (Půdorys) relativně větší než vložené náhledy kolem? = úkol 012 (designer: zhodnotit poměr velikostí a čitelnost mapy proti náhledům podle zdrojů, navrhnout měřítko zvětšení mapy a nové rozložení; po 010b, 010c, 011).

## 7. 12. 2026 — pokračování po týdenním limitu: dokončit review 010b, pak 010c, 011, 012. Po dokončení zavřít Codex panel uživatele wA:p1J (jeho časovač obnovil práci).

## 7. 12. 2026 — review-b1: 0/1/3. Master: značku D–D posunout na skutečný konec řezu; spojeno s 010c (zrcadlení 4.4, 4.7: sever vlevo).

## 7. 12. 2026 — 010b-2 + 010c sloučeno do v4, hash 46c15a7ceaf9b15d61cd9d267242e6c28c03a968e597c2f6cd5ac03628376b1e; čeká review-b2.

## 7. 12. 2026 — 010c-2 (jižní čelo 4.7 neotáčet, D/4.6 u značky, popisek Š1) sloučeno, hash e19d7e8620f5bb9b0fcbe3ff57b6f8a7cb63889e82cce2c593637d719aab7bd1; čeká krátká kontrola b3.

## 7. 12. 2026 — 010 (a, b, c) přijato: review-b3 0/0/0. Dál 011 (designer pracuje), pak 012.

## 7. 12. 2026 — 011: master (podle delegace uživatele na rozhodování o kvalitě) volí variantu A (příkos od paty po +2,50, jen v4), police +7 (varianta W) jako 011b, v1–v3 zůstávají s římsami + poznámka v legendě v4 (zmrazené verze se nepřepisují; zpětná oprava jen na výslovné přání uživatele).

## 7. 12. 2026 — 011a+b sloučeno do v4, hash 04ed686b29cb3849427c42f0620666ab595efc27a4330750ebbd494292d72f92; čeká review (2 kola).

## 7. 12. 2026 — 011-2 sloučeno do v4, hash 395006bb6e349d04aafd888dda39bde27e92d8c9c5924166fbba03b0033f64b3; čeká review-2. Otevřené: krytí na +7 se u oken sálu přerušuje, ukončení a odvod vody u ostění nevyřešen (hrot okna +7,9, krytí do +7,73).

## 7. 12. 2026 — 011-3 (detail krytí v 3.1, výplň a okna v pohledech) sloučeno, hash 9aa4681f6a77f082c19fb01db779dec2c7d37a4fcbeaf39fb6fa832b2eb841c9; krátká kontrola review-3.

## 7. 12. 2026 — 011 přijato (review-3: 0/1/2; H1 kroužek detailu opravil master, hash a01b7aac4d80cc77cc5587bd74f813c91ff2e4da990ea8783582c1b1e9e34428). M1, M2 detailu ponechány. Otevřené: ukončení krytí u ostění oken. Dál 012.

## 7. 12. 2026 — 012: master volí B (mapa 2×) a rozložení L1 (etapa 4 vpravo pod etapou 3; pořadí 0–1→2→3→4 zachováno) podle delegace uživatele. Pozor: mění tvar prstence potvrzeného v 009 — uživateli oznámit, L2 (etapa 4 dole) jako návrat.

## 7. 12. 2026 — 012 (B/L1) sloučeno do v4, hash 617f0b3fcd17b057c718d31f5c0991df388039960e34aa0f9a915d3d7838ce5c; čeká review (2 kola). Drobnost: čísla měřítka zůstala pod dílky.

## 7. 12. 2026 — 012-2 sloučeno, hash b7f01574bc67d1cdb8990c4c1b7996ccda460f3b9096ae56c4b85e533a283959; čeká review-2.

## 7. 12. 2026 — 012 přijato (review-2: 0/0/4). Master opravil m1, m3 (popis měřítka, README), hash 2d8e395655cdf036bd8aed2fa196ed4716f7a06a9335d3e8800989f2965b1ba0; m2, m4 ponechány. Fronta 010–012 hotová.

## 7. 12. 2026 — 013: 3D model poslední etapy (uživatel: rozhodni, jak vést práci; nutné rychlé vizuální smyčky; pi, pokud brání sandbox)
- Master zvolil: jeden builder (pi/Codex) + stávající reviewer; designer ne. Jen vnější hmota, vnitřek zatím ne.

## 7. 12. 2026 — 014 krajina
- Uživatel: terén má být karpatský/alpský, hrad víc se tyčící na skále; hrad se nezvětšuje. Náhled „terén 2×“ překonán.
- Uživatel: „necham to na tobe podle referenci ktere najdes ale doporuceni se mi zatim libi“ → karpatský ráz, nádvoří ≈80–100 m nad řekou; zbytek rozhoduje master podle referencí. 2D výkresy se zatím nemění.
- Uživatel (doplnění): spodní nádvoří v příjezdové části bude vůči hradu níž, logicky to souvisí s výškovým škálováním terénu.
- Uživatel: volná ruka doupravit terén podle referencí, aby vypadal reálněji: např. cesta od mostu k první bráně smí překonat větší výškový rozdíl; doladit tvar kopce ve zlomech; odstranit divné díry v rozích hradby a podobné vady.
- Uživatel: designer smí být pověřen, aby si na výpočetní úkoly sám vytvořil (levnějšího) workera.
- 013 přijato s přiznanými zbytky (ROZPORY.md, result.md); třetí kontrola se spojí s 014.
- 014 master (delegace): varianta V-A (voda −90), předhradí Δ = 6 m. Studna W1–W3 a jeskyně K1–K3 čekají na uživatele (kánon).
- Uživatel 7. 12.: „tvoje doporuceni se mi libi pouzijeme je W2 + K!“ (čteno K1). Zapsáno do ARCHITECTURE.md (veřejné: studna ≈90 m, nádvoří ≈90 m nad řekou) a LORE.md DM ONLY (jeskyně 20–35 m).
- Uživatel šel spát: dokončovat logické celky tak, aby vystačily limity; master smí sám zvážit kompakci (přes herdr).
- 8. 12. uživatel: hradby/nádvoří možná moc vysoké, skála vyšší a hrad víc do ní zapojený (jako reference). Zadáno designerovi: work/014-krajina/skala-brief.md (A terén = stavět po dokončení builderu; B změna výšek hradu = jen návrh, čeká na uživatele).
- 8. 12. noc (master): review-1 a jedno kolo oprav provedeno, zastaveno; zbytky v result-skala.md. Přijetí 014b a varianty B čekají na uživatele.
- 8. 12. ráno uživatel: otočka cesty se nelíbí → cesta smí být strmější, žádná smyčka; spodní nádvoří smí být zkosené ve svahu (015, jen model; 2D beze změny).

## 9. 12. 2026 — 016: obnovit rozhodnutí 005 ve 3D (uživatel)
- 014/015 daly most na JV v rozporu s 005 (chyba mastera). Uživatel volí variantu 1: **most na JZ pod věží**, cesta stoupá po jižním boku pod věží na východ a pak na SV k bráně.
- Smí být strmější (běžně 14–18 %), nejvýš jeden obrat, žádná smyčka. Skálu pod věží lze přetvarovat na lavici pro cestu.
- Trasa je po celé délce pod dohledem a palbou z věže a hradby. Jádro hradu, kánon a 2D výkresy beze změny.
- Zadání, která se týkají terénu, začínají výpisem platných rozhodnutí; kontroluje je i reviewer.
- 9. 12. večer, uživatel (přímo designerovi): „můžete trochu zvednout výšku mostu nebo přidat serpentiny“. Návrh 016: mostovka −74, 3 obraty, 526 m; čeká na potvrzení.

## 9. 12. 2026 — kratší smyčka (uživatel)
- Nejdřív hrubý návrh (lomová trasa, obrázek, pár čísel) k výběru uživatelem; teprve vybranou variantu rozpracovat, zkontrolovat a stavět.
- Před návrhem se jednou ověří podklad (správný terén bez zrušených prací); všichni měří z téhož rastru.

## 9. 12. 2026 — 017: kopec podle cesty (uživatel)
- Nádvoří ≈40 m nad řekou (nahrazuje ≈90 m). Hloubku studny a znění v kánonu upravit až po schválení modelu.
- Cestu vést podle čistého plánu 4. etapy (v4); terén se přizpůsobí cestě. Sklon podle historických údajů. Nejdřív hrubý tvar k výběru.

## 9. 12. 2026 – 017 cesta, most a tvar kopce (pracovní, ne kánon)
- Uživatel určil tvar cesty a polohu mostu; plánek se srázy `work/017-kopec/plan-v4-srazy.png` schválen jako podklad pro 3D.
- Hrubá 3D zkouška schválena směrem; uživatel chtěl členit terén uvnitř obratu a na jihovýchodě a navrhl možná zvednout řeku.
- Zkušebně: hladina −19 m pod nádvořím (jako plán kroku 013). Tím padá dřívější pracovní zvednutí jádra o 3 m a 40 m výšky.
- Uživatel: na východě staré opuštěné koryto řeky (náčrt `017-kopec/nacrt-v3-2d-stare-koryto.png`), východní strana má být dobře hájitelná; v 3D zkušebně dno −16,4 m. Čeká na posouzení.
- Uživatel: koryto logicky prodloužit i na druhý břeh dnešní řeky, aby vznikl zářez vysvětlující vyvýšené místo mostu (výklad mastera, potvrdit).
- Uživatel (náčrt v4): řeka teče od severu k jihu; dnešní řeku na západě posunout o něco na západ (víc místa pro obrat a sráz u hradeb), staré koryto s meandry, srázy u mostu. Zpracováno v 3D zkoušce.
- Uživatel schválil tvar („takhle muze byt“); staré koryto na obou stranách řeky nechat zestárnout o tisíce let (eroze, zemina). Provedeno v 3D zkoušce.
- Uživatel: „jinak to pekne sedi“. Dno starého koryta na severu beze změny, k jihu o 1 m níž; v místě křížení s novou řekou vymleté (víc po proudu). Provedeno.
- Uživatel souhlasil s přenosem do hlavního modelu; hotovo jako varianta 017 (výchozí v `make.sh`), na větvi `kopec-40m`.
- Kánon výšek se řídí modelem 017: nádvoří asi 19 m nad řekou (ruší 90 m ze 7. 12.). Studna zůstává asi 90 m hluboká. Otevřené: jeskyně vůči hladině.
- 10. 12.: uživatel upozornil na chybějící zeď západně od hlavní brány k patě hradby jádra; v 017 obnovena (koruna asi −2 m, výška je návrh).
- 10. 12.: úklid repa na přání uživatele (stav před ním v git tagu `pred-uklidem`).
- 10. 12.: cesta 2,6 m, obrat 3,5 m, most 3,0 m, výhybna před mostem – vozy se na kritickém úseku nemíjejí.
- 10. 12.: vstupní brána, stáje a opěrná zeď vznikly v etapě 1; v etapě 0 tam byly rozvaliny.
