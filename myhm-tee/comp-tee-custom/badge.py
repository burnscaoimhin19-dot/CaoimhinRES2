import math, sys
sys.argv = ['build.py', '#ffffff', '/dev/null']
exec(open('build.py').read().split('# Collar geometry')[0])
INK = sys_ink = __import__('os').environ.get('INK', '#ffffff')
R = 120
parts = []
# ring: solid band
steps = 240
outer = [(R*math.cos(2*math.pi*i/steps), R*math.sin(2*math.pi*i/steps)) for i in range(steps)]
inner = [((R-9)*math.cos(2*math.pi*i/steps), (R-9)*math.sin(2*math.pi*i/steps)) for i in range(steps)][::-1]
ring = 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in outer) + ' Z M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in inner) + ' Z'
parts.append(f'<path fill-rule="evenodd" d="{ring}"/>')
# outward thorns around the ring
for k in range(0, 360, 20):
    a = math.radians(k); ca, sa = math.cos(a), math.sin(a); tx, ty = -sa, ca
    base = [(R*ca - tx*7, R*sa - ty*7), ((R+20)*ca + tx*9, (R+20)*sa + ty*9), (R*ca + tx*7, R*sa + ty*7)]
    parts.append(f'<path d="{poly(base)}"/>')
# the M, centred
m = letter_paths(M)
parts.append(f'<g transform="scale(0.95) translate(-50,-72)">{m}</g>')
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-150 -150 300 300" width="1200" height="1200"><g fill="{INK}">{"".join(parts)}</g></svg>'
open(sys.argv_out if False else 'badge-white.svg', 'w').write(svg)
