# 013-2 — opravy hmotového modelu po review

[Blender](../../model3d/svicov.blend) · [GLB](../../model3d/svicov.glb) · [kontaktní list](../../model3d/out/prehled.png) · [protokol](../../model3d/out/kontroly.txt) · [rozpory a odhady](../../model3d/ROZPORY.md)

## Nálezy z review-1

| Nález | Stav a ověření |
|---|---|
| B1 · kontrolní smyčka | **Opraveno pro ohlášené poruchy.** Nezávislé kóty z v4, polohové svědky pro všechny pojmenované stavby a seznam povinných sítí; testy ukotvení, vybraných průniků a mezery pod střechou. Neopraveno v plném rozsahu přijetí: svědek líce není obousměrná kontrola celého obvodu, prostorové kontroly nejsou úplný kolizní audit. |
| B2 · zadní stěna východního patra | **Opraveno.** Souvislá stěna tl. 0,50 m při vnitřním líci hradby od +3,80 a zakončení pultu, viditelné v [C–C](../../model3d/out/prekryv-C.png). Všech osm paprsků od východu zasáhne stěnu. |
| B3 · pulty předhradí ve fasádách | **Opraveno.** Krytiny neklesají pod okap. V [M](../../model3d/out/prekryv-M.png) sedí kóty hran a jsou čitelná okna; konce a podnože nemají totožnou siluetu s výkresem. |
| B4 · mezera nad dvorní zdí dílny | **Opraveno.** Doplněné zdivo sleduje rub střechy; tři kontrolní paprsky už neprojdou. |
| B5 · hradba ve věži | **Opraveno.** Ořez s rezervou 6 cm a odstranění zbytkových čoček. Průnik v průmětu 0,0000 m², svislé lišty zmizely v [JZ](../../model3d/out/JZ.png) i [od mostu](../../model3d/out/most.png). |
| B6 · nečitelné otvory v překryvech | **Opraveno.** Tmavé zapuštěné výplně oddělí otvor od stěny za ním; např. [K](../../model3d/out/prekryv-K.png), [L](../../model3d/out/prekryv-L.png), M. Rámy a členění oken nejsou součástí hmotového modelu. |
| H1 · hrot nad vjezdem | **Opraveno.** Horní mez pultu klesá k vjezdu podle L. Krajní detaily se od L ještě liší. |
| H2 · cimbuří v oknech knihovny | **Opraveno.** Cimbuří vynechá celou zástavbu knihovny včetně pláště nahrazujícího hradbu; průnik 0,0000 m². |
| H3 · krytí koruny | **Opraveno hmotově.** Šikmé krytí 60° na odkrytých přímých úsecích; styky v rozích zjednodušené. |
| H4 · pilíře a hlavy opěráků | **Opraveno hmotově.** Přílože patra po obou stranách a šikmé hlavy opěráků. |
| H5 · střecha T1 | **Opraveno.** Jedna uzavřená síť od okapu k +13,00, silueta odpovídá L. |
| H6 · pult přístavku Rychty | **Opraveno.** Okap +4,00 a zalomená horní hrana +5,50 v K. |
| H7 · visící rumpál, prevét a ochoz | **Opraveno.** Stojky dosedají k terénu, prevét a ochoz nesou doplněné podpory; graf kontaktů nemá volnou hmotu. |
| H8 · vstup hlavní věže | **Opraveno.** Vstup +7,00 na straně lávky, viz [řez 0.1](../../model3d/out/prekryv-vez.png). |
| H9 · obdélníkové nebo průhledné otvory | **Opraveno hmotově.** Lomené otvory knihovny a Rychty, tmavé výplně; osazení není truhlářský detail. |
| H10 · kamery a světlo | **Opraveno.** [Nádvoří](../../model3d/out/nadvori.png) ukazuje knihovnu a podloubí, most je čitelný v popředí a věž celá. Světlo je neutrální. |
| H11 · pásy a moaré | **Opraveno na pásovaných pláštích.** Nahrazeny souvislou sítí bez vnitřních stěn a víček; styky samostatných hmot a některé plošky u střech a korun jsou nadále vidět. |
| M1 · podhled a pulty v okolním zdivu | **Částečně opraveno.** Podhled a pulty dílny/přístavku oříznuty; bez plošného kolizního auditu. |
| M2 · most | **Částečně opraveno.** Přidáno zábradlí (ODHAD), konstrukční pilíře nepřidány. |
| M3 · pilovité skalní hrany | **Neopraveno.** Beze změny schváleného terénu 008. |
| M4 · úlomky střechy T1 | **Opraveno.** Jedna uzavřená síť. |
| M5 · dvojí koruna a popis F | **Opraveno.** Koruna generována jednou; omezení překryvu F výslovně uvedeno v ROZPORY.md. |
| M6 · kontaktní list, řez věží, barvy GLB | **Částečně opraveno.** List se obnovuje i po `--jen`, přidán řez 0.1. GLB zůstává bez materiálů. |

