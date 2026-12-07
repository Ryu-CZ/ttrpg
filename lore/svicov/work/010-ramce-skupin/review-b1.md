# Review 010b-1 — titulky, odkazy, stopy řezů, šipky pohledů, rejstřík (v4)

Zkoumáno: `maps/svicov-plan-v4-etapa4.excalidraw`, sha `44636bb0…2771`. Srovnáno s verzí před 010b (`a07e8a2~1`). Výsledek: **0 blocking, 1 hurts, 3 minor**. Nic jsem neopravoval.

## Hurts

**H1 — Jižní konec stopy D–D leží 150 j. za koncem řezu 4.6.**
- Řez 4.6 sahá na x 600 od y −1256 do −880 (`etapa4_rezy_d.py`: `cut`, j. −314…−220).
- Jižní značka `e4-rez-D-j` je na y −730 (koncový tah −730…−766).
- Čtenář z půdorysu čeká, že řez vede i prostorem mezi −880 a −730. V 4.6 nic takového není.
- Builder se držel tabulky v briefu a rozdíl uvedl správně (150 j.). „36 j.“ v `build-brief-b.md` je chyba zadání.
- Rozhodnutí pro designera: posunout značku k y −880 (a uhnout štítkům `e3-vetrani-t`, `e3-sklad-t`), nebo rozdíl vědomě přijmout.

## Minor

**M1 — Písmeno M a jeho šipka leží na zelené čáře cesty (`e-cesta`).** Čára se dotýká levého tahu písmene a protíná začátek šipky. „M/4.7“ je ale čitelné.

**M2 — Hrot pohledu G je vedle modré šipky odtoku (`e3-odtok-pult-hrot`, asi 21 j.).** Dva trojúhelníky vedle sebe se na první pohled čtou jako dvojice. Liší se barvou a směrem.

**M3 — 3.5 a): průchod popsaný „0,9 × 2,05“ je nakreslený 78,8 × 205 j.** Při novém měřítku 100 j./m vychází šířka 0,79 m, výška sedí. Kresba je starší než 010b, nové měřítko rozdíl jen zviditelní. Neověřil jsem, jestli jde o záměrný šikmý průmět.

## Odchylky uváděné builderem

| Místo | Posouzení |
|---|---|
| F přes řeku | Protíná jen začátek šipky, čitelnost neruší. |
| H mezi vrstevnicemi | Písmeno, číslo i hrot jsou čitelné. |
| M u zelené čáry | Viz M1. |
| Severní D u vrstevnice | Čitelnost neruší. |
| Posuny písmen a čísel, `e4c-b-okna` x 234 | V `result.md` zapsané, nejvýše 16 j. na osu. |

Odstup 8 j. (bod 5 kontrolního seznamu) tedy není všude splněn. V prohlédnutých výřezech jsem neviděl, že by nová značka překrývala zeď nebo nápis.

## Prošlo

- **Prvky:** 7026 + 84 = 7110, ID unikátní, indexy vzestupné, nové na konci, bez koncové „0“. Nic nezmizelo. Změnilo se 252 stávajících prvků, v rozsahu B1, B2, B5 a posunu 4.6/4.7 o +97.
- **Mapa:** 1567 původních prvků beze změny, přibylo 52 prvků značek.
- **Rámy:** mezery skupin 128, podskupin 112, náhledů 56. Každý prvek je v jednom náhledu nebo v půdorysu. Mimo rámy jsou jen nadpisy skupin a rejstřík.
- **Texty:** titulky a odkazy B1/B2 přesně podle tabulek. Jsou to „číslo + název“, 4.3 a 4.5 mají druhé nadpisy 14,4.
- **Písmena:** řezy A–D a pohledy F–M jsou jednoznačné. Části v 3.5 a 4.5 mají malá písmena, kóta v 4.6 je „h“.
- **Značky:** čísla u všech sedí s náhledy. C–C je na y −544 s pohledem k severu, D–D na x 600 k východu. Šipky F–M odpovídají směru pohledu v titulku a podtitulku.
- **Měřítka 3.5:** délky 100, 87 a 150 j. V a) a c) souhlasí s výškovými kótami. U b) jsem ověřil jen shodu s faktorem 2,6× z briefu.
- **4.5:** 31 textů zvětšeno, žádný pod 12,8, uvnitř rámu s okrajem přes 24 j.
- **Rejstřík:** 18 řádků, mimo rámy, odkazy na značky pravdivé. Názvy 3.4, 4.1 a 4.7 jsou proti titulkům zkrácené (u 3.4 a 4.7 to tak chce brief).
- **Regenerace:** dvakrát stejný sha, shodný s `maps/`. `regrese-a.sh` rc 0. Rerender PNG RS=0,6 světlý i tmavý bajtově shodný. README obsahuje nový hash, řádek 190 popisuje 010b.
- **Zrak:** mapa sever i jih, 2.1, 3.5, 4.3, 4.5, 4.6/4.7, rejstřík; tmavý režim celek a mapa. Ořezy ani popisky přes hranu rámu jsem nenašel.
- **Čtenářský test:** C/4.2, D/4.6, F/2.1, L/4.4 i M/4.7 vedou k náhledu bez hádání (číslo → titulek se stejným písmenem).

## Mimo rozsah (nepočítáno)

- 4.4 a 4.7 jsou zrcadlené proti směru šipek L a M („Jih vlevo“ při pohledu k východu). Čtenář to po 010b uvidí; patří do 010c.
- 4.6: vedle „h: 4,02 m“ stojí kóta „4,20 m“. Vypadá to jako dvě různé míry, ale svádí to k záměně. Stojí za ověření.

Skripty: `review-b1/kontrola.py` (argumenty: nová a předchozí v4), `review-b1/znacky.py` (cesta k předchozí v4 je v něm napevno do dočasného adresáře).
