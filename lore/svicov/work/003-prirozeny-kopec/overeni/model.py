"""Common numeric model of task 003: the final field of terrain.py (south=1 hill=1) and H0 (task 001),
loaded without writing into the project. The drainage correction is cached in the system temp directory
(key = hash of the generator sources and the sketch)."""
import contextlib, hashlib, io, json, math, os, pickle, sys, tempfile
sys.dont_write_bytecode = True
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
OUT = os.path.join(ROOT, 'work', '003-prirozeny-kopec')
TOOLS = os.environ.get('SVICOV_TOOLS', os.path.join(ROOT, 'maps', 'nastroje'))
SKETCH = os.path.join(ROOT, 'maps', 'svicov-tom-plan.excalidraw')
PARAMS = 't=0.6 gdrop=1.0 west=3 river=1 lmin=-7 kfar=0.2 kbank=0.4 south=1 hill=1'.split()
GRID = (-230, 430, -460, 500, 2)
V1, V2 = 'maps/svicov-plan-v1-jadro.excalidraw', 'maps/svicov-plan-v2-etapa1-2.excalidraw'
B1, B2 = (os.path.join(OUT, 'baseline', v) for v in (V1, V2))
M = 0.12

def load():
    """returns the namespace of terrain.py (functions, SOUTH, HILL); HILL.H is the final field"""
    for m in ('jih', 'kopec'): sys.modules.pop(m, None)
    ns = {'__name__': 'terrain', '__file__': os.path.join(TOOLS, 'terrain.py')}
    full = open(ns['__file__']).read()
    src = full.split('grid = HILL.solve(')[0]
    argv, sys.argv = sys.argv, ['terrain.py', SKETCH, os.devnull] + PARAMS
    sys.path.insert(0, TOOLS)
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(src, 'terrain.py', 'exec'), ns)
    sys.argv = argv; sys.path.remove(TOOLS)
    H = ns['HILL']
    key = hashlib.sha256(b''.join(open(f, 'rb').read() for f in
          [SKETCH] + [os.path.join(TOOLS, n) for n in ('terrain.py', 'jih.py', 'kopec.py', 'sraz.py') if os.path.exists(os.path.join(TOOLS, n))])).hexdigest()[:16]
    cache = os.path.join(tempfile.gettempdir(), f'svicov003-{os.getuid()}-{key}.pkl')
    if os.path.exists(cache):
        H.corr, H.stats, ns['grid'] = pickle.load(open(cache, 'rb'))
    else:
        ns['grid'] = H.solve(*GRID)
        pickle.dump((H.corr, H.stats, ns['grid']), open(cache + '.part', 'wb')); os.replace(cache + '.part', cache)
    return ns

_NS = None
def _eval(p):
    S, H = _NS['SOUTH'], _NS['HILL']
    d, s, _ = S.nearest(p)
    return (H.H(p), d, S.level(s))
def sample(ns, pts, workers=8):
    """final H, distance to the axis and local reference level for many points (forked workers)"""
    global _NS
    import multiprocessing as mp
    _NS = ns
    with mp.get_context('fork').Pool(workers) as pool:
        return pool.map(_eval, pts, chunksize=2000)

def plan(path):
    d = json.load(open(path if os.path.isabs(path) else os.path.join(ROOT, path)))
    return {e['id']: e for e in d['elements']}
def pts(e, sc=4.0):
    return [((e['x'] + p[0]) / sc, (e['y'] + p[1]) / sc) for p in e['points']]
def along(line, step):
    """(arc length, point) along a polyline, every vertex included, spacing at most `step`"""
    acc = 0.0; out = [(0.0, line[0])]
    for a, b in zip(line, line[1:]):
        l = math.dist(a, b)
        if l == 0: continue
        n = max(1, math.ceil(l / step))
        for k in range(1, n + 1):
            out.append((acc + l * k / n, (a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n)))
        acc += l
    return out

def _eval2(p):
    S, H = _NS['SOUTH'], _NS['HILL']
    d, s, _ = S.nearest(p)
    return (H.H(p), S.H(p), d, s, S.level(s))
def sample2(ns, pts, workers=8):
    """(final H, H0 of task 001, distance to the axis, arc length of the foot, reference level) per point"""
    global _NS
    import multiprocessing as mp
    _NS = ns
    if len(pts) < 400: return [_eval2(p) for p in pts]
    with mp.get_context('fork').Pool(workers) as pool:
        return pool.map(_eval2, pts, chunksize=500)
def grids(ns):
    """base grid of the final field and of H0 on the same nodes: (H, H0), grid[j][i]; cached next to the H cache"""
    X0, X1, Y0, Y1, D = GRID
    nx, ny = int((X1 - X0) / D) + 1, int((Y1 - Y0) / D) + 1
    key = hashlib.sha256(b''.join(open(os.path.join(TOOLS, n), 'rb').read() for n in ('terrain.py', 'jih.py'))
                         + open(SKETCH, 'rb').read()).hexdigest()[:16]
    cache = os.path.join(tempfile.gettempdir(), f'svicov003-h0-{os.getuid()}-{key}.pkl')
    if os.path.exists(cache): h0 = pickle.load(open(cache, 'rb'))
    else:
        flat = [(X0 + i * D, Y0 + j * D) for j in range(ny) for i in range(nx)]
        v = sample2(ns, flat)
        h0 = [[v[j * nx + i][1] for i in range(nx)] for j in range(ny)]
        pickle.dump(h0, open(cache + '.part', 'wb')); os.replace(cache + '.part', cache)
    return ns['grid'], h0
def contour_fn(grid):
    """contour(level) of terrain.py applied to a base grid"""
    src = open(os.path.join(TOOLS, 'terrain.py')).read()
    X0, X1, Y0, Y1, D = GRID
    g = {'grid': grid, 'X0': X0, 'Y0': Y0, 'D': D, 'ny': len(grid), 'nx': len(grid[0])}
    exec(src[src.index('def contour(level):'):src.index('def clip_split(')], g)
    return g['contour']
