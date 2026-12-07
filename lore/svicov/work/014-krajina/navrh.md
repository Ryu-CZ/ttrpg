# 014 – návrh krajiny Svícova

Návrh designera. Kánon nemění. Souřadnice jsou v metrech modelu (X na východ, Y na sever) a výšky relativně k nádvoří (0). Ke každé úpravě terénu a cesty uvádím oporu: **[R]** odkazuje na [reserse.md](reserse.md), **[F n]** na snímek n v [ref/SOURCES.md](ref/SOURCES.md) a [ref/POZOROVANI.md](ref/POZOROVANI.md). Co oporu nemá, je označeno **ODHAD**. Přesnou geometrii cest dopočítá builder. Zde jsou jen zásady, cílová čísla a schematický průběh.

## 1. Doporučená varianta V-A: „Ostroh nad řekou“ (Orava, Strečno)

Hrad stojí na konci skalního ostrohu. Řeka teče pod západní stěnou, obtéče jižní stranu a pokračuje na JV, jak určuje kánon v ARCHITECTURE.md. Na východě klesá zalesněný bok k potoku a na severu je sedlo.

| Prvek | Cíl | Opora |
|---|---|---|
| Hladina řeky u mostu | **−90** (nádvoří 90 m nad vodou) | rozhodnutí 80–100 m; Orava 112 m, Strečno 103 m, Starhrad ≈ 95 m [R] |
| Spád řeky přes model | −88 (S) → −91 (JV) | ODHAD (≈ 0,5 %) |
| Západní stěna | skalní stěna 70–80° od paty zdi (−4) asi do −70, pod ní suť 40–45° k břehu −88 | Strečno: skála 103 m nad údolím, rozlámaný profil [R][F 3]; kánon: západ nejstrmější |
| Jih pod věží | lámaná skála 50–60° přes stupně a plošky; k řece na JZ až 60° | [F 3, 6] |
| JV a východní bok | zalesněný svah 25–35° nese serpentinu | [F 6, 9]: les na přístupnějších svazích. Sklon je ODHAD |
| Sever | svah 35–40° do sedla **−35** asi v (10, 110), dál stoupá k hřebeni | ODHAD (typ ostrohu: Starhrad, Orava) |
| Protější břeh na J a JZ | terasa −86 až −80 pro Voskovice a pole, šíře 80–150 m | kánon: plošší protější břeh s poli; [F 10] |
| Hřebeny | +60 až +120 (150–210 m nad řekou), zalesněné, bez holých štítů | rozhodnutí uživatele (Karpaty); [F 5] |

### Řezy V-A (vzdálenost → výška)

Řez Z–V vede po Y = 18, středem jádra:

| X | −250 | −150 | −90 | −60 | −52…−40 | −36 | −30 | −20 | −13 | 0…18 | 23 | 30 | 40 | 60 | 120 | 200 | 255 | 350 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| z | +80 | +5 | −70 | −86 | **−90 řeka** | −88 | −70 | −20 | −4 (pata Z zdi) | 0 | −3 | −10 (rampa) | −10 | −20 | −50 | −72 | −80 potok | +80 |

Řez S–J vede po X = 20:

| Y | +300 | +200 | +110 | +70 | +38 | 36…−6 | −7 | −30 | −48 | −68 | −88 | −108 | −128 | −150 | −165…−300 | −450 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| z | +100 | +20 | **−35 sedlo** | −20 | −5 (pata S zdi) | 0 | **−13,8 brána** | −16 | −18 | −44 | −57 | −70 | −80 | **−90 řeka** | −86…−80 terasa | +120 (mimo model) |

### Čáry v půdorysu

