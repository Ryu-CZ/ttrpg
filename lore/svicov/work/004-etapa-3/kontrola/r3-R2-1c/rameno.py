"""R2-1c: variant D, courtyard door outside the landing, threshold 0. Reuses ../r3-R2-1b/vypocet.py (its model and limits)."""
import contextlib, io, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, '../r3-R2-1b/vypocet.py'), encoding='utf-8').read()
V = {}
exec(src.split("print('A) zadani mastera")[0], V)
A = math.degrees(math.asin(0.45 / (10.5 * 0.12)))                   # half angle of a 0.9 m door
cnt = ok_all = ok_head = 0; best = (-9, None)
for th in (177.0, 178.0, 179.0, 180.0, 181.0):                      # the only centres with a free way into the courtyard
    V['DOOR0'], V['DOOR1'] = th - A, th + A
    for start in (th + A, th - A):
        for k in (1, 2):
            sw = (334 - start) % 360 + 360 * k
            for n in range(17, 61):
                good = V['check'](start, sw, n, entry=(th - A, th + A), lintel=2.1); cnt += 1
                ok_all += good
                head = V['check'].head
                V['check'](start, sw, n, entry=(th - A, th + A), lintel=0.0); ok_head += V['check'].head >= 2.0 - 1e-9
                best = max(best, (round(V['check'].head, 2), (th, round(start, 1), round(sw), n)))
print(f'kombinaci {cnt}: vyhovuje vse {ok_all} | jen podchozi vyska (bez nadprazi) {ok_head} | nejlepsi vyska {best}')
print('uhlova mezera mezi koncem podesty (156) a hranou dveri: stred 177 -> %.1f deg, stred 181 -> %.1f deg' % (177 - A - 156, 181 - A - 156))
need = 2.1 + 0.2 - (3.6 - 2.0)
print(f'v te mezere musi rameno stoupnout z nejvys +1,6 na nejmene +2,3 = {need:.1f} m; pri stupni 0,23 m a naslapu 0,22 m je k tomu potreba '
      f'nejmene {math.ceil(need / 0.23)} stoupani = asi {(math.ceil(need / 0.23) - 1) * math.degrees(0.22 / 0.732):.0f} deg')
print('nadprazi, pri kterem by podminky u dveri nekolidovaly: nejvys +%.1f' % (3.6 - 2.0 - 0.2))
for th in (177.0, 181.0):
    for k in (1, 2):
        sw = (334 - (th + A)) % 360 + 360 * k
        n = 24 if k == 1 else 34
        print(f'priklad: stred dveri {th:.0f}, rameno {sw:.0f} deg, {n} stupnu')
        V['DOOR0'], V['DOOR1'] = th - A, th + A
        V['check'](th + A, sw, n, entry=(th - A, th + A), lintel=2.1, show=True)
