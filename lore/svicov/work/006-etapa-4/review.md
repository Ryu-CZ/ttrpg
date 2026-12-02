# 006 — review návrhu etapy 4 (reviewer, 2. 12. 2026)

Zkontrolováno: `navrh.md` proti `brief.md`, DECISIONS (oddíl 006), ASSUMPTIONS 006-A1–A14, `mereni.md`, `research.md`, náčrtu, LORE/ARCHITECTURE a `maps/nastroje/etapa3.py`. Nic jsem neopravoval. Součty výšek a ploch jsem přepočítal ručně z čísel v návrhu a v ASSUMPTIONS.

Body 1–10 zadání jsou zodpovězeny a otázky pro uživatele jsou tři, každá s doporučením. Rozhodnutí 006 nejsou porušena: nic nepřesahuje přes hradbu, ubytování je jen nad kuchyní, knihy nejsou u ohně, krby jsou v obou patrech čítárny a u strážce, převis je malý. Žádné nové osoby ani tajemství pro DM. Nálezy níže.

## Blokující

1. **Koruna a ochoz východní hradby +7,0 nejsou ověřené.** `navrh.md` §1 (řádek „Hradba jádra"), §3 („Ochoz zůstává na koruně hradby +7,0… v3 (SZ křídlo)"), §4 a §7. `etapa3.py` a `etapy_zastavby.py` definují `H_WALL` = +7 a ochoz jen na západní a severozápadní hradbě (SZ křídlo, galerie k věži). Východní hradba za kuchyní a skladem a SV zeď trojúhelníku ochoz ani výšku koruny ve v1–v3 nemají. Přitom na této hodnotě stojí celé ověření z bodu 3 (okap +6,8, zadní zeď +11,1, „nad cimbuřím 3,1–3,5 m", T1 +10). Terén u východní hradby je navíc −0,4 až −1,4, tedy níž než na západě. Oprava: do ASSUMPTIONS přidat řádek „koruna východní hradby +7,0, ochoz 1,0–1,1 m je předpoklad etapy 4" a v §3 to napsat jako předpoklad, ne jako stav v3; nebo koruna východní hradby změřit v generátoru.

## Opravit

2. **Tvrzení „okruh +7" je nepodložené a odporuje kánonu.** §7, Knihovníci: „Ochoz pokračuje k SZ křídlu, věžičce a Rychtě, takže vzniká okruh +7." ARCHITECTURE (Věž B): ochoz „kolem věže nevede" (uživatel 30. 11.). Východní ochoz tedy nevede kolem věže k západnímu. S1 končí na +3,8 a na ochoz nevede. Ochoz za kuchyní navíc končí slepě u dílny. Oprava: napsat „řetěz od SZ křídla přes sever do trojúhelníku a podél východní hradby, slepě zakončený", slovo „okruh" i zmínku o věžičce vypustit.
3. **T1 mění hradbu, ne jen budovu, a otázka 2 to neříká.** §4 (T1) a §10 otázka 2. Zdi trojúhelníku se zvedají „nad korunu do +10", čímž zanikne cimbuří +8 na třech úsecích hradby a ochoz vede uvnitř věže přes dveře. Rozhodnutí 006 říká „ochozu a výhledu nesmí být bráněno". T1 to splňuje jen tehdy, jsou-li v obvodu okna či střílny a dveře zůstávají volné. Chybí také výška střechy T1 (stanová nad +10) a vztah k sousedním střechám +11,1/+11,2, takže věž by byla nižší než střecha vedle ní. Oprava: do otázky 2 přidat jednu větu „T1 zvedá hradbu nad cimbuří" a uvést výšku hřebene T1 (nebo ji dát do ASSUMPTIONS jako 006-A15 s řádkem „+10").
4. **Podhled převisu nad cestou v předhradí nesedí s A8 a A14.** §5 a A8: „asi 2,3 m nad cestou u strážce a 3,4 m u čítárny". Strážce: podhled −3,95 a cesta −6,2 až −6,9 dává 2,25–2,95 m. Čítárna: patro −2,8, podhled −3,15 (trámy 0,30 m), cesta −6,2 dává asi 3,05 m. Cesta klesá k jihu, tedy k bráně a ke strážci, takže pod strážcem je podhled výš než pod čítárnou, ne naopak. Oprava: přepočítat z A14 a uvést rozsah, např. „2,3–3,0 m", a u čítárny asi 3,0 m.
5. **Schodiště S1 odděluje kuchyni od ubytování.** §7, Ubytovaní: „z nádvoří po schodech do patra, potom do kuchyně dolů a do dvora". Věžička S1 stojí zvenku a v kuchyni nemá dveře. Dvanáct lidí, kteří v kuchyni jedí a ohřívají se, by tedy chodilo přes nádvoří při každém jídle a v zimě. Ubytování je přitom stejně vytápěno jen z kuchyňského komína. Otázka 1 tento nedostatek neuvádí jako nevýhodu S1. Oprava: do S1 doplnit vnitřní schody v kuchyni, nebo to uvést v otázce 1 jako nevýhodu S1 oproti S2 a upravit doporučení.
6. **Voda a hygiena všech obyvatel chybí.** Bod 2 zadání požaduje dopad na vodu a každodenní život. Návrh řeší jen odvod dešťové vody ze střech. Chybí zásobení vodou v patře, latríny po přesunu veškerého ubytování nad kuchyň (dosud prevét v Rychtě a na hradbě), voda a latrína pro strážce a čítárnu. Oprava: do §2 a §7 přidat odstavec, kam se latríny a voda přesouvají (nebo napsat „neřešeno, otevřené").
7. **Chybí plochy a kapacita ubytování.** Profil vyžaduje plochy v m² a srovnání s precedentem. §3 uvádí jen „denní jizbu asi 10 m²". Plocha patra nad kuchyní (asi 70 m² brutto), počet lůžek (7 běžně, až 12; kánon i 004-A2 počítá 5 m² na lůžko) a plochy knihovních místností (sklad 37,6, vjezd asi 57, trojúhelník asi 30 m² jsou jen jinde) nejsou sečteny. Oprava: přidat tabulku „plocha místnosti / lůžka / police" a zkontrolovat 12 × 5 m² + jizba proti ploše patra po odečtení komína a požární zdi.
8. **Plán kreslení má kroky delší než 10 min a závislosti ve špatném pořadí.** §11: K1 (pilíře, přizdívky, podpora, věžička, vyústění), K3 (celé patro s převisem, hrázděním, požární zdí, dveřmi, komínem a ochozem) i K8a/b (dva pohledy) jsou každý několik kroků. K3 kreslí věžičku S1 a ochoz u T1 dřív, než je rozhodnuto o otázkách 1 a 2 a než vznikne K7. K2 a K4 (komíny K-A/K-B) závisí na otázce 3. Oprava: rozdělit K1, K3 a K8 na dílčí kroky ≤ 10 min a výslovně uvést, že K1–K4 a K7 čekají na odpověď uživatele (nebo kreslit s doporučenou variantou a označit to).
9. **Čísla bez opory v ASSUMPTIONS ani v precedentu.** Doplnit řádky, nebo označit jako odvozená:
   - T1 +10 (a výška střechy T1);
   - denní jizba asi 10 m² a rozdělení patra (jizba na jihu, ložnice na severu);
   - plochy čítárny 30 + 30 m² a strážce 45 + 20 m² (dopočet z půdorysu);
   - schody čítárny 14 × 0,243 m (stoupání 24,3 cm je strmé; kánon ARCHITECTURE počítá s jedním ramenem 0,9 m) a schody strážce (výška schodiště od podlahy stájí −7,1 až −8,3 ke −3,6 je 3,5–4,7 m, nikde neuvedená);
   - „25 m" cesty z G2 do čítárny;
   - „≥ 0,5 m" vůle u pilířů a šířka cesty 2 m;
   - 7–9 m od průjezdu ve variantě K-A;
   - výška štítů brány a čítárny (jen „tvar se navrhne až v pohledu").
10. **Rozpory v číslech mezi oddíly a mezi `navrh.md` a ASSUMPTIONS.**
    - Světlé výšky v §3: sklad „asi 4,4 m", ale terén −1,3 a podhled +3,45 dávají 4,75 m. Vjezd pod průvlakem „4,2 m" při terénu −1,0 dává jen 4,1 m (K6 požaduje ≥ 4,2).
    - A7: rozpětí průvlaku „asi 3,9 m", ale pilíře x = 121 a x = 150 jsou od sebe 29 j. = 3,5 m. Vzdálenost od G2 není uvedena.
    - §1 tabulka, řádek Rychta: „Rychta (dosud Rychta; etapa 3)". DECISIONS ukládá „Rychta (Přijímna)", dosavadní název je Přijímna.
11. **Zeď předhradí je kánonem „tenká opěrná zeď".** §5 a A10: východní zeď předhradí (0,78–0,82 m) nově nese patro a střechu a dostává okna a střílnová okénka. ARCHITECTURE říká, že zeď „nekryje obránce". Zatížení a změna role nejsou zmíněny. Oprava: do A10 napsat, že zeď se kvůli patru zesílí (nebo že statika patra na ní není ověřena), a poznamenat, že se tím mění kánon o opěrné zdi.

## Drobnosti

12. §2, „Návštěvníků s právem čtení přibývá" je nový vývoj podaný jako fakt (kánon: omezená přístupnost, počet návštěvníků není dán). Oprava: „může přibývat" nebo vypustit.
13. §3 a §6: komín kuchyně a athanoru jde přes jižní místnost ubytování. §6 jej proto nazývá „společným" komínem s dílnou, ale jižní štít patra a střecha u dílny (tvar štítu, napojení na dílnu a věž) nejsou popsány. Oprava: jedna věta o jižním konci patra.
14. §4 (Střecha vjezdu): „ochoz po koruně ho obchází" je nejasné. Severní štít stojí 0,5 m od hradby a ochoz je podél něj úzká chodba mezi cimbuřím a štítem vysokým asi 4 m. Oprava: popsat šířku průchodu a odvodnění štítu.
15. §7, S1: dveře do ubytování i do knih vedou z téhož schodiště a obcházejí požární zeď K3. Poznámka patří k otázce 1 (nebo uvést, že schodiště je kouřotěsně oddělené).
16. §9 a `research.md` 1: 1 ft 9 in je 0,533 m, ne 0,52 m. Rozsah „0,52–0,61 m" je zaokrouhlený, zdroj uvádí 1′9″–2′.
17. §11: legenda etapy 4 uvádí „vlastní výplň", ale ne jakou; profil žádá, aby každá fáze byla ve výplni a v legendě. Chybí také měřítko a určení, zda jsou výřezy otočené (profil: stav úhlu).
18. §10 otázka 2, T2: „Knihy by se z trojúhelníku přesunuly jinam" odporuje rozhodnutí 006 („trojúhelník: knihy a hlídač"). Uvést to výslovně jako odchylku od rozhodnutí.
19. §5: T1 má odvodnění chrliči a zároveň „okap nepřesahuje vnější líc". Chrliči vyčnívají. Napsat jasně, že chrliči jsou výjimka (jako ve v3).

**Verdikt: přijmout po opravách** (nutná oprava bodu 1; ostatní jsou doplnění a úpravy textu, žádný zásadní konstrukční rozpor).
