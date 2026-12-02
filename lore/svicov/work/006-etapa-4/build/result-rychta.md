# Rychta — výsledek

1. **Zdroj:** pět viditelných popisků má jméno Rychta nebo tvar „v Rychtě“. Identifikátory a názvy proměnných zůstaly beze změny. Jediným zdrojem textu pro v3 a v4 je `maps/nastroje/etapa3.py`; v etapě 4 odpadlo dodatečné nahrazování.
2. **Regenerace:** v3 a oba náhledy v `maps/` vygenerovány z ověřeného `work/007-hradby-teren/build/teren-c.excalidraw` podle příkazů v README generátoru. Regenerované v1 a v2 s oběma náhledy jsou bajtově shodné, stejně jako jejich kopie.
3. **Diff proti výchozí revizi `7717a04`:** v3 má stále 5 161 prvků. Změnily se pouze `text` a `originalText` u pěti popisků a schválené šířky jejich rámečků u tří z nich: `leg-etapa3-t` −30,8, `x-titul` a `y-titul` po −26,4 jednotkách Excalidraw. Žádné změny geometrie kresby, poloh, ID ani pořadí. Hledání `Přijímn` ve v3 i v4 nemá nález.
4. **Otisky:** aktualizován README generátoru, přidán dodatek do `otisky-a.txt`. Regresní skript při opakovaném záznamu bere poslední otisk; historické otisky zůstaly. Regrese prošla 9/9.
5. **v4:** přegenerována (5 266 prvků); výkres i oba náhledy jsou bajtově shodné s výchozí revizí. Všech pět popisků včetně šířek rámečků se shoduje s novou v3, pouze známé rozložení legendy v4 zůstalo odlišné. [Pět detailů v Excalidraw](rychta-excalidraw.png) bylo prohlédnuto bez překryvů u změněných textů; editor načetl všech 5 161 prvků v3 beze změny jejich pořadí, geometrie kresby či obsahu textů.

```bash
python3 work/006-etapa-4/build/kontrola-rychta.py
bash work/006-etapa-4/build/regrese-a.sh
```

| Verze / výstup v `maps/` | SHA-256 |
|---|---|
| v3 Excalidraw | `148c11a0cc16c988584f5cad85b930e907f2ecaafdf1aa38d6543bd221a4b015` |
| v3 světlý PNG | `a51b4679f17ab250885dac8f6957cf9c486722a992d7d4bef6a4b178839c824b` |
| v3 tmavý PNG | `f69b2de16eac44987179d4ed1f43d34a265991eb0853c728f2e3cc1f11b7c1d4` |
| v4 Excalidraw | `837265cbcccdd5f85fd5d20a19ac2bb79c48eb33a27e4ff834dbd08d5ac6d706` |
| v4 světlý PNG | `61d3f44d8f3d71b728ff78dfb975efe3002f8d1b61293436d409d0c12bee276b` |
| v4 tmavý PNG | `a9e9a0827b484bd456fdfc1ee64cd81155240acd22022495c7dfa35c3cbaa01a` |

Bez commitu; nezávislá revize je na workshopu.
