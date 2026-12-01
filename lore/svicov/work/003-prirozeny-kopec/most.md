# 003 — poloha mostu pod věží (designer; master, 1. 12. 2026)

Požadavek uživatele (1. 12. 2026): most pod věží má být **lehce bránitelný, realistický a pokud možno panoramaticky umístěný nad srázem řeky**. Odtok a kaluže neřeš.

Podklady: `maps/svicov-plan-v2-*.png` (aktuální náhled), `uzivatel-nacrt-sraz-u-veze.png`, `fix-1d.md`, `research.md`, `work/DECISIONS.md`. Kód v `maps/nastroje` jen čti.

## Úkol (krátce, max ~2 strany)

1. Navrhni polohu a natočení mostu a trasu příchodu most → brána. Řeka na jihu se smí přimknout k věži pod skalní sráz (viz `fix-1d.md`); severní a východní tok, protější břeh a příchod od Voskovic zůstávají.
2. Bránitelnost ověř podle skutečných vzorů (krátce, 2–3 analogie s odkazem): most v dostřelu a ve výhledu z věže; příchod těsně pod zdí, útočník má k hradbě nekrytý (pravý) bok; úzké místo nebo odnímatelné poslední pole (dřevěné pole, padací most) jen jako **varianta** — nové stavby nezaváděj jako fakt.
3. Realističnost: most přes nejužší místo, pevné skalní opěry, rozumná délka a výška nad vodou, sklon příchodu nejvýš 20,63 %, bez protispádu.
4. Panoramatičnost: most viditelný ze stezky a z věže, sráz nad řekou. Uveď, jak to ovlivní terén (hrubě).
5. Nejvýš 2 varianty, jedna doporučená. Pro builder uveď **souřadnice v jednotkách mapy**: konce mostu, natočení, lomové body příchodu. Volitelně malý náčrt `most-varianty.svg`.

Výstup: `most.md` doplň oddílem „Návrh designera“ níže. Odpověz jen krátkým shrnutím. Při nejasnosti napiš `returned.md`.

## Návrh designera

### Doporučení

Most ponechat v ose varianty A jihovýchodně pod věží. Jižní koryto přitáhnout ke skále **před mostem**, příchod k bráně vést po východním rameni kopce a v závěru jej stočit pod jihovýchodní hradbu. Z mostu se tak otevře pohled proti proudu na sráz pod věží. Od Voskovic zůstane nástup i přímý pohled na most.

### Souřadnice pro buildera

Souřadnice jsou v jednotkách náčrtu před `SCALE=4`, `x` roste k východu a `y` k jihu. Jedna jednotka je 0,12 m. Pro sklony a výšky platí pracovní převod jednoho výškového kroku na přibližně 1 m.

| Bod | `x` | `y` | Výška v krocích |
|---|---:|---:|---:|
| Aₙ, hradní konec mostovky | 146.12 | 263.54 | 0 |
| B, střed mostovky | 131.45 | 320.00 | 0 |
| Aᵥ, konec od Voskovic | 116.78 | 376.46 | 0 |
| G, napojení u brány | 195.40 | 74.80 | 3.862 |

Osa mostovky Aₙ → Aᵥ má azimut **194,6° od severu**, kolmo k místnímu toku. Mostovka má **14 × 3 m**, přibližně **7,25 m nad referenční hladinou**. Při stavbě použij přesné body Aₙ a Aᵥ z `jih.py`. Obě krajní opěry posaď na předpokládanou nosnou skálu za hranou svahu. Na hradní straně ponech u Aₙ skalní rameno a na straně Voskovic použij stávající patu nástupu. Nenosný překryv na skále patří do řezu jako zemina, ne pod základ opěry.

Kolmá osa dává nejkratší přímé překlenutí mezi zvolenými opěrami při pevném nástupu od Voskovic. V pracovních příčných řezech stávajícího terénu na úrovni asi 3,25 m nad hladinou má žlab u B šířku přibližně 3,6 m, zhruba stejnou jako v řezech o 4,2 m proti a po proudu. Čtrnáct metrů je délka mezi horními nástupy. Souvislou nosnou skálu vrstevnice nedokládají. Po vytvarování srázu ověř v příčném řezu u B obě skalní opěry i sousední profily, zda při zachování nástupu od Voskovic nevychází kratší použitelné pole.

