"""Vnější skalní plášť V-A; souřadnice v metrech, stavba se zde nemění."""
rock_old=Z.copy()
west_axis=[(-38,-5),(-12,-10),(0,-14),(18,-18),(36,-10),(51,-9),(65,3)]
west_cut=profile(Y,west_axis)
run=west_cut-X
# Lavice mají v řezu 2–3 m a výška každé vrstvy se mírně vlní
# podél stěny. Anizotropie vede podél lavic, ne po celé spádnici.
bedding=.51*noise(Y,Y,11,2)+.18*noise(Y,Y,5,1)
narrow=1+.25*(1-ease(abs(Y-18)/13))
shift=run*narrow+bedding+.37*noise(Y+run*.85,Y+run,6,6)
strata=profile(shift,[(0,-4),(2,-5),(3.48,-11),(5.5,-11.2),(7,-17.4),
    (9.3,-17.6),(10.8,-23.7),(13,-24),(14.6,-30.3),(16.9,-30.7),
    (18.6,-37.4),(20.8,-37.7),(22.5,-44.1),(24.8,-44.5),
    (26.5,-51),(28.7,-51.4),(31,-62),(34,-66),(39,-82),(45,-88)])
chips=.81*noise(run*1.65,Y,4.9,4)+.38*noise(run*1.4,Y,2.9,5)
blend=ease(run/2.1)*ease((Y+33)/25)*(1-ease((Y-40)/24))
blend*=ease((shore-1)/4)*wet
Z+=(strata+chips-Z)*blend
# Pod čely spodních bloků se hromadí suť, oddělená od holé skály.
low=wet*ease((run-23)/9)*ease((shore-1)/5)*ease((Y+43)/28)*(1-ease((Y-43)/22))
Z+=low*(2.5*noise(run*1.2+Y*.41,Y,5.0,1)+.72*grain)
# Jižní výběžky: nepravidelně vylézají skrz les, přitom neprodlužují nádvoří.
for x,y,k,w,d in ((13,-12,7,5,8),(3,-24,9,6,9),(22,-23,7,4,9),(31,-33,9,5,12),
                  (26,-49,12,8,15),(49,-57,8,9,14),(46,-78,9,12,16),(15,-58,11,7,11)):
    patch=np.hypot((X-x+.26*(Y-y))/w,(Y-y)/d)
    Z+=k*(1-ease(patch))*ease((C-1.5)/2.4)

# Zvednout jen vnější prstenec koruny. Chybějící spoj v místě brány
# se uzavře pouze pro klasifikaci vnějšku, ne v geometrii hradu.
wall_axes=metric(unary_union([crown_foot,main,tower]))
closed=wall_axes.buffer(2).buffer(-2)
outline=max((Polygon(p.exterior) for p in parts(closed)),key=lambda p:p.area)
distwall=distance(points(X,Y),outline)
outside=~intersects_xy(outline,X,Y)
# Zachovat všechny uzly uvnitř obvodu a přesah triangulace u
# skutečného volného dvora. Vnější hrana hradeb patří do řezu skály.
inner=max((Polygon(r) for p in parts(closed) for r in p.interiors),key=lambda p:p.area)
court_lock=~outside|intersects_xy(inner.buffer(.35),X,Y)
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
target=np.minimum(cap-.16,1.40+1.55*noise(X,Y,3.8,7)+.62*noise(X,Y,1.7,8))
f=ease((distwall+.02)/.33)*(1-ease((distwall-.85)/2.0))
f*=outside&~near_access&~north_east&~garden&~prev_mask
# Mezi bloky ponechat úseky s původním ústupem zeminy.
gap_band=ease((noise(X+2,Y,7.5,6)-.065)/.30)
f*=1-.97*gap_band
backed_gap=outside&(distwall<=1.4)&~near_access&~north_east&~prev_mask&(X>0)&(Y>19)
Z+=(np.minimum(Z,rock_old+.45)-Z)*backed_gap*gap_band
Z+=np.maximum(0,target-1.82*np.maximum(0,distwall-.95)-Z)*f
Z-=np.maximum(0,Z-cap)*outside*(1-ease((distwall-1.5)/1.5))
Z[prev_mask]=np.minimum(Z[prev_mask],-3.10)
# Podél nízké zdi doplnit výchoz jen vně zastavěného předhradí.
pocket=ward_tip&~contains_xy(ward,X,Y)&~near_access
Z+=np.maximum(0,rock_old+1.10+.47*noise(X,Y,2.4,0)-Z)*pocket*(1-ease(wd/3.2))
del pi
