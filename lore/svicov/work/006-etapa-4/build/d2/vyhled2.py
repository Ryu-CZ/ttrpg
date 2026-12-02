import math, sys
sys.path.insert(0, ".")
from profil import profile
M=.12
A=(199.5,-281.5);B=(232.5,-243.2); L=math.dist(A,B);u=((B[0]-A[0])/L,(B[1]-A[1])/L);n=(u[1],-u[0])
W=0.96; FOOT=1.89   # od vnitřního líce: vnější líc koruny, vnější pata
def terrain(t, ext=True):
    P=(A[0]+(B[0]-A[0])*t, A[1]+(B[1]-A[1])*t)
    pr=[]
    for d,z in profile(P,n):
        if not pr or d*M>pr[-1][0]+1e-6: pr.append((d*M,z))
    if ext:   # za posledním vrstevnicí pokračuje sklon posledních dvou (odhad)
        (x1,z1),(x2,z2)=pr[-3],pr[-1]; s=(z2-z1)/(x2-x1)
        pr.append((x2+(-19-z2)/s, -19.0))
    return pr
def zat(pr,x):
    for (x0,z0),(x1,z1) in zip(pr,pr[1:]):
        if x0<=x<=x1: return z0+(z1-z0)*(x-x0)/(x1-x0)
    return None
def visible(pr, ho, eye=8.6, setback=0.3):
    """nejbližší viditelný bod terénu od vnější paty: [m od paty], nebo None; paprsek z oka přes hranu (vnější líc koruny, +7+ho)."""
    e=W+setback; m=(eye-(7+ho))/e
    x=W
    while x<pr[-1][0]:
        if x>=FOOT and 7+ho-m*(x-W) <= zat(pr,x)+1e-9: return x-FOOT, 7+ho-m*(x-W)
        x+=0.01
    return None,None
if __name__=="__main__":
    for t in (0.4,0.62,0.8):
        pr=terrain(t); print("t",t,"z u paty", round(zat(pr,FOOT),2))
        for ho in (0,0.15,0.3,0.45,0.6,0.9):
            d,z=visible(pr,ho); print("  ho",ho,"→", None if d is None else (round(d,2), round(z,2)))
