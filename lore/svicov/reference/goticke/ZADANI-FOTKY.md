# Zadání 2: fotografie gotických staveb

Navazuje na `ZADANI.md` a platí z něj stejná pravidla pro stahování: pauzy kvůli HTTP 429, nikdy neukládat neúspěšné stažení, kontrola duplicit přes `sha256sum` a `file`, User-Agent bez osobních údajů.

## Účel

K výkresům potřebuji fotografie skutečných staveb, abych viděl hmotu, okna, střechy, materiál a světlo. Navrhujeme:
- **první samostatnou gotickou knihovnu** v jádru malé románské tvrze: dlouhý úzký sál v patře, klenuté přízemí, okna prorazená do starší hradby kvůli světlu zvenčí, točité schodiště ve věžičce, opěráky do dvora. Nemá působit jako kaple;
- **kuchyni** s velkým krbem a komínem;
- **Igorovu dílnu**: přístřešek mezi věží a hradbou, později alchymická dílna s pecí (athanorem).

## Co hledat (přednostně Wikimedia Commons, volné licence)

1. **Exteriéry středověkých knihoven a knihovních křídel:** Zutphen (Librije), Merton College Old Library, Trinity Hall Old Library, Hereford, Wells Cathedral Library, Lincoln, Bayeux (samostatná kamenná knihovna kapituly), Cesena (Biblioteca Malatestiana). Hledej i fotky interiérů s pulty a okny mezi nimi.
2. **Gotické paláce přistavěné ke starší hradbě, okna prolomená do hradby:** Valdek, Zvíkov (královský palác a arkády), Křivoklát, Kost, Bouzov, Pernštejn, Lipnice, Rabí, Švihov, Točník, Eltz (dvůr a domy namačkané uvnitř hradby), Kokořín. Hledej okna s ostěním a sedátky (sedilia), arkýře, pavlače, točitá schodiště ve věžičkách.
3. **Středověké kuchyně:** opatská kuchyně v Glastonbury, Fontevraud, Durham, kuchyně na českých hradech (Křivoklát, Karlštejn, Kost). Krby, digestoře, komíny zvenku.
4. **Alchymistické dílny:** Speculum Alchemiae v Praze, Oberstockstall (budova Kasten), muzejní rekonstrukce laboratoří, Zlatá ulička. Jen volně licencované fotky, jinak uveď odkaz.
5. **Detaily:** gotická okna s kamennými křížovými rámy, ostění s bočními sedátky ve zdi, žebrová klenba nízkého přízemí, opěráky u světské stavby, prevét (arkýř latríny).

Cíl: 30–50 fotografií, celkem do 200 MB. Rozlišení stačí kolem 1600–2500 px na delší straně, plné originály nestahuj.

## Kam ukládat

- Složka: `reference/goticke/foto/`.
- Jména: `foto-<kategorie>-<objekt>-<co>.jpg`, malá písmena bez diakritiky. Kategorie: `knihovna`, `palac`, `kuchyne`, `alchymie`, `detail`.
- Seznam: `reference/goticke/foto/FOTKY.md` s tabulkou soubor | objekt | co je vidět | autor | licence | URL. U každé fotky jeden řádek „k čemu pro Svícov“. Licence CC BY a CC BY-SA vyžadují uvedení autora, zapiš ho přesně.
- Neměň jiné soubory projektu, ani `ZDROJE.md`.

## Výstup

V panelu odpověz jen krátce: počet souborů, velikost, cesta k FOTKY.md, problémy.
