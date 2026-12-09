"""016: souhrn výsledku hledani_trasy.py (délka, obraty >120°/40 m, max. násyp a výkop na ose). python souhrn_variant.py varianty/X.json"""
import json,sys,math,numpy as np
r=json.load(open(sys.argv[1]))
if not r['nalezeno']: print('NENALEZENO',r); sys.exit()
P=np.array(r['body']); s=np.r_[0,np.cumsum(np.hypot(*np.diff(P[:,:2],axis=0).T))]
h=np.degrees(np.arctan2(*np.diff(P[:,:2],axis=0).T[::-1]))
# obraty: změna směru >120° v okně 40 m
turns=[];i=0
while i<len(h):
    for j in range(i+1,len(h)):
        if s[j]-s[i]>40: break
        dd=abs(((h[j]-h[i]+180)%360)-180)
        if dd>120: turns.append((round(P[j,0]),round(P[j,1]),round(P[j,2],1))); i=j; break
    i+=1
e=P[:,2]-P[:,3]
print(f"mostovka {r['mostovka']} T {r.get('T')} delka {s[-1]:.0f} m, obratu {len(turns)} {turns}, nasyp max {e.max():.1f}, vykop max {-e.min():.1f}, start {P[0,:3]}")
print(' lomy:',[tuple(np.round(P[k,:3],1)) for k in range(0,len(P),6)])
