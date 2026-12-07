"""Nezávislé svědky polohy a kót ze schváleného souboru v4, nikoli z vysky.py."""
import re
from collections import Counter

# Revidovaný inventář odpovídající tomuto vydání modelu. Při vědomé
# změně geometrie se referenční inventář upravuje odděleně od sestavení.
reference=json.loads(Path('referencni-sit.json').read_text())

def check(label, good, detail=''):
    global failed
    checks.append(('OK ' if good else 'CHYBA ')+label+(f': {detail}' if detail else ''))
    failed |= not good

got=Counter((g,n,k) for g,n,k,_,_ in meshes)
want=Counter(map(tuple,reference['objekty']))
for key,diff in [('neočekávané objekty',got-want),('chybějící objekty',want-got)]:
    names=[k[1] for k in diff]
    detail=', '.join(names[:8])+(f' (+{len(names)-8} dalších)' if len(names)>8 else '')
    check(key,not diff,detail or f'{sum(got.values())} sítí')
mesh_names = {m[1] for m in meshes}
def matching(name):
    return [m for m in meshes if m[1] == name or m[1].startswith(name+' – pás ')]

def projection(selected):
    polys=[]
    for _,_,_,coords,faces in selected:
        for face_idx in faces:
            p=Polygon([coords[i][:2] for i in face_idx])
            if p.area>1e-10:
                polys.append(p.buffer(0) if not p.is_valid else p)
    return unary_union(polys)

def from_plan(id):
    return Polygon(canonical_xy(id)).buffer(0)

def ids(prefix):
    return sorted(i for i,e in elements.items() if i.startswith(prefix) and e.get('points'))

def plan_witness(label, refs, selected, exact=False):
    """Je-li zakreslený jen výřez stejné hmoty, měří pokrytí svědka, ne celý vnější obrys."""
    want=unary_union([from_plan(i) for i in refs])
    got=projection(selected)
    if not got.area or not want.area:
        check('půdorys '+label, False, 'chybí síť / podklad')
        return
    local=got if exact else got.intersection(want.buffer(.2))
    overlap=want.intersection(local).area/want.union(local).area
    # Husté vzorkování v4 obvodu proti hotové ploše. Při shodném výřezu i opačný směr.
    delta=(got.boundary.hausdorff_distance(want.boundary) if exact else
           max(got.distance(Point(p)) for g in parts(want)
               for p in list(g.exterior.segmentize(.06).coords)))
    check('půdorys '+label, delta<=.2, f'IoU {overlap:.5f}; Δmax {delta:.4f} m ({refs[0]}; '+('celý obrys)' if exact else 'svědek líce)'))

# Závazné samostatné prvky. Přidání nebo spojení pásů nemění pravidlo výběru.
for names in [
    ('Skalní ostroh a údolí','Řeka','Mostovka','Koruna hradeb jádra','Příkos od terénu po svislý líc',
     'Opěrná zeď předhradí','Nízká zeď k bráně','Románský plášť','Stanová střecha'),
    ('Plášť sálu','Ustoupené patro','Sedlová střecha patra','Osmiboká věžička','Střecha věžičky',
     'Podloubí a dvorní průčelí','Zadní stěna','Pultová střecha'),
    ('Obvod hlavní lodi','Přístavek','Střecha Rychty','Pult přístavku','Lávka k věži',
     'Přízemní stěny kuchyně a skladu','Dvorní průčelí patra','Zadní zeď patra','Pult kuchyně a vjezdu',
     'Dílna – dvorní stěna','Pult dílny','Nadezdění T1'),
    ('Brána dole – ostění','Byt strážce – horní plášť','Stáje a schodišťová přístavba',
     'Sýpka','Horní plášť čítárny','Dolní plášť čítárny','Požární zeď','Kamenná obruba',
     'Stojka rumpálu l','Stojka rumpálu p','Hřídel rumpálu')
]:
    for name in names:
        if name not in mesh_names:
            check('povinný objekt '+name,False)
check('povinné střechy', all(any(m[0]==g and m[2]=='střecha' for m in meshes)
                           for g in ('Věž T1','Vnější brána','Stáje','Čítárna')))

plan_witness('hradby – severovýchodní blok',['zdivo-lic-1-0'],
             [m for m in meshes if m[0]=='Hradby' and m[2]=='zdivo'])
