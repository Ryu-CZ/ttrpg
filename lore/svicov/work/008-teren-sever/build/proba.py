import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    from diagnoza import *
sys.path.insert(0,str(ROOT/"maps/nastroje"))
import kopec
import sever
X,Y=np.meshgrid(np.arange(-230,431,2),np.arange(-460,501,2))
new=grid.copy()
axis=LineString(json.loads(raw.read_text())["svicov_south"]["axis"])
river=lambda p: axis.distance(Point(p))
for j,i in zip(*np.where((X>=-170)&(X<405)&(Y<-237))):
    new[j,i]=sever.grade(grid[j,i],(X[j,i],Y[j,i]),*kopec.FOOT_NW,kopec.NW_AXIS,kopec.frame,river,lambda p: False)
np.save(Path(__file__).with_name("mrizka-pokus.npy"), new)
mask=new!=grid
print(mask.sum(),(X[mask].min(),X[mask].max(),Y[mask].min(),Y[mask].max()),np.min(new-grid))
for name,ring,a,b in specs[4:6]:
    t=mer.unit(a,b)
    n=(-t[1],t[0])
    length=math.dist(a,b)*mer.SCALE
    count=math.ceil(length/3)
    for k in range(count):
        s=length*(k+.5)/count
        foot=mer.outside_foot(mer.plus(a,t,s/mer.SCALE),n,rim)
        z=np.array([height(mer.plus(foot,n,d/mer.SCALE),new) for d in np.arange(0,8.01,.05)])
        old=height(foot)
        cross=np.where(np.floor(z)!=np.floor(z[0]))[0]
        print(name,round(s,2), 'toe',round(z[0],2), 'delta',round(z[0]-old,2), 'mingrade',round(min(z[:81]-z[20:101]),2),'first',cross[0]/20 if len(cross) else '—', z[0:101:20].round(2))