- **Osa řeky**, šířka 12–15 m: (−60, 300) → (−55, 150) → (−48, 60) → (−45, 20) → (−42, −10) → (−38, −60) → (−20, −120) → (40, −155) → (150, −160) → (260, −170) → (350, −200).
- **Potok na V**, šířka 3–5 m, dno −40 → −90: (270, 300) → (255, 100) → (250, −50) → (260, −168), kde ústí do řeky. ODHAD
- **Úpatí** (horní hrana suti a břehu): na Z souběžně s řekou asi 6 m od osy (X ≈ −36). Na J asi 10 m severně od osy. Na V je úpatím údolní niva potoka.
- **Hřebeny:** Z (X −250…−200, +60…+100); S za sedlem (Y 300, +100); V (X 350, +80); J za terasou (Y −450, +120, okraj nebo mimo model).
- **Rozsah modelu:** X −250…350, Y −300…300, tedy **600 × 600 m**. Současná mřížka 0,24 m zůstane jen do 60 m od hradeb. Dál stačí krok 2 m. ODHAD (výkon)

## 2. Alternativy

| | V-B: skalní věž v soutěsce (Poenari, Starhrad) | V-C: nižší ostroh nad nivou (Trenčín, Hohenwerfen) |
|---|---|---|
| Nádvoří nad vodou | +100 | +80 |
| Údolní dno | 30–40 m, řeka obtéká ze tří stran | niva 150–250 m s poli na obou březích |
| Svahy | Z a J 75–85°, V 45° | Z 60–70°, V 25° |
| Přístup | ze severního sedla po svahu, asi 1 km, most přes řeku až pod sedlem | kratší serpentina asi 550–600 m, most přímo z nivy |
| Pro | nejdramatičtější silueta | nejlevnější cesta, víc místa pro Voskovice |
| Proti | most k Voskovicím daleko od brány, což je v napětí s kánonem („od brány přes most“) | méně karpatský dojem, slabší obrana |

## 3. Co se nemění a jak na to terén navazuje

- **Beze změny:** jádro, hradby, věž, studna, G1 a G2 (−1,10 a −0,78) i všechny jejich výšky.
- **Napojení:** terén v pásu 2–4 m od paty zdí se odvodí z výšek paty, bez prohlubní. Pod patou může lokálně vystoupit skála [F 6, 9, 10] (výtvarná interpretace podle POZOROVANI).
- **Lámané stěny:** mimo tento pás terén navazuje lámanými stěnami (stupně 3–8 m s ploškami), ne hladkým kuželem [F 3].

## 4. Předhradí níž (doplnění 1)

**Doporučení: Δ = 6 m.** Předhradí se stájemi, branou a nízkou zdí k bráně klesá jako celek, rozměry zůstávají.

| Prvek | Teď | Nově (Δ 6) |
|---|---|---|
| Hlavní brána (práh) | −7,8 | **−13,8** |
| Stáje (paty) | −6,0 … −8,3 | −12,0 … −14,3 |
| Konec předhradí u rampy (28,5, 9,6) | ≈ −5 | ≈ −11 |
| G1 | −1,10 | −1,10 (beze změny) |

- **Opora:** stupňovité předhradí pod jádrem jako na Oravě [F 7, 10]; [R]. Konkrétní hodnota 6 m je ODHAD: 6 m znamená zřetelný stupeň a rampa ještě vyjde pod 10 %.
- **Alternativy:** Δ = 3 m (stačí jedno rameno se zatáčkou, stoupání ≈ 6 %) nebo Δ = 8–9 m (delší rampa, ramena ≈ 11–12 %, na hraně [R: 12 %]).
- **Uvnitř předhradí** zůstává dnešní sklon brána → stáje (15–19 %), protože se vše posouvá jako celek. Na krátkém úseku pro káru to vadí málo. Ověřit, nebo předhradí vyrovnat terasou (ODHAD).

### Rampa předhradí → G1 (schematicky)

- **Převýšení:** ≈ 10 m (−11 → −1,1). Délka ≈ 120–130 m. Ramena ≤ 10 %, obraty ≤ 5 %, šířka 3 m. Opora pro sklon: [R: 12 %, Simplon 7,7 %]. Šířka je ODHAD: v kánonu vůz neprojede lomenou vnitřní branou, takže rampu stačí dimenzovat pro káru a soumary.
- **Průběh:** od severního konce předhradí na sever podél opěrné zdi k obratu asi v (35, 33). Odtud se rampa vrací po vnější straně (X ≈ 40) a další obrat ji přivede rovně na G1 po její ose. Na posledním úseku je dřevěný most se zvedací částí před G1. Opora: spirála s branami u Hochosterwitz [R]. Pokud cesta přejde sama nad sebou, je potřeba most, jinak ODHAD.
- **Ověřit (builder):** žádné rameno nesmí procházet stájemi (X 26–36, Y −12…9). Obraty musí mít poloměr ≥ 5 m pro káru. Navázání na G1 přímo v ose průchodu.

