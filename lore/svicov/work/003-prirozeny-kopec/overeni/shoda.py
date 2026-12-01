"""Criteria 1, 8, 14, 16: protected geometry, styles and texts against the baseline of task 001 (contour
elements and their ids/indexes aside), terrain mask reported separately, file format, river data, protected
files. Writes mereni/shoda.txt."""
import sys, json, hashlib, subprocess, tempfile, collections, contextlib, io
sys.dont_write_bytecode = True
from model import *
from shapely.geometry import Polygon
lines = []
def P(*a): lines.append(' '.join(str(x) for x in a)); print(lines[-1])
contour = lambda i: i.startswith('vrst-') and i != 'vrst-vrchol'
SKIP = {'index', 'version', 'versionNonce', 'seed', 'updated', 'created'}      # bookkeeping, compared separately
GROUND = ('p-teren', 't-teren', 't-podlaha')  # changed by the brief
CUTS = ('pohled-hradba-', 'rez-hradba-')      # masonry of the cut-outs: may only be hidden by the ground, never grow
def grown(b, n):
    """area (sketch units^2) of the new outline outside the baseline outline, and depth below its lower edge in m"""
    poly = lambda e: Polygon([((e['x'] + p[0]) / 4, (e['y'] + p[1]) / 4) for p in e['points']]).buffer(0)
    pb, pn = poly(b), poly(n)
    return pn.difference(pb.buffer(0.01)).area, max(0.0, pn.bounds[3] - pb.bounds[3]) * M
for name, newf, basef in (('v1', V1, B1), ('v2', V2, B2)):
    d = json.load(open(os.path.join(ROOT, newf))); els = d['elements']; b = json.load(open(basef))
    new = {e['id']: e for e in els}; base = {e['id']: e for e in b['elements']}
    P(f'\n######## {name}')
    a = [i for i in base if not contour(i)]; n = [i for i in new if not contour(i)]
    gone, added = sorted(set(a) - set(n)), sorted(set(n) - set(a))
    P(f'prvky bez vrstevnic: baseline {len(a)}, nyní {len(n)}; zmizely {gone or "žádné"}; přibyly {added or "žádné"}')
    diff = collections.defaultdict(list)
    for i in set(a) & set(n):
        k = tuple(sorted(k for k in set(base[i]) | set(new[i]) if k not in SKIP and base[i].get(k) != new[i].get(k)))
        if k: diff[k].append(i)
    ch = sorted(i for v in diff.values() for i in v)
    exp = [i for i in ch if i.startswith(GROUND)]
    cuts = {i: grown(base[i], new[i]) for i in ch if i.startswith(CUTS)}
    ok = [i for i, (a_, d_) in cuts.items() if a_ < 1e-3 and d_ < 1e-3]
    other = [i for i in ch if i not in exp and i not in ok]
    P(f'změněné prvky: {len(ch)}; z toho zemní čáry {len(exp)}, zdivo výřezů jen zakryté terénem {len(ok)}; ostatní: {other or "žádné"}')
    for i, (a_, d_) in sorted(cuts.items()): P(f'   zdivo výřezu {i}: přibylo {a_:.3f} j.² mimo původní obrys, pod spodní hranou {d_:.3f} m')
    for k, v in sorted(diff.items()): P(f'   klíče {k}: {sorted(v)}')
    same_style = all(all(base[i].get(k) == new[i].get(k) for k in ('type', 'strokeColor', 'backgroundColor', 'fillStyle', 'strokeWidth', 'strokeStyle', 'opacity', 'angle', 'groupIds')) for i in ch)
    P(f'styly změněných prvků (typ, barvy, výplň, tloušťka, styl, krytí, úhel, skupina) shodné: {same_style}')
    P(f'texty shodné (obsah, poloha, velikost): {all(all(base[i].get(k) == new[i].get(k) for k in ("text", "x", "y", "fontSize", "width", "height", "angle")) for i in a if i in new and base[i]["type"] == "text")} ({sum(base[i]["type"] == "text" for i in a)} textů)')
    walls = [i for i in a if '-lic-' in i or i.startswith('zdivo')]
    P(f'zdivo, tělesa a šrafy (id zdivo*/*-lic-*) mimo zemní masku: {sum(not i.startswith(GROUND) for i in walls)} prvků, změněných {sum(i in ch and not i.startswith(GROUND) for i in walls)} (z toho výřezy zakryté terénem {sum(i in ok for i in walls)})')
    cb = [e for i, e in base.items() if contour(i)]; cn = [e for i, e in new.items() if contour(i)]
    P(f'vrstevnice (terén): baseline {len(cb)} prvků / {sum(len(e["points"]) for e in cb)} bodů, nyní {len(cn)} / {sum(len(e["points"]) for e in cn)}')
    P(f'styly vrstevnic baseline {sorted({(e["strokeColor"], e["strokeWidth"], e.get("opacity")) for e in cb})}')
    P(f'styly vrstevnic nyní     {sorted({(e["strokeColor"], e["strokeWidth"], e.get("opacity")) for e in cn})}')
    if 'vrst-vrchol' in new: P(f'značka vrcholu shodná: {all(base["vrst-vrchol"].get(k) == new["vrst-vrchol"].get(k) for k in ("x", "y", "points", "text"))}')
    ids = [e['id'] for e in els]; ix = [e['index'] for e in els]
    P(f'formát: JSON typu {d.get("type")} verze {d.get("version")}; prvků {len(els)}; unikátní id {len(set(ids)) == len(ids)}; unikátní indexy {len(set(ix)) == len(ix)}; '
      f'indexy vzestupně v pořadí pole {ix == sorted(ix)}; index končící 0: {sum(i.endswith("0") and len(i) > 2 for i in ix)}; rastry (image) {sum(e["type"] == "image" for e in els)}, files {len(d.get("files") or {})}; typy {dict(collections.Counter(e["type"] for e in els))}')
