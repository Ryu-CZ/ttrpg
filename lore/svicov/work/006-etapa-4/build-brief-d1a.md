Builder: pi, openai-codex/gpt-6.2-sol, thinking medium — d1a

**Souběžná práce (master, 2. 12. 2026):** druhý builder dělá druhou polovinu briefu d ve vlastním modulu. Smíš měnit jen nový modul `maps/nastroje/etapa4_rezy_c.py` (hák v `etapa4.py` je; **neměň ho**, master přidá modul do výchozího seznamu), `build/result-d1a.md` a `build/d1a/`. **Nezapisuj do `maps/svicov-plan-v4*`, do `etapa4.py`, do jiných modulů ani do souborů druhého builderu.** Generuj s `E4_MODULES=jadro,predhradi,jadro_patro,predhradi_patro,rezy_c` (příkazy jako v `build/result-c1.md`: `ETAPY=etapa4.py … draw.py ../../work/007-hradby-teren/build/teren-c.excalidraw build/d1a/v4-d1a.excalidraw`). Sloučení udělá master. Briefy a–c jsou přijaté a ve v4 (čti `build/result-a.md`, `result-b1.md`, `result-b2.md`, `result-c1.md`, `result-c2.md`; čísla výšek ber odtud). Otisk v1–v3: `build/otisky-a.txt` + `build/regrese-a.sh`.
**Umístění výřezu:** zjisti volné plátno (stávající výřezy: `build/c1/misto.txt`, `build/c2/misto.txt` a dřívější) a zapiš zvolené obdélníky do `build/d1a/misto.txt` (j.) před kreslením; nepřekrývej se s druhým builderem (d1a vpravo od všech výřezů na východ (y 1700–2100 j.), d1b dále na východ od něj, d2 pod nimi na jih od y=2100 j.).
Měřítko plánu, texty česky, „knihy“, bez tajemství DM, nic za vnějším lícem hradby. Výstup: `build/result-d1a.md`; po dokončení: herdr agent prompt master 'builder: 006 brief d1a hotový, viz work/006-etapa-4/build/result-d1a.md'.

# 006 — brief d1a: řez C–C (K5)

## K5 — řez C–C kuchyní (západ–východ)

Terén, hradba po úkolu 007 s ochozem a cimbuřím, vyzdívka kuchyně, zadní zeď 0,5 m, kuchyně, strop +3,8 (podhled +3,45), převis 0,45 m se vzpěrou, hrázděná stěna, koruna stěn +6,8, vazný trám +7,05, pult 30° s přesahem 0,4 m a okapem asi +6,8. Kóty výšek.

## Kritéria přijetí
1. v1–v3 beze změny (regrese-a.sh).
2. K5: okap ani přesah střechy nesahá nad ochoz ani za vnější líc hradby; voda ze střechy teče do dvora. Horní hrana pultu u vnitřního líce zadní zdi je +11,1 ± 0,2 m (kuchyně), jinak zapiš rozdíl a příčinu.
3. K5: ochoz má v řezu světlou šířku ≥ 1,0 m mezi cimbuřím a zadní zdí patra nebo střechy.
8. Všechny kóty v řezech souhlasí s výřezy z briefu c (±0,05 m).

## Doplněk mastera (2. 12. 2026) — rozhodnutí k vráceným bodům
- **Rovinu řezu zvol sám** (K5: západ–východ středem kuchyně přes hradbu u K12; K6: sever–jih osou vjezdu) a zapiš ji ve j. do `build/d1a/misto.txt`. Profil hradby, hloubku kuchyně, kóty terénu, průvlak, pilíř, římsu **změř z geometrie v3/v4 a modulů a–c** (`MAIN`, `CURTAIN_CROWN`, terén po 007, `result-a..c`) a uveď jako měření se zdrojem. Co v geometrii není (římsa štítu, profil průvlaku), zvol nejmenší rozumnou hodnotu a označ „předpoklad“ (zapiš do result).
- **Kritérium 3 (ochoz K5) se mění:** světlá šířka ochozu mezi cimbuřím (≥ 0,3 m silné, předpoklad) a vnitřním okrajem koruny / zadní zdí **≥ 0,7 m**; zapiš skutečnou hodnotu (K1a: koruna 0,865 m u K12). Pokud při tloušťce cimbuří 0,3 m vychází méně než 0,7 m, **nezastavuj se**: zapiš hodnotu a v `result` navrhni řešení (např. cimbuří 0,25 m nebo ochoz vykonzolovaný dovnitř), master rozhodne.
- Pult 30°: vodorovné rozpětí a horní hrana +11,1 ± 0,2 spočítej z naměřené hloubky; odchylku zapiš s příčinou (kritérium 2 umožňuje).
- Základní kresba řezu: podle `etapa3.py` (řez B–B) se styl a značky přebírají; v modulu napiš vlastní funkce.