### Opěrné zdi

- **Východní opěrná zeď předhradí:** podle kánonu je „na úrovni cesty“. Klesne s předhradím a zůstane nízká, jen jako zábradlí rampy.
- **Jádro:** stojí nad předhradím na skalním stupni 8–10 m. Ten je ze skály, ne z nové zdi, podle Oravy [F 6, 9].
- **Nízká zeď k bráně:** pata klesne s branou o 6 m. Koruna stoupá stupňovitě k rohu jádra, takže na horním konci zeď vyroste asi o 6 m (ODHAD). Kánon: zeď je vysoká jako brána.
- **Nová zeď pod rampou:** vnější opěrná nebo parkánová zeď pod vnějším ramenem, 2–4 m. ODHAD; nemá oporu ve fotografiích [F 2: zeď u cesty, výška zadržení neprokázána].

## 5. Cesta od mostu k bráně a most

- **Převýšení:** ≈ 69 m (most −83 → brána −13,8). Délka **≈ 750–800 m**. Ramena ≤ 10 %, obraty 5 %, poloměr ≥ 8 m. Opora: [R: max. 12 %, Simplon ≤ 7,7 %]. S 10 % jde o kompromis mezi károu a délkou.
- **Schematický průběh** (5 ramen po JV boku, rozestup 20 m):
  - most, severní předmostí (150, −140) → (30, −128) → obrat
  - → (165, −108) → obrat
  - → (30, −88) → obrat
  - → (165, −68) → obrat
  - → (9, −48) → obrat k severu
  - → brána (23,8, −7,0) po ose brány ze SSZ
  - Výšky ramen přibližně −72, −59, −46, −32, −18.
- **Opora a ODHAD:** dlouhé šikmé vedení po svahu s obraty je podle [F 1, 2, 4] a POZOROVANI jen modelářská hypotéza, sklony fotky nedokládají. Rozestup ramen a opěrné zdi 1,5–3 m pod rameny jsou ODHAD. Poslední přímý úsek k bráně odpovídá kánonu (brána do SSZ).
- **Ověřit (builder):** sklon terénu mezi rameny ≤ 35°, jinak přidat opěrné zdi. Horní rameno nesmí zasáhnout jižní skálu pod věží. Délka po přepočtu musí dát ≤ 10 %.
- **Most:** přes řeku u (150, −140…−170), délka 30–40 m, mostovka **−83 (7 m nad vodou** jako dosavadní návrh kresby). Kamenný most se 2–3 oblouky, nebo dřevo na kamenných pilířích (ODHAD). Na jižním břehu navazuje terasa Voskovic.

## 6. Zlomy svahu

- **Mimo pás 60 m u hradeb:** vyhladit pilové zuby (Laplace, několik průchodů) a omezit sklon mimo skalní pásy.
- **Skalní pásy:** vědomě nechat lámané, stupně 3–8 m s ploškami, na kterých roste les.
- **Opora:** [F 3, 6, 9]; ROZPORY.md uvádí „ostré zlomy a místní zuby“ na terénu 008.

## 7. Vady na styku zdi, paty a skály (doplnění 2)

Rendery: [vady/corners.png](vady/corners.png) (přehled) a `vady/c1–c10.png`. Kamera míří z vnější strany rohu (elevace 18°, vzdálenost 13 m). Kontrola sítí ukázala 0 otevřených hran, takže „díry“ jsou tvar terénu nebo štěrbiny mezi tělesy, ne chybějící plochy.

