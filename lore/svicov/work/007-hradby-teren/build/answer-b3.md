# Odpověď mastera na returned-b3.md (2. 12. 2026)

Doporučený krok přijat, ale s omezením, aby se ladění nezacyklilo:
1. **Jedna** další iterace: oddělit průběh horní +10 K05/K06 od obecné obálky odkopu, ladit obě zakončení analyticky nad uloženou mřížkou, pak hustě změřit (nástup S, R). Teprve potom jeden plný běh `po`.
2. Přijmout, pokud nové ostré body (R < 5 m do 4 m od paty) mají **R ≥ 3,0 m** a nejsou souvislé (izolované vzorky, ne pás ≥ 3 m délky izolinie). Zbylá místa vypiš do `result-b.md` jako výjimky (poloha, výška, R před/po) – kritérium 7 se tím vede jako splněné s výjimkami.
3. Pokud ani po jedné iteraci nevyjde R ≥ 3,0 m, **nepokračuj dál**: zapiš skutečné hodnoty do výjimek, dokonči result-b.md a ohlas hotovo; rozhodnu o přijetí já.
4. Cílem je nejmenší rozumná změna; kritérium K05/K06 (strmé v 1. metru) a G1 výjimka platí dál.

Po dokončení: herdr agent prompt master 'builder: brief b hotový, viz result-b.md'.
