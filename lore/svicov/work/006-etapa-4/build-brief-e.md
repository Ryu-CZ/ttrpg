Builder: pi, openai-codex/gpt-6.2-sol, thinking medium — pohledy a dokončení v4 (popisky, otisky, náhledy, README)

# 006 — kreslení v4, brief e: Pohledy a dokončení v4 (K8a, K8b, K8c, K9)

Kroky jsou z `navrh.md`, oddíl 11. Výstup: `work/006-etapa-4/build/result-e.md`. V panelu odpověz jen krátce: které kroky jsou hotové, kolik kritérií splněno, cesta k `result-e.md`.

## Společná pravidla (platí pro všechny briefy a–e)

- Čti projektové `AGENTS.md`, `maps/nastroje/README.md` a `work/006-etapa-4/navrh.md` (hlavně oddíly 3–7 a 11). Rozhodnutí jsou ve `work/DECISIONS.md` (oddíly 006 a 007), předpoklady ve `work/ASSUMPTIONS.md` (006-A*).
- **Začni jen tehdy, když** master v panelu potvrdil, že úkol 007 (zesílení hradeb ven, úprava terénu, nové v1–v3 a otisky v README) je hotový a předchozí brief je převzatý. Jinak nic nedělej, zapiš `build/returned-e.md` s důvodem a skonči.
- Pracuj v hlavní kopii `/home/tomt/sandbox/ttrpg/lore/svicov`. Worktree `ttrpg-wt/b` nepoužívej. Měníš jen `maps/nastroje/etapa4.py`, výstupy v4 (`maps/svicov-plan-v4-etapa4.excalidraw` a náhledy) a soubory ve `work/006-etapa-4/build/`. V1–v3, jejich generátory (`etapa0.py` … `etapa3.py`, `draw.py`), kánon a `navrh.md` neměň. Pokud by krok bez změny dřívějšího generátoru nešel, zastav se a napiš to do `build/returned-e.md`.
- Spouštění: `~/.venvs/svicov/bin/python`, příkazy přesně podle `maps/nastroje/README.md` **v jeho stavu v době zahájení** (úkol 007 je mohl změnit). 1 j. = 0,12 m, y roste k jihu, výšky v m od nádvoří ±0 (Z_REF).
- **Otisk v době zahájení:** než cokoli změníš, vygeneruj v1, v2 a v3 do dočasného adresáře, ověř shodu sha256 s odevzdanými soubory v `maps/` (excalidraw i PNG náhledy) a zapiš je do `build/otisky-e.txt` s datem, časem a `git rev-parse HEAD`. Pokud se neshodují, zastav se (`build/returned-e.md`). Po každém kroku vygeneruj v1–v3 znovu a porovnej s tímto otiskem. Pevné hashe z 2. 12. 2026 ani z `navrh.md` nepoužívej.
- Kreslí se zvolené varianty **S1, T1, K-B** (navrh.md, oddíl 10). Čísla bez zdroje nevymýšlej. Co v návrhu chybí, zvol nejmenší rozumnou hodnotu, označ ji v popisku „předpoklad“ a zapiš do `build/result-e.md` (oddíl „Nové předpoklady“). Do `ASSUMPTIONS.md` je nepiš, to udělá designer.
- Každý krok ≤ 10 min práce. Po každém kroku krátký zápis do `build/result-e.md`: co se nakreslilo, čísla kontroly, otisk v1–v3 shodný ano/ne. Necommituj. Po posledním kroku skonči.
- Popisky v plánu česky, bez tajemství pro DM (Ramon, zakázaný archiv). Knihovní místnosti se v plánu popisují jen jako „knihy“.

Předpoklad: briefy a–d a f–f4 jsou převzaté. Terén je **teren-s** (úkol 008, `work/008-teren-sever/build/teren-s.excalidraw`), v1–v3 v `maps/` už jsou verze z 008; regrese: `bash work/006-etapa-4/build/regrese-a.sh` (musí skončit 0). Úvodní „Začni jen tehdy, když master potvrdil 007“ je splněno (007 i 008 hotové).
Generování v4: `cd maps/nastroje; ETAPY=etapa4.py ~/.venvs/svicov/bin/python -B draw.py ../../work/008-teren-sever/build/teren-s.excalidraw ../svicov-plan-v4-etapa4.excalidraw`. Náhledy vždy `RS=0.6` (jinak se liší od odevzdaných) a navíc zvětšené výřezy RS≥1.2 měněných míst před/po. Panel po skončení nezavírej sám; napiš jen shrnutí.
Moduly: edituj jen své (`etapa4_*.py`) a `build/e/`; hlavní v4 sloučí master.