## Ověření

- Dvě plná sestavení: **12,56 s a 12,74 s**, obě rc 0, shodný SHA256 geometrie `739f3d52c06c0433ba6b8860be20e64083ac9df4db4c3fa13e80546b0a226bb4`. Jeden pohled JZ: **6,68 s**.
- Čistý import GLB v Blenderu 5.3: **285 sítí**. Hrany sítí prošly kontrolou incidence. V4 se regeneruje bajtově shodně a `maps/` je beze změn.
- Po první úpravě smyčky jsem prohlédl K, C a oba pohledy z výšky očí; po opravách znovu zejména K, L, M, C, JZ, nádvoří a most. Zbývající odchylky jsou v [ROZPORY.md](../../model3d/ROZPORY.md).

### Výpis `model3d/test-smycky.sh`

```text
OK kóty (rc 1)
CHYBA kóta koruna hradby: síť +5.000 / v4 +7.000 m
OK Rychta +3 m (rc 1)
CHYBA půdorys Rychta: IoU 0.24848; Δmax 1.6846 m (etapa3-prijimna-lic-0-0; svědek líce)
OK chybějící stavby + kvádr (rc 1)
CHYBA povinný objekt Plášť sálu
OK malé střechy (rc 1)
CHYBA pokrytí Pult kuchyně a vjezdu: 0.0% pláště pod krytinou
OK otevřená síť (rc 1)
Manifold (incidence hran): CHYBA
OK díra v zadní zdi (rc 1)
CHYBA paprsky – zadní zeď východního patra: mezery v y,z: [(16.3, 7.6), (16.3, 9.0)]
```

Skript navíc vyžaduje, aby první porucha vyvolala chybu kóty špice věže a třetí porucha přímo ohlásila visící kvádr. Samotný skript po šesti zamítnutých kopiích skončil rc 0.

## Revize 013-3 — review-2

