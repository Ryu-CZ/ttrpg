Builder: pi, openai-codex/gpt-6.2-sol, thinking medium — d2

**Souběžná práce (master, 2. 12. 2026):** druhý builder dělá druhou polovinu briefu d ve vlastním modulu. Smíš měnit jen nový modul `maps/nastroje/etapa4_t1.py` (hák v `etapa4.py` je; **neměň ho**, master přidá modul do výchozího seznamu), `build/result-d2.md` a `build/d2/`. **Nezapisuj do `maps/svicov-plan-v4*`, do `etapa4.py`, do jiných modulů ani do souborů druhého builderu.** Generuj s `E4_MODULES=jadro,predhradi,jadro_patro,predhradi_patro,t1` (příkazy jako v `build/result-c1.md`: `ETAPY=etapa4.py … draw.py ../../work/007-hradby-teren/build/teren-c.excalidraw build/d2/v4-d2.excalidraw`). Sloučení udělá master. Briefy a–c jsou přijaté a ve v4 (čti `build/result-a.md`, `result-b1.md`, `result-b2.md`, `result-c1.md`, `result-c2.md`; čísla výšek ber odtud). Otisk v1–v3: `build/otisky-a.txt` + `build/regrese-a.sh`.
**Umístění výřezu:** zjisti volné plátno (stávající výřezy: `build/c1/misto.txt`, `build/c2/misto.txt` a dřívější) a zapiš zvolené obdélníky do `build/d2/misto.txt` (j.) před kreslením; nepřekrývej se s druhým builderem (d1 kreslí vpravo od všech výřezů dál na východ, d2 pod ním na jih od y=2100 j.).
Měřítko plánu, texty česky, „knihy“, bez tajemství DM, nic za vnějším lícem hradby. Výstup: `build/result-d2.md`; po dokončení: herdr agent prompt master 'builder: 006 brief d2 hotový, viz work/006-etapa-4/build/result-d2.md'.

# 006 — brief d2: Věž T1 (K7)

## K7 — věž T1

Půdorys +7 (strážnice, dveře ochozu ze severu a z jihu, schody 3,2 m z +3,8, okna nebo střílny v každé stěně) a řez věží: zdi do asi +10, stanová střecha s hřebenem asi +13, chrliče (006-A16).

## Kritéria přijetí
1. v1–v3 beze změny (regrese-a.sh).
6. K7: ochoz prochází strážnicí dveřmi o světlé šířce ≥ 0,8 m a výšce ≥ 2,0 m na obou stranách; průchod nikde neblokují schody ani nábytek.
7. K7: **výhled:** z výšky oka +7 + 1,6 m otvorem každé stěny strážnice změř vodorovnou vzdálenost od vnější paty zdi k nejbližšímu viditelnému bodu terénu (po úkolu 007). Porovnej s cimbuřím v3 na sousedním úseku stejnou metodou. Strážnice nesmí být horší o víc než 0,5 m; jinak zastav a zapiš návrh (širší nebo níže položená střílna) do `build/returned-d.md`.
8. Všechny kóty v řezech souhlasí s výřezy z briefu c (±0,05 m).
