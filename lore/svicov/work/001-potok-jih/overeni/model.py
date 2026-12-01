"""Loads the terrain model of maps/nastroje/terrain.py (south=1) without writing any file."""
import io, os, sys, json, math, contextlib
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
TOOLS = os.path.join(ROOT, 'maps', 'nastroje')
OUT = os.path.join(ROOT, 'work', '001-potok-jih')
PARAMS = 't=0.6 gdrop=1.0 west=3 river=1 lmin=-7 kfar=0.2 kbank=0.4 south=1'.split()
sys.dont_write_bytecode = True
PREV = os.path.join(OUT, 'pred-opravou-1')              # state reviewed in review-1.md
def load(tools=TOOLS):
    sys.modules.pop('jih', None)
    ns = {'__name__': 'terrain', '__file__': os.path.join(tools, 'terrain.py')}
    src = open(ns['__file__']).read().split('grid = [[HF(')[0]
    argv, sys.argv = sys.argv, ['terrain.py', os.path.join(ROOT, 'maps', 'svicov-tom-plan.excalidraw'), os.devnull] + PARAMS
    sys.path.insert(0, tools)
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(src, 'terrain.py', 'exec'), ns)
    sys.argv = argv
    import jih
    sys.path.remove(tools)
    while tools in sys.path: sys.path.remove(tools)
    assert os.path.dirname(jih.__file__) == tools
    return ns, ns['SOUTH'], jih
def plan(name):
    d = json.load(open(os.path.join(ROOT, name) if not os.path.isabs(name) else name))
    return {e['id']: e for e in d['elements']}
def pts(e, sc=4.0):
    """points of an exported element in sketch units"""
    return [((e['x'] + p[0]) / sc, (e['y'] + p[1]) / sc) for p in e['points']]
V1, V2 = 'maps/svicov-plan-v1-jadro.excalidraw', 'maps/svicov-plan-v2-etapa1-2.excalidraw'
B1, B2 = ('work/001-potok-jih/baseline/' + v for v in (V1, V2))
