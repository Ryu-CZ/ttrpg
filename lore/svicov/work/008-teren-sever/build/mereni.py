"""Kontrola mřížky, normál K05/K06 a zaoblení na severozápadním zlomu."""
import ast
from contextlib import redirect_stdout
import io
with redirect_stdout(io.StringIO()):
    from diagnoza import *

from shapely import contains_xy
from shapely.geometry import Polygon
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here/"generator"))
import kopec
import sever

updated = np.load(Path(sys.argv[1]) if len(sys.argv)>1 else here/"mrizka-008.npy")
delta = updated-grid
X,Y = np.meshgrid(np.arange(-230,431,2.),np.arange(-460,501,2.))
x0,x1,y0,y1=sever.BOUNDS
inside=(X>x0)&(X<x1)&(Y>y0)&(Y<y1)
areas = {getattr(node.targets[0],"id",None):Polygon(ast.literal_eval(node.value))
         for node in ast.parse((ROOT/"maps/nastroje/terrain.py").read_text()).body
         if isinstance(node,ast.Assign) and getattr(node.targets[0],"id",None) in ("CORE","BAILEY","GARDEN")}
for k,area in (("mimo obálku 008", ~inside),
               ("jádro za patou", contains_xy(areas["CORE"].buffer(-2),X,Y)),
               ("předhradí", contains_xy(areas["BAILEY"],X,Y)),
               ("zahrada", contains_xy(areas["GARDEN"],X,Y))):
    print(f"{k}: max |Δ| {np.abs(delta[area]).max():.6f} m ({area.sum()} uzlů)")
    assert not np.any(delta[area])

cj = json.loads(raw.read_text())
for name,line,buffer in (("cesta vnitřní",cj["svicov_hill"]["road_ctl"],kopec.ROAD_BAND[1]),
                         ("cesta vnější",cj["svicov_south"]["road"],26),
                         ("koryto",cj["svicov_south"]["axis"],14)):
    area = contains_xy(LineString(line).buffer(buffer+2),X,Y)
    print(f"{name}, ochranný pás {buffer:g} j. + buňka: max |Δ| {np.abs(delta[area]).max():.6f} m")
    assert not np.any(delta[area])
_,center,_,r,_=next(p for p in kopec.PADS if "G1" in p[0])
d=np.hypot(X-center[0],Y-center[1])
print(f"G1: poloměr {r:g} j., nejbližší upravený uzel {d[delta != 0].min():.2f} j.")
assert not np.any(delta[d <= r+2])
idx = np.unravel_index(np.argmin(delta),delta.shape)
print(f"{np.count_nonzero(delta)} z {delta.size} uzlů změněno; max odkop "
      f"{-delta[idx]:.3f} m v ({X[idx]:.0f},{Y[idx]:.0f}) j.; navážka {delta.max():.3f} m.")
# Priority flood of a north-only window with fixed perimeter, compared before/after.
i0,i1,j0,j1=34,320,1,125
start=[(j,i) for j in range(j1-j0) for i in range(i1-i0)
       if i in (0,i1-i0-1) or j in (0,j1-j0-1)]
fills=[]
for field in (grid,updated):
    win=field[j0:j1,i0:i1]
    fills.append(np.asarray(kopec.Hill._flood(win.tolist(),start,0.))-win)
print(f"Nárůst bezodtokého zahloubení v severním okně: "
      f"{np.max(fills[1]-fills[0]):.6f} m; uzly s nárůstem nad 0,01 m: "
      f"{np.count_nonzero(fills[1]-fills[0]>.01)}.")

v3 = here/"odevzdani"/plan.name
old_lines=contours(plan,4)
new_lines=contours(v3,4) if v3.exists() else contours(here/"preview.excalidraw",4)
print()
print("| Úsek | Stan. [m] | z0 před → po | z5 před → po | První vrstevnice [m] před → po | Nejm. metrový spád [m/m] před → po | Plošina [m] před → po |")
print("|" + "---|"*7)
for name,ring,a,b in specs[4:6]:
    u=mer.unit(a,b)
    n=(-u[1],u[0])
    length=math.dist(a,b)*mer.SCALE
    count=math.ceil(length/3)
    for k in range(count):
        s=length*(k+.5)/count
        foot=mer.outside_foot(mer.plus(a,u,s/mer.SCALE),n,rim)
        at=lambda d: mer.plus(foot,n,d/mer.SCALE)
        profiles = [[height(at(k/20),f) for k in range(101)] for f in (grid,updated)]
        grades = [np.array(z[:81])-np.array(z[20:]) for z in profiles]
        def plateau(values):
            start=best=0
            for value in values:
                start=start+1 if abs(value)<.15 else 0
                best=max(best,start)
            return best/20
        ray = LineString([foot,at(10)])
        print(f"| {name} | {s:.2f} | {profiles[0][0]:.2f} → {profiles[1][0]:.2f} |"
              f" {profiles[0][-1]:.2f} → {profiles[1][-1]:.2f} | {first(ray,old_lines)} → {first(ray,new_lines)} |"
              f" {grades[0].min():.2f} → {grades[1].min():.2f} | {plateau(grades[0]):.2f} → {plateau(grades[1]):.2f} |")

# Hustší kontrola, aby 12 odevzdaných stanic nezakrylo mezilehlá místa.
print()
for name,ring,a,b in specs[4:6]:
    u=mer.unit(a,b)
    n=(-u[1],u[0])
    length=math.dist(a,b)*mer.SCALE
    slopes=[]
    for s in np.linspace(.15,length-.15,100):
        foot=mer.outside_foot(mer.plus(a,u,s/mer.SCALE),n,rim)
        z=np.array([height(mer.plus(foot,n,d/mer.SCALE),updated) for d in np.arange(0,5.001,.05)])
        slopes.append((z[:81]-z[20:]).min())
    print(f"{name}, 100 normál: minimum metrového spádu 0–5 m: {min(slopes):.4f} m/m")
    assert min(slopes)>=.5

# R z nevyhlazené mřížkové izolinie: stejný bisektor a ±0,75 m jako 007.
def radius(a,b,c):
    area2=abs((a[0]-b[0])*(c[1]-b[1])-(a[1]-b[1])*(c[0]-b[0]))
    return math.dist(a,b)*math.dist(b,c)*math.dist(a,c)/(2*area2)*mer.SCALE if area2>1e-10 else math.inf

def bend(field, text, k):
    global nx, ny, X0, Y0, D, grid
    nx, ny, X0, Y0, D = 331,481,-230,-460,2
    grid=field
    src = (ROOT/"maps/nastroje/terrain.py").read_text()
    exec(src[src.index("def contour("):src.index("def clip_split(")],globals())
    u=mer.unit(*specs[k][2:])
    v=mer.unit(*specs[k+1][2:])
    n=mer.unit((0.,0.),(-u[1]-v[1],u[0]+v[0]))
    base=mer.outside_foot(specs[k][3],n,rim)
    ray=LineString([base,mer.plus(base,n,10/mer.SCALE)])
    print(text)
    for level in range(4,12):
        for pts in contour(level):
            line=LineString(pts)
            for hit in mer.points(line.intersection(ray)):
                st=line.project(hit)
                a,b,c=(line.interpolate(st+k/mer.SCALE).coords[0] for k in (-.75,0,.75))
                print(f"+{level}: {ray.project(hit)*mer.SCALE:.2f} m od paty; R {radius(a,b,c):.2f} m")

original = grid
for i in (4,5):
    key = f"{specs[i][0]}/{specs[i+1][0]}"
    bend(original, key+" před",i)
    bend(updated, key+" po",i)
