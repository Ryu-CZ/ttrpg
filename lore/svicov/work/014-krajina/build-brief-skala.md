# 014b – skála kolem hradu, varianta A (builder)

**Podklad:** `skala-navrh.md`, oddíl A, včetně tabulky úseků. Stavěj nad dosavadní krajinou 014.

**Smíš psát jen do** `model3d/` a `work/014-krajina/`. Hrad, `maps/`, 2D, kánon a stavby (půdorys i výšky) se nemění. Necommituj.

## Úkol
1. **Temeno a paty zdí.** Kolem jádra a předhradí vymodeluj skalní hranu 0–1,5 m před lícem a výchozy, hrboly a žebra široká 2–6 m. Respektuj horní meze a koridory z tabulky úseků. Pata zdi sleduje skálu stupňovitě. Nádvoří jádra se nemění.
2. **Západní stěna.** Žebra, rozsedliny, stupně 3–8 m, plošky 1–4 m, suť u paty. Odstraň svislé hladké žlaby.
3. **JV svah.** Odstraň vodorovné terasy a pravoúhlé šedé záplaty. Police cest = šířka cesty + ≤ 1 m. Zářez a násyp mají 35–45° nebo opěrnou zeď.
4. **Kopec vpravo** v pohledu `udoli-jv` přetvoř na hřbet s nepravidelným hřebenem.
5. **Les** sahá až k holé skále a na plošky. Hranice lesa není vodorovná.
6. Pravidlo obrany: výchoz nad −2 má vnější líc ≥ 60° a temeno ≤ 1 m.

## Měřitelné podmínky
Zapiš je do kontroly (`kontroly.txt`). Po obvodu vnějšího líce jádra vzorkuj po 2 m, terén odečítej 1 m před lícem.
1. **Odhalená výška zdi** (koruna − terén) má medián 5–7 m a minimum ≥ 3 m. Výjimky: brány a SV roh u G1, kde zůstává dnešní stav. Na Z srázu se počítá hrana skály.
2. **Styk se skálou:** 40–70 % obvodu jádra má do 1 m od líce skálu aspoň o 1 m výš než dosavadní pata.
3. **Horní meze z tabulky úseků** platí všude. Pod prevétem je v pásu 0–3 m od líce terén ≤ −3.
4. **Otvory:** pod parapetem každého okna a střílny a 1,5 m před ním je terén aspoň 2 m pod parapetem.
5. **Koridory cest a bran:** terén se od úrovně cesty liší nejvýš ±0,1 m. Sklony cest a rampy se oproti 014 nezhorší.
6. **Bez teras:** mezi řekou a hradbami, mimo cesty, předhradí a zahradu, není souvislá plocha větší než 20 m² se sklonem pod 10°.
7. **Lámaný profil:** v řezech Z stěny při Y = 0, 18 a 36 jsou v každém aspoň 3 stupně o výšce 3–8 m. Žádný úsek spádnice není hladký (bez zlomu) na délce přes 20 m.
8. **Les:** výška hranice lesa se podél vrstevnice mění aspoň o 10 m. U ≥ 50 % skalních pásů rostou stromy do 2 m od paty.
9. **Hrad beze změny:** vrcholy sítí staveb jsou shodné s dosavadním exportem. Paty zdí nevisí a terén nestoupá nad mez.
10. **Vady c1–c10** se neobjevují. Ověř to ze stejných kamer, s pevnými parametry, které jsem ti poslal 8. 12.
11. Dosavadní kontroly 014 a rychlá smyčka (≤ 90 s) dál procházejí.

## Smyčka se srovnáním s referencemi
Každé kolo:
- vyrenderuj `udoli-jv`, `protisvah`, `reka-zapad` a detail paty zdí, aspoň c1, c4, c6 a c9;
- slož `srovnani-skala.png`, kde vedle sebe stojí render a fotka:
  - `protisvah` × `ref/foto-strecno-03`;
  - `udoli-jv` × `ref/foto-orava-06`;
  - `reka-zapad` × `ref2/krajina-orava-zapad`;
  - detail paty × `ref2/detail-strecno-vez`;
  - temeno × `ref2/detail-orava-28`;
- do `result-skala.md` zapiš body 1–5 z `feedback-1.md` (ano / ne / částečně) s větou, co ještě chybí, a k tomu výsledky podmínek 1–11.

Iteruj, dokud všechny podmínky neprojdou a body 1–5 nejsou „ano“. Nejvýš 6 kol. Pak napiš, co nevyšlo, a uveď čísla. Meze neohýbej.

## Konec
- Výsledek popiš v `result-skala.md`: změny, čísla, zbylé problémy a cesty k obrázkům.
- Po velkém tvaru: `herdr agent prompt master 'builder: 014b velký tvar hotov'`.
- Na konci: `herdr agent prompt master 'builder: 014b hotovo'`.
