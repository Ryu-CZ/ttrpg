Builder: pi, openai-codex/gpt-6.2-sol, thinking medium — výřezy horních pater jádra a předhradí se zvolenými variantami S1, T1 a K-B

# 006 — kreslení v4, brief c: Výřezy pater +3,8 a předhradí (K3a, K3b, K3c, K4)

Kroky jsou z `navrh.md`, oddíl 11. Výstup: `work/006-etapa-4/build/result-c.md`. V panelu odpověz jen krátce: které kroky jsou hotové, kolik kritérií splněno, cesta k `result-c.md`.

## Společná pravidla (platí pro všechny briefy a–e)

- Čti projektové `AGENTS.md`, `maps/nastroje/README.md` a `work/006-etapa-4/navrh.md` (hlavně oddíly 3–7 a 11). Rozhodnutí jsou ve `work/DECISIONS.md` (oddíly 006 a 007), předpoklady ve `work/ASSUMPTIONS.md` (006-A*).
- **Začni jen tehdy, když** master v panelu potvrdil, že úkol 007 (zesílení hradeb ven, úprava terénu, nové v1–v3 a otisky v README) je hotový a předchozí brief je převzatý. Jinak nic nedělej, zapiš `build/returned-c.md` s důvodem a skonči.
- Pracuj v hlavní kopii `/home/tomt/sandbox/ttrpg/lore/svicov`. Worktree `ttrpg-wt/b` nepoužívej. Měníš jen `maps/nastroje/etapa4.py`, výstupy v4 (`maps/svicov-plan-v4-etapa4.excalidraw` a náhledy) a soubory ve `work/006-etapa-4/build/`. V1–v3, jejich generátory (`etapa0.py` … `etapa3.py`, `draw.py`), kánon a `navrh.md` neměň. Pokud by krok bez změny dřívějšího generátoru nešel, zastav se a napiš to do `build/returned-c.md`.
- Spouštění: `~/.venvs/svicov/bin/python`, příkazy přesně podle `maps/nastroje/README.md` **v jeho stavu v době zahájení** (úkol 007 je mohl změnit). 1 j. = 0,12 m, y roste k jihu, výšky v m od nádvoří ±0 (Z_REF).
- **Otisk v době zahájení:** než cokoli změníš, vygeneruj v1, v2 a v3 do dočasného adresáře, ověř shodu sha256 s odevzdanými soubory v `maps/` (excalidraw i PNG náhledy) a zapiš je do `build/otisky-c.txt` s datem, časem a `git rev-parse HEAD`. Pokud se neshodují, zastav se (`build/returned-c.md`). Po každém kroku vygeneruj v1–v3 znovu a porovnej s tímto otiskem. Pevné hashe z 2. 12. 2026 ani z `navrh.md` nepoužívej.
- Kreslí se zvolené varianty **S1, T1, K-B** (navrh.md, oddíl 10). Čísla bez zdroje nevymýšlej. Co v návrhu chybí, zvol nejmenší rozumnou hodnotu, označ ji v popisku „předpoklad“ a zapiš do `build/result-c.md` (oddíl „Nové předpoklady“). Do `ASSUMPTIONS.md` je nepiš, to udělá designer.
- Každý krok ≤ 10 min práce. Po každém kroku krátký zápis do `build/result-c.md`: co se nakreslilo, čísla kontroly, otisk v1–v3 shodný ano/ne. Necommituj. Po posledním kroku skonči.
- Popisky v plánu česky, bez tajemství pro DM (Ramon, zakázaný archiv). Knihovní místnosti se v plánu popisují jen jako „knihy“.

Předpoklad: briefy a a b jsou převzaté.

## K3a — výřez 2. patra +3,8, obrys

Samostatný výřez v měřítku plánu, neotočený, sever nahoře. Obrys patra nad kuchyní, skladem, vjezdem a trojúhelníkem. Čelo do nádvoří je rovnoběžné s líci přízemí ve vzdálenosti 0,45 m (převis), lom mezi kuchyní a skladem se opakuje (navrh.md, oddíl 3, „Výklad náčrtu“). Zadní stěna 0,5 m na vyzdívce kuchyně a na podporách z K1b a K1c. Přízemí čárkovaně pro orientaci.

## K3b — stěny

Hrázděné dvorní stěny (značka z legendy), zděná zadní stěna, požární zeď K3 až pod střechu s jedněmi dveřmi, kuchyňský komín v jižní místnosti, zeď G2 s dveřmi do trojúhelníku.

## K3c — místnosti a ochoz

Popisky místností (jizba, ložnice, chodba, knihy, knihy, knihy v trojúhelníku), dveře z věžičky S1 do ubytování a do knih (každé na jedné straně požární zdi), výstup vnitřních schodů z kuchyně, schody 3,2 m z trojúhelníku na +7. Ochoz na koruně hradby podle K1a a obrys věže T1 (strážnice na +7 nad trojúhelníkem). Plochy místností v m².

## K4 — výřez pater předhradí

Výřez: přízemí čítárny −6,2 a patro −2,8; patro nad branou a stájemi −3,6. Byt strážce nad průjezdem s krbem v komíně pilíře, sklad nad stájemi mezi strážcem a čítárnou, požární příčná zeď. Hrázděná stěna s převisem 0,45 m jen na západ do předhradí, ostatní stěny zděné (navrh.md, oddíl 5). Mezi čítárnou a strážcem žádné dveře.

## Kritéria přijetí

1. `build/otisky-c.txt` existuje; v1–v3 se po každém kroku shodují s otiskem v době zahájení.
2. Žádná část patra (ani převis, ani střešní přesah v půdorysu) neleží za vnějším lícem hradby jádra nebo vnější zdi předhradí, měřeno proti v3 po úkolu 007 (překryv 0 m²).
3. Převis je 0,45 m ± 0,05 m po celé délce dvorního čela; nikde jinde převis není.
4. Ochoz na koruně zůstává ve výřezu souvislý od trojúhelníku po severní hradbě a podél východní hradby k dílně; nic z patra na něj nezasahuje.
5. Plochy místností jsou v tabulce v `result-c.md` proti tabulce v navrh.md, oddíl 3 (006-A17). Odchylku nad 15 % zapiš jako nález, nekresli jinak.
6. Ubytování (12 lůžek × 5 m²) se vejde do ložnice; zapsáno číslem.
7. Žádná knihovní místnost nesousedí s komínem ani krbem bez zděné požární zdi mezi nimi; v čítárně je severní polovina s knihami ≥ 3 m od ohniště (006-A12).
8. Podhled převisu v předhradí je nad cestou ≥ 2,2 m (patro −3,6 a −2,8 proti terénu cesty z v3 po 007). Změřeno ve třech bodech a zapsáno.
