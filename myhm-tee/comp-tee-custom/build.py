import math, sys
INK = sys.argv[1] if len(sys.argv) > 1 else '#ffffff'

def blade(p0, p1, w, taper=0.18):
    """Tapered blade: sharp points at both ends, full width in the middle section."""
    (x0, y0), (x1, y1) = p0, p1
    dx, dy = x1-x0, y1-y0; L = math.hypot(dx, dy); ux, uy = dx/L, dy/L; nx, ny = -uy, ux
    a = (x0+dx*taper, y0+dy*taper); b = (x0+dx*(1-taper), y0+dy*(1-taper))
    h = w/2
    pts = [p0, (a[0]+nx*h, a[1]+ny*h), (b[0]+nx*h*0.85, b[1]+ny*h*0.85), p1,
           (b[0]-nx*h*0.85, b[1]-ny*h*0.85), (a[0]-nx*h, a[1]-ny*h)]
    return pts

def thorn(p0, p1, t, side, length=22, base=11, lean=0.6):
    """Small curved-looking barb off a stroke at fraction t, pointing outwards and swept forward."""
    (x0, y0), (x1, y1) = p0, p1
    dx, dy = x1-x0, y1-y0; L = math.hypot(dx, dy); ux, uy = dx/L, dy/L; nx, ny = -uy*side, ux*side
    cx, cy = x0+dx*t, y0+dy*t
    tip = (cx+nx*length+ux*length*lean, cy+ny*length+uy*length*lean)
    return [(cx-ux*base/2, cy-uy*base/2), tip, (cx+ux*base/2, cy+uy*base/2)]

def poly(pts):
    return 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in pts) + ' Z'

# Letters on a 100 x 140 box (y down). Strokes overshoot cap/base so terminals become spikes.
M = dict(strokes=[((8,165),(14,-22),27), ((16,4),(50,104),17), ((50,104),(84,4),17), ((86,-22),(92,165),27)],
         thorns=[(0,.22,-1),(0,.45,-1),(0,.68,-1),(0,.82,1),(1,.40,1),(1,.62,-1),(2,.40,-1),(2,.62,1),(3,.22,1),(3,.45,1),(3,.68,1),(3,.82,-1)])
Y = dict(strokes=[((-4,-20),(50,82),21), ((104,-20),(50,82),21), ((50,70),(50,170),27)],
         thorns=[(0,.28,1),(0,.55,-1),(0,.70,1),(1,.28,-1),(1,.55,1),(1,.70,-1),(2,.35,-1),(2,.60,1),(2,.80,-1)])
H = dict(strokes=[((11,-22),(14,168),27), ((86,-22),(89,168),27), ((-14,76),(114,64),15)],
         thorns=[(0,.20,-1),(0,.48,-1),(0,.78,-1),(1,.20,1),(1,.48,1),(1,.78,1),(2,.30,1),(2,.70,-1)])
LETTERS = [M, Y, H, M]

def letter_paths(L):
    out = []
    for p0, p1, w in L['strokes']:
        out.append(poly(blade(p0, p1, w)))
    for i, t, side in L['thorns']:
        p0, p1, _ = L['strokes'][i]
        out.append(poly(thorn(p0, p1, t, side)))
    return ''.join(f'<path d="{d}"/>' for d in out)

# Collar geometry: neck centre at origin, letters face the neck.
R_TOP = 250          # radius of cap line
R_MID = R_TOP + 70
angles = [-37, -12.5, 12.5, 37]   # degrees from straight down; negative = viewer's left
g = []
for L, th in zip(LETTERS, angles):
    r = math.radians(th); x, y = R_MID*math.sin(r), R_MID*math.cos(r)
    g.append(f'<g transform="translate({x:.2f},{y:.2f}) rotate({-th}) translate(-50,-70)">{letter_paths(L)}</g>')

# Barbed-wire strand following the neckline under the letters
R_W = R_TOP + 152
def arcpt(deg, rad): r = math.radians(deg); return (rad*math.sin(r), rad*math.cos(r))
span = 62
wire = []
steps = 160
pts_a = [arcpt(-span+2*span*i/steps, R_W-2.2) for i in range(steps+1)]
pts_b = [arcpt(-span+2*span*i/steps, R_W+2.2) for i in range(steps+1)][::-1]
wire.append(poly(pts_a + pts_b))
# taper ends into spikes
for s in (-1, 1):
    end = arcpt(s*span, R_W); tip = arcpt(s*(span+9), R_W-14)
    wire.append(poly([arcpt(s*span, R_W-2.2), tip, arcpt(s*span, R_W+2.2)]))
# barbs: small X knots every few degrees, skipping where letters sit
for k in range(-60, 61, 8):
    if any(abs(k-a) < 6 for a in angles): continue
    cx, cy = arcpt(k, R_W); r = math.radians(k)
    tx, ty = math.cos(r), -math.sin(r)   # tangent
    nx, ny = math.sin(r), math.cos(r)    # outward normal
    for sgn in (1, -1):
        p = [(cx+(tx*sgn*9)+(nx*-9), cy+(ty*sgn*9)+(ny*-9)), (cx+tx*sgn*1.5, cy+ty*sgn*1.5), (cx+(tx*sgn*9)+(nx*9), cy+(ty*sgn*9)+(ny*9))]
        wire.append(poly([(cx+(-tx*sgn*9)+(-nx*9)*-1, cy+(-ty*sgn*9)+(-ny*9)*-1)]+[p[0]]+[(cx,cy)]) )
    a1 = (cx-tx*8-nx*8, cy-ty*8-ny*8); a2 = (cx+tx*8+nx*8, cy+ty*8+ny*8)
    b1 = (cx+tx*8-nx*8, cy+ty*8-ny*8); b2 = (cx-tx*8+nx*8, cy-ty*8+ny*8)
    wire = wire[:-2]
    wire.append(poly(blade(a1, a2, 3.2, .3))); wire.append(poly(blade(b1, b2, 3.2, .3)))

body = ''.join(g) + ''.join(f'<path d="{d}"/>' for d in wire)
vb = (-480, 120, 960, 420)
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}" width="{vb[2]*4}" height="{vb[3]*4}"><g fill="{INK}">{body}</g></svg>'
open(sys.argv[2] if len(sys.argv) > 2 else 'collar.svg', 'w').write(svg)
