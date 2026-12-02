Builder: pi, openai-codex/gpt-6.2-sol, thinking medium — malé opravy po revizi 1 (nálezy 1–3, 5); mechanické

# 007 brief a — opravy po revizi 1 (master, 2. 12. 2026)

Čti `review-a-1.md` (nálezy) a `build/result-a.md`. Pracuj v hlavní kopii `/home/tomt/sandbox/ttrpg/lore/svicov`. Opravuj jen v generátoru (`maps/nastroje/etapa0.py`) a pracovních výstupech `build/v?-a.excalidraw`; odevzdané plány `maps/svicov-plan-v?-*.excalidraw` NEMĚŇ. Necommituj.

1. **Nález 1 (klín paty za čelem RET, SV roh):** pata končí na líci RET (`zdivo-operna`), nepřečnívá a nekříží šrafy. Kontrola: průnik paty s tělesem RET i s plochou za jeho východním lícem = 0 m², korunová čára nekončí uvnitř klínu.
2. **Nález 2 (legenda):** `leg-koruna` a `leg-koruna-t` do sloupce legendy (x −800 / −688) se stejným řádkováním jako ostatní položky; v1, v2 i v3.
3. **Nález 3:** odstraň zbytkové polygony `zdivo-lic-2-1`, `zdivo-lic-2-2` a vlásečnice paty u (561, 132–164), pokud je odstranění nemění viditelnou geometrii (0 m² rozdílu u viditelných těles).
4. **Nález 5:** do `result-a.md` (oddíl Výjimky) připiš rohy s tloušťkou 2,07–2,08 m (zalomení odsazení) jako přijatou výjimku. Nález 4 (kosmetika náběhu u G1) se přijímá beze změny.
5. **Nález 6** řeší brief b; nic nedělej.

Kritéria: (a) vnitřní líc 0,000 j. a porovnej.py bez změn mimo rozsah, (b) vůle k pásu cesty stále ≥0,50 m, G1 2,00 m, (c) všech šest regresních otisků opět shodných s HEAD, (d) zblízka vyrenderuj SV roh a legendu a přilož PNG do `build/`. Po skončení piš do `build/result-a.md` oddíl „Opravy po revizi 1“ a pošli zprávu: herdr agent prompt master 'builder: opravy a1 hotové'.
