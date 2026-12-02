exec(open("/home/tomt/sandbox/ttrpg/lore/svicov/work/006-etapa-4/build/d1a/probe.py").read().split("r=lambda")[0])
x0,y0,d,rows=g["HILL"]["curtain_ground"]
print(x0,y0,d,len(rows[0]),len(rows), "x range",x0,x0+d*(len(rows[0])-1),"y range",y0,y0+d*(len(rows)-1))
import math
ch=g["curtain_height"]
ok=[]
for X in range(0,260,20):
    row=""
    for Y in range(-330,-40,25):
        try: row+=f"{ch((X,Y)):6.2f}"
        except AssertionError: row+="     ."
    print(X,row)
