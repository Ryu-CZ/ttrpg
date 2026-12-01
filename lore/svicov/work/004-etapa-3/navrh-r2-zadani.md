# 004 — zadání pro designera: vstupní dům přes celé průčelí, opěráky SZ křídla (master, 1. 12. 2026)

Rozhodnutí uživatele jsou v `work/DECISIONS.md`, oddíl „004 — vstupní dům a SZ křídlo“. Vize: `uzivatel-vize-etapa3.png` (červené čáry). Stav: v3 v commitu 0f91615, `result.md`, `review-1.md`, tvůj `fix-r1.md`.

## 1. Vstupní dům (pracovně Přijímna), hlavní ubytování etapy 3
- Půdorys podle vize: trojúhelník mezi JZ hradbou, severním obloukem věže a čarou od jižního konce knihovny ke vstupu do věže. Odvoď souřadnice z generátoru a z červené čáry, ne odhadem. Dosavadní malá Přijímna ve v3 se ruší.
- V domě nebo s ním musí fungovat: dřevěné schody k ochozu (etapa 1), vstup do věže v +7 m z dřevěného ochozu (etapa 1), převét, příchod od brány ke vstupu do věže a ke dvoru, jižní konec knihovny (vstup, okna, opěráky), průchody kolem dílny a kuchyně.
- Dej 2–3 varianty výšky a provozu (přízemí + patro na úrovni ochozu +7, nebo vyšší; jak se jde do věže, kudy schody; kde ubytování, kde příjem/sklad). U každé: hrubá kapacita lůžek jako odhad, ne kánon; střecha a její styk s věží, hradbou a knihovnou; co ze stávajících prvků se mění. Doporuč jednu.
- Historické obdoby (palác/purkrabství u hradby, dům přimknutý k bergfritu) s prameny, pokud je máš. Čísla označ jako návrh.

## 2. SZ křídlo: opěráky
- Podloubí zůstává (varianta). Dvorní pilíře P1–P5 doplň o vnější opěráky do dvora po vzoru knihovny (tvar a hloubku převezmi z knihovny v generátoru). Ověř průchody: trasa od vnitřní brány, studna, sklad. Kolize zapiš.

## 3. Úprava `fix-r1.md`
- Uprav kroky R1 tak, aby navazovaly: nejdřív hrubý tvar (vstupní dům, opěráky), pak detaily R1. Kroky, které nová dispozice ruší nebo mění (např. trasa ochoz–věžička–knihovna, nález 5 nástup na schody), přepiš nebo označ. Každý krok ≤30 min pro buildera, jedna věc na krok.
- Terén (`sraz.py`) neměň, běží oprava 003/fix-3a. Vstupní terén pro v3 bude nový po jejím commitu.

Výstup: `navrh-r2.md` (varianty, doporučení, jednoduché půdorysné náčrty variant jako PNG nebo SVG do `kontrola/navrh-r2/`) a upravený `fix-r1.md`. Nic nestav v generátoru. Na konci odpověz jen krátkým shrnutím.

## 2a. Doplněk uživatele (1. 12. 2026): nižší podloubí ve stylu knihovny
- Navrhni **nižší variantu podloubí** SZ křídla (dnes 6,2 m pod obloukem), která **stylem kopíruje hlavní loď knihovny**: stejný rytmus os, lomené oblouky, klenuté přízemí, vnější opěráky, okna a jejich tvar podle knihovny (vše z generátoru).
- Vyřeš, co je nad nižším podloubím vzhledem k ochozu +7,0: např. dvě patra (mezipatro + patro), nebo patro v jiné výšce a napojení na ochoz schody. Dej 2 varianty s doporučením, každou s příčným řezem (náčrt) a kótami. Čísla jako návrh.

## 4. Velikost kroků (uživatel, 1. 12. 2026)
- Každý krok pro buildera musí být hotový do ~10 minut (jedna věc). Delší = rozdělit.
- U každého kroku uveď, na jakých souborech/výstupech závisí a které kroky mohou běžet paralelně (víc builderů). Regeneraci v3 dělá vždy jen jeden builder; paralelní kroky proto rozděl na „úprava kódu“ a společnou regeneraci.
