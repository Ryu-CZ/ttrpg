# 004 — zadání pro designera: dopracování R2 po rozhodnutí uživatele (master, 1. 12. 2026)

Rozhodnutí: `work/DECISIONS.md`, oddíl „004 — Přijímna, SZ křídlo, topení“. Terén 003/fix-3a je commitnutý (57300d3); běží 3b (západ od věže, jen `sraz.py`), etapu 3 neovlivní.

1. **Přijímna V2 „nižší“:** úrovně ±0 / +3,8 / +7,0 drž. Navrhni nižší obal: horní podlaží částečně v krovu (nadezdívka nad +7,0), okap pod +10,0, např. v úrovni nadezdění knihovny +8,6. Ověř podchozí výšky v horním podlaží (užitná plocha ≥2,0 m), styk s oknem věže +12,2 a se střechou knihovny. Do `navrh-r2.md` doplň řez V2-nižší (přepiš `kontrola/navrh-r2/prijimna-rezy.png` nebo přidej nový náčrt) a krátké zdůvodnění. Pokud je výklad „nižší“ nejasný nebo vede ke kolizi, dej 2 podvarianty a doporuč jednu.
2. **Schodiště:** dům slouží jako schodiště na ochoz a ke vstupu do věže (V2 už počítá s dvouramenným schodištěm v klínu). Ověř, že schody vedou i do horního podlaží a že průchod ochoz → věž → převét je souvislý.
3. **Kamna:** kachlová kamna v Přijímně pro etapu 3 (v další etapě se odstraní). Umísti kamna a komín (u hradby, přikládání ze síně/chodby, ne v sousedství knih). Komín veď tak, aby šel později zrušit.
4. **SZ křídlo 2a-A** podle `navrh-r2.md` (opěráky, klenuté podloubí do +3,4, mezipatro +3,8, patro +7,0).
5. **`fix-r1.md`:** uprav na zvolené varianty. Kroky ≤10 min, vyznač závislosti a paralelní větve, regeneraci v3 dělá vždy jeden builder. Nejdřív hrubý tvar (obrys Přijímny, schodiště, opěráky, podloubí), potom řezy a pohledy, potom detaily R1 (průchod ochoz–věžička, uzavření čela, okno v řezu, neutrální popisky, …). Uveď, které kroky R1 se ruší nebo mění.

Nic nestav v generátoru, necommituj. Na konci odpověz jen krátkým shrnutím.