## K8a — pohled z nádvoří: obrys a pole

Východní křídlo od dílny po trojúhelník: přízemí, převis, hrázdění v polích asi 2,4 m (006-A4), střecha, věž T1, komín kuchyně (+12,1, 006-A11).

## K8b — pohled z nádvoří: detaily

Křížová okna jednotné výšky v patře, zdobné vzpěry pod hlavními sloupky, BEZ věžičky S1 (zrušena; vnitřní zděná šachta Š1 ve skladu se zvenku neprojeví kromě dveří 0,8 m z nádvoří), kamenný portál, dveře kuchyně a skladu, vjezd s průvlakem a pilíři (navrh.md, oddíl 8).

## K8c — pohled z předhradí

Blok brány a čítárny ze západu: průjezd, patro strážce a skladu, čítárna o 0,8 m výš, požární zeď přes střechy, komíny, štít s renesančním obrysem na jižním čele brány a menší štít čítárny na severu. Výšky štítů zapiš jako předpoklad.

## K9 — dokončení

Popisky bez překryvů, světlý a tmavý náhled v4 (`render.py` a `rsvg-convert` podle README), řádek pro v4 v tabulce `maps/nastroje/README.md` (popis a sha256 v4) a popis `etapa4.py`. Otisky v1–v3 v README neměň.

## Kritéria přijetí

1. `build/otisky-e.txt` existuje; v1–v3 se po každém kroku shodují s otiskem v době zahájení a v README jsou jejich řádky beze změny.
2. Výšky v pohledech souhlasí s řezy z briefu d (±0,05 m) a rytmus polí s výřezem patra.
3. Nad cimbuřím je z nádvoří vidět stejná střecha jako v řezu C–C; žádný prvek pohledu nepřesahuje vnější líc hradby.
4. v4 se dvakrát po sobě vygeneruje se stejným sha256 a ten je zapsaný v README i v `result-e.md`.
5. Světlý i tmavý náhled existují; seznam překryvů textu a čar je prázdný, nebo každý zbývající překryv je zapsaný s místem.
6. Seznam všech popisků v4 je v `result-e.md`; žádný neprozrazuje tajemství pro DM.
7. `result-e.md` obsahuje souhrnný oddíl „Nové předpoklady“ ze všech briefů a–e pro designera.

## Doplněk mastera (2. 12. 2026, po revizi b-1)
V K9 odstraň z plánu všechny pracovní značky „(předpoklad)“ v popiscích (věžička, schody do jizby, schody strážce, krb, …). Předpoklady zůstávají v `build/result-*.md` a `ASSUMPTIONS.md`.

## Doplněk mastera (3. 12. 2026) — drobnosti k opravě v e (z review-d-3 a review-f-4)

- d-3 č. 1: úhel symbolu schodů v T1 sjednoť (56° vs 58°; měř skutečný sklon ze souřadnic). d-3 č. 2: kótu 2,21 m nevést odkazem skrz zeď. d-3 č. 3: popisek „0,50 m“ posunout k měřené věci. d-3 č. 4: nová hnědá osa schodů v poznámce plánu T1 popsat v legendě.
- f-4 č. 1: osu krytého odtoku odsadit od rohu zdi skladu/hradby aspoň 0,6 m (nyní 0,44 m u ohybu (428;−932), konec skluzu 0,56 m od líce hradby); délky a spád znovu přeměř a uveď. f-4 č. 2: popisek odtoku sjednoť na „vnitřní brána“ (ne „brána u skladu“); odkaz kříží cestu — zkus přesunout popisek, ať nekříží. f-4 č. 3: V3 prvky `e3-odtok-osa`/`e3-odtok-hrot` (šipka přes zdivo jižně od Š1) se ve v4 smí skrýt/nepřevzít jen pokud to nezmění v3; jinak zapiš do `result-e.md`.
- Ponech „(předpoklad)“ jen u `e4-sachta-t`, `e4-kuch-schody-t` a „(návrh)“ u krytého odtoku, pokud designer neurčí jinak; ostatní značky pryč (viz doplněk výše).
