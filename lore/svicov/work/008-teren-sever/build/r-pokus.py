import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
 from diagnoza import *
sys.path.insert(0,str(ROOT/"maps/nastroje"))
import kopec,sever
from shapely import contains_xy
source=(ROOT/"maps/nastroje/terrain.py").read_text()
exec(source[source.index("def contour("):source.index("def clip_split(")])
base_grid=grid
axis=LineString(json.loads(raw.read_text())["svicov_south"]["axis"])
river=lambda p: axis.distance(Point(p))
orig=Path(sever.__file__).read_text()
X0,Y0,D,nx,ny=-80,-400,2,165,83
for rad in (2.9,3.,3.05,3.10,3.15,3.2,3.3,3.4):
 env={}
 exec(orig.replace(".38)", ".38+"+str(rad-.38)+"*ease(west,-7,0))"),env)
 g=env["grade"]
 grid=[[g(height((x,y),base_grid),(x,y),*kopec.FOOT_NW,kopec.NW_AXIS,kopec.frame,river,lambda p: False)
        for x in range(X0,X0+nx*D,D)] for y in range(Y0,Y0+ny*D,D)]
 print("k",rad,end=": ")
 for k in (4,5):
  u=mer.unit(*specs[k][2:])
  v=mer.unit(*specs[k+1][2:])
  n=mer.unit((0.,0.),(-u[1]-v[1],u[0]+v[0]))
  base=mer.outside_foot(specs[k][3],n,rim)
  ray=LineString([base,mer.plus(base,n,6/mer.SCALE)])
  for level in range(4,11):
   for pts in contour(level):
    line=LineString(pts)
    for hit in mer.points(line.intersection(ray)):
     st=line.project(hit)
     a,b,c=(line.interpolate(st+k/mer.SCALE).coords[0] for k in (-.75,0,.75))
     area2=abs((a[0]-b[0])*(c[1]-b[1])-(a[1]-b[1])*(c[0]-b[0]))
     R=math.dist(a,b)*math.dist(b,c)*math.dist(a,c)/(2*area2)*mer.SCALE if area2>1e-10 else math.inf
     print(f"{k}/{level} {R:.2f}",end=" ")
 print()
