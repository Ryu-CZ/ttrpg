# 006 — předání měření

- Výsledky a metody: [mereni.md](../mereni.md). Sedí vjezd a plocha skladu; odchylky jsou u osy cesty, odstupů S1 a výšky střechy kuchyně. Oba pilíře mají požadovanou vůli.
- Reprodukce: `mereni.py`, surový výpis `vystup.txt`. Vstup byl nově vytvořen pouze zde příkazem z `work/004-etapa-3/result.md` (§ 0):
  ```bash
  # Z maps/nastroje hlavní kopie
  python3 -B terrain.py ../svicov-tom-plan.excalidraw ../../work/006-etapa-4/mereni/teren.excalidraw t=0.6 gdrop=1.0 west=3 river=1 lmin=-7 kfar=0.2 kbank=0.4 south=1 hill=1
  ~/.venvs/svicov/bin/python -B ../../work/006-etapa-4/mereni/mereni.py
  ```
- Kontrola: samostatný běh pro vjezd, poté všech pět položek; v obou bězích se vygenerovaný plán v3 bajtově shodoval s uloženým plánem. Geometrie vygenerovaného v3 se neupravovala; žádná změna v mapách ani kánonu. Nebyla provedena vizuální kontrola v Excalidraw, jde o numerické měření beze změny výkresu.
