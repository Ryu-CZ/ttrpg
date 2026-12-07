# Review 011-3 (krátká)

Stav: HEAD `3e8b25a`, v4 `9aa4681f…41c9`, základ HEAD~1 `395006bb…64b3`. Nic jsem neopravoval.
**Verdikt: 0 blocking, 1 hurts, 2 minor.** Detail i oba pohledy jsou čitelné. Chybně sedí jen kroužek v řezu A–A.

## Hurts

**H1. 3.1: kroužek neoznačuje místo krytí.** `r-kryti-krouzek` leží celý ve volném místě vlevo od líce (pravý okraj asi 1 j. před lícem, střed 0,12 m pod korunou). Krytí patří na korunu napravo od líce, od +7,0 do +7,72. Kroužek tak neobkružuje nic a vypadá jako volná značka u kóty +7,0. Protože bílý trojúhelník z řezu zmizel, je to jediná vazba detailu na řez. Příčina je v `etapa3.py`: `_cx, _cy = Rv(_co - 2.0, H_WALL - 0.12)`. Směr nápravy: kroužek se středem na místě krytí, i přes šrafu (jen obrys bez výplně), nebo to v zadání výslovně povolit jako výjimku z „nic přes šrafu“.

## Minor

- **m1.** Detail: horní hrana nadezdění končí plnou čarou 1,0 m nad korunou bez značky přerušení. Ve skutečnosti zeď pokračuje do +8,6.
- **m2.** Detail stojí těsně vedle sloupce výškových kót (+3,8, +2,50, „hradba“, ±0). Nic se nepřekrývá, ale „koruna“ a „nadezdění“ se čtou ve stejném sloupci jako popisky řezu. Rámeček kolem detailu by je oddělil.

## Ověření

| Bod | Výsledek |
|---|---|
| detail, míry a sklon | OK: z vrcholů 0,416 × 0,721 m, 60,0°, měřítko 3× řezu (100 j./m); titulek, popisek a obě kóty čitelné |
| detail, odkaz | veden pod jiným úhlem (vodorovně a 14°), nekříží žádný prvek; místo v řezu viz H1 |
| detail, kolize | skript ani rendery nenašly překryv textu, šrafy ani kóty |
| 2.1 | OK: pruh #e9ecef od +7,0 do +7,73 se čte jako samostatná plocha, přerušený v pěti oknech a u věžičky |
| 3.4 | OK: dvě okna, šířka 0,95 m, hrot +7,9, osy 2,50 m od sebe jako v `WIN_U`; důvod přerušení je zřejmý; třetí okno leží celé za ořezem; pilíře krytí přerušují; `s-pozn` odpovídá |
| tmavý režim | OK: výplň je slabá, ale od pozadí i nadezdění rozlišitelná |
| diff | 13 odebraných, 24 přidaných, 3 změněné, jen v 2.1, 3.1 a 3.4 |
| ID, indexy, rámy | unikátní, vzestupné, 24 rámů beze změny |
| `regrese-a.sh` | rc 0, v1–v3 beze změny |
| regenerace | dvakrát `9aa4681f…41c9`; PNG RS=0,6 shodné s `maps/` (světlý i tmavý) |
| README | hash v4 souhlasí |

Zrakem jsem prošel vlastní rendery RS=1,2 (světlé i tmavé) a nativní náhledy buildera pro 3.1 a 3.4. Excalidraw jsem sám nespouštěl.
Mimo toto kolo zůstává otevřené ukončení krytí a odvod vody u oken sálu (zapsáno v `DECISIONS.md`).
