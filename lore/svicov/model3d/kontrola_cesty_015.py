"""Kontroly trasy proti hotové triangulaci, nikoli jen návrhovému profilu."""

def verdict(name,ok,info):
    global failed
    checks.append(f'{"OK" if ok else "CHYBA"} 015 {name}: {info}')
    failed|=not ok

# Kontrola spojitosti zahrnuje most, přístup i obě brány.
path=LineString(np.vstack((deck_rows[:1,1:3],through[:,1:3])))
angles=[abs(math.degrees(p[-1])) for p in approach.parts+ramp.parts if p[-2] is not None]
sharp=[a for a in angles if a>=60.]
verdict('trasa bez křížení a smyčky',path.is_simple and len(sharp)<=2,
        f'{path.length:.2f} m od začátku mostu, z toho {rows1[-1,0]:.2f} m příjezd a '
        f'{rows2[-1,0]:.2f} m předhradí; +81,90 m; ostré obraty '+
        ' / '.join(f'{a:.1f}°' for a in sharp))
for name,rows in (('přístup',rows1),('předhradí',lower)):
    values=[]
    for a,b in zip(rows[:-1],rows[1:]):
        t=terrain_crossings(a[1:3],b[1:3])
        x,y=(a[i]+t*(b[i]-a[i]) for i in (1,2))
        d=np.hypot(np.diff(x),np.diff(y))
        z=ground_m(x,y)
        for run,rise,px,py in zip(d,np.diff(z),x,y):
            if run>1e-6:
                values.append((rise/run,run,px,py))
    grade,ds,px,py=np.array(values).T
    i=np.argmax(abs(grade))
    peak=abs(grade[i])
    over16=ds[grade>.1601].sum()
    band=ds[(grade>=.12)&(grade<=.1601)].sum()
    verdict(f'{name} – max sklon',peak<=.1801 and grade.min()>=-.005,
            f'{100*peak:.2f} % v ({px[i]:.2f}; {py[i]:.2f}), min. {100*grade.min():.2f} %; '
            f'12–16 % {band:.1f} m; nad 16 % {over16:.1f} m')
bridge_grade=(upper[-1,3]-upper[0,3])/(upper[-1,0]-upper[0,0])
step=max(abs(ground_m(r[1],r[2])-r[3]) for r in (rows1[0],rows1[-1],lower[-1]))
verdict('napojení mostovek a GM',step<=.055 and bridge_grade<=.18,
        f'výškový schod nejvýše {step:.3f} m; padací pole {100*bridge_grade:.2f} %')
vol=np.max(abs(Z-new_flank))
retaining=max(max(z-float(ground_m(x,y)) for x,y,z in v)
              for g,n,k,v,f in meshes if n.startswith(('Opěrná zeď předhradí','Nízká zeď k bráně','Opěra padacího pole')))
verdict('zemní práce a opěrky',vol<=6. and retaining<=6.,
        f'max. lokální výškový zásah vůči novému boku {vol:.2f} m; zdivo nad terénem {retaining:.2f} m')
actual={n:(g,n,k,v,f) for g,n,k,v,f in meshes if n in core_meshes}
court=float(np.max(abs(Z[court_lock]-reference_ground[court_lock])))
verdict('chráněné sítě jádra a nádvoří',actual==core_meshes and court<=1e-6,
        f'{len(actual)}/{len(core_meshes)} sítí; ΔZ nádvoří {court:.6f} m')
water_delta=float(np.max(abs(Z[keep_channel]-predchozi_teren[keep_channel])))
west_delta=float(np.max(abs(Z[keep_west&(distwall>1)]-predchozi_teren[keep_west&(distwall>1)])))
verdict('beze změny v korytech a západním srázu',max(water_delta,west_delta)<=1e-6,
        f'ΔZ {water_delta:.6f} / {west_delta:.6f} m; vlastní hrana paty do 1 m vyňata')
worst=(-math.inf,'',0.,0.)
for name in core_meshes.keys()&reference_beds.keys():
    v=np.asarray(actual[name][3])
    for a,b in reference_beds[name]:
        t=terrain_crossings(v[a],v[b])
        x,y,z=(v[a,i]+t*(v[b,i]-v[a,i]) for i in range(3))
        gaps=z-ground_m(x,y)
        i=int(gaps.argmax())
        worst=max(worst,(float(gaps[i]),name,float(x[i]),float(y[i])))
verdict('pata jádra',worst[0]<=.01,f'max. {worst[0]:+.3f} m ({worst[1]}; {worst[2]:.2f}; {worst[3]:.2f})')
obstacles=metric(unary_union([src('STAB'),src('GATEB'),src('E4B_WEST'),src('E4B_FIRE')]))
overlap=roadpoly.intersection(obstacles).area
verdict('průjezd předhradím',overlap<.005,f'průnik silnice se zdivem {overlap:.4f} m² v půdorysu')
floor_ok=set()
for _,name,_,verts,_ in meshes:
    if name in floors and set(round(z,5) for x,y,z in verts)=={round(floors[name]-.18,5),floors[name]}:
        floor_ok.add(name)
verdict('vodorovné podlahy předhradí',floor_ok==floors.keys(),
        ', '.join(f'{name.removeprefix("Vodorovná podlaha – ")} {level:+.2f} m'
                  for name,level in floors.items())+f'; práh vnější brány {gate_z:+.2f} m')
