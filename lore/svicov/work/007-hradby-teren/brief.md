Builder: pi, model openai-codex/gpt-6.2-sol, thinking medium — jen měření (čtení), bez změn v maps/ a kánonu

# 007 K1 — měření: kde u hradby stojí zlom svahu

Čti projektové AGENTS.md a work/DECISIONS.md (oddíl 007). Nic v `maps/` neměň. Piš jen do `work/007-hradby-teren/`.

## Zadání
Pro v1 (etapa 0) zjisti pro každý úsek obvodové hradby jádra a východní vnější zdi (mladší zdivo):
1. Terénní výšku podél vnějšího líce hradby a ve vzdálenostech 2, 5 a 10 m ven kolmo ke zdi (jednotky náčrtu 1 = 0,12 m; výšky terénu jsou v krocích vrstevnic, 1 krok ≈ 1 m, odhad). Použij výškový model z `maps/nastroje/terrain.py` + `kopec.py` (parametry v `maps/nastroje/README.md`), ne z obrázku.
2. Sklon (m/m) mezi těmito body a **vzdálenost zlomu svahu od paty zdi** (kde sklon klesne pod 0,15 m/m nebo naopak vzroste nad 0,5 m/m).
3. Označ úseky, kde je před zdí plošina širší než 3 m (dobré stanoviště pro útočníka), a úseky, kde zlom svahu kopíruje lom hradby ostrým rohem (poloměr zaoblení vrstevnice < 5 m).
4. Seznam doporučených úprav terénu pro každý označený úsek (kam posunout zlom, o kolik, jak zaoblit), v krocích ≤ 10 minut práce.

## Výstup
`work/007-hradby-teren/result.md`: tabulka úseků (souřadnice konců, délka m, sklon 0–2, 2–5, 5–10 m, odsazení zlomu m, příznak), seznam doporučených úprav, jak jsi měřil, známé problémy. Na konci krátká zpráva.

## Kritéria
1. Každý úsek má všechna čísla s jednotkami.
2. Měření lze zopakovat (napiš příkaz a skript do `work/007-hradby-teren/mereni/`).
3. Nic mimo `work/007-hradby-teren/` se nezměnilo (`git status` v maps/ čistý).
