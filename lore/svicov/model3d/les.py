"""Výsev korun po stanovištích; všechny prototypy jsou sdílené."""
tx,ty=np.meshgrid(np.arange(-249,350,3.4),np.arange(-299,300,3.4))
tx=tx.ravel()+rng.uniform(-1.53,1.53,tx.size)
ty=ty.ravel()+rng.uniform(-1.53,1.53,ty.size)
if rock_revision:
    lx,ly=np.meshgrid(np.arange(-47,-5,1.31),np.arange(-48,49,1.31))
    tx=np.r_[tx,lx.ravel()+rng.uniform(-.63,.63,lx.size)]
    ty=np.r_[ty,ly.ravel()+rng.uniform(-.63,.63,ly.size)]
co,wa=footprints(tx,ty)
rd,rs,rb=project(tx,ty,river)
pd,ps,_=project(tx,ty,brook)
tz=ground_m(tx,ty)
grade=np.hypot((ground_m(tx+.9,ty)-ground_m(tx-.9,ty))/1.8,
               (ground_m(tx,ty+.9)-ground_m(tx,ty-.9))/1.8)
ma=roadpoly.union(corridor(upper,1.55)).union(box(147,-181,153,-144))
fromroad=distance(points(tx,ty),ma)
forest=.83+.34*noise(tx,ty,36,6)+.33*noise(tx,ty,12,7)
# Na široké terase zůstává otevřená plocha/pole, ne nová vesnice.
terrace=(rb<0)&(ty<-171)&(rd>19)&(rd<136)&(tz<-72)
forest*=np.where(terrace,.09,1.)
forest*=1-.71*ease((grade-.69)/.55)
size=rng.uniform(.69,1.27,len(tx))*(.62+.38*ease((rd-8)/18))*(1-.37*ease((grade-.5)/.65))
mask=(tx>-249.8)&(tx<349.8)&(ty>-299.8)&(ty<299.8)&(co>4.7)&(wa>2.3)&(
      fromroad>1.5+size)&(rd>river_width(rs)/2+1.6)&(pd>brook_width(ps)/2+1.2)&(
      grade<1.10)&(rng.random(len(tx))<forest)
if rock_revision:
    cliffside=(tx<4)&(ty>-100)&(ty<52)
    mask&=~(cliffside&(grade>.83)&(noise(tx,ty,8,2)<-.28))
    ledge=cliffside&(co>2.8)&(wa>2.8)&(grade<.82)&(rd>river_width(rs)/2+1.7)&(fromroad>2.7)
    mask|=ledge&(noise(tx,ty,9,4)>-.47)
    ramp_brow=(tx>38)&(tx<82)&(ty>-13)&(ty<40)&(co>4.7)&(wa>2.8)&(grade<1.38)&(fromroad>3.1)
    mask|=ramp_brow&(noise(tx,ty,7,5)>-.53)
    openings=(tx>-6)&(tx<58)&(ty<-5)&(ty>-91)&(noise(tx+ty*.25,ty,7,6)>-.16)
    mask&=~(openings&(grade>.49))
color=rng.integers(0,4,len(tx))
pine=(rng.random(len(tx))<(.27+.28*ease((tz+63)/118)))
var=color+4*pine
krajina['les']=np.column_stack((tx[mask],ty[mask],tz[mask],size[mask],
                                rng.uniform(0,math.tau,int(mask.sum())),var[mask])).round(5).tolist()
checks.append(f'OK výsev lesa: {int(mask.sum())} instancí, min. odstup od říční osy mimo břeh, '
              f'max. sklon stanoviště {np.max(grade[mask]):.3f}, kořen v povrchu sítě')
