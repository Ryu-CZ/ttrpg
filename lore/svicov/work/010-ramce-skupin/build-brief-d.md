# 010c-2 — oprava po review-b2 (builder)

Základ: HEAD, v4 sha `46c15a7c…6b1e`. Nálezy: `review-b2.md`. Výstup: `work/010-ramce-skupin/build/e/` (kopie upravených .py, `po.excalidraw`, `po-nahled(-dark).png` RS=0.6, `result.md`, ověřovací skript a log). Nekopíruj do `maps/`, necommituj, README neupravuj.

1. **B1 (4.7, jižní čelo):** pohled na koncové čelo se zrcadlením hlavního pohledu NEMĚNÍ, jen se přemístí. V `etapa4_pohledy.py` nahraď překlopení jižního čela (`stit-brany`) čistým posunem `start → south_start`. Výsledek: nízký okap vlevo (západ), vysoká hrana pultu vpravo; osy oken 1,65 a 5,25 m od levé hrany; průjezd stejně jako ve v4 před commitem 010c (sha `44636bb0…`). Severní čelo neměň. Dolož porovnáním prvků jižního čela s verzí `44636bb0` (jen konstantní posun).
2. **H1 + m2 (D jih):** písmeno „D /4.6“ musí být těsně u konce své značky (≤ 20 j. od hrotu/čáry), nesmí číst jako součást štítků skladu a nesmí se krýt s žádným textem (box ≥ 4 j. od cizích boxů). Zkus druhou (levou, západní) stranu čáry; značku a konec y −880 neposouvej. Když to nejde bez posunu štítku, posuň co nejméně a uveď.
3. **m1:** popisek „Š1 schody do knih“ v 4.4 vystřeď pod dveře Š1 (bez kolize s popiskem skladu; jinak odsuň na druhý řádek).
Kritéria: ID, indexy, 7110 prvků; nic jiného se nemění (diff proti HEAD); každý prvek v rámu; `regrese-a.sh` rc 0; dvakrát stejný sha; výřezy RS=1.2: jižní čelo 4.7 (před 010c / po), mapa u D, 4.4 popisky. Odpověz masteru `herdr agent prompt master 'builder: …'` s cestou k result.md.
