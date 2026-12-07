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
