# HR-1 a HR-2 · aplikace vlny H a regenerace v3

Hotovo 1. 12. 2026, builder, hlavní repo na `bcedb70`. Návrh kresby, ne kánon. Necommitováno.

## Patche

`git apply --3way` v pořadí H1a, H1b, H1c, H1d, H1g, H1f, H1h, H1e, H2a, H2b, R1-4, R1-8, R1-7: **všech 13 čistě, bez konfliktu**. Mění jen `maps/nastroje/etapa3.py` (sha256 po aplikaci `8fed1e5c538249b1…`). `--3way` soubor zapsal i do indexu; z indexu jsem ho vyňal (`git reset -- <soubor>`), změna zůstala v pracovní kopii.

## Terén

Terén jsem negeneroval znovu: použil jsem terén z dnešní regenerace 003/3c (sha256 `9d01f28533dca7b66c102ee7d0d755e4b722b41a82ccf594ca47bc779100dd45`, dočasný soubor mimo projekt). Skripty z `bcedb70` z něj před aplikací patchů nakreslily v3 i PNG bajtově shodné s commitem (`4f520234…`, `f52df5d2…`).

## Otisky

| Soubor (`maps/svicov-plan-…`) | sha256 | Stav |
|---|---|---|
| `v3-etapa3.excalidraw` | `1e8ad865860a14f3d98ac325af826000636e40ba936c78ba9817f330cc461310` | nový |
| `v3-etapa3-nahled.png` | `c4ac4e9d232a91a24cd1135fdb22d7c46cc766eab23f80ee0ccbc346bad96113` | nový |
| `v1-jadro.excalidraw` | `3ec7faa4afca611ea298136e36e303492cc14ca171986cce42f56b55c833fd26` | = README |
| `v1-jadro-nahled.png` | `ad1f16a5404f4649eee8ab514e3ced565460ae11fd84b0cc200be711ed3ffcbc` | = README |
| `v2-etapa1-2.excalidraw` | `74b0f911cbba813c0cdfe57b08fae67dd788b6bf793d883b5b73b69ace2b4be8` | = README |
| `v2-etapa1-2-nahled.png` | `c13351f3258201100efb22b9bbca37e7ba1e596eca66f71d9135ec991b89596c` | = README |

v1 a v2 se nezapisovaly. Druhý běh v3 `.excalidraw` je shodný (PNG se podruhé nekreslilo). 3459 prvků.

## Výřezy (`kontrola/r3-HR/`, světlé, z SVG; v Excalidraw nekontrolováno)

`prijimna.png`, `dilna.png`, `sz-kridlo.png`, `jadro.png`.
