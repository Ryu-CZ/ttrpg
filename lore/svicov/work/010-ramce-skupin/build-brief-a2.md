# 010a-2 — oprava nálezů z review-1 (builder)

Základ: dnešní `maps/nastroje/etapa4_rozlozeni.py` a v4 (sha `a16d8bee…e563`). Nálezy: `review-1.md`. Výstup: `work/010-ramce-skupin/build/b/po.excalidraw`, `po-nahled(-dark).png` (RS=0.6), `build/b/result.md`. Nic nekopíruj do `maps/` kromě README (viz 4), necommituj.

1. **H1:** titulek sloučeného řezu schodištěm věžičky (`j-titul`) změň na „D. Řez schodištěm věžičky“ (size 14,4). Pokud je někde odkaz „část C“ na něj, uprav; původní „C. rozvinutý řez…“ nech.
2. **H2:** oddělení podskupin v etapě 3 mezerou 112 j.: sloupec Věžička (s, k vč. j) posuň o +56 j. doprava a sloupec SZ křídlo/Rychta (q, w, x, y) o +112 j. Nové x: s,k = 3856; q,w,x,y = 5476. Knihovna beze změny. Rám skupiny 3 se prodlouží o 112 j. (šířka 4908); nic jiného se nemění. Plátno: x −992…7064. Přepočti mezery skriptem (`overeni.py`): skupinové rámy ≥128, podskupiny 112 (také mezi Knihovna|Věžička|SZ), náhledy 56.
3. **M3:** titulek „Detail stájí“ v d (4.6) na size 14,4 (jen titulek, pozice horní hrany zachovej tak, aby seděl nad svou kresbou; ověř výřezem).
4. **M4:** v `maps/nastroje/README.md` (řádek v4 a odstavec o etapa4_rozlozeni) doplň jednou větou: rámy skupin a nadpisy v čáře, číslování náhledů 0.1–4.7, g a j sloučeny do c a k. Hash v4 doplň až po mém sloučení (ponech zatím a16d8bee).
5. **M1:** šířka mezery pod nadpisem: dnes odhad 0,55×size, rsvg ji kreslí užší. Zkus přesnější odhad pro font 5 (Excalidraw „Nunito“-like; změř šířky znaků v použité sadě, pokud je v repu dostupná, jinak ponech 0,55 a napiš to do result.md). Jen pokud je to snadné a bezpečné; jinak neměň.
Kritéria: 7026 prvků, ID unikátní, indexy vzestupné, regrese `regrese-a.sh` rc 0, dvakrát stejný sha256, mapa beze změny, výřezy RS=1.2 kolem nadpisu skupiny 3, k (část D) a d (detail stájí).
Po dokončení odpověz masteru jednou větou s cestou k result.md.
