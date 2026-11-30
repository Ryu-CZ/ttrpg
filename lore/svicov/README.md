# Svícov, Voskovice a Kvil

Autorský svět pro české D&D dobrodružství, volně inspirovaný Candlekeepem a Zeměplochou: hrad-knihovna Svícov, vesnice Voskovice, Řád písařů a postava Kvila. Vznikl v konverzaci s ChatGPT, od 29. 11. 2026 pokračuje s Codexem a Claude Code. Agent nejdřív čte `AGENTS.md`.

## Soubory

| Soubor | Obsah |
|---|---|
| `AGENTS.md` | Trvalé instrukce pro agenta a metoda světatvorby |
| `LORE.md` | Kánon řádu, Ramona, Svícova a Voskovic; na konci poznámky jen pro DM |
| `CHARACTERS.md` | Kvil, Ramon Ľuľ, Stefania Vilčiňská, Igor |
| `ARCHITECTURE.md` | Stavební vývoj, provoz a schválená zástavba jádra |
| `REFERENCES.md` | Historické předobrazy a odkazy na půdorysy Sovince |
| `ART_DIRECTION.md` | Vizuální zadání a prompt pro panoráma |
| `NEXT_STEPS.md` | Aktuální stav, otevřené otázky, doporučený postup |

## Složky

| Složka | Obsah |
|---|---|
| `sources/` | Původní podklady od uživatele. `background-kvil.pdf` je autoritativní pro Kvilův původ a nemění se. |
| `images/` | Výtvarné studie (panoráma). Nejsou to stavební plány. |
| `maps/` | Plány Svícova v Excalidraw. Klíčové verze `svicov-plan-vN-….excalidraw` s náhledem `-nahled.png` se nepřepisují; zpětně se do nich doplňují jen doladěné věci z dřívějších etap (původní stav zůstává v git tagu). Pracovní náčrt `svicov-tom-plan.excalidraw`, čistopis `svicov-tom-plan-teren.excalidraw`. |
| `maps/navrhy/` | Rozpracované návrhy a varianty. |
| `maps/nastroje/` | Generátor plánu (Python). Spuštění a popis v `maps/nastroje/README.md`. |
| `reference/sovinec/` | Půdorysy Sovince a naše převedené náčrty a srovnání. |
| `reference/goticke/` | Plány, články a fotky gotických staveb. Zdroje a licence v `ZDROJE.md` a `foto/FOTKY.md`. |

## Klíčové verze plánu

| Git tag | Soubor | Datum |
|---|---|---|
| `svicov-plan-v1` | `maps/svicov-plan-v1-jadro.excalidraw` | 29. 11. 2026 |
| `svicov-plan-v2` | `maps/svicov-plan-v2-etapa1-2.excalidraw` | 30. 11. 2026 |
| `svicov-plan-v3` | sloučeno do v2, soubor odstraněn | 30. 11. 2026 |

Tagy v1 a v2 ukazují původní podobu. Od tagu v3 jsou v1 a v2 zpětně doplněné o věci ze své etapy (věž B, studna, brány, cesta, terén s řekou, most a směrovka Voskovice; ve v2 i schody a ochoz ke dveřím věže, rumpál a prevét). Tag v3 obsahuje v2 s výřezem věže. Uživatel v3 30. 11. 2026 sloučil do v2, výřez věže je teď ve v2. Popis v `maps/nastroje/README.md`.

Dokumenty rozlišují schválený kánon a pracovní návrhy. Pozdější výslovně schválené změny v textových souborech mají přednost před PDF, kromě Kvilova původu.
