# 006 e2 — opravy po review e-1

Všech osm bodů zapracováno. [Pracovní v4](e2/po.excalidraw) byla po sloučení masterem (3. 12. 2026) zkopírována do `maps/`. Výchozí [v4](e2/pred.excalidraw) má SHA-256 `a883f571d9638bff70bd054bba7099d141ee88cd5d0a826ca8b1871d3796b75b`.

1. **Počty:** v [result-e.md](result-e.md) je nyní **16 polí a 11 křížových oken**. Ověřeno podle 17 sloupků a 11 samostatných obrysů oken v exportu.
2. **Veřejné popisky:** v C–C „terén po zesílení hradby“ a „hradba“; z legendy zmizel také odkaz „Podrobnosti a měření: 007.“ Kontrola všech [572 popisků](e2/popisky.md) nenašla další 007/008/brief ani tajemství pro DM. Označení skutečných stavebních etap zůstala.
3. **K8a:** odstraněn osamělý čárkovaný úsek skrytého cimbuří i zmínka o něm pod pohledem. Střecha a kóta cimbuří v řezu C–C se nemění.
4. **Š1:** pod dveřmi v K8a je „Š1 schody do knih“.
5. **Překryvy:** v e bylo 51 zbývajících dvojic obálek text–čára, ne 51 zděděných. Oba prvky z v3 má 34 dvojic, alespoň jeden prvek v4 má 17. Po e2 zbývá **50** (34 + 16), žádná nová dvojice ani překryv text–text. [Seznam s ID a souřadnicemi](e2/kontrola.log).
6. **Schody čítárny:** popisek posunut z (262; −38) na (260; −33) v jednotkách náčrtu. Od nejbližší vrstevnice má **0,345 m** mezi obálkou textu a okrajem tahu, více než požadovaných 0,25 m.
7. **K8c:** pata čítárny byla **−6,20 m**, plochá pata požární zdi **−6,45 m**, rozdíl **0,25 m**. Upraven je pouze pohled: viditelná pata zdi nyní sleduje už zakreslený vzestup terénu z −6,45 m u stájí na −6,20 m u čítárny. V samotném styku výškový skok zmizel. Jde o schematický profil, nikoli výšku základů; půdorys i výšky podlah beze změny.
8. **Odtok:** osa v e2 stejná jako v e. V souřadnicích Excalidraw zůstává ohyb **(428; −932)**, další bod byl v e posunut proti f-4 **(472; −956) → (464; −964)**; mezilehlý bod otevřeného skluzu **(876; −888) → (876; −884)**. Krytý úsek má **15,647 m v půdorysu**, **15,661 m po povrchu** (interpolace výškové mřížky 008) a **15,660 m po dně**. Hodnota ≈15,8 m z review odpovídá hrubému odečtu ~525 jednotek místo 521,55; výškový profil přidává jen přibližně 0,015 m, nikoli 0,15 m. Podrobnosti jsou i v [result-e.md](result-e.md).

## Výstupy a ověření

- [Světlý](e2/po-nahled.png) a [tmavý](e2/po-nahled-dark.png) náhled (RS 0,6).
- Výřezy RS 1,2: K8a [před](e2/dvur-pred.png) / [po](e2/dvur-po.png); K8c [před](e2/predhradi-pred.png) / [po](e2/predhradi-po.png); C–C [před](e2/rez-cc-pred.png) / [po](e2/rez-cc-po.png); schody čítárny [před](e2/schody-citarny-pred.png) / [po](e2/schody-citarny-po.png); legenda [před](e2/legenda-pred.png) / [po](e2/legenda-po.png).
- [Dva shodné exporty v4](e2/sha256.txt), SHA-256 `b9bf628d8bc8d1e38b4fac03d8130188607bb2956cd21b4fd69d4142448832c7`, zapsáno i v [README generátoru](../../../maps/nastroje/README.md).
- [Regrese v1–v3](e2/regrese.log): exit 0, 9/9 souborů shodných se vstupními [otisky](e2/otisky.txt). [Kontrola](e2/kontrola.log): 7017 prvků, bez duplicitních ID.
- [Předpoklady z e](result-e.md#nové-předpoklady) platí dál; e2 pouze sjednocuje schematickou patu požární zdi s profilem pohledu (bod 7).