| Nález | Výsledný stav a doklad |
|---|---|
| N1 · prorážení krytiny | **Opraveno v měřených místech.** Stěny a střechy používají stejné roviny a dělicí hrany. Sýpka, čítárna a severní konec východního křídla prohlédnuty zblízka; šest zkoušených dvojic stěna/krytina má max. přesah **0,0000 m**. U východní zadní zdi je krytina do 0,13 m nad **173/173** horních vrcholů. |
| H1 · krytí koruny | **Opraven směr, poloha a sklon.** Krytí stoupá 60° z police +7,00. A: **+6,997 až +7,721**, R1–6: **+6,997 až +7,693**, Rychta: **+6,997 až +7,434 m**; max. chyba tangenty 0,0002. Viz [A](../../model3d/out/prekryv-A.png); napojení u otvorů a opěr zůstává schematické. |
| H2 · kontroly | **Rozšířeny, ne úplný audit.** Inventář hlásí přidané i odebrané objekty; meze XY střech hlídají posuny a smršťování. Řez zadní zdí na +7,60 pokrývá všech 27,72 m zkoušeného úseku; východní hřbet +11,283 proti +11,280 z v4. Všech **13** mutací včetně opakování šesti sabotáží z review-2 končí rc 1 a očekávaným hlášením; samotný skript končí rc 0. Viz [výpis smyčky](../../model3d/out/test-smycky.txt). |
| H3 · roviny střech | **Částečně opraveno.** Každý ze tří pultů předhradí je rovina (max. odchylka pod 0,001 m). Dílna je rovinná, přístavek a východní pult jsou dělené na rovinné části. V [K](../../model3d/out/prekryv-K.png) sedí hlavní okap přístavku; v [L](../../model3d/out/prekryv-L.png) zůstávají odchylky konců a dílny, v [M](../../model3d/out/prekryv-M.png) šikmý levý kraj čítárny a sklon průmětu okapů. T1 zůstává členěný jako vějíř. |
| H4 / M1 · hlavní věž | **Opraveno.** Zaoblení dříku už nevyhlazuje zlom krytiny ani hranatý komín. Doplněna koule s tyčí podle [0.1](../../model3d/out/prekryv-vez.png). |
| H5 · pásy a překryvy | **Zmenšeny, ne odstraněny.** Především omezeny překrývající se pláště u dílny, přístavku a předhradí. V detailu ještě zůstávají svislé pruhy příkosu, úzké hrany u brány a styků krytin; není doloženo, že ve všech úhlech zmizí blikání. |
| H6 · kamery | **Částečně opraveno.** Nádvoří má dva protisměrné pohledy ([sever](../../model3d/out/nadvori.png), [jih](../../model3d/out/nadvori-jih.png)). Vyvýšený [pohled od mostu](../../model3d/out/most.png) ukazuje celou střechu s makovicí, most i předhradí; věž stále zakrývá část jádra. Není to pohled z výšky očí. |
| M2 · starší zbytky | **Ponechány.** Schválený terén 008 včetně skalních zubů, most bez hlubokých pilířů, GLB bez barev. Staré průniky podhledu nebyly plošně přeměřeny. |

### Detailní kontrola rohů, příkopu a pat hradeb

[14 detailních pohledů](../../model3d/out/detail-hradeb.png) pokrývá obvod jádra od knihovny přes Rychty a věž po východní lomy, dolní bránu G1, rohy T1 a sever pod podloubím; zvlášť patu předhradí u příkopu a obě opěry mostu.

- **Uzavřené mezery:** západní a jihovýchodní napojení kurtiny na hlavní věž. Oba konce sahají až k dříku (mezera v půdorysném průmětu **0,0000 m**, překryv ploch **0,0000 m²**). Doplnění je jen u konců, ne přes průchody.
- **Opravené styky příkosu:** souvislé zasunutí pod svislý líc o 4 cm uzavřelo drobné štěrbiny pásu a omezilo klíny v lomech. Upravený výškový přechod je nejlépe čitelný u SZ rohu a západního lomu knihovny, JZ paty Rychty, jižního rohu dvora a severu pod podloubím.
- **Paty a skála:** ve zlomech triangulované mřížky jsou zkoušené hrany pat nejméně **0,264 m** pod terénem u kurtiny, **0,271 m** u příkosu, **0,304 m** u opěrné zdi předhradí a **0,276 m** u opěr mostu. V prohlédnutých místech nebyla doložena otevřená spodní hrana. Průchod G1 a příkop zůstaly volné. V detailu jsou pořád vidět stíny ve zlomech skály, trojúhelníkové plochy konců příkosu a vlasové čáry na styku samostatných sítí.

### Ověření a omezení

- Dvě úspěšná plná sestavení: **13,01 a 12,52 s**; SHA256 geometrie shodný: `2af72aadd3cbc282786af3c74fba5b9357ca700e1905b35aebf3169da255cb5e`. Samostatný JZ **6,53 s**, čistý import GLB **279 sítí**. Hrany sítí prošly kontrolou incidence. `maps/` beze změn, bez commitu.
- Viz [číselné kontroly](../../model3d/out/kontroly.txt), [kontaktní list](../../model3d/out/prehled.png) a [zbývající odchylky](../../model3d/ROZPORY.md). Jde o vnější hmotu: bez interiérů, krovů a rámů, s tmavými výplněmi otvorů. F neověřuje spodní část; základy, tloušťky krytin a drobné podpory jsou odhady. Pro detaily jsou směrodatné 2D výkresy.
