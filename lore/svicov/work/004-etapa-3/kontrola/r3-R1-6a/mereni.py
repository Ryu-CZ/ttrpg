"""R1-6a check: the strip behind the north gable. Run from maps/nastroje of the worktree:
python -B mereni.py <terrain.excalidraw> <empty temp dir>"""
import contextlib, io, json, os, runpy, sys
from shapely.geometry import LineString, box
sys.dont_write_bytecode = True
os.environ['ETAPY'] = 'etapa3.py'
OUT = os.path.join(sys.argv[2], 'v3.excalidraw')
sys.argv = ['draw.py', sys.argv[1], OUT]
with contextlib.redirect_stdout(io.StringIO()): G = runpy.run_path(os.path.abspath('draw.py'))
A = G['UNIT_M'] ** 2
UV, urect, uoct, MAIN = (G[k] for k in ('UV', 'urect', 'uoct', 'MAIN'))
LF, S, SW, EW, CXT, DV = (G[k] for k in ('LF_U0', 'R16_POLY', 'SW_', 'EW_', 'CXT', 'LF_DV'))
def m2(g): return round(g.area * A, 2)
shaft = uoct(G['TUR_C'], G['TUR_R'])
print('pruh (bez osmibokeho driku) m2', m2(S), '| delka podel u m', round(LF * G['UNIT_M'], 2))
print('prekryv s drikem', m2(S.intersection(shaft)), '| s obrysem patra', m2(S.intersection(G['LF_POLY'])))
print('z toho nad zdivem hradby (MAIN)', m2(S.intersection(MAIN)), '| nad dvorni zdi v 53..', m2(S.intersection(urect(0, 53, LF, 62)).difference(MAIN)),
      '| nad vnitrkem salu', m2(S.difference(MAIN).intersection(urect(0, -40, LF, 53))))
body = urect(CXT - SW, DV - SW, CXT + SW, DV + SW); eaves = urect(CXT - EW, DV - EW, CXT + EW, DV + EW)
print('pod telesem nadstavby (podlaha +8,3; pricny rozmer = predpoklad 4b)', m2(S.intersection(body)), '| pod jejim presahem strechy', m2(S.intersection(eaves)))
land = urect(CXT + SW, DV - G['LF_DW'] / 2, LF, DV + G['LF_DW'] / 2)
print('pod podestou (lavkou) +8,30..+8,45', m2(land), '| u', round(CXT + SW, 2), '..', LF, 'v', round(DV - G['LF_DW'] / 2, 2), '..', round(DV + G['LF_DW'] / 2, 2))
print('zbyva mimo teleso nadstavby', m2(S.difference(body)))
d = {e['id']: e for e in json.load(open(OUT))['elements']}
def geom(e):
    if e.get('points') and len(e['points']) > 1: return LineString([((e['x'] + a) / 4, (e['y'] + b) / 4) for a, b in e['points']])
    return box(e['x'] / 4, e['y'] / 4, (e['x'] + e['width']) / 4, (e['y'] + e['height']) / 4)
for i in ('leg-pult', 'leg-pult-t'):
    g = geom(d[i]); print(i, [round(v, 1) for v in g.bounds], 'protina', [j for j, e in d.items() if j != i and geom(e).intersects(g)])
for i in ('leg-meritko', 'm-meritko'):
    if i in d: print(i, [round(v, 1) for v in geom(d[i]).bounds])
