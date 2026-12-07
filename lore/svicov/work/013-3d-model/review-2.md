# Review 013-2

**1 blocking, 6 hurts, 2 minor.** Díry z prvního kola jsou zavřené. Opravy ale přinesly zdi prorážející střechami a krytí koruny je udělané špatně.

**Verdikt:** jako hmotový model ho zatím nepředávat; po opravě N1 (a levně i H4) předat lze, s přiznanými zbytky níže.

Jak ověřeno: sestavení v kopii (12,4 s, rc 0, SHA256 `739f3d52…` shodný s dodaným), vlastní rendry, paprsky a měření sítí, dodané překryvy A, G, H, K, L, M a 0.1, `test-smycky.sh` a 6 vlastních sabotáží. V repu jsem přidal jen tento soubor. Souřadnice jsou v metrech modelu.

## Nálezy z review-1

| Nález | Stav |
|---|---|
| B1 kontroly | Částečně. Ohlášené poruchy chytá, jiné hrubé ne (H2). |
| B2 zadní zeď | Opraveno, paprsky od východu ji zasáhnou. |
| B3 pulty ve fasádách | Opraveno, okna jsou volná. Vznikly nové vady (N1, H3). |
| B4 díra nad dílnou | Opraveno. Paprsky projdou jen nad střechou. |
| B5 hradba ve věži | Opraveno, bez průniku. |
| B6 otvory v překryvech | Opraveno. |
| H1 hrot nad vjezdem | Opraveno, nejvýš +11,28. |
| H2 cimbuří v oknech | Opraveno. |
| H3 krytí koruny | **Neopraveno**, v result.md vedeno jako opravené (H1). |
| H4 pilíře, hlavy opěráků | Opraveno. |
| H5 střecha T1 | Opraveno (vějíř hran viz H3). |
| H6 pult přístavku | Opraveno, sedí v K. |
| H7 visící tělesa | Opraveno. |
| H8 vstup do věže | Opraveno. |
| H9 otvory | Opraveno. |
| H10 kamery, světlo | Částečně: světlo ano, pohledy ne (H6). |
| H11 pásy, moaré | Částečně (H5). |

## Blocking

**N1. Zdi prorážejí střechami (nová chyba).** Na třech místech trčí ze střechy zuby nebo bílé „držáky“. Je to vidět při pohledu shora i šikmo, na severním konci východní střechy také v překryvu L.
- Sýpka, jižní konec: `Pult nad sýpkou – štíty` je nad krytinou na 2,2 m², až o **1,17 m** (30,4; −9,8). Vypadá to jako rozbitý hřeben.
- Čítárna, západní roh u okapu: `Pult nad čítárnou – štíty`, 0,3 m², o 0,14 m, tvar „Γ“.
- Východní křídlo, severní konec: `Zadní zeď patra` vystupuje štěrbinou v krytině (kolem 18,5–21; 28–29), tvar „L“.

Pravděpodobná příčina: stěna a krytina berou výšku z téže funkce jen ve svých vrcholech, ale trojúhelníky mají každá jiné. Kontroly hlásí OK; test „spoj zadní zdi a střechy“ navíc toleruje osminu vrcholů bez krytiny.

## Hurts

**H1. Krytí koruny není to z výkresu.** 011 a detail v 3.1 chtějí šikmou plochu 60° na polici +7, od líce koruny **nahoru** k nadezdění (u knihovny 0,72 m, jinde 0,69 a 0,43 m). Model má 9 proužků v rozsahu **+6,91 až +7,00** na otevřené hradbě a knihovnu z nich výslovně vynechává (`export.py:217–239`). Tvrzení „Opraveno hmotově“ neplatí.

**H2. Smyčka stále pustí hrubou chybu.** `test-smycky.sh` prošel (6/6). Vlastní sabotáže:

| Úmyslná chyba | rc | Co ji chytilo |
|---|---|---|
| dům 6×6 m do +12 navíc na nádvoří | **0** | nic |
| štěrbina 3 m v zadní zdi mimo 4 zkoušené řezy | **0** | nic |
| střecha knihovny posunutá o 2 m v x i y | **0** | nic |
| smazané všechny výplně otvorů, cimbuří, krytí, přílože, opěráky, komíny | 1 | jen půdorys SZ opěr a visící prevét |
| hřeben východní střechy o 5 m výš | 1 | jen spoj se zadní zdí, kóta chybí |
| střecha T1 nahrazená drobkem | 1 | jen ukotvení |

Chybí: zákaz neočekávaných objektů, kontrola polohy střech, kóta východního hřebene, průnik zeď × krytina (N1).

**H3. Střešní plochy jsou zkroucené a vějířovité.** Ty plošky nejsou jen stínování.
- Pulty sýpky a čítárny nejsou roviny: sklon se počítá po řezech podle okamžité šířky. U čítárny je v jižním rohu vodorovná plošina +3,2 a v M má střecha vlevo šikmo seříznutý roh, výkres má obdélník.
- Východní pult má 524 jehlových plošek z 1031 a viditelný zlom u severního konce. Vějíře jsou i na T1, dílně a přístavku.

**H4. Střecha hlavní věže vypadá jako kupole.** Geometrie je správný jehlan se zlomem, ale `stavba.py` vyhlazuje všechny nevodorovné plochy skupiny „Hlavní věž“. Na `prehled.png` je z ní hříbek; hranatý komín vypadá jako roura. Oprava je levná.

**H5. Povrchy ruší (zbytek H11).** Svislé pruhy na hradbách, příkosu a fasádách; šrafované blikání na pásu nad dvorním průčelím, u pultu brány, sýpky, dílny a přístavku.

**H6. Pohledy z výšky očí ukazují málo.** `most`: skála zakrývá většinu hradu a ze střechy věže je vidět jen okap, takže „věž celá“ v result.md neplatí. `nadvori`: zblízka vzhůru na knihovnu a podloubí, zbytek dvora chybí.

## Minor

- **M1. Tyč a „válec“ na věži** mají oporu v řezu 0.1: komín (`t-komin`) a makovice (`t-makovice-tyc`, `t-makovice`). Nejsou to chyby polohy. Makovici ale chybí koule, takže je to holá trubka.
- **M2. Zbytky z minula:** most bez pilířů, zuby terénu, GLB bez barev (vše přiznáno). Průniky podhledu a pultů do zdiva (staré M1) jsem znovu neměřil.

## Co uživateli při předání přiznat

- Je to hmota zvenku: bez interiérů, krovů, rámů oken; otvory jsou tmavé desky.
- Paty, most, zábradlí, podpory prevétu a ochozu a tloušťky střech jsou odhady.
- Krytí koruny 60° v modelu zatím není (dokud nebude opraveno H1).
- Střechy předhradí a východního křídla mají zjednodušený a místy zkroucený tvar; směrodatné jsou 2D výkresy.
- Pohled F neověřuje spodní část; terén má ostré zlomy.
- Zelené kontroly neznamenají shodu s výkresy: hlídají vybrané líce a kóty, ne celý model.
