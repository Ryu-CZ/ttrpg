Builder: Claude Code (sonnet, effort medium) — řezy C–C a D–D

**Souběžná práce (master, 2. 12. 2026):** druhý builder dělá druhou polovinu briefu d ve vlastním modulu. Smíš měnit jen nový modul `maps/nastroje/etapa4_rezy.py` (hák v `etapa4.py` je; **neměň ho**, master přidá modul do výchozího seznamu), `build/result-d1.md` a `build/d1/`. **Nezapisuj do `maps/svicov-plan-v4*`, do `etapa4.py`, do jiných modulů ani do souborů druhého builderu.** Generuj s `E4_MODULES=jadro,predhradi,jadro_patro,predhradi_patro,rezy` (příkazy jako v `build/result-c1.md`: `ETAPY=etapa4.py … draw.py ../../work/007-hradby-teren/build/teren-c.excalidraw build/d1/v4-d1.excalidraw`). Sloučení udělá master. Briefy a–c jsou přijaté a ve v4 (čti `build/result-a.md`, `result-b1.md`, `result-b2.md`, `result-c1.md`, `result-c2.md`; čísla výšek ber odtud). Otisk v1–v3: `build/otisky-a.txt` + `build/regrese-a.sh`.
**Umístění výřezu:** zjisti volné plátno (stávající výřezy: `build/c1/misto.txt`, `build/c2/misto.txt` a dřívější) a zapiš zvolené obdélníky do `build/d1/misto.txt` (j.) před kreslením; nepřekrývej se s druhým builderem (d1 kreslí vpravo od všech výřezů dál na východ, d2 pod ním na jih od y=2100 j.).
Měřítko plánu, texty česky, „knihy“, bez tajemství DM, nic za vnějším lícem hradby. Výstup: `build/result-d1.md`; po dokončení: herdr agent prompt master 'builder: 006 brief d1 hotový, viz work/006-etapa-4/build/result-d1.md'.

# 006 — brief d1: Řezy C–C a D–D (K5, K6)

## K5 — řez C–C kuchyní (západ–východ)

Terén, hradba po úkolu 007 s ochozem a cimbuřím, vyzdívka kuchyně, zadní zeď 0,5 m, kuchyně, strop +3,8 (podhled +3,45), převis 0,45 m se vzpěrou, hrázděná stěna, koruna stěn +6,8, vazný trám +7,05, pult 30° s přesahem 0,4 m a okapem asi +6,8. Kóty výšek.

## K6 — řez D–D vjezdem (sever–jih)

Osamělá zeď s přizdívkou, průvlak (spodek +3,10) na pilíři, cesta, severní pole k podpoře u hradby, patro s knihami, střecha a severní štít s římsou, hradba s ochozem. Kóty světlých výšek.

## Kritéria přijetí
1. v1–v3 beze změny (regrese-a.sh).
2. K5: okap ani přesah střechy nesahá nad ochoz ani za vnější líc hradby; voda ze střechy teče do dvora. Horní hrana pultu u vnitřního líce zadní zdi je +11,1 ± 0,2 m (kuchyně), jinak zapiš rozdíl a příčinu.
3. K5: ochoz má v řezu světlou šířku ≥ 1,0 m mezi cimbuřím a zadní zdí patra nebo střechy.
4. K6: světlá výška pod průvlakem ≥ 4,0 m a pod trámy ≥ 4,4 m nad cestou; nejmenší hodnota zapsaná s místem.
5. K6: voda ze severního štítu nejde na ochoz (římsa se spádem do dvora je nakreslená).
8. Všechny kóty v řezech souhlasí s výřezy z briefu c (±0,05 m).

## Doplněk mastera (2. 12. 2026, po revizi b-2)
V řezu D–D / u stájí uveď kótu podlahy stáje u dveří pod schody strážce a světlou výšku pod ramenem (≥ 2,40 m, schodnice 0,15 m); porovnej s b2 (2,724 m) a rozdíl vysvětli.
