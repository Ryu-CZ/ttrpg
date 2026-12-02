"""K7 výhled: nejbližší viditelný bod terénu od vnější paty zdi, shodnou metodou pro cimbuří v3 a okno T1.
Řez kolmo na zeď: x = vodorovně ven od vnějšího líce koruny (m), z = výška od ±0 (m). Terén z vrstevnic teren-c (profil.py)."""
import math, sys
sys.path.insert(0, ".")
from profil import profile
M = 0.12
def ground(prof, foot_x):
    pts = [(0.0, prof[0][1])] + [(d * M, z) for d, z in prof]
    def z(x):
        if x <= pts[0][0]: return pts[0][1]
        for (x0, z0), (x1, z1) in zip(pts, pts[1:]):
            if x0 <= x <= x1: return z0 + (z1 - z0) * (x - x0) / (x1 - x0)
        return None
    return z, pts
def seen(prof, eye_h, setback, lim_x, lim_z, foot_x):
    """Oko ve vzdálenosti setback před limitní hranou (lim_x = 0 je vnější líc koruny)."""
    ex, ez = lim_x - setback, eye_h
    m = (ez - lim_z) / setback                      # klesání na metr
    z, pts = ground(prof, foot_x)
    x = lim_x
    while x < pts[-1][0]:
        line = lim_z - m * (x - lim_x)
        gz = z(x)
        if gz is not None and line <= gz + 1e-9 and x >= foot_x:
            return x - foot_x, x, line
        x += 0.01
    return None, None, None
if __name__ == "__main__":
    A=(199.5,-281.5);B=(232.5,-243.2); P=((A[0]+B[0])/2,(A[1]+B[1])/2)
    L=math.dist(A,B);u=((B[0]-A[0])/L,(B[1]-A[1])/L);n=(u[1],-u[0])
    prof = profile(P, n)
    print("profil (m od vnitřního líce, z):", [(round(d*M,2), round(z,1)) for d, z in prof])
