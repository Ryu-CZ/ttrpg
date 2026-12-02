# Vráceno: brief d1 (řezy C–C a D–D)

Nic nebylo nakresleno ani změněno. Důvody:

## 1. Kritérium 3 (K5) se nedá splnit s čísly z K1a
`result-a.md` (K1a): celá koruna hradby, tedy ochoz i cimbuří dohromady, měří 0,75–1,09 m. U kuchyně (východ K12) je to **0,865 m**. Čistá šířka ochozu mezi cimbuřím a zadní zdí tedy nemůže být ≥ 1,0 m. Brief navíc říká, že zadní zeď patra 0,5 m stojí na vyzdívce kuchyně vedle hradby, ne na koruně. Cimbuří je v v3 bez určené tloušťky.
Návrhy: (a) ochoz bere jen šířku koruny bez cimbuří a limit se sníží na ≥ 0,7 m; (b) hradba v řezu C–C se v místě patra zesílí dovnitř; (c) kritérium se zruší s odkazem na 006-A15.

## 2. Chybí vstupy, které bych musel vymyslet
- K5: poloha a rovina řezu C–C v plánu, půdorysná hloubka kuchyně (od dvorního líce k zadní zdi) a profil hradby (líc, pata, sklon, základ). Pult 30° s okapem +6,8 dává +11,1 jen při vodorovném rozpětí asi 7,45 m. To je jiné, než co jsem z výsledků a–c odvodil, a bez změřené hloubky to neověřím.
- K6: výška stáje a rovina řezu D–D (kde přesně prochází vjezdem a stájemi), kóty terénu po 007 podél řezu, profil průvlaku a pilíře, římsa severního štítu (brief zná jen „s římsou“, bez rozměrů) a zda řez zasahuje do předhradí (b2: 2,724 m u dveří stáje).
- Obě kresby nemají ve v4 žádný kreslicí základ. Existuje jen řez B–B v `etapa3.py`, a ten je pro SZ křídlo.

## 3. Velikost
Dva nezávislé řezy v novém modulu s měřením terénu, hradby, střechy a kót. To přesahuje jednu revizi (builder.md: víc než asi 3 nesouvisející změny).

## Návrh dalšího postupu
1. Master rozhodne bod 1 (a/b/c).
2. Rozdělit na d1a (K5) a d1b (K6). Pro každý dodat rovinu řezu (dvě souřadnice v j.) nebo povolit builderovi je zvolit a zapsat do `build/d1/misto.txt`.
3. Povolit, aby builder profil hradby a hloubku kuchyně změřil z v3/v4 geometrie (`MAIN`, `CURTAIN_CROWN`) a uvedl je jako měření, ne předpoklad.