plan_witness('zahradní zeď',['zdivo-vstup-lic-0-0'],matching('Nízká zeď k bráně'),exact=True)
plan_witness('opěrná zeď',['zdivo-operna-lic-2-0'],matching('Opěrná zeď předhradí'))
plan_witness('věž – vnitřní líc',['zdivo-lic-2-1'],matching('Románský plášť')+matching('Příkos věže'))
plan_witness('knihovna',ids('etapa2-knihovna-lic-')[:7],matching('Plášť sálu'))
plan_witness('věžička',ids('etapa2-knihovna-lic-')[7:],matching('Osmiboká věžička'))
plan_witness('SZ opěry',ids('etapa3-szk-pilire-lic-'),
             [m for m in meshes if m[0]=='Severozápadní křídlo' and m[2]=='zdivo'])
plan_witness('Rychta',ids('etapa3-prijimna-lic-'),matching('Obvod hlavní lodi')+matching('Přístavek'))
plan_witness('kuchyně a sklad',ids('etapa3-kuchyne-lic-')+ids('etapa3-sklad-lic-'),
             matching('Přízemní stěny kuchyně a skladu'))
plan_witness('dílna',ids('etapa3-dilna-lic-'),matching('Dílna – dvorní stěna'))
# Panel 4.3: čtyři pixely na jednotku a známá poloha rámu vůči hlavnímu plánu.
t1_frame=frame('e4-t1-frame')
t1_expected=unary_union([Polygon([((x-t1_frame[0])/4*U+90*U,-((y-t1_frame[1])/4-400)*U)
                                 for x,y in point2(elements[i])]) for i in ids('e4-t1-zed-')]).buffer(0)
t1_got=projection(matching('Nadezdění T1'))
check('půdorys T1',bool(t1_got.area) and t1_got.buffer(.2).covers(t1_expected),
      f'pokrytí v4 {t1_expected.intersection(t1_got).area/t1_expected.area:.1%}')
plan_witness('vnější brána',ids('zdivo-brana-lic-'),matching('Brána dole – ostění'),exact=True)
plan_witness('stáje',ids('zdivo-staje-lic-'),matching('Stáje a schodišťová přístavba'))
plan_witness('čítárna – požární zeď',ids('e4b-pozarni-zed-lic-'),matching('Požární zeď'),exact=True)

# 4.5: okna a hrázděný líc zakládají polohové svědky pro horní objemy,
# u nichž hlavní plán zachycuje jen spodní zdivo. Nejde o úplné obrysy.
def bailey_witness(label, refs, group, name):
    anchor='e4c-b-cesta'
    tx,ty=[i-4*j for i,j in zip(point2(elements[anchor])[0],raw_lines[anchor][0])]
    def xy(id):
        return [((x-tx)/4*U-src('E4C_DX')['b']*U,-((y-ty)/4-src('E4C_DY'))*U)
                for x,y in point2(elements[id])]
    got=projection([m for m in meshes if m[0]==group and m[1]==name])
    err=max((got.distance(Point(p)) for id in refs for p in xy(id)),default=float('inf')) if got.area else float('inf')
    check('půdorys '+label,err<=.20,f'Δmax {err:.4f} m na výkrese 4.5')
bailey_witness('sýpka',['e4c-b-hr-s2-hrazda-0','e4c-b-hr-s1-hrazda-0'],'Stáje','Pult nad sýpkou – krytina')
bailey_witness('čítárna',['e4c-b-hr-c-hrazda-0','e4c-b-hr-c0-hrazda-0'],'Čítárna','Pult nad čítárnou – krytina')
def exact_foot(label,name,want):
    got=projection(matching(name))
    delta=got.boundary.hausdorff_distance(want.boundary)
    check('půdorys '+label, got.area and delta<=.2,
          f'IoU {got.intersection(want).area/got.union(want).area:.5f}; Δmax {delta:.4f} m')
exact_foot('mostovka','Mostovka',Polygon(canonical_xy('e0-most-hrana-l')+canonical_xy('e0-most-hrana-p')[::-1]))
exact_foot('studna','Kamenná obruba',from_plan('etapa0-studna-lic-0-0').difference(from_plan('etapa0-studna-lic-0-1')))

