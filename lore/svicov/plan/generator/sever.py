"""008: lokální odkop severního ramene na finálním poli hill=1."""
SCALE = .12
BOUNDS = (-170, 405, -460, -237)

def ease(x, lo, hi):
    u = min(1., max(0., (x-lo)/(hi-lo)))
    return u**3 * (10 + u*(-15 + 6*u))

def rounded_max(a, b, k):
    return max(a, b) + max(0., k-abs(a-b))**2/(4*k)

def grade(z, p, k05, k06, axes, frame, river, far):
    x, y = p
    x0, x1, y0, y1 = BOUNDS
    if not (x0 < x < x1 and y0 < y < y1):
        return z
    _, a = frame(p, k05[0], axes[0])
    _, b = frame(p, k06[0], axes[1])
    a, b = (a-k05[2])*SCALE, (b-k06[2])*SCALE
    d = rounded_max(a, b, 7.)
    # On the east the station coordinate turns outwards, away from G1.
    # The taper itself has 15 m width on both sides.
    east = ((x-203)*.94+(y+300)*.34)*SCALE
    west = ((y+254)*.91-(x+37)*.41)*SCALE
    w = ((1-ease(east, 0, 15)) * (1-ease(west, 0, 15))
         * ease(max(a,b), -1.05, -.13) * (1-ease(d, 9, 15))
         * (1-ease(y,-264,-237)))
    if not w:
        return z
    # Ease from 0.96 to 0.45 without a second bench; the old, steeper
    # lower flank passes beneath the cap. The river band stays unchanged.
    t = min(1., max(0., (d-5.2)/2.4))
    cap = 10.83 - .96*d + .51*(2.4*(t**3 - .5*t**4) + max(0., d-7.6))
    # The western flank is much steeper: spread the join over a wider
    # height range there, so +9 does not turn abruptly at K06/K07.
    blend = .38 + 2.82*ease(west, -7, 0)
    h = -rounded_max(-z, -cap, blend)
    if h == z or far(p):
        return z
    return z + w*ease(river(p), 14, 33)*(h-z)
