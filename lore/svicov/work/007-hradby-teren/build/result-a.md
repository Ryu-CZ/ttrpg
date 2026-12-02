# 007a — Z0 dokončen, vráceno před Z1

- [Otisky před](otisky-a.txt): HEAD `e2fc1da` a všech devět souborů v1–v3 (plány a světlé/tmavé náhledy); po Z0 všech devět stále shodných.
- Beze změny `mereni/mer.py --vse` znovu naměřil 175 profilů na 18 úsecích. Všechny tři soubory v [pred/](pred/) sedí bajtově; tabulka je totožná s tabulkou v [K1](../result.md). Reprodukce současné v1 prošla ([log](mereni-pred.log)).
- [porovnej.py](porovnej.py) na odevzdané v1 proti ní samé: **0 změn, 0 mimo rozsah**. Hlásí rozdíly podle ID, ne mechanické přečíslování indexů; kontroluje vzájemné pořadí chráněných prvků.
- Bez `ETAPY` vyšel očekávaný SHA-256 `62e0f5e0…6748`; historické režimy s `ETAPY` nesedí už na výchozím HEAD. Navíc při započtení plně modelovaného pásu vnitřní cesty nevyjde požadovaná vůle u G1. Čísla a potřebná rozhodnutí: [returned-a.md](returned-a.md). Z1–Z3 nezahájeny; generátory, odevzdané výkresy ani kánon jsem neměnil.

## Tloušťka před a sousedství

Nominály z `draw.py`, vnější a vnitřní líc po transformacích etapy 0 měřeny po normálách K1 ([skript](pred/lic.py), [výpis](pred/lic.txt)). Kde normála protíná styk, napojení nebo jiné těleso, jde o délku průniku, nikoli o běžnou tloušťku hradby. Hodnota 3,00 m znamená, že normála v limitu nedošla na druhý líc.

| Úsek | Nominál [j.] | Průnik [m] | Vnější sousedství / styky |
|---|---:|---:|---|
| K01 | 7,0 | 0,85–3,00 | Severní ostění G1, vnitřní cesta, RET |
| K02 | — | ≥3,00 | Krátký lom na styku RET a severní hradby, bez samostatné tloušťky |
| K03 | — | ≥3,00 | Druhý krátký lom na styku RET a severní hradby, bez samostatné tloušťky |
| K04 | 8,0 | 0,93–3,00 | RET u východního konce; přechod do severního líce K05 |
| K05 | 9,5 | 1,05–1,18 | Severní svah, ne příchod k mostu |
| K06 | 9,5 | 1,07–1,18 | Severozápadní svah |
| K07 | 9,5 | 1,22–1,28 | Západní svah nad korytem |
| K08 | 9,5 | 1,18–1,33 | Západní svah; nad ním prevét od v2 |
| K09 | 9,5 | 0,94–1,21 | Západní napojení věže a svah nad příchodem k mostu |
| K10 | 8,0 | 0,97–3,00 | Východní napojení věže a ENTR; GATEB navazuje na ENTR, ne přímo na K10 |
| K11 | 8,0 | 0,91–2,32 | Styk s ENTR u jihu, skalní hrana u severního konce |
| K12 | 8,0 | 0,85–0,91 | Zahrada, její skalní hrana, dvířka z kuchyně od v2 |
| K13 | 7,0 | 0,79–0,87 | Jižní ostění G1, vnitřní cesta, konec skalní hrany |

STAB je samostatné těleso v předhradí; nepřiléhá k měřeným lícům K01–K13. Příchod k mostu je samostatná vnější trasa, nikoli vnitřní cesta přes G1.

## Nové předpoklady

Žádné přijaté. Pás `ROAD_BAND[0]` je v diagnostice zkoušen jako okraj cesty, nikoli prohlášen za schválenou šířku.
