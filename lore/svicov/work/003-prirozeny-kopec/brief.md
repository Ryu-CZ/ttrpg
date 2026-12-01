# 003 Přirozený tvar kopce pod hradem (fronta, po 001)

## Požadavek uživatele (30. 11. 2026, číslováno)

1. Terén dnes nepřirozeně kopíruje lomy hradby, hlavně zlom, kde se věž napojuje na zeď. Vrchol kopce by ve skutečnosti nebyl „seknutý“ podle zdí.
2. Základy zdí mají obepínat různé propady a výstupky kopce: zeď může protínat více vrstevnic, věž může stát na nižších vrstevnicích než nádvoří.
3. (doplněno po náhledu 001) Uživatel výslovně vidí, že vrstevnice pořád kopírují pravý úhel mezi věží a západní zdí. Ten kout musí zmizet.
4. Dohledat reálné vzory (zaměření hradů s vrstevnicemi) a podle nich kopec upravit, aby vypadal reálně.

6. (uživatel, 1. 12. 2026, náčrt `uzivatel-nacrt-sraz-u-veze.png`) Sráz pod věží má být výrazně strmější. Červené vrstevnice jsou napojené jen u brány, na západním strmém svahu končí „do ztracena“. Výklad mastera: skalní sráz pod věží na jihu a jihozápadě, níž zaoblený výběžek k jihu. Podmínky:
   - Vrstevnice smí končit jen na téměř svislé skalní stěně, kreslené značkou skály/srázu. Jinak se slévají nebo běží těsně u sebe.
   - Výběžek nesmí změnit řeku, most a přijatý břeh z 001.
   - Cesta a příchod k bráně bez protispádu, sklon nejvýš jako dosavadní maximum (~20,63 %).

5. (master) Vyřeš i nálezy v `master-findings.md`: terén pod úrovní řeky na východě a severu, dokonale rovná terasa, nízká rovina u stájí.

## Krok 1: researcher

Najdi 4–6 skutečných zaměření nebo situačních plánů malých hradů a tvrzí na skalním kopci s vrstevnicemi, nejlépe středoevropské (Durdík, Plaček, NPÚ, Archeologický atlas, zahraniční ekvivalenty). U každého popiš:
- jak vrstevnice vedou vůči hradbě: souběžně, šikmo, kolik vrstevnic hradba protne, kde je hradba na hraně a kde níž ve svahu;
- kde stojí věž vůči vrcholu (na nejvyšším bodě, na šíji, na výběžku níž);
- jak vypadá terén uvnitř hradeb (rovné nádvoří, terasy, skalní výchozy).
Odkazy, strana, licence. Uložené obrázky do `work/003-prirozeny-kopec/research-sources/`. Výstup `work/003-prirozeny-kopec/research.md`.

## Krok 2: designer (až po dokončení 001)

Návrh úpravy výškového modelu v `maps/nastroje/terrain.py`: přirozený vrchol a svahy nezávislé na obrysu zdí, zdi a věž sedí na terénu (mohou protínat vrstevnice), nádvoří zůstává použitelné. Dodrž ohledy: cesta bez protispádu, brány, zahradní terasa a skalní hrana, studna, západní sráz a řeka z úkolu 001, výška nádvoří vůči řece (studna). Výstup `proposal.md` s variantami jen tam, kde jde o vkus uživatele.

## Nesmí se změnit

Zdivo a zástavba etap 0–2, poloha cesty, řeka a most z úkolu 001.
