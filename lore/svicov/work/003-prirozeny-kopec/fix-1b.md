## TEĎ (master, 1. 12. 2026) — opravy 1a, 1c, 1d přijaty (d822b5e)
- Terén, cestu, řeku, most ani sráz neměň. Jen výřez knihovny ve v2, kontrola shody a popisek prevétu.
- Regeneruj přes `overeni/regen.sh` (cache `model.py` neobsahuje `sraz.py`; ověř, že sráz ve výstupu zůstal).
- Snímky do `kontrola/oprava-1b/`, oddíl „Oprava 1b“ do `result.md` včetně hashů v1/v2 a náhledů. Max ~30 minut, pak konec.

# 003 — oprava 1b (master, 1. 12. 2026)

Malá část opravy 1: kresba v2 bez zásahu do terénu. Podklady: `review-1.md` nálezy 2 a 6. Měř proti `kontrola/pred-opravou-1/`. Terén ani jiné nálezy neměň.

1. **Knihovní výřez (nález 2).** Prvek `pohled-hradba-lic-0-0` ve v2 vrať na −2,50 m. Oprav kontrolu shody (`etapy_zastavby.py` ~L234, `mereni/shoda.txt`), aby zdivo výřezu nevyřazovala jako terénní masku. Kontrola shody pak projde bez výjimky pro tento prvek.
2. **Popisek „prevét z ochozu“ (nález 6).** Ve v2 posuň popisek tak, aby byl čitelný a vrstevnice jím zjevně neprocházely. Posouvej jen popisek.

## Předání

- Regeneruj v1 i v2 a PNG. Ulož zvětšené snímky výřezu a popisku.
- Ověř, že se terénní elementy proti stavu po opravě 1a nezměnily.
- Do `result.md` přidej oddíl „Oprava 1b“. Při nejasnosti napiš `returned.md` a skonči.
