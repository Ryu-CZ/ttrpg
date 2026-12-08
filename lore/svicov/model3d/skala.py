"""Vnější skalní plášť V-A; souřadnice v metrech, stavba se zde nemění."""
rock_old=Z.copy()
west_cut=np.interp(Y,[-24,0,18,36,64],[-6,-15,-19,-9,4])
run=west_cut-X
# Vrstvy mají vlastní čela a pásy ústupu. Posouvají se i s výškou
# a podél stěny se lámou v různých směrech.
seams=1.3*noise(X+.38*Y,Y,8,2)+.55*noise(X,Y,4.3,1)
strata=profile(run+seams,[(0,-2),(1.6,-4),(3.0,-10),(4.9,-11),
    (6.2,-17),(8.2,-18),(9.5,-25),(11.8,-26),(13.1,-33),
    (15.5,-34),(16.9,-41),(19.1,-42),(20.5,-49),(22.5,-50),
    (24.3,-57),(26.7,-58),(28.4,-65),(30.8,-66),(34,-75),(46,-88)])
ribs=(3.9*noise(X+.82*Y,Y-.55*X,4.5,4)+1.25*noise(X,Y,2.4,5))
blend=ease(run/2.6)*ease((Y+47)/27)*(1-ease((Y-38)/24))
blend*=ease((shore-1)/4)*wet
Z+=(strata+ribs-Z)*blend
# Dolní žebra se sbíhají do suti, ne do hladkého svahu.
low=wet*ease((run-13)/8)*ease((shore-1)/5)*ease((Y+49)/29)*(1-ease((Y-43)/22))
Z+=low*(3.25*noise(X*.60+Y*.51,Y-.43*X,3.8,1)+1.0*grain)
# Jižní výběžky: nepravidelně vylézají skrz les, přitom neprodlužují nádvoří.
for x,y,k,w,d in ((13,-12,7,5,8),(3,-24,9,6,9),(22,-23,7,4,9),(31,-33,9,5,12),
                  (26,-49,12,8,15),(49,-57,8,9,14),(46,-78,9,12,16),(15,-58,11,7,11)):
    patch=np.hypot((X-x+.26*(Y-y))/w,(Y-y)/d)
    Z+=k*(1-ease(patch))*ease((C-1.5)/2.4)

# Zvednout jen vnější prstenec koruny. Chybějící spoj v místě brány
# se uzavře pouze pro klasifikaci vnějšku, ne v geometrii hradu.
wall_axes=metric(unary_union([crown_foot,main,tower]))
outer=max(parts(wall_axes.buffer(1.05).buffer(-1.05)),key=lambda p:p.area)
outline=Polygon(outer.exterior)
distwall=distance(points(X,Y),outline)
outside=~contains_xy(outline,X,Y)
# Vnější pás pod arkýřem; nikoli sklep za vlastním lícem.
prev=metric(src('PREVET')).buffer(3.05)
prev_mask=contains_xy(prev,X,Y)&outside&(X<metric(src('PREVET')).centroid.x-.45)
pi=points(X,Y)
to_tower=distance(pi,metric(tower))
near_tower=to_tower<3.2
north_east=(X>22)&(Y>19)
garden=(X>14)&(Y<24)&(Y>8)&~north_east
ward_wall=metric(src('ENTR'))
wd=distance(pi,ward_wall)
ward_tip=(wd<3.2)&(Y<4)
near_access=contains_xy(metric(src('E4_GATES')).buffer(2.4),X,Y)
cap=np.where(X<0,1.5,2.)
cap=np.where(near_tower,np.minimum(cap,(h('věž příkos')+h('věž pata'))/2),cap)
cap=np.where(north_east,-1.4,cap)
cap=np.where(garden,np.minimum(rock_old,-.25),cap)
cap=np.where(prev_mask,-3.16,cap)
target=np.minimum(cap-.16,.93+1.64*noise(X,Y,3.8,7)+.62*noise(X,Y,1.7,8))
f=ease((distwall+.02)/.33)*(1-ease((distwall-.85)/2.0))
f*=outside&~near_access&~north_east&~garden&~prev_mask
Z+=np.maximum(0,target-1.82*np.maximum(0,distwall-.95)-Z)*f
Z-=np.maximum(0,Z-cap)*outside*(1-ease((distwall-1.5)/1.5))
Z[prev_mask]=np.minimum(Z[prev_mask],-3.10)
# Podél nízké zdi doplnit výchoz jen vně zastavěného předhradí.
pocket=ward_tip&~contains_xy(ward,X,Y)&~near_access
Z+=np.maximum(0,rock_old+1.10+.47*noise(X,Y,2.4,0)-Z)*pocket*(1-ease(wd/3.2))
del pi
