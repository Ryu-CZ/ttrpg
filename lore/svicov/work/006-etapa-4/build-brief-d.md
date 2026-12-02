Builder: pi, openai-codex/gpt-6.2-sol, thinking medium — řezy, které ověřují výšky, světlé výšky a podmínku uživatele u věže T1

# 006 — kreslení v4, brief d: Řezy C–C, D–D a věž T1 (K5, K6, K7)

Kroky jsou z `navrh.md`, oddíl 11. Výstup: `work/006-etapa-4/build/result-d.md`. V panelu odpověz jen krátce: které kroky jsou hotové, kolik kritérií splněno, cesta k `result-d.md`.

## Společná pravidla (platí pro všechny briefy a–e)

- Čti projektové `AGENTS.md`, `maps/nastroje/README.md` a `work/006-etapa-4/navrh.md` (hlavně oddíly 3–7 a 11). Rozhodnutí jsou ve `work/DECISIONS.md` (oddíly 006 a 007), předpoklady ve `work/ASSUMPTIONS.md` (006-A*).
- **Začni jen tehdy, když** master v panelu potvrdil, že úkol 007 (zesílení hradeb ven, úprava terénu, nové v1–v3 a otisky v README) je hotový a předchozí brief je převzatý. Jinak nic nedělej, zapiš `build/returned-d.md` s důvodem a skonči.
- Pracuj v hlavní kopii `/home/tomt/sandbox/ttrpg/lore/svicov`. Worktree `ttrpg-wt/b` nepoužívej. Měníš jen `maps/nastroje/etapa4.py`, výstupy v4 (`maps/svicov-plan-v4-etapa4.excalidraw` a náhledy) a soubory ve `work/006-etapa-4/build/`. V1–v3, jejich generátory (`etapa0.py` … `etapa3.py`, `draw.py`), kánon a `navrh.md` neměň. Pokud by krok bez změny dřívějšího generátoru nešel, zastav se a napiš to do `build/returned-d.md`.
- Spouštění: `~/.venvs/svicov/bin/python`, příkazy přesně podle `maps/nastroje/README.md` **v jeho stavu v době zahájení** (úkol 007 je mohl změnit). 1 j. = 0,12 m, y roste k jihu, výšky v m od nádvoří ±0 (Z_REF).
- **Otisk v době zahájení:** než cokoli změníš, vygeneruj v1, v2 a v3 do dočasného adresáře, ověř shodu sha256 s odevzdanými soubory v `maps/` (excalidraw i PNG náhledy) a zapiš je do `build/otisky-d.txt` s datem, časem a `git rev-parse HEAD`. Pokud se neshodují, zastav se (`build/returned-d.md`). Po každém kroku vygeneruj v1–v3 znovu a porovnej s tímto otiskem. Pevné hashe z 2. 12. 2026 ani z `navrh.md` nepoužívej.
- Kreslí se zvolené varianty **S1, T1, K-B** (navrh.md, oddíl 10). Čísla bez zdroje nevymýšlej. Co v návrhu chybí, zvol nejmenší rozumnou hodnotu, označ ji v popisku „předpoklad“ a zapiš do `build/result-d.md` (oddíl „Nové předpoklady“). Do `ASSUMPTIONS.md` je nepiš, to udělá designer.
- Každý krok ≤ 10 min práce. Po každém kroku krátký zápis do `build/result-d.md`: co se nakreslilo, čísla kontroly, otisk v1–v3 shodný ano/ne. Necommituj. Po posledním kroku skonči.
- Popisky v plánu česky, bez tajemství pro DM (Ramon, zakázaný archiv). Knihovní místnosti se v plánu popisují jen jako „knihy“.

Předpoklad: briefy a–c jsou převzaté. Výšku koruny a ochozu ber z `build/result-a.md` (K1a), ne z navrh.md, pokud se liší.

## K5 — řez C–C kuchyní (západ–východ)

Terén, hradba po úkolu 007 s ochozem a cimbuřím, vyzdívka kuchyně, zadní zeď 0,5 m, kuchyně, strop +3,8 (podhled +3,45), převis 0,45 m se vzpěrou, hrázděná stěna, koruna stěn +6,8, vazný trám +7,05, pult 30° s přesahem 0,4 m a okapem asi +6,8. Kóty výšek.

## K6 — řez D–D vjezdem (sever–jih)

Osamělá zeď s přizdívkou, průvlak (spodek +3,10) na pilíři, cesta, severní pole k podpoře u hradby, patro s knihami, střecha a severní štít s římsou, hradba s ochozem. Kóty světlých výšek.

## K7 — věž T1

Půdorys +7 (strážnice, dveře ochozu ze severu a z jihu, schody 3,2 m z +3,8, okna nebo střílny v každé stěně) a řez věží: zdi do asi +10, stanová střecha s hřebenem asi +13, chrliče (006-A16).

## Kritéria přijetí

1. `build/otisky-d.txt` existuje; v1–v3 se po každém kroku shodují s otiskem v době zahájení.
2. K5: okap ani přesah střechy nesahá nad ochoz ani za vnější líc hradby; voda ze střechy teče do dvora. Horní hrana pultu u vnitřního líce zadní zdi je +11,1 ± 0,2 m (kuchyně), jinak zapiš rozdíl a příčinu.
3. K5: ochoz má v řezu světlou šířku ≥ 1,0 m mezi cimbuřím a zadní zdí patra nebo střechy.
4. K6: světlá výška pod průvlakem ≥ 4,0 m a pod trámy ≥ 4,4 m nad cestou; nejmenší hodnota zapsaná s místem.
5. K6: voda ze severního štítu nejde na ochoz (římsa se spádem do dvora je nakreslená).
6. K7: ochoz prochází strážnicí dveřmi o světlé šířce ≥ 0,8 m a výšce ≥ 2,0 m na obou stranách; průchod nikde neblokují schody ani nábytek.
7. K7: **výhled:** z výšky oka +7 + 1,6 m otvorem každé stěny strážnice změř vodorovnou vzdálenost od vnější paty zdi k nejbližšímu viditelnému bodu terénu (po úkolu 007). Porovnej s cimbuřím v3 na sousedním úseku stejnou metodou. Strážnice nesmí být horší o víc než 0,5 m; jinak zastav a zapiš návrh (širší nebo níže položená střílna) do `build/returned-d.md`.
8. Všechny kóty v řezech souhlasí s výřezy z briefu c (±0,05 m).

## Doplněk mastera (2. 12. 2026, po revizi b-2)
V řezu D–D / u stájí uveď kótu podlahy stáje u dveří pod schody strážce a světlou výšku pod ramenem (≥ 2,40 m, schodnice 0,15 m); porovnej s b2 (2,724 m) a rozdíl vysvětli.
