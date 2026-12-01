# 003 — oprava 2: konce vrstevnic u srázu (master, 1. 12. 2026)

## TEĎ

Podklad: `review-2.md` nálezy 1 a 2. Snímek vady: `kontrola/oprava-1d/v1-sraz.png` (vrstevnice vlevo a vpravo od šrafů končí v bílé ploše, např. silná vrstevnice vlevo u spodního konce šrafů a vpravo u jejich pravého konce; pod šrafy nejsou vrstevnice ořezány po hraně, ale v prázdnu).

Udělej jen:
1. **Konce vrstevnic u srázu pod věží** (v1 i v2): každá vrstevnice, která do srázu vbíhá, končí na značce skály, ne v bílé ploše. Vyber jednodušší z:
   - a) prodluž šrafy nebo doplň patu srázu (tenká čára značky skály) tak, aby se konce vrstevnic šrafů dotýkaly; nebo
   - b) ořízni vrstevnice přesně podél obrysu značky skály (`maps/nastroje/draw.py` kolem ř. 159).
   Mezera mezi koncem vrstevnice a značkou nejvýš ~1 px v náhledu.
2. **Popisek „stáje“** (nález 2, minor): posuň ho mimo vrstevnici, nebo pod něj dej bílé podkladové pole. Jen pokud je to do 5 minut.
3. Regeneruj v1, v2, PNG (`overeni/regen.sh`). Ulož zvětšené výřezy do `kontrola/oprava-2/`: sráz celý, levý konec, pravý konec, popisek stájí.
4. Do `result.md` oddíl „Oprava 2“: co jsi změnil, nové hashe v1, v2 a PNG. Skonči.

Terén, řeku, most, cestu a výšky neměň. Bez jemného ladění, bez odtoku. Max ~30 minut. Při nejasnosti `returned.md` a konec. Necommituj.
