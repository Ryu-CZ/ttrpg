Builder: pi, openai-codex/gpt-6.2-sol, thinking medium — kostra v4 a první geometrie přízemí; nejdřív se musí změřit hradba po úkolu 007

# 006 — kreslení v4, brief a: Kostra v4, měření hradby a podpory ve vjezdu a skladu (K0, K1a, K1b, K1c)

Kroky jsou z `navrh.md`, oddíl 11. Výstup: `work/006-etapa-4/build/result-a.md`. V panelu odpověz jen krátce: které kroky jsou hotové, kolik kritérií splněno, cesta k `result-a.md`.

## Společná pravidla (platí pro všechny briefy a–e)

- Čti projektové `AGENTS.md`, `maps/nastroje/README.md` a `work/006-etapa-4/navrh.md` (hlavně oddíly 3–7 a 11). Rozhodnutí jsou ve `work/DECISIONS.md` (oddíly 006 a 007), předpoklady ve `work/ASSUMPTIONS.md` (006-A*).
- **Začni jen tehdy, když** master v panelu potvrdil, že úkol 007 (zesílení hradeb ven, úprava terénu, nové v1–v3 a otisky v README) je hotový a předchozí brief je převzatý. Jinak nic nedělej, zapiš `build/returned-a.md` s důvodem a skonči.
- Pracuj v hlavní kopii `/home/tomt/sandbox/ttrpg/lore/svicov`. Worktree `ttrpg-wt/b` nepoužívej. Měníš jen `maps/nastroje/etapa4.py`, výstupy v4 (`maps/svicov-plan-v4-etapa4.excalidraw` a náhledy) a soubory ve `work/006-etapa-4/build/`. V1–v3, jejich generátory (`etapa0.py` … `etapa3.py`, `draw.py`), kánon a `navrh.md` neměň. Pokud by krok bez změny dřívějšího generátoru nešel, zastav se a napiš to do `build/returned-a.md`.
- Spouštění: `~/.venvs/svicov/bin/python`, příkazy přesně podle `maps/nastroje/README.md` **v jeho stavu v době zahájení** (úkol 007 je mohl změnit). 1 j. = 0,12 m, y roste k jihu, výšky v m od nádvoří ±0 (Z_REF).
- **Otisk v době zahájení:** než cokoli změníš, vygeneruj v1, v2 a v3 do dočasného adresáře, ověř shodu sha256 s odevzdanými soubory v `maps/` (excalidraw i PNG náhledy) a zapiš je do `build/otisky-a.txt` s datem, časem a `git rev-parse HEAD`. Pokud se neshodují, zastav se (`build/returned-a.md`). Po každém kroku vygeneruj v1–v3 znovu a porovnej s tímto otiskem. Pevné hashe z 2. 12. 2026 ani z `navrh.md` nepoužívej.
- Kreslí se zvolené varianty **S1, T1, K-B** (navrh.md, oddíl 10). Čísla bez zdroje nevymýšlej. Co v návrhu chybí, zvol nejmenší rozumnou hodnotu, označ ji v popisku „předpoklad“ a zapiš do `build/result-a.md` (oddíl „Nové předpoklady“). Do `ASSUMPTIONS.md` je nepiš, to udělá designer.
- Každý krok ≤ 10 min práce. Po každém kroku krátký zápis do `build/result-a.md`: co se nakreslilo, čísla kontroly, otisk v1–v3 shodný ano/ne. Necommituj. Po posledním kroku skonči.
- Popisky v plánu česky, bez tajemství pro DM (Ramon, zakázaný archiv). Knihovní místnosti se v plánu popisují jen jako „knihy“.

## K0 — kostra `etapa4.py`

Nový `maps/nastroje/etapa4.py`, který nejdřív spustí `etapa3.py` (stejně jako `etapa3.py` spouští `etapy_vez.py`). Výstup `maps/svicov-plan-v4-etapa4.excalidraw`. Titul v4. Do legendy dvě nové položky: výplň „zdivo etapy 4“ (šrafa odlišná od etap 0–3, např. křížová) a značka „hrázdění“ (dvojitá tenká čára se šikmými vzpěrami). Zatím bez nové geometrie.

## K1a — měření hradby (nic se nekreslí)

Ve v3 (po úkolu 007) změř a zapiš do tabulky v `build/result-a.md`:
- severní hradba jádra u vjezdu, východní hradba za kuchyní a skladem, SV zeď a zeď G1 u trojúhelníku: výška koruny a ochozu, výška cimbuří, šířka koruny (ochozu), poloha vnitřního a vnějšího líce. Kde v3 výšku neurčuje, napiš „neurčeno, platí 006-A15 (+7,0 / +8,0)“ a uveď, odkud hodnota je (proměnná a soubor);
- vjezd: světlá šířka sever–jih u x = 125, 150 a 170; sklad: plocha uvnitř; obojí proti `navrh.md`, oddíl 1 (7,35–7,47 m; 43,5 m²).

## K1b — vjezd

Dvorní a střední pilíř 0,6 × 0,6 m se středem 4,6 m severně od líce osamělé zdi (u x ≈ 121 a x ≈ 150), přizdívka 0,4 m na straně skladu podél osamělé zdi, podpora 0,5 m u vnitřního líce severní hradby (navrh.md, oddíl 4; 006-A7). Výplň etapy 4.

## K1c — sklad

Podpora 0,5 m podél vnitřního líce východní hradby ve skladu (jako `LW_SUP` u SZ křídla). Výplň etapy 4.

## Kritéria přijetí

1. `build/otisky-a.txt` existuje a v1–v3 se po K0, K1b a K1c shodují s otiskem v době zahájení.
2. v4 se vygeneruje bez chyby a dvakrát po sobě dá stejný sha256.
3. Legenda v4 má položky „zdivo etapy 4“ a „hrázdění“ a nepřekrývá jiný text.
4. Tabulka K1a má všechny položky s jednotkami a zdrojem. **Pokud se koruna nebo ochoz liší od +7,0 / +8,0 o víc než 0,2 m, nebo se šířka vjezdu či plocha skladu liší od oddílu 1 o víc než 0,2 m / 2 m², zastav se po K1a** a zapiš `build/returned-a.md` (výšky v oddílech 3–4 a řezy K5 a K7 na tom stojí).
5. Okraj cesty je ≥ 0,5 m od obou pilířů vjezdu (navrh: 1,34 m u x ≈ 121, 0,69 m u x ≈ 150). Změřeno a zapsáno.
6. Plocha skladu po K1b a K1c je 37,6 m² ± 2 m². Změřeno a zapsáno.
7. Nic nového neleží za vnějším lícem hradby ani v průchodech G1 a G2 (překryv 0 m²).
8. Měřicí skript je v `build/` a jde spustit znovu jedním příkazem, který je zapsaný v `result-a.md`.
