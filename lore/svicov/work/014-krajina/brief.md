# 014 — karpatská krajina pro 3D model (designer)

Rozhodnutí uživatele: karpatský ráz (zalesněné strmé svahy, skalní stěny; holé alpské štíty ne), nádvoří ≈80–100 m nad bystřinou, sevřené údolí, hrad jako ostroh; **hrad se nemění ani nezvětšuje**. Kánon `ARCHITECTURE.md` (odstavec o poloze, západní svah nejprudší jako v Karpatech/Dolomitech) — přečti. Zbytek podle referencí rozhodne master.
1. **Rešerše** (WebSearch/WebFetch, jen důvěryhodné zdroje; max 3 subagenti): 4–6 skutečných hradů v karpatské/alpské poloze (např. Orava, Poenari, Strečno, Lietava, Hohenwerfen — ověř): převýšení nad vodou, tvar ostrohu, sklony, šířka dna údolí, okolní hřebeny, jak vede přístup, voda/studna. Fakta se zdrojem, odhady označ. → `work/014-krajina/reserse.md`.
2. **Návrh** `navrh.md`: 1 doporučená + 2 alternativní varianty krajiny, číselně a stavitelně: řezy Z–V a S–J (vzdálenost → výška od nádvoří 0), půdorysné čáry bystřiny, úpatí, hřebenů; rozsah terénu v modelu (stovky m); co z dnešního terénu v okolí hradeb, předhradí, brány, mostu a cest zůstane beze změny (spodní stavby a jejich vzájemné výšky pokud možno neměnit) a jak se na něj navazuje; nový přístup (serpentina se sklonem sjízdným pro povoz, zdroj pro sklon), most; studna a zásobování — důsledky a proveditelnost.
Terén ve 3D: `model3d/` (nyní ho upravuje builder 013 — jen čti). 2D výkresy neměň. Otázky na uživatele nepokládej; volby rozhodne master. Na konci `herdr agent prompt master 'designer: 014 návrh hotový …'`.

## Doplnění uživatele (má přednost před bodem 2)
Spodní nádvoří v příjezdové části (předhradí) **smí a má být vůči hradu níž** než dnes, v logické vazbě na výškové zvětšení terénu. Stavby předhradí a brána klesnou jako celek (rozměry beze změny). Urči o kolik, jak se projde výškový rozdíl k vnitřní bráně sjízdně pro povoz (délka, sklon, zdi/most) a co to udělá s opěrnými zdmi.

## Doplnění uživatele 2: volná ruka k terénu a vadám
Podle referencí doupravit terén, aby vypadal reálněji: cesta od mostu k první bráně **smí** překonat větší výškový rozdíl; doladit tvar kopce ve zlomech (ostré/pilovité hrany); a **najít a odstranit divné díry v rozích hradby** a podobné vady na styku hradby, paty a skály. Do návrhu dej seznam míst (souřadnice, rendr).

U každé úpravy terénu a cesty v navrh.md uveď, o kterou referenci se opírá; co oporu nemá, označ ODHAD.