def cote(id):
    return float(re.search(r'[−+\-]\d+(?:[,.]\d+)?',elements[id]['text'])[0].replace('−','-').replace(',','.'))
def drawing_z(view,id,selector):
    p=panels[view]
    return (p['sheet0'][1]-selector(y for x,y in point2(elements[id])))/p['ppm']
def compare_height(label,name,expected,selector=max):
    z=[p[2] for m in matching(name) for p in m[3]]
    if z:
        got=selector(z)
        check('kóta '+label,abs(got-expected)<=.10+1e-6,f'síť {got:+.3f} / v4 {expected:+.3f} m')
    else:
        check('kóta '+label,False,'chybí síť')
for label,name,id,selector in [
    ('koruna hradby','Koruna hradeb jádra','r-kota-t2',max),
    ('koruna věže','Románský plášť','t-kota-t5',max),
    ('okap věže','Stanová střecha','t-kota-t6',min),
    ('špice věže','Stanová střecha','t-kota-t7',max),
    ('hřeben knihovny','Sedlová střecha patra','c-kota-t-hreben',max),
    ('okap knihovny','Sedlová střecha patra','c-kota-t-okap',min),
    ('vrchol věžičky','Střecha věžičky','w-kota-t11',max),
    ('horní hrana SZ','Pultová střecha','w-kota-t10',max),
    ('hřeben Rychty','Střecha Rychty','y-kota-t5',max),
    ('hrana přístavku','Pult přístavku','y-kota-t2',max),
    ('koruna T1','Nadezdění T1','e4-t1-sec-kota-text-koruna',max),
]:
    # U krytiny s pevnou tloušťkou dolní kótu reprezentuje horní líc (kde je relevantní).
    compare_height(label,name,cote(id),selector)
compare_height('východní hřbet','Pult kuchyně a vjezdu',cote('e4-pohled-dvur-roof-t'))
for name,expected in reference['střechy'].items():
    pts=[p for m in matching(name) for p in m[3]]
    bounds=[fn(p[i] for p in pts) for fn in (min,max) for i in range(2)] if pts else []
    error=max((abs(a-b) for a,b in zip(bounds,expected)),default=float('inf'))
    check('poloha střechy '+name,error<=.15,f'Δmax mezí XY {error:.3f} m')
check('kóta špice T1',any(abs(p[2]-cote('e4-t1-sec-kota-text-vrchol'))<=.10
                     for g,_,k,vs,_ in meshes if g=='Věž T1' and k=='střecha' for p in vs))
for m,roof_id in [('Pult nad branou','brana'),('Pult nad sýpkou','sklad'),('Pult nad čítárnou','sever')]:
    # Horní bod a okap krytiny čteme z obrysu M. Tloušťka 0,15 m je pod okapem.
    id='e4-pohled-predhradi-pult-'+roof_id
    compare_height('horní hrana '+m,m+' – krytina',drawing_z('M',id,min))
    compare_height('okap '+m,m+' – krytina',drawing_z('M',id,max)-.15,min)

# Podklady pro prostorové kontroly: maximální překrytí na skutečných půdorysech sítí.
def overlap(label,a,b,limit=.006):
    area=projection(a).intersection(projection(b)).area
    check('průnik '+label,area<=limit,f'{area:.4f} m² v průmětu')
overlap('hradba × dřík věže',matching('Koruna hradeb jádra'),matching('Románský plášť'))
overlap('cimbuří × plášť knihovny',[m for m in meshes if m[1].startswith('Cimbuří ')],matching('Plášť sálu'))

# Výškové pokrytí střech proti objemu obvodových stěn. Čte pouze hotové sítě.
for wall,top in [('Dvorní průčelí patra','Pult kuchyně a vjezdu'),('Dílna – dvorní stěna','Pult dílny'),
                 ('Byt strážce – horní plášť','Pult nad branou – krytina'),
                 ('Sýpka','Pult nad sýpkou – krytina'),('Horní plášť čítárny','Pult nad čítárnou – krytina')]:
    a,b=projection(matching(wall)),projection(matching(top))
    cover=a.intersection(b.buffer(.12)).area/max(a.area,.001)
    check('pokrytí '+top,cover>.80,f'{cover:.1%} pláště pod krytinou')

exec(Path('kontrola_krytiny.py').read_text())
