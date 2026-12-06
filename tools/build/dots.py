"""Desk Pink v2 patterns: everything is made of dots and quarter circles. All vector SVG.

dots()      dot matrix over a box; value(u, v) decides which dots show and how strong
quad_dots() the logo mark drawn as a dot matrix, on a faint full grid
ksa()       dot-matrix map of Saudi Arabia with Riyadh marked
ticks()     ring of ticks with a highlighted share (for 12 months, 90 days...)
dotline()   a dotted path through points (timelines, growth lines)
quads()     tiled quarter circles, the bold block pattern
"""
import json, math, os
from matplotlib.path import Path

PINK, INK, WHITE = "#E8236F", "#1C1B1F", "#FFFFFF"
HERE = os.path.dirname(os.path.abspath(__file__))

def _svg(w, h, body, cls="", style=""):
    return (f'<svg class="{cls}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="display:block;overflow:visible;{style}" '
            f'xmlns="http://www.w3.org/2000/svg">{body}</svg>')

def smooth(t):
    t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)

def dots(w, h, value=lambda u, v: 1, pitch=12, r=1.6, color=INK, levels=8, max_op=1.0, cut=0.02, size_mode=False,
         marks=None, ring_marks=None, mark_color=PINK, mark_r=None):
    """Grid of dots. With size_mode the value scales the radius (halftone); otherwise it sets opacity.
    marks: [(col,row)] drawn solid in mark_color; ring_marks: [(col,row)] drawn as rings."""
    cols = int((w - 2 * r) // pitch) + 1; rows = int((h - 2 * r) // pitch) + 1
    ox = (w - (cols - 1) * pitch) / 2; oy = (h - (rows - 1) * pitch) / 2
    marks = set(map(tuple, marks or [])); ring_marks = set(map(tuple, ring_marks or []))
    buckets = {}
    for j in range(rows):
        for i in range(cols):
            if (i, j) in marks or (i, j) in ring_marks:
                continue
            x = ox + i * pitch; y = oy + j * pitch
            val = value(x / w, y / h)
            if val <= cut:
                continue
            q = min(levels, max(1, round(val * levels)))
            buckets.setdefault(q, []).append((x, y))
    out = []
    for q in sorted(buckets):
        if size_mode:
            rr = r * (0.35 + 0.65 * q / levels)
            out.append(f'<g fill="{color}" opacity="{max_op:.3f}">' + "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr:.2f}"/>' for x, y in buckets[q]) + '</g>')
        else:
            out.append(f'<g fill="{color}" opacity="{max_op * q / levels:.3f}">' + "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}"/>' for x, y in buckets[q]) + '</g>')
    mr = mark_r or r * 1.6
    for i, j in marks:
        out.append(f'<circle cx="{ox + i * pitch:.1f}" cy="{oy + j * pitch:.1f}" r="{mr:.2f}" fill="{mark_color}"/>')
    for i, j in ring_marks:
        out.append(f'<circle cx="{ox + i * pitch:.1f}" cy="{oy + j * pitch:.1f}" r="{mr:.2f}" fill="none" stroke="{mark_color}" stroke-width="{max(.8, r * .55):.2f}"/>')
    return _svg(w, h, "".join(out))

def quad_dots(w, h, pitch=14, r=2.2, a=PINK, b=INK, faint=INK, faint_op=0.12, size=None, at=(0.5, 0.5), faint_on=True):
    """The logo mark as a dot matrix centred at `at` (u, v) with `size` px, over a faint grid."""
    size = size or min(w, h) * 0.8
    cx = at[0] * w; cy = at[1] * h; R = size / 2
    cols = int((w - 2 * r) // pitch) + 1; rows = int((h - 2 * r) // pitch) + 1
    ox = (w - (cols - 1) * pitch) / 2; oy = (h - (rows - 1) * pitch) / 2
    A, B, F = [], [], []
    for j in range(rows):
        for i in range(cols):
            x = ox + i * pitch; y = oy + j * pitch
            dx, dy = x - cx, y - cy
            d = math.hypot(dx, dy)
            if dx <= 0 and dy <= 0 and d <= R: A.append((x, y))
            elif dx >= 0 and dy >= 0 and d <= R: B.append((x, y))
            else: F.append((x, y))
    c = lambda pts, col, op=1: f'<g fill="{col}" opacity="{op}">' + "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}"/>' for x, y in pts) + '</g>'
    return _svg(w, h, (c(F, faint, faint_op) if faint_on else "") + c(A, a) + c(B, b))

# ---- Saudi Arabia ------------------------------------------------------------
_KSA = None
CITIES = {"Riyadh": (46.675, 24.714), "Jeddah": (39.19, 21.49), "Makkah": (39.83, 21.42), "Madinah": (39.61, 24.47),
          "Dammam": (50.10, 26.43), "Tabuk": (36.57, 28.38), "Abha": (42.50, 18.22), "Hail": (41.69, 27.52), "Jazan": (42.55, 16.89),
          "Al Jouf": (40.21, 29.97), "Najran": (44.13, 17.49), "Buraydah": (43.97, 26.33)}

def _ksa_paths():
    global _KSA
    if _KSA is None:
        g = json.load(open(os.path.join(HERE, "data", "ksa.json")))
        _KSA = [Path(p[0]) for p in g["coordinates"]]
    return _KSA

def ksa(w, pitch=9, r=2.0, color=INK, op=1.0, highlight="Riyadh", hcolor=PINK, rings=(), ring_color=None, halo=True, label=None, label_color=None):
    """Dot-matrix map of Saudi Arabia, w px wide. Returns (svg, (x, y) of the highlight)."""
    lon0, lon1, lat0, lat1 = 34.4, 55.8, 16.2, 32.3
    k = math.cos(math.radians(24.2))
    W = (lon1 - lon0) * k; H = lat1 - lat0
    s = w / W; h = H * s
    paths = _ksa_paths()
    to_xy = lambda lon, lat: ((lon - lon0) * k * s, (lat1 - lat) * s)
    cols = int(w // pitch) + 1; rows = int(h // pitch) + 1
    pts = []
    for j in range(rows):
        for i in range(cols):
            x = i * pitch + pitch / 2; y = j * pitch + pitch / 2
            lon = lon0 + x / s / k; lat = lat1 - y / s
            if any(p.contains_point((lon, lat)) for p in paths):
                pts.append((x, y))
    hx, hy = to_xy(*CITIES[highlight])
    # snap highlight to nearest grid dot
    hx, hy = min(pts, key=lambda p: (p[0] - hx) ** 2 + (p[1] - hy) ** 2)
    body = [f'<g fill="{color}" opacity="{op}">' + "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}"/>' for x, y in pts if (x, y) != (hx, hy)) + '</g>']
    rc = ring_color or color
    for name in rings:
        cx, cy = to_xy(*CITIES[name]); cx, cy = min(pts, key=lambda p: (p[0] - cx) ** 2 + (p[1] - cy) ** 2)
        body.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * 1.9:.2f}" fill="none" stroke="{rc}" stroke-width="{r * .55:.2f}"/>')
    if halo:
        body.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{r * 4.2:.2f}" fill="none" stroke="{hcolor}" stroke-width="{r * .5:.2f}"/>')
    body.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{r * 2.1:.2f}" fill="{hcolor}"/>')
    if label:
        lc = label_color or color
        body.append(f'<path d="M{hx + r * 5.5:.1f} {hy:.1f}h{pitch * 3:.1f}" stroke="{lc}" stroke-width=".8"/>'
                    f'<text x="{hx + r * 5.5 + pitch * 3 + 6:.1f}" y="{hy + 3.4:.1f}" fill="{lc}" font-family="DP Sans" font-weight="600" font-size="9.5" letter-spacing=".6">{label}</text>')
    return _svg(w, round(h, 1), "".join(body)), (hx, hy)

# ---- ticks, lines, quads ---------------------------------------------------------
def ticks(d=200, n=60, share=0.25, start=0.0, on=PINK, off=INK, off_op=0.25, inner=0.72, width=2.2, arc_w=None):
    """Ring of n ticks, the first `share` highlighted (clockwise from 12 o'clock + start)."""
    R = d / 2; r0 = R * inner; out = []
    for i in range(n):
        a = 2 * math.pi * (i / n + start) - math.pi / 2
        x0, y0 = R + r0 * math.cos(a), R + r0 * math.sin(a)
        x1, y1 = R + R * math.cos(a), R + R * math.sin(a)
        hi = i < round(share * n)
        out.append(f'<path d="M{x0:.2f} {y0:.2f}L{x1:.2f} {y1:.2f}" stroke="{on if hi else off}" stroke-width="{width}" opacity="{1 if hi else off_op}"/>')
    return _svg(d, d, "".join(out))

def dotline(w, h, pts, step=9, r=2.2, color=PINK, nodes=(), node_color=None, node_r=None):
    """Dots spaced `step` px along a polyline. pts in 0..1 box coords. nodes: indices of pts drawn big."""
    P = [(u * w, v * h) for u, v in pts]
    out = []; carry = 0.0
    for (x0, y0), (x1, y1) in zip(P, P[1:]):
        L = math.hypot(x1 - x0, y1 - y0); t = carry
        while t <= L:
            out.append((x0 + (x1 - x0) * t / L, y0 + (y1 - y0) * t / L)); t += step
        carry = t - L
    body = f'<g fill="{color}">' + "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}"/>' for x, y in out) + '</g>'
    nc = node_color or color; nr = node_r or r * 2.4
    for i in nodes:
        x, y = P[i]
        body += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{nr}" fill="{nc}"/>'
    return _svg(w, h, body)

def quads(cols, rows, cell, pattern, colors):
    """Tiled quarter circles. pattern[row][col] = (orientation 0-3 or None, color index)."""
    out = []
    for j in range(rows):
        for i in range(cols):
            o, ci = pattern[j % len(pattern)][i % len(pattern[0])]
            if o is None: continue
            x, y = i * cell, j * cell; c = colors[ci]
            corner = [(x, y), (x + cell, y), (x + cell, y + cell), (x, y + cell)][o]
            # quarter disc with its right angle at `corner`, radius = cell
            sx, sy = corner
            dx = cell if o in (0, 3) else -cell; dy = cell if o in (0, 1) else -cell
            sweep = 1 if o in (0, 2) else 0
            out.append(f'<path d="M{sx} {sy}H{sx + dx}A{cell} {cell} 0 0 {sweep} {sx} {sy + dy}Z" fill="{c}"/>')
    return _svg(cols * cell, rows * cell, "".join(out))

def halftone(img_path, w, h, pitch=9, color=PINK, rmax=None, gamma=1.3, invert=False, cut=0.06):
    """Dot-screen of a photo: one dot per grid cell, radius from the cell's brightness."""
    from PIL import Image, ImageOps
    im = ImageOps.grayscale(Image.open(img_path))
    cols = int(w // pitch); rows = int(h // pitch)
    im = ImageOps.fit(im, (cols, rows), Image.LANCZOS)
    im = ImageOps.autocontrast(im, cutoff=1)
    px = im.load(); rmax = rmax or pitch * 0.52; out = []
    for j in range(rows):
        for i in range(cols):
            v = px[i, j] / 255
            if invert: v = 1 - v
            v = v ** gamma
            if v < cut: continue
            out.append(f'<circle cx="{i * pitch + pitch / 2:.1f}" cy="{j * pitch + pitch / 2:.1f}" r="{rmax * v:.2f}"/>')
    return _svg(w, h, f'<g fill="{color}">{"".join(out)}</g>')

# ---- the mark as dots ------------------------------------------------------------
_MARK = None
def _mark_path():
    """The logo mark as a matplotlib Path, normalised to a 0..1 box (height 1)."""
    global _MARK
    if _MARK is None:
        import re
        from svgpath2mpl import parse_path
        src = open(os.path.join(HERE, "img", "source", "DPlogo.svg")).read()
        d = re.search(r'<path class="st0" d="([^"]+)"', src).group(1)
        p = parse_path(d)
        v = p.vertices.copy(); x0, y0 = v.min(axis=0); x1, y1 = v.max(axis=0)
        v[:, 0] = (v[:, 0] - x0) / (y1 - y0); v[:, 1] = (v[:, 1] - y0) / (y1 - y0)
        _MARK = (Path(v, p.codes), (x1 - x0) / (y1 - y0))
    return _MARK

def logo_dots(w, h, size=None, at=(0.5, 0.5), pitch=14, r=2.8, color=PINK, faint=WHITE, faint_op=0.22, faint_on=True):
    """The logo mark drawn as a dot matrix (dots inside the mark in `color`) over a faint dot grid.
    size = mark height in px, centred at `at` (u, v)."""
    path, aspect = _mark_path()
    size = size or min(h * 0.8, w * 0.8 / aspect)
    mw = size * aspect
    left = at[0] * w - mw / 2; top = at[1] * h - size / 2
    cols = int((w - 2 * r) // pitch) + 1; rows = int((h - 2 * r) // pitch) + 1
    ox = (w - (cols - 1) * pitch) / 2; oy = (h - (rows - 1) * pitch) / 2
    pts = [(ox + i * pitch, oy + j * pitch) for j in range(rows) for i in range(cols)]
    import numpy as np
    P = np.array(pts); Q = np.column_stack(((P[:, 0] - left) / size, (P[:, 1] - top) / size))
    inside = path.contains_points(Q)
    A = [p for p, k in zip(pts, inside) if k]; F = [p for p, k in zip(pts, inside) if not k]
    c = lambda pp, col, op=1: f'<g fill="{col}" opacity="{op}">' + "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}"/>' for x, y in pp) + '</g>'
    return _svg(w, h, (c(F, faint, faint_op) if faint_on else "") + c(A, color))

def mark_field(w, h, value=lambda u, v: 1, pitch=34, mh=12, color=PINK, levels=8, max_op=1.0, cut=0.03):
    """Rows of small logo marks whose opacity follows value(u, v)."""
    import re
    src = open(os.path.join(HERE, "img", "source", "DPlogo.svg")).read()
    d = re.search(r'<path class="st0" d="([^"]+)"', src).group(1)
    path, aspect = _mark_path()
    sid = "mk" + str(abs(hash((w, h, pitch, mh))) % 10**6)
    # source bbox for the symbol
    import svgpathtools
    x0, x1, y0, y1 = svgpathtools.parse_path(d).bbox()
    s = mh / (y1 - y0); mw = (x1 - x0) * s
    sym = f'<symbol id="{sid}" overflow="visible"><g transform="scale({s:.5f}) translate({-x0:.2f} {-y0:.2f})"><path d="{d}"/></g></symbol>'
    cols = int((w - mw) // pitch) + 1; rows = int((h - mh) // (pitch * .62)) + 1
    buckets = {}
    for j in range(rows):
        for i in range(cols):
            x = i * pitch + (pitch / 2 if j % 2 else 0); y = j * pitch * .62
            if x + mw > w: continue
            val = value((x + mw / 2) / w, (y + mh / 2) / h)
            if val <= cut: continue
            q = min(levels, max(1, round(val * levels))); buckets.setdefault(q, []).append((x, y))
    body = "".join(f'<g fill="{color}" opacity="{max_op * q / levels:.3f}">' + "".join(f'<use href="#{sid}" x="{x:.1f}" y="{y:.1f}"/>' for x, y in pts) + '</g>' for q, pts in sorted(buckets.items()))
    return _svg(w, h, f'<defs>{sym}</defs>{body}')
