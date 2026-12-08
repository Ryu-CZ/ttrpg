"""Společné operace pro vozovku, mostovky a opěry v metrech."""

def offsets(rows,half):
    v=rows[:,1:3]
    d=np.gradient(v,axis=0)
    d=np.stack((-d[:,1],d[:,0]),axis=1)/np.linalg.norm(d,axis=1)[:,None]
    return np.array([v+d*np.asarray(half)[...,None],v-d*np.asarray(half)[...,None]])

def nearest_grid(rows, reach):
    """Spojitá kilometráž z nejbližšího bodu úseku, jen uvnitř pásu."""
    dist=np.full(Z.shape,np.inf)
    ht=np.zeros_like(Z)
    sta=np.zeros_like(Z)
    for (s,x,y,z),(t,u,v,w) in zip(rows,rows[1:]):
        if abs(x-u)+abs(y-v)<1e-8:
            continue
        i,j=xs.searchsorted([min(x,u)-reach,max(x,u)+reach])
        k,l=ys.searchsorted([min(y,v)-reach,max(y,v)+reach])
        if i==j or k==l:
            continue
        section=np.s_[k:l,i:j]
        ex,ey=X[section]-x,Y[section]-y
        abx,aby=u-x,v-y
        f=np.clip((ex*abx+ey*aby)/(abx*abx+aby*aby),0,1)
        dd=(ex-f*abx)**2+(ey-f*aby)**2
        ok=dd<dist[section]
        dist[section][ok]=dd[ok]
        ht[section][ok]=(z+f*(w-z))[ok]
        sta[section][ok]=(s+f*(t-s))[ok]
    return np.sqrt(dist),ht,sta

def grade_bed(rows, half, feather, core_buffer=0, cap=False):
    d,hz,s=nearest_grid(rows,half+feather+.1)
    w=1-ease((d-half)/feather)
    if core_buffer:
        w*=ease(C/core_buffer)
    if cap:
        hz=np.minimum(hz,Z)
    Z[:]+=w*(hz-Z)
    return d

def draw_solid(group,name,geom,lo,hi,kind='zdivo'):
    from shapely.affinity import scale
    def conv(v):
        return (lambda x,y:float(v(x*U,-y*U))) if callable(v) else v
    solid(group,name,scale(geom,1/U,-1/U,origin=(0,0)),conv(lo),conv(hi),kind)

def prism(group,name,rows,half,thick,kind):
    """Spojitá mostovka s příčnými profily."""
    vv=offsets(rows,half).transpose(1,0,2).reshape(-1,2)
    zz=np.repeat(rows[:,3],2)
    nv=len(vv)
    vs=np.column_stack((vv,zz)).tolist()+np.column_stack((vv,zz-thick)).tolist()
    fs=[[i,i+1,i+3,i+2] for i in range(0,nv-2,2)]
    fs += [[v+nv for v in f[::-1]] for f in fs]
    rim=list(range(0,nv,2))+list(range(nv-1,0,-2))
    fs += [[i,j,j+nv,i+nv] for i,j in zip(rim,rim[1:]+rim[:1])]
    mesh_m(group,name,kind,vs,fs)

def sample(rows,s):
    return np.array([np.interp(s,rows[:,0],rows[:,i]) for i in range(4)])

def parapets(group,rows,half,last_gap=0):
    for k,path in enumerate(offsets(rows,half)):
        rail=np.column_stack((rows[:,0],path,rows[:,3]+.96))
        rail=rail[rail[:,0]<=rows[-1,0]-last_gap]
        prism(group,f'Madlo {k+1}',rail,.07,.12,'dřevo')
        for i,s in enumerate(np.linspace(rail[0,0],rail[-1,0],max(3,round((rail[-1,0]-rail[0,0])/2)))):
            q=sample(rail,s)
            draw_solid(group,f'Sloupek {k+1}.{i+1}',Point(*q[1:3]).buffer(.09,quad_segs=1),
                       q[-1]-.99,q[-1]-.04,'dřevo')

