# 016 v2 · Most na JZ a cesta k vnější bráně (návrh, čeká na rozhodnutí)

Nahrazuje v1 (most −74, 3 obraty, 526 m), která stála na špatném terénu (review-0, bod 1). Souřadnice modelu v m: X na východ, Y na sever, výšky vůči nádvoří.

## Terén a nástroje (ve složce)
- `teren_paprsek.py`: svislé paprsky na síť „Skalní ostroh a údolí“ z exportu `--teren=014b` beze změn, rastr 1 m. Kontrolní body reviewera sedí na 0,1 m: (106,−88) −77,6, (90,−96) −73,9, (100,−73) −70,4, (53,−15) −33,3, (−86,−66) −78,0.
- `hledani_trasy.py`: Dijkstra po síti 3 m (sklon ≤ 17,7 %, násyp, výkop, voda, zákaz jádra a předhradí). Výsledky jsou ve `varianty/A–D.json`, souhrn dává `souhrn_variant.py`.
- `trasa_016.py`: vyhlazená osa A (přímky a oblouky), niveleta a všechna měření níže. Výpis je ve `varianty/A_osa.txt`, body v `trasa-body.json`.
- `kresba_016.py`: `trasa.png`, tj. půdorys na stínovaném terénu 014b a profil A s terénem na ose i na hranách lavice ±2 m.

## Proč se to nevejde do „jeden obrat, násyp ≤ 6 m“
- Z mostovky −78 k prahu −7,00 se stoupá 71 m. Při 17 % je potřeba aspoň 420 m cesty, ale most a brána jsou od sebe 65 m a brána hledí na JJZ.
- Cesta tedy musí odejít na východ a vrátit se. Bez obratu by to šlo jen smyčkou, kterou 9. 12. zakazuje.
- Vyšší most obrat neušetří: varianta D s mostovkou −70 má stále dva.

## Varianty (čísla z rastru 014b)
| | Mostovka, most | Obratů | Osa | Násyp max | Výkop max | Úleva |
|---|---|---|---|---|---|---|
| **A** | −78; 67 m, 11 m nad vodou | 2 | 445 m | 7,4 / 9,7 hrana (jen rampy u opěry a brány, jinde ≤ 6) | 10,8 / 15,2 | +1 obrat |
| B | −74; 88 m, 15 m nad vodou | 3 | 414 m* | 5,9 | 6,8 | most +4 m a +2 obraty |
| C | −78; 59 m | 1 | 388 m* | **17,4**; 135 m úseků nad 6 m | 11,9 | terasy a zdi 6–17 m, tj. přisypání boku |
| D | −70; 97 m, 19 m nad vodou | 2 | 393 m* | 10,2 | 11,9 | most +8 m, obrat neubude |

\* Neuhlazeno ze sítě 3 m (±1,5 m). Terasy C: JV ostroh (15…27, −99…−111), O1 (123…138, −21…−6), stará rampa (93,0)→(45,−45) a místo před F.
**Doporučuji A:** zemní práce jsou nejmenší, jaké se ještě dají brát jako cesta. Proti 9. 12. má ale o obrat víc, proto potřebuje potvrzení uživatele, jinak C.

## Varianta A: vrcholy tečného polygonu
| Uzel | x, y | r | Změna směru | z na oblouku | Poznámka |
|---|---|---|---|---|---|
| E opěra | −18, −78 | – | – | −78,0 | most z W (−85,−78), terén −77,9, nasedá; E terén −81,2 |
| 1 / 2 | 8, −82 / 42, −117 | 20 / 12 | 37° / 97° | −73,6 / −66,1 | R1 na V podél paty srázu; ohyb na JV ostrohu není obrat |
| 3 / 4 | 72, −80 / 122, −22 | 25 / 25 | 2° / 41° | −58,6 / −45,8 | R2 na SV |
| O1 | 122, 30 | 10 | 134° | −40,2 | oblouk 24 m na 8 % |
| O2 | 4, −82,7 | 6,5 | 136° | −18,0 | oblouk 16 m na 8 %, na plošině smyčky 014 |
| 7 / F | 5, −58 / 17,88, −23,95 | 12 / – | 18° / 2° | −15,8 / −9,52 | R4 na SSV; z F 18 m na 14 % do GM −7,00 |

| Úsek | s [m] | z | Sklon | Násyp osa / hrana | Výkop osa / hrana |
|---|---|---|---|---|---|
| R1 | 0–71 | −78,0 → −66,1 | 16,8 % | 7,4 / 9,7 (s 0–45) | 10,8 / 15,2 (s 45–75) |
| R2 / O1 | 71–219 / –243 | → −41,3 / −39,3 | 16,7 / 7,9 % | 4,1 / 5,5; 0 | 8,3 / 9,9; 6,9 / 7,2 |
| R3 / O2 | –366 / –382 | → −18,7 / −17,3 | 16,7 / 8,1 % | 1,0 / 2,6; 2,0 / 2,7 | 6,1 / 6,7; 0 |
| R4 / brána | –427 / –445 | → −9,52 / −7,00 | 17,1 / 14,0 % | 6,0; 6,8 zděná rampa | 0 |

- Délky: osa 445,4 m (z toho 18 m osa brány) a most 67 m, celkem 512 m. Převýšení po zaoblení vychází 71,00 m.
- Sklon: nejvýš 17,3 % na 10 m. Úseky nad 16,5 % mají dohromady 385 m a dělí je jen obraty s 8 %.
- Výkop na vnější hraně lavice je nejvýš 6,8 m. Je to tedy lavice zaříznutá do svahu, ne kaňon.
- Odstup od zdí: výkop začíná nejblíž 27,8 m od obrysu staveb a osa vede nejblíž 17,6 m od nich (mimo úsek F→GM). Skálu 014b před lícem trasa nemění.
- O2 leží 9,8 m vodorovně a 56 m výš nad R1. Mezi nimi je přirozený sráz 014b, nic se netesá. R3 běží souběžně se starou rampou 014.
- Dohled: paprsek z ochozu věže (z 24) a koruny jádra (z 7) na hlavu chodce (z + 1,7) vidí 66 % bodů osy. Kryté úseky jsou s 21–114 (R1 za ostrohem) a s 228–282 (O1). Osa je nejdál 103 m od pozorovatele.
- Most stojí 82,6 m od středu věže v azimutu 207° (JJZ) a řeku přetíná u (−34,−78).

## Rozpory a otevřené body (pro mastera)
1. 9. 12. povoluje nejvýš jeden obrat, A má dva. Volbu A, B nebo C musí uživatel zapsat do DECISIONS, do té doby se nestaví.
2. Znění 005 („na V po lavici pod věží, pak na SV k bráně“) doslova nesplní žádná varianta, protože všechny se vracejí ramenem R3 na JZ. Navrhuji znění upřesnit: „na V a SV po jižním boku, obratem zpět pod věž a na SSV k bráně“.
3. Stará lože 014 (rampa za O1 a smyčka u předhradí) zůstávají jako tvar terénu. Jejich návrat do svahu je samostatný úkol: `doprava.py` mění i plochu boku (20 % okna o víc než 1 m), takže nejde jen odečíst cestu.
4. Násyp nad 6 m vzniká jen za východní opěrou a na zděné rampě před branou, kterou vynucuje práh −7,00 nad terénem −14. Pokud má mez 6 m platit bez výjimky, most se prodlouží o 40 m na východ.
