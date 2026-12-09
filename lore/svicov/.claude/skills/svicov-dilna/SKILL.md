---
name: svicov-dilna
description: Pracovní postup pro svět Svícova - kánon, 2D plán, 3D model, rešerše a hráčské výstupy. Použij při každé změně hradu, terénu, mapy nebo kánonu a když uživatel chce pomocníka nebo experta v Herdr panelu.
---

# Svícovská dílna

Vychází ze skillu `agent-workshop`, upraveno pro tento projekt. Pravidla světatvorby jsou v `AGENTS.md`.

## Kdo pracuje

Běžně **jeden agent**, který mluví s uživatelem a sám mění soubory. Stálá posádka se nestaví.

Pomocník v Herdr panelu jen na přání uživatele:

| Kdy | Model | Zadání |
|---|---|---|
| nezávislý posudek (struktura, historie, stavby) | Sonnet | „buď kritický“, nic neměnit, výsledek do souboru |
| výpočty, dlouhé logy | Sonnet nebo pi/Codex | jeden uzavřený úkol |

Zadání a výsledek jsou v `work/NNN-nazev/` (`brief.md`, `review.md`). Po převzetí panel zavři. Před tvrzením z posudku ověř ta nejzávažnější.

## Zdroje pravdy

| Co | Kde | Pohledy z toho |
|---|---|---|
| kánon | `kanon/`, `dm/` | hráčské texty |
| zdivo a budovy | `plan/generator/` | `plan/svicov-plan.*`, 3D model |
| terén, řeka, cesta, most | `model/teren.py`, `model/teren.json` | 3D náhledy, hlavní půdorys (`plan/generator/data/teren-model.json`) |

Po změně terénu: sestav model, vyrob plán, sestav model znovu. Řezy a pohledy v plánu mají ještě starý terén z `terrain.py`.

Po každé změně plánu přegeneruj i náhledy etap: `~/.venvs/svicov/bin/python plan/etapy.py`.

## Smyčka

1. **Pochop.** Požadavky z jedné zprávy očísluj a na konci každý odškrtni. U náčrtu uživatele řekni, jak ho čteš; sever, směr toku a strany ověř.
2. **Hrubý náhled.** Nejdřív obrázek nebo tabulka rozměrů, podrobnosti až po souhlasu. Zkoušky patří do `work/`.
3. **Zapracuj** do zdroje pravdy, ne do pohledu. Změna z dřívější etapy patří do `etapa0.py`, aby se propsala dál.
4. **Zkontroluj** (níže).
5. **Zapiš a sluč.** Rozhodnutí do `kanon/rozhodnuti.md`, kánon jen se souhlasem. Pracuje se přímo na `main` (uživatel, 10. 12. 2026): `git pull --ff-only`, commit, push. Vedlejší větev jen na riskantní zkoušku.
6. **Ohlas** krátce česky: co se změnilo, co ještě není v pořádku, nanejvýš jedna otázka.

## Kontrola před ohlášením

- `model/sestav.sh` a `model/nahledy/kontroly.txt` bez `CHYBA`.
- Po výměně terénu nebo části modelu porovnej seznam objektů před a po. Takhle vypadla zeď u hlavní brány.
- Změněné místo si prohlédni zblízka, přehled nestačí.
- Smysl: dá se tudy jít a jet vozem, kam teče voda, drží stavba na skále, sedí výšky s kánonem.
- Úklid bez změny tvaru: stejný SHA256 geometrie a bajtově shodný plán.

## Hráčské výstupy

Nic z `dm/` ani z toho, co postavy nevědí. Před odesláním je uživatel zkontroluje. Viditelnost repozitáře rozhoduje DM.

## Rešerše

U historických tvrzení uveď pramen. Poznámky se zdroji a licencemi jdou do `reference/`. Odhad bez pramene označ slovem „odhad“.

## Údržba skillu

Když uživatel opraví způsob práce nebo se chyba zopakuje, doplň sem jednu krátkou větu a zastaralou smaž.
