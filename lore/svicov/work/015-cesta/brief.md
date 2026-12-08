# 015: cesta bez smyčky, spodní nádvoří ve svahu (uživatel 8. 12.)
Uživatel: „ta otočka se mi vůbec nelíbí, klidně udělej cestu strmější, ale nedělej loop; třeba v Troskách v KCD je taky velké převýšení
a nevadí to; spodní nádvoří je možné udělat trochu zkosené v kopci."

## Úkol
1. Zruš smyčku rampy před G1 (kruhová otočka v `model3d/out/krajina.png`). Cesta se nikde nekříží, neobtáčí ani nevede po mostku nad sebou.
   Od mostu k bráně co nejpřímější přirozená trasa po svahu: nejvýš 1–2 ostré obraty celkem, raději strmě než dlouze.
2. Sklon: běžně 12–16 %, krátce do 18 %. Dřívější mez 10 % neplatí.
3. Předhradí (spodní nádvoří) smí stoupat po svahu (do ~12 %) mezi svou branou a G1; výšku předhradí a jeho bran si zvol tak, aby cesta vyšla.
   Stáje, čítárna a další stavby předhradí mají vodorovné podlahy, osazené stupňovitě do svahu (smí se svisle posunout / mít vyšší podezdívku);
   zdi předhradí sledují svah. Jádro hradu, jeho výšky a nádvoří se NEMĚNÍ.
4. Odstraň vysoké hladké násypy/„hráz" u rampy (`reka-zapad`, `udoli-jv`, `protisvah`): žádný umělý násyp či opěrka vyšší než ~6 m; terén přirozený, skalnatý.
5. Pokud to s tím souvisí: pata koruny hradeb nesmí viset nad terénem (teď až 0,89 m).
## Meze a ověření
`maps/`, kánon beze změny. `--teren=014` a `--teren=008` dál stejné. Kontroly uprav na nové meze (chráněné sítě = jádro; předhradí se smí měnit),
přidej kontrolu „trasa se nekříží, max sklon". make.sh a test-smycky.sh rc 0, GLB ≤ 30 MB.
Šetři limit: nejvýš 3 vizuální průchody, po každém sestavitelný stav. Zastaralé mezivýstupy nepiš.
Výstup `result.md` (max 30 řádků: délka, převýšení, sklony, obraty, co nevyšlo). Necommituj.
Hotovo: herdr agent prompt master 'builder: 015 hotovo'.
