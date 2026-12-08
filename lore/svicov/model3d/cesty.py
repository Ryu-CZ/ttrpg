"""Tangenciální přímky a kružnicové oblouky, samostatný výškový profil."""
import math
import numpy as np
from shapely.geometry import LineString

class Cesta:
    def __init__(self, nodes, radius, z0, z1, ends_flat=0):
        self.parts=[]
        self.extra_grade=0.
        self.pulses={}
        self.radius=radius
        self.ends_flat=ends_flat
        start=0.
        nodes=np.asarray(nodes,dtype=float)
        self.first=nodes[0]
        self.last=nodes[-1]

        def add(a,b,center=None,angle=0.):
            nonlocal start
            length=np.linalg.norm(b-a) if center is None else abs(angle)*radius
            assert length>.001, (a,b)
            self.parts.append((start,start+length,a,b,center,angle))
            start+=length

        last=nodes[0]
        for a,b,c in zip(nodes,nodes[1:],nodes[2:]):
            u,v=b-a,c-b
            u,v=u/np.linalg.norm(u),v/np.linalg.norm(v)
            angle=math.atan2(u[0]*v[1]-u[1]*v[0],np.dot(u,v))
            d=radius*math.tan(abs(angle)/2)
            p,q=b-u*d,b+v*d
            if np.dot(p-last,u)<=0 or np.dot(c-q,v)<=0:
                raise ValueError(f'Oblouk R={radius} se nevejde v {b}: tečna {d:.2f} m.')
            add(last,p)
            add(p,q,p+np.array([-u[1],u[0]])*math.copysign(radius,angle),angle)
            last=q
        add(last,nodes[-1])
        self.length=start
        # Změna sklonu se odehrává na přímce, ne těsně v oblouku.
        self.arc_grade=.026
        fast=slow=0.
        for i,(s0,s1,a,b,c,h) in enumerate(self.parts):
            if c is not None:
                slow+=s1-s0
            else:
                p,q=self.knots(i)
                fast+=np.trapezoid(q,p)
                slow+=p[-1]-p[0]-np.trapezoid(q,p)
        self.linear_grade=(z1-z0-slow*self.arc_grade)/fast
        self.z0=z0

    def knots(self, i):
        s0,s1,*_=self.parts[i]
        start=self.ends_flat if i==0 else 0
        length=s1-s0
        if length-start<.775*self.radius and 0<i<len(self.parts)-1:
            return np.array([start,length]),np.zeros(2)
        r=min(3.,(length-start)*.40)
        return (np.array([start,start+r,length-r,length]),
                np.array([int(i==0),1,1,int(i==len(self.parts)-1)]))

    def short_grades(self, pulses, base, z1):
        """Krátké strmější přímky s lineárními přechody, beze změny oblouků."""
        self.pulses=pulses
        self.linear_grade=base
        self.extra_grade=1.
        length=sum(b-a-4 for windows in pulses.values() for a,b in windows)
        self.extra_grade+=(z1-self.samples()[-1,3])/length

    def samples(self, step=.45):
        rows=[]
        z=self.z0
        for i,(s0,s1,a,b,o,t) in enumerate(self.parts):
            length=s1-s0
            stations=np.linspace(0,length,math.ceil(length/step)+1)
            if o is None:
                knots,weight=self.knots(i)
                stations=np.unique(np.r_[stations,knots])
                windows=self.pulses.get(i,())
                for lo,hi in windows:
                    stations=np.unique(np.r_[stations,lo,lo+4,hi-4,hi])
                grade=self.arc_grade+(self.linear_grade-self.arc_grade)*np.interp(stations,knots,weight)
                for lo,hi in windows:
                    grade+=self.extra_grade*np.interp(stations,[lo,lo+4,hi-4,hi],[0,1,1,0])
                grades=np.r_[0,np.cumsum(np.diff(np.maximum(stations,knots[0]))*(grade[1:]+grade[:-1])/2)]
                xy=a+(b-a)*stations[:,None]/length
            else:
                theta=math.atan2(*(a-o)[::-1])+t*stations/length
                xy=o+self.radius*np.stack((np.cos(theta),np.sin(theta)),axis=1)
                grades=self.arc_grade*stations
            rows.extend(np.column_stack((s0+stations,xy,z+grades))[:-1])
            z+=grades[-1]
        rows.append((self.length,*self.last,z))
        return np.asarray(rows)

    def geometry(self):
        return LineString(self.samples()[:,1:3])
