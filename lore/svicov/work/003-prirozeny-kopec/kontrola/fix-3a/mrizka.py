# usage: python3 mrizka.py <grid.pkl>   (about 4 min; runs terrain.py and saves its contour grid)
import sys, runpy, pickle, os, tempfile
OUTF = os.path.abspath(sys.argv[1]); S = tempfile.mkdtemp()
T = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../maps/nastroje'))
sys.path.insert(0, T); os.chdir(T); sys.dont_write_bytecode = True
sys.argv = ['terrain.py', '../svicov-tom-plan.excalidraw', S + '/teren-m.excalidraw'] + 't=0.6 gdrop=1.0 west=3 river=1 lmin=-7 kfar=0.2 kbank=0.4 south=1 hill=1'.split()
g = runpy.run_path(T + '/terrain.py', run_name='__main__')
pickle.dump({k: g[k] for k in ('grid', 'X0', 'Y0', 'D')}, open(OUTF, 'wb'))
print('GRID OK')