| # | Místo (X, Y), terén | Vada | Oprava |
|---|---|---|---|
| c1 | (29,1, 29,6) roh u G1, −1,8 | prohlubeň tvaru V, pata zdi v korytě | terén v pásu ≤ 4 m odvodit z výšek paty |
| c2 | (24,5, 36,2), −4,8 | hluboký propad přesně v rohu | dtto + skalní výchoz pod rohem |
| c3 | (4,8, 39,1) S roh, −2,9 | ostrý zářez ve tvaru V | dtto |
| c4 | (−13,0, 15,9) Z roh, −4,1 | zubatý, rozervaný propad | dtto; navázat na západní stěnu |
| c5 | (−10,2, 5,3) JZ, −0,9 | hranatý vystouplý blok terénu | vyhladit |
| c6 | (−2,1, 0,2) zeď × věž Z, 0,1 | tmavá trojúhelníková štěrbina mezi koncem zdi a příkosem věže (**skutečná díra**) | protáhnout příkos nebo terén pod spoj |
| c7 | (10,0, −7,8) zeď × věž V, −0,5 | štěrbiny a trojúhelníkové mezery mezi příkosem zdi a věží | dtto |
| c8 | (17,8, −6,1) JV roh, −6,4 | propast mezi rohem jádra a nízkou zdí k bráně, střep terénu | vyřešit spolu se snížením předhradí (§ 4) |
| c9 | (18,2, 11,5) V zeď, −0,3 | zářezy mezi úseky příkosu, pilovitý hřbet | spojit příkosy, vyhladit |
| c10 | (22,8, 22,9), −2,0 | hranatý blok terénu | vyhladit |
| – | všechny příkosy | svislé „plisé“ ve stínování (vějířová triangulace) | triangulovat pásy nebo spočítat normály |

## 8. Studna a jeskyně (posouzení, kánon beze změny)

Starší odhad v ARCHITECTURE.md (19 m nad řekou, studna 20–25 m) neplatí. Při 90 m nad řekou by studna k hladině podzemní vody měla mít **≈ 90–95 m**.

| Varianta | Popis | Opora | Důsledky |
|---|---|---|---|
| **W1** | Studna 20–25 m narazí na jeskyni s vodou, která se drží nad nepropustnou vrstvou nebo ji udržuje magie | ODHAD (krasová zavěšená voda); kánon dovoluje, že jeskyně „studnu napájí“ (otevřené) | navazuje na Ramonovo prohlubování; vysvětlení je DM tajemství |
| **W2 (doporučeno)** | Románská studna byla mělká, Ramonovi sluhové ji prohloubili na ≈ 90 m k úrovni řeky | Trenčín 80 m, Karlštejn 78 m [R] | prohlubování trvá roky a je veřejně vidět, což sedí s kánonem; rumpál nestačí, je potřeba šlapací kolo (ODHAD) |
| **W3** | Mělká studna jako cisterna (dešťová voda) a voda nošená od řeky | ODHAD | slabé při obléhání; studna nemusí sahat hluboko |

Poloha jeskyně (jen pro DM, nepatří do hráčských výstupů):

- **K1:** pod jádrem v hloubce 20–35 m, suchý kras nad úrovní řeky. Vstup je bočně ze šachty studny. Hodí se k W2: kopáči ji míjejí cestou dolů.
- **K2:** u úrovně řeky, −85 až −90. Jeskyně studnu napájí. Vstup ze dna studny.
- **K3:** v západní stěně, −40 až −70, se skrytým výstupem ve skále nad řekou. Únikový nebo zásobovací východ. Viditelný jen jako puklina [F 3]; ODHAD.

## 9. Co ověřit

1. Builder ověří geometrii rampy (§ 4) a serpentiny (§ 5): sklony, poloměry, kolize se stájemi a skálou pod věží.
2. Pohledy SZ, JV a z mostu porovnat s [F 3, 6, 9]: lámaná skála, les na svazích, holé nejstrmější stěny.
3. Po opravě rohů c1–c10 znovu udělat detailní rendery ze stejných kamer.
4. Pro master/uživatele: výběr Δ (3 / 6 / 8–9 m), studna W1–W3 a poloha jeskyně.
