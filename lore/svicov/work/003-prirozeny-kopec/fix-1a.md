# 003 — oprava 1a (master, 1. 12. 2026)

## DŮLEŽITÉ — dokončení (master, 1. 12. 2026, po ukončení předchozího buildera)

Předchozí builder měl jádro hotové: pás koryta šířka 2,95 j., nejnižší rezerva −0,104 kroku, `kontrola/vzorky-h0.csv` + `vzorky-h0.py` existují. Zasekl se na odchylce 0,00003 kroku u (−112; −230); **tu neřeš, je přijatelná.**

Udělej jen:
1. Spusť generátor, regeneruj v1, v2 a PNG (kód v `maps/nastroje` už změny obsahuje, nepřepisuj je).
2. Ověř jedním během, že pás d < 8 je H0 (tolerance 0,001 kroku) a rezerva za d = 8 ≤ 0,105.
3. Zapiš do `result.md` oddíl „Oprava 1a“: hodnoty výše, stav nálezů 1 a 7, poznámka o odchylce 0,00003. Skonči.

Žádné nové ladění, žádné další opravy. Max ~15 minut práce.

---

Malá část opravy 1. Podklady: `review-1.md` nálezy 1 a 7, `result.md` oddíl „Oprava 1: zastaveno na konfliktu“, `work/DECISIONS.md` oddíl „003 — fix-1: pás koryta a sklon cesty“. Měř proti `kontrola/pred-opravou-1/` (už existuje, nepřepisuj).

Dělej jen tyto dvě věci. Ostatní nálezy a sráz pod věží přijdou v dalších částech; neměň je.

1. **Pás koryta (nález 1, varianta A).** Do d < 8 od osy řeky přesně H0. Za d = 8 plynulý náběh zpět k terénu úkolu 003. Pod místní hladinou smí terén za d = 8 ležet jen tam, kde H0 na hranici d = 8 už pod hladinou leží, a nejvýš o 0,105 kroku. Změř a uveď: počet vzorků pod hladinou za d = 8, nejnižší rezervu a polohu, největší šířku pásu (v j. od d = 8). Pokud pás přesáhne 4 j., nepokračuj a vrať to (`returned.md`).
2. **Vzorky H0 (nález 7).** Ulož nezávislé vzorky výšek H0 (mřížka nebo body z kontrol) do `kontrola/` se skriptem, který je vytvořil.

## Předání

- Regeneruj v1 i v2 a PNG. Ulož zvětšený snímek pásu koryta v místě nejnižší rezervy.
- Do `result.md` přidej oddíl „Oprava 1a“: změny, naměřené hodnoty, stav nálezů 1 a 7.
- Při nejasnosti nebo novém konfliktu napiš `returned.md` a skonči.

> Doplněk (uživatel, 1. 12. 2026): řeš jen zjevné vady, žádné jemné ladění. Jižní úsek řeky se může v opravě 1d posunout k věži; tam neinvestuj čas navíc.
