# Review 009-2 — doplnění vizuální kontroly v4

Zkoumáno: `maps/svicov-plan-v4-etapa4.excalidraw` (sha `dd2b4d55…049c80`), `maps/nastroje/render.py`, `maps/svicov-plan-v4-etapa4-nahled-dark.png`. Nic jsem neopravoval.

## Nálezy

### Blocking
Žádné.

### Hurts
Žádné.

### Minor
1. **Velké prázdné plochy.** Mezi `v-ramec` (dolní hrana y −3096) a horním okrajem mapy (−1832) je volný pás asi 1260 j. a pod `t-ramec` vlevo od etapy 3 další. Je to důsledek varianty A (mapa se nehýbe), ne chyba. Stejně tak prázdné pravé dolní rohy pod dolní řadou etapy 4.
2. **`render.py` kreslí text písmem `sans-serif`, ne fontem 5.** Šířky popisků v RS=1,2 jsou proto jen přibližné. Ořez uvnitř rámečků jsem ověřil už v kole 1 výpočtem z obalů, vizuální kontrola jeho výsledek nezměnila.

## 1. Výřezy RS=1,2 (světlý režim)
Celé v4 jsem vykreslil `RS=1.2 render.py` (8789 × 13170 px) a vyřezal:
- **Čtyři nadpisy** (Etapa 0–1, 2, 3, 4): čitelné, nic neuseknuto. Zarovnané na levý okraj skupiny. Nad „Etapa 4“ leží poznámka legendy a po ní mezera; nadpis se s ní nespojuje.
- **Styk mapy s etapou 3 vpravo** (x 1100–2400, y −1900…3700): vrstevnice končí na x ≈ 1720, rámečky `c`, `g`, `j` začínají na 1776 a od 3340. Žádná vrstevnice ani popisek nezasahuje do rámečku, žádný text rámečku nezasahuje do mapy. Popisky v rámečku `c` (pohled z nádvoří) a `g` jsou celé.
- **Styk mapy s `v-ramec` nahoře:** mezi spodní hranou rámečku a mapou je volný pás (viz minor 1); vlevo od `v` stojí `t-ramec` s měřítkem 5 m uvnitř. Nic se nedotýká.
- **Dolní řada etapy 4:** `e4c-ramec` (Přízemí a Patra předhradí, Poznámky k patrům, měřítko 0–5 m, všechny uvnitř rámečku), `d-ramec` (D–D, Detail stájí, měřítko i závěrečná poznámka uvnitř), `e4-pohled-predhradi-ramec` (4 pohledy, popisky pod nimi, měřítko a závěrečný řádek uvnitř). Nic není ořezané, nic nepřesahuje přes hranu, popisky nejsou odděleny od svých náhledů.

## 2. Tmavý PNG
Světlý a tmavý PNG mají stejný rozměr (4431 × 6639). Prohlédl jsem tmavý celek zmenšený i výřez horního pásu (nadpisy 0–1, 2, 3 a první rámečky): kompozice stejná jako světlá, rámečky jsou šedé linky, čitelné, nic se neztrácí. Zkontroloval jsem i spodní okraj etapy 3 → „Etapa 4“ ve výřezu RS=1,2 tmavého režimu.

## 3. Nadpisy v tmavém režimu
Nadpisy se invertují stejně jako ostatní text: `#1e1e1e` → `#d3d3d3` na pozadí `#121212` (změřeno v SVG i na pixelu PNG). Kontrast asi 12 : 1, nadpisy nesplývají s pozadím. Stejná barva jako ostatní popisky, takže velikost 40 je jediný rozdíl.
