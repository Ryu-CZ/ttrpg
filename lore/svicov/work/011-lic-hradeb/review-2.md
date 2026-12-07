# Review 011-2

Stav: HEAD `fadb44c`, v4 `395006bb…64b3`, základ HEAD~1 `04ed686b…2f92`. Nic jsem neopravoval.
**Verdikt: 0 blocking, 2 hurts, 2 minor.** M1–M3 jsou opravené. H1 opravená není, H2 jen zčásti (2.1 ano, 3.4 ne).

## Hurts

**H1 (trvá). A–A: krytí se pořád nedá přečíst.** Bílý trojúhelník (0,42 × 0,73 m, v renderu RS=1,2 asi 17 × 29 px) a šikmá čára tu jsou, ale odkaz `r-kryti-odkaz` končí uprostřed přepony a jde skoro stejným směrem (58,6° proti 60°). Odkaz a hrana krytí tak splývají v jednu dlouhou čáru od popisku ke kříži šrafy. Trojúhelník vypadá jako díra v řezaném pilíři a navíc ho protíná čárkovaná čára okna. V nativním náhledu `b/vyrezy/native-r-ramec.png` je vidět jen odkaz. Platí pro světlý i tmavý režim. Směr nápravy: odkaz pod zřetelně jiným úhlem, nebo malý zvětšený detail krytí.

**H2a. 3.4 (pohled H): mezery v hraně krytí nemají viditelný důvod.** Okna sálu se v tomto náčrtu nekreslí (`s-pozn`: „Okna sálu a nadstavby nejsou zakreslená“), přesto je hrana v místě dvou oken (u = 22 a 42,9) přerušená na 0,2 m. Čára proto vypadá jako čárkovaná, tedy jako skrytá hrana, a čtenář nepozná, že krytí přerušují okna. S pohledem 2.1, kde okna jsou, to není srozumitelně svázané. Směr nápravy: dokreslit obrysy horních částí obou oken, nebo mezery vysvětlit popiskem.

## Minor

- **m1.** 2.1 a 3.4: krytí je jen jedna tenká vodorovná čára ve stejné výplni jako nadezdění. Na obranném líci se může číst jako římsa. Popisek „krytí 60° na koruně“ pomáhá, šikmou plochu ale nic neodlišuje.
- **m2.** Návaznost krytí na okna zůstává nevyřešená (už zapsáno v `DECISIONS.md`): výřez v krytí kopíruje lomený oblouk bez přesahu a bez ostění, odvod vody není určený.

## Střet krytí s okny

Střet je skutečný, chyba výšek v kresbě to není.

- Okna sálu mají parapet +4,8, patku oblouku +7,1 a hrot +7,9 (`H_SILL`, `H_SPRING`, `H_APEX`). Stejné hodnoty mají 2.1, A–A (obrys okna a kóta +7,9) i 3.3.
- Koruna je +7,0 a krytí sahá do +7,73 (R1-6: +7,69). Okna sálu jsou záměrně proražená přes korunu do nadezdění, krytí se tedy v jejich šířce musí přerušit.
- V +7,73 je lomený oblouk široký asi 0,2 m, v +7,0 celých 0,95 m. Mezery v 2.1 tomu odpovídají.
- R1-6 (u = 16,4) leží vedle prvního okna (od u ≈ 18,0), souvislé krytí v řezu je správně.
- A–A řeže pilíř, popisek „mezi pilíři“ odpovídá. Pilíře (0,6 m) hranu v 3.4 přerušují správně.
- 2.1 pilíře nemá, protože ukazuje etapu 2.

## Ověření ostatního

| Bod | Výsledek |
|---|---|
| H2, 2.1 | OK (viz m1): hrana v +7,73, přerušená v pěti oknech, schovaná za věžičkou |
| M1 | OK: popisek u věže je odsazený od hrany, světlý i tmavý |
| M2 | OK: „příkos do +2,50“ stojí u čáry +2,50 s odkazem |
| M3 | OK: slovo „stupňovaná“ zmizelo, „do 0,10 m“ odpovídá ústupkům 0,10 a 0,07 m |
| diff | 0 odebraných, 17 přidaných, 4 změněné, jen v 0.1, 2.1, 3.1 a 3.4 |
| ID, indexy, rozložení | unikátní, vzestupné, 24 rámů beze změny, skript nenašel kolizi změněných popisků |
| `regrese-a.sh` | rc 0, v1–v3 beze změny |
| regenerace | dvakrát `395006bb…64b3`; PNG RS=0,6 shodné s `maps/` (světlý i tmavý) |
| README | hash v4 souhlasí |

Zrakem jsem prošel vlastní rendery RS=1,2 (světlé i tmavé) a nativní náhledy buildera pro 3.1 a 3.4. Excalidraw jsem sám nespouštěl.
