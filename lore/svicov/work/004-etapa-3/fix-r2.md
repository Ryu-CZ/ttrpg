# 004 · opravy po revizi 2 (master, 1. 12. 2026)

Základ: commit 6458a83 (worktrees a, b, c přepnuté). Pravidla jako v `fix-r1.md` (krok ≤10 min, patch `patches/<krok>.patch`, poznámky `r3/<krok>.md`, výřezy `kontrola/r3-<krok>/`, lokální commit ve worktree, v hlavním repu necommituj). Rozhodnutí níže jsou mastera (návrh, ne kánon).

| Krok | Builder | Co |
|---|---|---|
| R2-1 | builder-b (wt/b) | **Mezipatro SZ křídla z věžičky (nález 1).** Ve věžičce na +3,8 podesta (výsek schodiště) obsluhující oba vstupy ve stejné výšce: dveře do sálu knihovny a nové dveře do mezipatra; podchozí výška nad podestou ≥2,0 m (proti dalšímu ramenu). Průchod mezi dříkem a čelem: dřevěná podlaha +3,8 na trámech uložených do dříku a do čela/podpory, zakreslit v půdorysu (čárkovaně, úroveň +3,8) a v podélném náčrtu. Dveře z věžičky do dvora pod tím: nadpraží +2,1 (zapsat), takže svisle nekolidují; v půdorysu ponech překryv a připiš „nad sebou: dvůr ±0 / mezipatro +3,8“. Měř: šířka a výška podesty, průchod ≥0,9 × 2,0 m. |
| R2-2 | builder-a (wt/a) | **Jižní štít knihovny (nález 2).** Rozhodnutí: štít spodní lodi zůstává do +14,6 (jak kreslí pohled S5/R1-9), nad +8,6 je ztenčený vnitřním odstupkem o 0,38 m, takže se s patrem nestýká; patro zůstává, kde je. Uprav pohled `c` (knihovna z nádvoří, 4c) tak, aby kreslil štít do +14,6 před ustoupeným patrem, a do řezu/náčrtu, kde je štít vidět, odstupek. Oba pohledy pak musí ukazovat stejný tvar. |
| R2-3 | builder (wt/c) | **Střecha nad výplní čela (nález 3)** + popisek chrliče. Rozšiř obrys pultové střechy SZ křídla nad celou výplň čela u podpory (0,90 m² mimo střechu), aby půdorys i pohled popisovaly stejnou konstrukci. Popisek chrliče v pohledu posuň na odstup ≥4 j. od popisku podesty. |
| R2R | builder (hlavní repo) | Po R2-1 až R2-3: `git apply --3way` v pořadí R2-1, R2-2, R2-3, jedna regenerace v3 a PNG, otisky v1/v2 proti README, výřezy `kontrola/r3-R2R/` (mezipatro-dvere, okno-c, pohled-prijimna, celo-plan, celo-pohled, mapa), dvě regenerace v3 bajtově shodné. `r3/R2R.md`. |

Nález 4 (kontrola v Excalidraw) řeší master s uživatelem.
