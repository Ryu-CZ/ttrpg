# Revize 006 brief c (c1 + c2), kolo 2

Reviewer: Claude Code (Sonnet 5.5). Nic neopraveno. Měřeno z `maps/svicov-plan-v4-etapa4.excalidraw` a z renderů výřezů zblízka (výřezy jsem vyrenderoval z aktuálního souboru).

**Nálezy: 2 (1 hurts, 1 minor). Žádný blocking.**

## Nové nálezy

1. `[hurts]` Převis nad vjezdem má jen 0,15 m — c1, výřez 2. patra, západní čelo knih (vjezd) — čelo (`e4-p2-hrazda-v-8`) vede přímo od čela skladu (113,5; −231,8) do (119,5; −296,4). Na y = −272 j. leží na x = 117,2 j., kdežto západní líc dvorního pilíře (`zem-pilire-0`) je na x = 118,5 j. Rozdíl je 1,3 j. = 0,15 m místo 0,45 m (navrh § 4: převis vjezdu 0,45 m na výložných trámech nad pilířem). Čelo patra má být asi 3,75 j. před pilířem, tj. kolem x ≈ 114,8 j.
2. `[minor]` Popisek „dveře strážce (u konce schodů)“ zasahuje do popisku „sklad −3,6 56 m²“ — c2, patra, u dveří strážce — bounding boxy `e4c-b-dv-str` a `e4c-b-sklad` se překrývají; text „(u konce schodů)“ končí v písmenu „s“ slova sklad.

## Opravy nálezů z kola 1

| # | Stav | Měření |
|---|---|---|
| 1 chybí stěna nad vjezdem | opraveno, vznikl nález 1 | hrázdění pokračuje až k severní hradbě (y −296 j.); dvojitá čára 1,6 j. = 0,19 m |
| 2 dveře strážce | opraveno | `e4c-b-dv-str-*`: křídlo 0,86–0,9 m, oblouk; dveře jsou na východním konci severní stěny strážce u konce schodů |
| 3 ořez jižní zdi | opraveno | jižní zeď stájí i skladu dojde do rohu s východní zdí, obě patra jsou uzavřená |
| 4 plochy | přijato dle DECISIONS (c, revize 1) | ložnice 54,7 m² (10–11 lůžek), vjezd 54,4 (dříve 50,4), sklad 46,9, strážce 10 m² beze změny, triangl 28,1 |
| 5 popisky | opraveno | „chodba“ už nepřekrývá schody; „knihy v trojúhelníku“ nezasahuje do šrafy; „převis 0,45 m“ je v rámu; „věžička S1“ a „ochoz“ stojí u svých prvků |
| 6 T1 a ochoz | opraveno | jsou severní i jižní dveře T1 (`dv-t1-sever`, `dv-t1-jih`); popisky „ochoz pokračuje k SZ křídlu / k dílně (mimo výřez)“ |
| 7 komín | opraveno | komín v jizbě je zvětšen (obrys 8 j. široký) |
| 8 cesta ve strážci | opraveno | tečkovaná cesta už nekříží místnost; popisek „cesta (pod patrem vede dál k bráně)“ |

## Regrese a kontroly

- v1–v3: `regrese-a.sh` OK (excalidraw i PNG, dodatek Rychta).
- v4: dva nové běhy mají stejné sha256 (`5e4af2d8…`) jako soubor v `maps/`; 6384 prvků, duplicitních id 0.
- Texty se nepřekrývají kromě nálezu 2. Výřezy neobsahují cizí prvky.
- Nic za vnějším lícem hradby (log generátoru: 0 vrcholů z 865). Zdivo v G1/G2 3,14 m² a podlaha nad G1/G2 1,82 a 3,06 m² jsou beze změny proti kolu 1 (zeď G2 s dveřmi a podlaha patra jsou zadání, ne nová výjimka).
- Cesta: světlost pod převisem v c2 se neměnila (geometrie čela beze změny; kolo 1: ≥ 2,3 m).
