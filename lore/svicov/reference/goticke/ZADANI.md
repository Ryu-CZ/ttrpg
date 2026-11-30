# Zadání: rešerše gotických plánů pro Svícov

Pro koho: Codex v sousedním panelu. Zadal Claude, který kreslí plán Svícova.

## Účel

Sbírka plánů, řezů a výkresů gotických staveb jako předloha pro zástavbu jádra Svícova. Jde o malou románskou tvrz na skále, jádro asi 34 × 37 m, kruhová věž ⌀ asi 16 m, hradba asi 1–2 m. Učenec mág do ní po zpustošení vestavuje gotické budovy a obranu neřeší, tu dává stávající hradba. Hledané typy budov:

- knihovní palác nebo křídlo (sál knihovny, písárna s dobrým světlem);
- kuchyně se společnou síní, později ubikace (jediný otevřený oheň, místo setkávání);
- alchymická dílna u věže, která vyrostla z přístřešku;
- cisterna, latríny, schodiště, pavlače, arkýře;
- gotické budovy vestavěné do starší hradby na malém prostoru.

Chci historické zdroje (19. stol. a starší, volné dílo) i současné (stavebně historické průzkumy, archeologie, moderní plány).

## Kam a jak ukládat

- Složka: `reference/goticke/`. Už tu je: `eltz-pudorys-1.svg`, `eltz-pudorys-2.svg`, `krivoklat-pudorys-heber-1849.jpg`, `klaster-fountains-pudorys-1878.png`, `kuchyne-dijon-violletleduc.png`, `kuchyne-fontevraud-violletleduc.png`, `knihovna-hereford-retezova-foto.jpg`. Soubor `.commons-info.json` je neúplný, můžeš ho přepsat.
- Jména: `<kategorie>-<objekt>-<autor-rok>.<přípona>`, malá písmena, bez diakritiky. Kategorie: `hrad`, `dum`, `knihovna`, `kuchyne`, `klaster`, `alchymie`, `detail`, `clanek` (PDF článku).
- Nejvýš asi 40 souborů a 150 MB. Přednost mají plány s grafickým měřítkem.
- Neměň žádné jiné soubory projektu (LORE.md, ARCHITECTURE.md, mapy, nástroje). Nic nepřidávej do kánonu.

## Pozor na stahování

- Wikimedia vrací HTTP 429 při rychlých dotazech. Dotazy na API spojuj (víc titulů přes `|` v jednom `action=query&prop=imageinfo`), mezi stahováním souborů čekej aspoň 5 s, při 429 opakuj s delší pauzou. Posílej vlastní User-Agent bez osobních údajů.
- Nikdy neukládej soubor, když stažení selhalo. Předchozí pokus kvůli tomu uložil 6× stejný obrázek pod různými jmény. Na konci ověř `file` a `sha256sum`, že nejsou duplicity a že je to opravdu obrázek nebo PDF.
- Licence: volné dílo a CC jsou v pořádku. Moderní články v otevřeném přístupu stáhni pro soukromé studium a zapiš licenci. Neveřejné nebo placené zdroje nestahuj, jen je uveď v seznamu.

## Konkrétní tipy (ověř, doplň vlastní)

Hrady s gotickým palácem ve starší hradbě:
- Commons: `File:Křivoklát - půdorys (Král, 1891).png`, `File:Zvíkov - půdorys (Král, 1885).png`, `File:Kost - půdorys (Král, 1895).png`, `File:Točník (Baltazar Kutina, 1889).png`, `File:Č. 2169. Půdorys hradu Karlšteina z r. 1898.jpg`. Dále Pernštejn, Bezděz, Rabí, Lipnice, Helfštýn, pokud se najdou volné plány.
- Současné: Razím, raně gotický palác hradu Valdeku, Průzkumy památek 2000 (https://www.pruzkumypamatek.cz/pdfs/prp/2000/02/04.pdf); Kašička, Staré purkrabství Pražského hradu, Archaeologia historica 14/1989 (https://digilib.phil.muni.cz/sites/default/files/pdf/AH_14_1989_18.pdf); Glosová, tvrz v Příbrami (digilib.phil.muni.cz); článek o Zvíkově v Památkách 2022 (https://pamatky.npu.cz/pdfs/pam/2022/01/02.pdf); Castellologica bohemica na dspace.zcu.cz (Bezděz, Nový Hrad u Jimlína).

Gotické domy a rezidence s dvorem:
- Commons, Viollet-le-Duc: `File:Plan.hotel.Cluny.png`, `File:Plan.hotel.Provins.png`, `File:Plan.cuisine.abbaye.Vendome.png`. Hledej v jeho Dictionnaire i další hesla: maison, salle, cheminée, latrines, escalier, cuisine.

Knihovny:
- J. W. Clark, The Care of Books (1901), Project Gutenberg 26378 s obrázky (https://gutenberg.org/cache/epub/26378/pg26378-images.html). Vyber půdorysy a řezy knihoven (Merton, Zutphen, Cesena, klášterní knihovny) a kresby pultů a regálů. Současné fotky interiérů: Zutphen Librije, Merton Old Library.

Kuchyně a ohřívárny:
- Glastonbury, opatská kuchyně (Pugin, Examples of Gothic Architecture, nebo moderní plán), Fontevraud. Ohřívárna (calefactorium) v plánech cisterciáckých klášterů: Zlatá Koruna (`File:Půdorys-Zlatá koruna.pdf`), Vyšší Brod.

Alchymie:
- Oberstockstall, budova „Kasten“: publikace univerzity v Grazu (https://library-publishing.uni-graz.at/index.php/lp/catalog/book/56), Martinón-Torres a kol., Antiquity. Rekonstrukce laboratoře z Wellcome Collection (https://wellcomecollection.org/works/vyrnag32). Speculum Alchemiae v Praze.

Řezy a pohledy gotických paláců: Pugin, Examples of Gothic Architecture; Viollet-le-Duc; Dehio.

## Výstup

1. Soubory ve složce `reference/goticke/`.
2. `reference/goticke/ZDROJE.md`, česky, krátce:
   - tabulka: soubor | objekt | co ukazuje | autor, rok | licence | URL zdroje;
   - u každého jeden řádek „k čemu pro Svícov“;
   - oddíl „Nestaženo“: dobré zdroje, které nešly stáhnout nebo nejsou volné (např. Durdíkova encyklopedie, Plačkovy plány), s odkazem.
3. Odpověď v panelu jen krátce: počet souborů, celková velikost, cesta k ZDROJE.md, případné problémy.