P('\n######## řeka, most, cesta: data terénu 001 (bez hill=1) proti poli s hill=1')
with tempfile.TemporaryDirectory() as t:
    out = os.path.join(t, 'teren.excalidraw')
    subprocess.run([sys.executable, '-B', os.path.join(TOOLS, 'terrain.py'), SKETCH, out] + [p for p in PARAMS if p != 'hill=1'], check=True, capture_output=True)
    t001 = json.load(open(out))
ns = load(); S = ns['SOUTH']
norm = lambda v: json.loads(json.dumps(v))
P(f'svicov_south shodné: {t001["svicov_south"] == norm(S.data())}')
ref = t001['svicov_river']
same = norm(ref) == norm(ns['RIVER']) or norm(ref) == norm(S.axis)
P(f'svicov_river shodné s osou použitou v hill=1: {same} ({len(ref)} bodů)')
P(f'hladiny a dno: parametry rlev {S.rlev}, bed0 {S.bed0:.6f}, LEVEL_FALL z jih.py (soubor beze změny proti HEAD: '
  f'{subprocess.run(["git", "-C", ROOT, "diff", "--quiet", "HEAD", "--", "maps/nastroje/jih.py"]).returncode == 0})')
P('\n######## chráněné soubory a refs proti manifestu před stavbou')
man = [l.rstrip('\n').split('  ', 1) for l in open(os.path.join(OUT, 'baseline', 'manifest-pred.sha256'))]
changed, missing = [], []
for h, f in man:
    p = os.path.join(ROOT, f)
    if not os.path.exists(p): missing.append(f); continue
    if hashlib.sha256(open(p, 'rb').read()).hexdigest() != h: changed.append(f)
allowed = ('work/003-prirozeny-kopec/', 'maps/nastroje/', 'maps/svicov-plan-', 'maps/svicov-tom-plan-teren', 'maps/navrhy/svicov-zastavba-etapa1-2')
P(f'manifest: {len(man)} souborů; změněné: {len(changed)}; chybějící: {missing or "žádné"}')
for f in changed:
    g = f.removeprefix('./')
    P(('   povolené  ' if g.startswith(allowed) else '   zápis mastera (ne buildera)  ' if g == 'work/DECISIONS.md' else '   MIMO POVOLENÉ  ') + g)
def git(*a): return subprocess.run(['git', '-C', ROOT, *a], capture_output=True, text=True).stdout.strip()
pred = open(os.path.join(OUT, 'baseline', 'git-pred.txt')).read()
refs = git('show-ref')
want = {l.split()[0]: l.split()[1] for l in pred.splitlines() if l.startswith('refs/')}
now = {l.split()[1]: l.split()[0] for l in refs.splitlines()}
P(f'HEAD {git("rev-parse", "HEAD")}; refs shodné se stavem před stavbou: {now == want}')
P('git status (svicov):'); P(git('status', '--short', '--', '.'))
open(os.path.join(OUT, 'mereni', 'shoda.txt'), 'w').write('\n'.join(lines) + '\n')
