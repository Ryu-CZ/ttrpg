# Revize 006 brief c (c1 + c2), kolo 3

Reviewer: Claude Code (Sonnet 5.5). Nic neopraveno. Měřeno z `maps/svicov-plan-v4-etapa4.excalidraw` (j. = 0,12 m).

**Nálezy: 0 (no findings).**

## Opravy nálezů z kola 2

1. Převis nad vjezdem: opraveno. Čelo `e4-p2-hrazda-v-8` vede (113,5; −231,6) → (115,5; −297,0), na y = −272 j. leží na x = 114,7 j. Západní líc pilíře je na x = 118,5 j., rozdíl 3,76 j. = 0,45 m. Lom čela je jen na styku skladu a vjezdu (osamělá zeď). Plocha „knihy (vjezd)“ 56,3 m² (tabulka návrhu 56).
2. Překryv popisků dveří strážce a skladu: opraveno. Bounding boxy všech textů v c1 a c2 se nepřekrývají (0 dvojic).

## Regrese

- v1–v3: `regrese-a.sh` OK (excalidraw i PNG, dodatek Rychta).
- v4: dva nové běhy a soubor v `maps/` mají stejné sha256 (`cd86d7de…`); 6384 prvků, duplicitních id 0.
- Nic za vnějším lícem hradby: 0 vrcholů z 868. Zdivo v G1/G2 3,14 m² a podlaha nad G1/G2 1,82 a 3,06 m² jsou beze změny proti kolům 1–2 (zeď G2 s dveřmi a podlaha patra jsou zadání). Na cestě nic nové; c2 se nezměnilo.