**Příchod od mostu.** Lomové body osy v pořadí od Aₙ k bráně:

```text
Aₙ → (166 | 217) → (201 | 172) → (244 | 125) → (183.4 | 109.40) → G
```

Lomy zaobli tečnými kruhovými oblouky o poloměrech **40, 40, 20,83 a 20,83 mapové jednotky**. Poslední přímý úsek míří v ose brány. Zaoblená osa probíhá přibližně od `(225 | 143)` přes `(226 | 135)` k `(210 | 116)` a postupně se stáčí k severozápadu. V závěru tohoto oblouku má příchozí po pravici jižní líc jihovýchodní hradby. U brány naváže šířka na stávající průjezd 2,5 m.

Zaoblená trasa měří asi **28,0 m**. Od Z = 0 u Aₙ stoupej první 3 m plynule z vodorovné na konstantní sklon zbytku trasy. Pro návrhové převýšení 3,862 vychází **průměr 13,8 % a maximum 14,6 %**, bez protispádu. V porovnání s terénem před 1d potřebuje oblouk v pracovní ose místy až asi 1,7 m doplnit a až 0,8 m ubrat. Utvoř tu souvislé rameno kopce pod cestou. Výškové doladění a kontrola sklonu po celé šířce cesty patří až po schválení hrubého tvaru podle `fix-1d.md`.

### Sráz, tok a výhled

- **Sráz.** Pod jihozápadním a jižním lícem věže veď hrubou korunu skály přes `(-45 | 91)`, `(-25 | 112)`, `(21 | 126)`, `(66 | 123)` a `(94 | 104)`. Patu veď přibližně přes `(-51 | 115)`, `(-34 | 143)`, `(20 | 155)`, `(68 | 149)` a `(101 | 128)`. Převýšení stěny orientačně 4–6 kroků. Pod patou nech zaoblený výběžek vybíhat kolem `(31 | 195)` a zužovat se k `(31 | 233)`. Na východě sráz postupně přejde ve svah s cestou. Jen téměř svislé plochy znač jako skalní stěnu s konci vrstevnic.
- **Řeka.** Vycházej ze stávající osy a tečny u napojení západního toku. Jižní osu plynule přitáhni přes okolí bodů `(-45 | 217)`, `(-5 | 239)`, `(31 | 253)`, `(78 | 292)`. K původní přímce se vrať nejpozději u `(102 | 312.35)`, před B. U `x≈31` to znamená přiblížení k věži asi o 4 m. V přesunuté části přetvaruj koryto na hradní straně a ponech dnešní geometrii protějšího břehu. Zachovej stávající výšku hladiny u mostu i pevné návaznosti toku.
- **Výhled.** Vzorkované pohledové přímky v terénu před 1d z bodu `(55 | 117)` na jižním okraji věže, z pracovní výšky oka Z ≈ 16,6, míjejí terén směrem ke středu i oběma koncům mostu. Vzdálenost je 21–32 m, tedy krátká pro obranu z věže. Z příchodu od Voskovic u `(98 | 448)` je střed mostovky vidět ze vzdálenosti přibližně 16 m. Hradní konec má při pohledu ze stezky malou rezervu nad terénem. Po změně srázu ověř oba pohledy na náhledu s hradbou i v řezu. Výška oka u věže je pracovní předpoklad pro kontrolu pohledu z ochozu.

### Historické analogie

- **Velhartice.** Průzkum vstupu dokládá komunikaci přes příkop vylámaný ve skále a mladší mostní pilíře. Pro Svícov je přenosný krátký přechod vázaný na tvrdé skalní hrany. [Nálezová zpráva NPÚ](https://iispp.npu.cz/mis/public/documentDetail.htm?id=354325)
- **Příběnice.** Archeologický atlas dokládá most přes Lužnici mezi dvěma hrady a v situačním plánu vyznačuje jeho opěru. Je to předloha pro říční přechod vázaný na opevněné výšiny. [Archeologický atlas Čech](https://www.archeologickyatlas.cz/cs/lokace/malsice_ta_hrad_pribenice.pdf#page=1)
