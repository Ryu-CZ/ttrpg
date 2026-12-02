Reviewer: pi, claude-bridge/claude-sonnet-5-5 (jiná modelová rodina než builder gpt-6.2-sol) — nezávislá revize, nic neopravuj

# 007 brief a — revize (kolo 1)

Přečti `~/.claude/skills/agent-workshop/roles/reviewer.md`, `profiles/worldbuilding-maps.md`, `work/007-hradby-teren/build-brief-a.md`, `work/DECISIONS.md` (oddíl 007 a odpověď mastera) a **až potom** `work/007-hradby-teren/build/result-a.md`. Builderovy úvahy nečti.

Zkontroluj **sám** výstupy `work/007-hradby-teren/build/v1-a.excalidraw`, `v2-a.excalidraw`, `v3-a.excalidraw` proti odevzdaným `maps/svicov-plan-v1-jadro.excalidraw` atd.:
1. Vnitřní líc hradby a všechny vnitřní budovy beze změny (porovnej prvky podle ID; použij vlastní krátký skript, ne `porovnej.py` buildera).
2. Nová pata ≈1,8–2,0 m vně, koruna tenká, legenda doplněná. Změř tloušťku na aspoň 10 místech obvodu.
3. Zesílení neleze do pásu vnitřní cesty (≥0,50 m od okraje pásu), nezužuje průchod G1 (2,00 m), neblokuje dvířka do zahrady (0,84 m), nevytváří plochu překryvu s mostem, STAB, GATEB.
4. **Vizuálně zblízka:** vyrenderuj výřezy (`maps/nastroje/render.py` + `rsvg-convert`, zvětšení) u G1 (obě ostění), u napojení věže, u severozápadního rohu K07/K08, u zahrady. Přečti obrázky. Hledej mezery, přečnívání, rozbitá napojení, zmizelé čáry.
5. Dává to fyzikální smysl: stojí pata na zlomu svahu, nevisí nad srázem do řeky, neblokuje výhled/ochoz?
6. Čísla v result-a.md odpovídají tvému měření (uveď své).

Výstup: `work/007-hradby-teren/review-a-1.md`, nálezy podle závažnosti (blokující / opravit / drobné), nebo „no findings“. Na konci pošli zprávu: herdr agent prompt master 'reviewer: review-a-1 hotová, <počet nálezů>'.
