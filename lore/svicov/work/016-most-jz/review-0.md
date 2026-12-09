# 016 · review-0 zadání (build-brief.md, navrh.md)
**Verdikt: nestavět. Trasa nesedí na terén 014b.** Měřeno paprskem na síť „Skalní ostroh a údolí“ (kopie, `--teren=014b`), niveleta podle tabulky. + násyp, − výkop.
## Blokující
1. **Násypy nejsou do 6 m, ale až 24,5 m.** (x,y), terén / niveleta:
   - R1 (106,−88): −77,6 / −53,1 → +24,5; (90,−96): −73,9 / −56 → +18 (návrh tvrdí 6,3).
   - R2 (100,−73): −70,4 / −52 → +18; max +19,1. R3 (74,−26): +14,7. R4 (53,−15): −33,3 / −15,4 → +18.
   - Výkopy: R1 (34,−90) −26,6 (návrh „až 15“), R2 −18,9, R3 −13.
   - Posun osy do 8 m nepomůže: u pěti zkoušených míst násypu zbývá 7–20 m.
   - Kontrola vzorcem `flank` v krajina.py: (106,−88) ≈ −73. Šedý profil v trasa.png (≈ −59) neodpovídá. Důsledek: neplatí ani „3 obraty stačí“, ani lavice, můstek a svahy mezi rameny.
   - Oprava: designer přepočítá terén ze sítě (skript do složky), pak teprve trasa. Uživateli zatím nedávat 3 obraty k potvrzení.
2. **Kritérium 4 odporuje vlastní trase.** Ohyb v F není 110°, ale 128° (R4 má azimut z (35,−18) na F proti GDIR). Při mezi 120° je to 4. obrat.
## Kritéria, která jdou splnit špatně
3. K6: „niveleta − terén“ neříká který terén. Po vytvarování je násyp vždy ≈ 0. Měřit proti neupravené síti 014b, na ose i na obou hranách lavice.
4. K6: výkop bez limitu → R1 může být 27 m zářez nebo kaňon. Stanovit mez nebo vnější stranu otevřenou.
5. K6: „nebo výslovně označená tesaná stěna“ propustí jakýkoli svah. Dát max. výšku stěny a že nejde o násyp.
6. K8: vzdálenost ≤ 120 m není palba ani dohled (rozhodnutí 9. 12.). Chce paprsek z koruny/věže na osu a % zakrytých bodů.
7. K3: „úseky ≤ 30 m smí 18 %“ lze řetězit na celé rameno 18 %. Omezit součet na rameno, určit minimální odstup úseků. 14 % z úkolů žádné kritérium neměří.
8. K9: „205/205 sítí jádra“ je tautologie, podlozi.py chráněné sítě přepisuje referencí (viz review 014). Porovnat nezávisle exporty dvou běhů.
9. Chybí 014b: skála 0–1,5 m před lícem a beze změny kontrol skály. Zářezy R3/R4 pod zdmi ji mohou porušit a nic to neohlídá.
10. Chybí kontrola, že obraty a lavice mají šířku 3,5–4 m a příčný sklon ≤ 3 % na hotové síti.
11. Mutace nekryjí K6 (výkop, stěna), K8 a šířku lavice.
## Rozpory s rozhodnutími
12. 9. 12.: „nejvýš jeden obrat“ proti 3 obratům. Brief to přiznává („náhledová větev“), ale kritéria i mutace vyžadují přesně 3 a „náhledová větev“ není definovaná. Do DECISIONS doplnit potvrzení, nebo nestavět.
13. 005: „na V po lavici pod věží, pak na SV k bráně“. Trasa má za R3 ještě R4 na Z a ostrý ohyb. K2 hlídá jen návrh, ne toto znění (navrh to uvádí v „Otevřené“).
## Drobnosti
14. Délky: součet tabulky ≈ 535 m, text 526 m. Obraty z lomových bodů 142°/175°/162° dávají kratší oblouky než 22 m; převýšení po zaoblení ověřit.
15. K1 prochází (azimut 221°, 83 m). Západní konec mostu: terén −78 proti mostovce −74 (4 m ve vzduchu), „nasedne bez náspu“ neplatí v (−86,−66).
