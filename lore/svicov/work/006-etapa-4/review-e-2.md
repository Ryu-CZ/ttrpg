# Review e-2 (kolo 2): ověření oprav e2

Reviewer, 3. 12. 2026. Nic jsem neopravoval. Přečteno: `review-e-1.md`, `build-brief-e2.md`, `build/result-e2.md`, `build/result-e.md`, kresba v4, výřezy `build/e2/*.png`.

**Verdikt: přijmout. 0× blocking, 0× hurts, 3× minor.**

## Úkoly e2

| # | Výsledek | Jak ověřeno |
|---|---|---|
| 1 | OK | V kresbě 16 polí (`hrazda-pole-N-0`, N=0–15), 11 oken (`kriz-5…15`). `result-e.md` říká 16 / 11 na všech místech (řádky 3, 4, 13); „15 polí“ ani „deset“ nezbylo. |
| 2 | OK | Popisky `e4-c5-kota-teren-vne-text` = „terén po zesílení hradby“, `e4-c5-hradba` = „hradba“. Odkaz „Podrobnosti a měření: 007“ zmizel z legendy. Regex 007/008/brief/Ramon/archiv/úkol přes všechny texty kresby: 0 zásahů (`leg-teren-007` je jen id, ne text). |
| 3 | OK | `e4-pohled-dvur-cimburi-kota` smazán, ze spodního řádku pryč i zmínka o cimbuří. Střecha K8a je v čistém výřezu bez čárkované čáry. |
| 4 | OK | „Š1 schody do knih“ pod dveřmi Š1 (výřez `dvur-po.png`), nekryje sousední popisky ani čáry. |
| 5 | OK | `result-e.md` řádek 16: „51 zbývajících“, 34 dvojic z v3, 17 s prvkem v4, po e2 50. Zbylé „zděděný“ nenalezeno. |
| 6 | OK | Popisek schodů čítárny posunut o (−8; +20) j. (260; −33 v j. náčrtu). Na výřezu nedotýká žádné vrstevnice, odstup viditelně větší než výška písmene; builder uvádí 0,345 m ≥ 0,25 m. Přeměřoval jsem jen z obrázku. |
| 7 | OK | Změněn jediný bod `e4-pohled-predhradi-pozarni-zed` (pata (0;0) → (0;−8,32) j. = 0,25 m, spodní hrana zdi nově šikmo ve směru profilu terénu). Pata čítárny a zdi se v pohledu K8c potkávají bez skoku, linie terénu plynule stoupá od stájí. Zapsáno v `result-e2.md` bod 7. |
| 8 | OK | Ohyb (428;−932) beze změny, bod (472;−956)→(464;−964), skluz (876;−888)→(876;−884). Délky 15,647 m půdorys / 15,661 m povrch / 15,660 m dno. Vysvětlení 15,8 m = hrubý odečet 525 j. je správné (521,55 j. × 0,03 = 15,647). Obsaženo v `result-e.md` řádek 23. |

## Ostatní kritéria

- **Diff e → e2 po prvcích:** 7018 → 7017 prvků, 1 odstraněn, 0 přidáno. Věcně změněno právě 8 prvků: `e4b-ctitarna-schody-t` (pozice), `leg-teren-007` (text, výška 90→60), `e4-c5-kota-teren-vne-text`, `e4-c5-hradba`, `e4-pohled-dvur-sachta-t`, `e4-pohled-dvur-urovne`, `e4-pohled-predhradi-pozarni-zed` (body) a smazané cimbuří. Jinak se mění jen pole `index` (posun o jedno po smazání), bez vlivu na vzhled. Nic nechtěného.
- **Regrese:** `bash work/006-etapa-4/build/regrese-a.sh` → exit 0, 9/9 souborů v1–v3 OK.
- **Duplicitní id:** 0 (7017 prvků).
- **Překryvy textů:** vlastní kontrola výřezů K8a, K8c, schodů čítárny: žádný překryv text–text ani text–čára. Číselný audit (50 zbývajících obálek z v3 a staré v4) beru z `e2/kontrola.log`, nepřepočítával jsem.
- **Hash a README:** `maps/svicov-plan-v4-etapa4.excalidraw`, `build/e2/po.excalidraw`, `sha256.txt` (oba exporty) i řádek v4 v `maps/nastroje/README.md` = `b9bf628d8bc8d1e38b4fac03d8130188607bb2956cd21b4fd69d4142448832c7`.
- **Náhledy:** světlý `9a7d89b3…` a tmavý `ee08b9a6…` v `maps/` mají stejný hash jako `build/e2/po-nahled*.png`, tedy aktuální.
- **Výřezy zblízka:** RS 1,2 výřezy z e2 prohlédnuty (K8a, K8c, schody čítárny); popisky čitelné.

## Minor

1. README řádek v4 (`maps/nastroje/README.md`, řádek 14) stále říká „pracovní revize e2 … zveřejněný soubor v `maps/` beze změny“ a odkazuje na `build/e2/po.*`. Soubor v `maps/` je přitom e2 (commit „e2 sloučeno do v4“). Opravit text a odkazy na `maps/`.
2. `result-e2.md` začíná „Pracovní v4 nebyla sloučena do `maps/`“, což po sloučení neplatí. Připsat, že sloučeno.
3. Čtyři-pět popisků v `result-e.md` a `result-e2.md` ukazuje počty překryvů (51/50) bez odkazu na audit v téže větě; kosmetika, nic neopravovat, jen pro orientaci: zdroj je `e2/kontrola.log`.
