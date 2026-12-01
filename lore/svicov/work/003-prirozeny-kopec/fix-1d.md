# 003 — oprava 1d: skalní sráz pod věží (master, 1. 12. 2026)

## TEĎ: KROK 2 (master, 1. 12. 2026) — krok 1 přijat a commitnut (ed058bd)

Hrubý tvar platí (oddíl „Oprava 1d — hrubý tvar“ v `result.md`). Kód je v `maps/nastroje/sraz.py`, regenerace `overeni/regen.sh`. Udělej jen:
1. **Značka skalní hrany** na stěně srázu pod věží (stejná značka jako u zahrady, legenda „skalní hrana“). Vrstevnice končí jen na ní.
2. **Uzel vrstevnic JZ od mostu** (x 10–40, y 240–270): buď tam je skalní stěna nad řekou (pak značka skály), nebo vrstevnice rozestup. Vyber jednodušší řešení, které vypadá přirozeně.
3. Změř vnitřní cestu (bez protispádu, změna ≤ ±0,15 kroku); příchod Aₙ→G už je změřen.
4. Regeneruj v1, v2, PNG. Ulož zvětšené snímky do `kontrola/oprava-1d/`: sráz, kout věž–západní zeď, most a uzel JZ od mostu, brána a cesta.
5. Do `result.md` oddíl „Oprava 1d — krok 2“: co jsi změnil, čísla, cesty ke snímkům. Skonči.

Bez jemného ladění, bez zoubků vrstevnic, bez odtoku. Max ~30 minut. Při nejasnosti `returned.md` a konec.

---

**HLAVNÍ CÍL (uživatel, 1. 12. 2026):** most pod věží lehce bránitelný, realistický, panoramaticky nad srázem řeky. Polohu mostu a příchodu ber z `most.md`, oddíl „Návrh designera“ (doporučená varianta). Odtok a jezírka neřeš.

**Přijato masterem (1. 12. 2026):** doporučená varianta A z `most.md` platí včetně přeložení příchodu (osa mostu, body Aₙ–G, sráz, výběžek, řeka). Ohyb cesty tak, aby útočník měl pravý, štítem nekrytý bok k hradbě, odpovídá Vitruviovi 1.5.2; obdoba hrad na skále nad řekou s mostem a stoupáním k bráně: Loket. Nové vyhledávání nedělej.

**Postup od velkého k malému (uživatel, 1. 12. 2026):**
1. Nejdřív jen hrubý tvar: strmý sráz pod věží, výběžek k jihu, poloha řeky a mostu. Regeneruj PNG celého kopce, napiš do `result.md` krátký oddíl „Oprava 1d — hrubý tvar“ a **skonči**. Master zkontroluje velký pohled.
2. Teprve po pokynu mastera doladíš zjevné vady (značka skály, sklony cest). Žádné jemné ladění čísel.

Brief bod 6 podle `uzivatel-nacrt-sraz-u-veze.png`. Podklady: `brief.md` bod 6, `work/DECISIONS.md` (oddíly „strmější sráz pod věží“ a „fix-1: pás koryta a sklon cesty“). Měř proti stavu po opravě 1a (commit d9f8527) a vzorkům H0. Opravy 1b a 1c přijdou až po 1d.

- Jižní a jihozápadní svah pod věží výrazně strmější; níž zaoblený výběžek k jihu.
- Vrstevnice smí končit jen na téměř svislé skalní stěně, kreslené značkou „skalní hrana“ jako u zahrady. Jinde se slévají nebo běží těsně u sebe.
- Řeku na jihu smíš přimknout blíž k věži (sráz nad řekou), most posunout nebo natočit, aby navazoval na bránu. Severní a východní tok, protější břeh a příchod ke mostu od Voskovic zachovej. Pás koryta z 1a se posune s řekou.
- Řeš jen zjevný tvar podle náčrtu, žádné jemné ladění čísel.
- Příchod od mostu k bráně: bez protispádu, sklon nejvýš 20,63 %. Vnitřní cesta: bez protispádu, změna nejvýš ±0,15 kroku. Změř maximum a průměr obou.

## Předání

- Regeneruj v1 i v2, PNG a řezy. Ulož zvětšené snímky srázu, koutu věž–západní zeď, brány a cesty.
- Do `result.md` přidej oddíl „Oprava 1d“: kde stěna začíná a končí, její výška v krocích, sklony cest.
- Pokud tvar srázu z náčrtu nejde vyložit jednoznačně, napiš `returned.md` se 2–3 variantami a skonči.
