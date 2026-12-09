"""016 v3: přísný souhrn výsledku hledani_trasy.py. python souhrn_variant.py X.json
Obrat = souvislý běh zatáček jedním směrem (rovné úseky ≤ 40 m ho nepřeruší) se součtem > 120°.
S-ohyb = zatáčky opačného směru blíž než 40 m. Násyp a výkop: osa / kruh r 2 m."""
import json, sys
import numpy as np
r = json.load(open(sys.argv[1]))
if not r['nalezeno']: print('NENALEZENO', r); sys.exit()
P = np.array(r['body']); s = np.r_[0, np.cumsum(np.hypot(*np.diff(P[:, :2], axis=0).T))]
h = np.degrees(np.arctan2(*np.diff(P[:, :2], axis=0).T[::-1])); dh = (np.diff(h) + 180) % 360 - 180
turns = [(s[k + 1], np.sign(a), abs(a), k + 1) for k, a in enumerate(dh) if abs(a) > 1]
obraty, sohyby, run = [], 0, None
for st, sg, a, k in turns:
    if run and sg == run[1] and st - run[2] <= 40: run = [run[0] + a, sg, st, run[3], k]
    else:
        if run and sg != run[1] and st - run[2] < 40: sohyby += 1
        if run and run[0] > 120: obraty.append(run)
        run = [a, sg, st, k, k]
if run and run[0] > 120: obraty.append(run)
e = P[:, 2] - P[:, 3]; ef = P[:, 2] - P[:, 4]; ec = P[:, 5] - P[:, 2]
print(f"mostovka {r['mostovka']} nasyp<={r['nasyp']} vykop<={r['vykop']} T {r['T']}: delka {s[-1]:.0f} m, obratu {len(obraty)} "
      f"{[(round(o[0]), tuple(P[o[3], :2].astype(int))) for o in obraty]}, S-ohybu {sohyby}, nasyp {e.max():.1f}/{ef.max():.1f}, "
      f"vykop {-e.min():.1f}/{ec.max():.1f}, nad 6 m {np.sum(np.diff(s)[ef[1:] > 6]):.0f} m, start {tuple(P[0, :2].astype(int))}")
