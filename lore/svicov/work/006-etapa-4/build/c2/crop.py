import re,sys,subprocess
src,out,x,y,w,h,z=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:8])
s=open(src).read()
s=re.sub(r'<svg[^>]*>',f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" width="{w*z}" height="{h*z}">',s,1)
open(out+'.svg','w').write(s)
subprocess.run(['rsvg-convert',out+'.svg','-o',out],check=True)
