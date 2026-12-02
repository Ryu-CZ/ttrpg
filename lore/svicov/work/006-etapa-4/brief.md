Designer: claude opus (běží v panelu wA:p8, workshop)

# 006 — etapa 4: návrh (designér, bez kreslení)

Přečti: `AGENTS.md`, `ARCHITECTURE.md`, `LORE.md`, `work/DECISIONS.md` (oddíl „006 — etapa 4“), `work/ASSUMPTIONS.md`, `~/.claude/skills/agent-workshop/roles/designer.md`, `profiles/worldbuilding-maps.md`. Pak se podívej na `work/006-etapa-4/uzivatel-nacrt-etapa-4.png` (náčrt) a `uzivatel-reference-presah-hrazdeni.png` (reference převisu).

## Cíl
Navrhni etapu 4 podle rozhodnutí uživatele v DECISIONS.md. Je to **návrh**, ne kánon. Výsledek napiš do `work/006-etapa-4/navrh.md` česky. Neměň kánonové soubory ani plán.

## Co udělat
1. **Výchozí stav (v3):** které budovy (půdorysy, výšky, střechy, komíny, vstupy, schodiště, okna) se mění a co už existuje. Čti z `maps/nastroje/etapa3.py`, `etapy_zastavby.py`, `etapa0.py`, ne z paměti.
2. **Dějiny:** kdo staví, proč právě teď (hromadění knih, stabilizace počtu členů), za co a z čeho. Co etapa změní v zásobování, provozu, ohni, vodě, hlídání a každodenním životě.
3. **Konstrukce 2. patra:** hrázděné horní patro na kamenném přízemí s malým převisem do nádvoří (konzoly/vzpěry, vložené trámy); orientační hloubka převisu, tloušťky, rozpětí, výšky; střecha a odvod vody; **nic nepřesahuje přes hradbu**, ochoz a výhled zůstávají volné. Ověř, jak vysoko je hradba a koruna oproti okapu a patru.
4. **Vnitřní brána:** patro nad průjezdem, který zůstává otevřený. Jak je přemostěn (průvlaky, klenba), světlá výška průjezdu, spojení obou bloků ve 2. patře.
5. **Vnější brána a stáje:** sklad a ubytování strážce brány, čítárna na JV konci. Čítárna s dočasně přinesenými knihami a krbem.
6. **Oheň a knihy:** kde jsou komíny a krby (obě patra čítárny a ubytování strážce vnější brány; ubytovny nad kuchyní z kuchyňského komína; potvrzeno uživatelem), kde jsou knihy, a ověř, že knihy nejsou u ohně. Co se děje s dosavadním kamny v Přijímně.
7. **Komunikace:** schodiště do 2. patra všech částí, spojitý průchod nad vnitřní bránou, kudy chodí ubytovaní, knihovníci a návštěvníci. Návštěvníci čítárny nesmějí procházet hradem do knihovny.
8. **Renesanční nádech:** čím se projeví (štíty, okna, rámy, podloubí) **bez** vymýšlení pojmenovaných osob, čísel a dějin navíc. Hrázdění je pokyn uživatele, anglický vzor.
9. **Precedent:** reálné příklady (hrázděný převis, patra nad branami, čítárny/knihovny v hradech). Specifická historická tvrzení označ jako ověřená jen když máš zdroj, jinak „kandidát k ověření“. Pokud potřebuješ výzkum s citacemi, napiš `research-brief.md` pro researchera.
10. **Varianty** jen tam, kde je opravdu volba (hlavně schodiště a komíny): 2–3 s doporučením.

## Co se nesmí změnit
Kánon, v1–v3 a plány v `maps/`. Nové předpoklady piš do `work/ASSUMPTIONS.md` jako „proposed“.

## Kritéria přijetí
1. Každý bod 1–8 má odpověď, nebo je označen jako otevřená otázka pro uživatele (max. 3, s doporučením).
2. Každé číslo je podložené precedentem nebo zapsané v ASSUMPTIONS.md.
3. Žádné nové jméno osoby, kosmologie ani historie jako fakt.
4. Je jasné, co se nakreslí (plán 2. patra, řezy, pohledy) a v jakém pořadí malých kroků ≤ 10 min.
5. Odpověď mi pošli jen krátce: cesta k `navrh.md` + max. 6 odrážek.
