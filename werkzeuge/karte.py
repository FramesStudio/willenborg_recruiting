#!/usr/bin/env python3
"""Erzeugt die SVG-Karte „Zusammen zur Baustelle“ (Dinklage + Einsatzgebiet) für das Team-Bento."""
import math

LAT0, LON0 = 52.662, 8.127          # Dinklage
KM_LON = 111.32 * math.cos(math.radians(LAT0))
KM_LAT = 110.57
C = 200.0                            # Mittelpunkt im viewBox 400 × 400
# Schematischer Maßstab: 10 km = 80 px, 20 km = 140 px, 30 km = 190 px (Richtungen bleiben echt)
RINGS = [(10, 80), (20, 140), (30, 190)]


def radius(d):
    prev_km, prev_px = 0, 0
    for km, px in RINGS:
        if d <= km:
            return prev_px + (d - prev_km) / (km - prev_km) * (px - prev_px)
        prev_km, prev_px = km, px
    return RINGS[-1][1]

# Orte aus dem Einsatzgebiet (maler-willenborg.de) plus Essen (Oldb.) mit der Großbaustelle
TOWNS = [
    # name, lat, lon, Label-Ausrichtung (dx, dy, anchor)
    ('Vechta',      52.726, 8.286, (10, 5, 'start')),
    ('Bakum',       52.741, 8.193, (-10, -6, 'end')),
    ('Lohne',       52.666, 8.238, (10, 5, 'start')),
    ('Steinfeld',   52.588, 8.215, (10, 5, 'start')),
    ('Holdorf',     52.585, 8.122, (-10, 6, 'end')),
    ('Damme',       52.522, 8.198, (10, 6, 'start')),
    ('Essen (Oldb.)', 52.694, 7.936, (0, -13, 'middle')),
]


def pos(lat, lon):
    dx = (lon - LON0) * KM_LON
    dy = (lat - LAT0) * KM_LAT
    d = math.hypot(dx, dy)
    r = radius(d)
    return C + dx / d * r, C - dy / d * r


def ctrl(a, b, bend=0.16):
    (x1, y1), (x2, y2) = a, b
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    dx, dy = x2 - x1, y2 - y1
    return mx - dy * bend, my + dx * bend


def qlen(a, c, b, n=60):
    L, prev = 0.0, a
    for i in range(1, n + 1):
        t = i / n
        x = (1 - t) ** 2 * a[0] + 2 * (1 - t) * t * c[0] + t * t * b[0]
        y = (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * c[1] + t * t * b[1]
        L += math.hypot(x - prev[0], y - prev[1]); prev = (x, y)
    return L


f = lambda v: f'{v:.1f}'
center = (C, C)
pts = {name: pos(lat, lon) for name, lat, lon, _ in TOWNS}

routes, towns = [], []
for i, (name, lat, lon, (lx, ly, anchor)) in enumerate(TOWNS):
    p = pts[name]
    c = ctrl(center, p)
    routes.append(f'<path class="km-route" pathLength="1" style="--d:{i}" d="M{f(C)} {f(C)} Q{f(c[0])} {f(c[1])} {f(p[0])} {f(p[1])}"/>')
    towns.append(f'<g class="km-town" style="--d:{i}"><circle cx="{f(p[0])}" cy="{f(p[1])}" r="5.5"/>'
                 f'<text x="{f(p[0] + lx)}" y="{f(p[1] + ly)}" text-anchor="{anchor}">{name}</text></g>')

# Rundtour des Firmenwagens: raus und zurück zu drei Baustellen, mit kurzen Stopps
tour_names = ['Essen (Oldb.)', 'Vechta', 'Damme']
segs, lens = [], []
for name in tour_names:
    p = pts[name]; c = ctrl(center, p)
    segs.append(f'Q{f(c[0])} {f(c[1])} {f(p[0])} {f(p[1])}')
    segs.append(f'Q{f(c[0])} {f(c[1])} {f(C)} {f(C)}')
    L = qlen(center, c, p); lens += [L, L]
tour = f'M{f(C)} {f(C)} ' + ' '.join(segs)
total = sum(lens)
STOP = 0.06                     # Anteil der Zeit, den der Wagen an jedem Ende steht
n_stops = len(lens)
drive = 1 - STOP * n_stops
kp, kt, acc_l, acc_t = ['0'], ['0'], 0.0, 0.0
for L in lens:
    acc_l += L; acc_t += drive * L / total
    kp.append(f'{acc_l / total:.4f}'); kt.append(f'{acc_t:.4f}')
    acc_t += STOP
    kp.append(f'{acc_l / total:.4f}'); kt.append(f'{min(acc_t, 1):.4f}')
kt[-1] = '1'; kp[-1] = '1'

RING_SVG = ''.join(f'<circle class="km-ring" cx="200" cy="200" r="{px}"/>' for km, px in RINGS) + ''.join(
    f'<text class="km-ring-label" x="{200 - px * 0.866:.1f}" y="{200 + px * 0.5 + 4:.1f}" text-anchor="middle">{km} km</text>' for km, px in RINGS)

svg = f'''<svg class="km-map" viewBox="0 0 400 400" role="img" aria-label="Karte: Dinklage in der Mitte, rundherum die Baustellen-Orte Vechta, Bakum, Lohne, Steinfeld, Holdorf, Damme und Essen (Oldenburg), alle innerhalb von 30 Kilometern">
            {RING_SVG}
            <g class="km-routes">{''.join(routes)}</g>
            <path id="kmTour" d="{tour}" fill="none" stroke="none"/>
            <g class="km-towns">{''.join(towns)}</g>
            <g class="km-van"><animateMotion dur="16s" repeatCount="indefinite" rotate="auto" calcMode="linear" keyPoints="{';'.join(kp)}" keyTimes="{';'.join(kt)}"><mpath href="#kmTour"/></animateMotion><rect x="-11" y="-6.5" width="22" height="13" rx="4" fill="#CF0162"/><rect x="4" y="-5" width="5" height="10" rx="1.6" fill="#fff" fill-opacity=".9"/><rect x="-9" y="-4.2" width="10" height="8.4" rx="1.5" fill="#fff" fill-opacity=".25"/></g>
            <g class="km-home"><circle class="km-pulse" cx="200" cy="200" r="23"/><circle cx="200" cy="200" r="23" fill="#fff"/><image href="assets/logo.png" x="184" y="184" width="32" height="32"/><text x="168" y="206" text-anchor="end">Dinklage</text></g>
          </svg>'''
print(svg)
