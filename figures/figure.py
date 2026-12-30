"""Render figures/diagnostic.png from data/dead_end_ledger.csv and witnesses/G66_20.txt.

Requires Pillow. Run from the repository root (`python3 figures/figure.py`) or from `figures/`.
"""
import csv
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

FIG_DIR = Path(__file__).resolve().parent
REPO_ROOT = FIG_DIR.parent

S = 3
im = Image.new('RGB', (1200 * S, 724 * S), 'white')
d = ImageDraw.Draw(im)

ink = '#152D42'
muted = '#455D70'
teal = '#00796E'
amber = '#B85C17'
indigo = '#3B4D9B'
rule = '#DCE5EA'


def f(size, bold=False):
    fname = 'Arial' + (' Bold' if bold else '') + '.ttf'
    path = Path('/System/Library/Fonts/Supplemental') / fname
    fallback = 'DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf'
    return ImageFont.truetype(str(path) if path.exists() else fallback, round(size * S))


def text(x, y, t, sz=16, c=ink, b=False, anc='la'):
    d.text((x * S, y * S), t, font=f(sz, b), fill=c, anchor=anc)


def line(x, y, x1, y1, c=rule, w=1):
    d.line((x * S, y * S, x1 * S, y1 * S), fill=c, width=int(w * S))


def dot(x, y, r, c, outline=None, w=1):
    d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=c, outline=outline, width=int(w * S))


def diamond(x, y, r, c, outline=None, w=1):
    pts = [((x) * S, (y - r) * S), ((x + r) * S, (y) * S), ((x) * S, (y + r) * S), ((x - r) * S, (y) * S)]
    d.polygon(pts, fill=c, outline=outline)
    if outline:
        d.line(pts + [pts[0]], fill=outline, width=int(w * S))


# Header
text(40, 24, 'Square-grid burning numbers: 19 new exact values and 3 certified priors', 30, ink, True)
text(
    40,
    72,
    'Every reported value has a legal ignition sequence and a solver-independent integer dual certificate.',
    18,
    muted,
)
line(40, 112, 1160, 112)

# Panel titles
text(40, 134, 'A    First burn round on the 66 x 66 grid', 19, ink, True)
text(530, 134, 'B    Open ESA 2024 intervals closed vs. certified prior values', 19, ink, True)

# Panel A: 66x66 arrival-time heatmap
_, *coords = (REPO_ROOT / 'witnesses' / 'G66_20.txt').read_text().splitlines()
src = [tuple(map(int, v.split())) for v in coords]
stops = [(31, 44, 83), (35, 89, 132), (24, 145, 147), (132, 202, 162), (254, 230, 130)]


def col(i):
    s = (i - 1) * 4 / 19
    a = min(int(s), 3)
    return tuple(round(u + (s - a) * (v - u)) for u, v in zip(stops[a], stops[a + 1]))


p = 6
left = 59
top = 190
for i in range(66):
    for j in range(66):
        t = min(h + abs(i - a) + abs(j - b) for h, (a, b) in enumerate(src, 1))
        assert 1 <= t <= 20
        x = left + p * j
        y = top + p * i
        d.rectangle((x * S, y * S, (x + p) * S - 1, (y + p) * S - 1), fill=col(t))

for a, b in src:
    dot(left + p * (b + 0.5), top + p * (a + 0.5), 4.6, 'white', ink, 1.6)

# Panel A colorbar & ignition legend
for i in range(20):
    x = left + i * 13
    d.rectangle((x * S, 610 * S, (x + 13) * S, 624 * S), fill=col(i + 1))
for i in (1, 5, 10, 15, 20):
    text(left + (i - 0.5) * 13, 632, str(i), 14, muted, False, 'ma')
dot(350, 617, 5, 'white', ink, 1.6)
text(364, 609, 'Ignition', 15, ink)

# Panel B: 19 newly closed ESA 2024 intervals + 3 previously determined (60, 61, 70)
with (REPO_ROOT / 'data' / 'dead_end_ledger.csv').open(newline='') as fh:
    rows = list(csv.DictReader(fh))

new_grid = [r for r in rows if r['graph'] == 'G' and r['outcome'] == 'new exact grid value']
prior_grid = [r for r in rows if r['graph'] == 'G' and r['outcome'].startswith('previously determined')]


def Y(k):
    return 548 - (k - 15) * 55


def X(n):
    return 583 + (n - 43) * 20.4


for k in range(15, 22):
    line(566, Y(k), 1150, Y(k))
    text(555, Y(k), str(k), 15, muted, False, 'rm')
text(531, 177, 'Rounds', 15, muted)

# Plot 19 newly closed intervals (with amber interval bars + teal dots)
for r in new_grid:
    n = int(r['side'])
    lo, hi = map(int, r['prior'][1:-1].split(','))
    if n >= 68:
        lo = 20  # volume bound strengthens raw ESA lower bound 11 to 20
    x = X(n)
    line(x, Y(lo), x, Y(hi), amber, 2.3)
    for k in (lo, hi):
        line(x - 5, Y(k), x + 5, Y(k), amber, 2.3)
    dot(x, Y(int(r['upper'])), 6.2, teal, 'white', 1.3)

# Plot 3 previously determined values (60, 61, 70) distinctly with NO open-interval bar
for r in prior_grid:
    n = int(r['side'])
    x = X(n)
    val = int(r['upper'])
    diamond(x, Y(val), 7.2, indigo, 'white', 1.4)

# X-axis ticks (carefully spaced to avoid collisions)
for n in (43, 48, 52, 57, 60, 62, 66, 70):
    text(X(n), 569, str(n), 15, ink, n == 66, 'ma')
text(858, 598, 'Grid side length n', 16, muted, False, 'ma')

# Two-row clean legend under Panel B
# Row 1: Amber interval bar
line(566, 638, 590, 638, amber, 2.4)
line(566, 633, 566, 643, amber, 2.0)
line(590, 633, 590, 643, amber, 2.0)
text(600, 629, 'Open ESA 2024 interval (incl. p. 15 inferences for 62, 66, 67 & volume bound for 68, 69)', 13.5, ink)

# Row 2: Markers
dot(578, 672, 6.2, teal, 'white', 1.2)
text(594, 663, 'New exact optimum (19 sides)', 14, ink)

diamond(836, 672, 7.2, indigo, 'white', 1.3)
text(852, 663, 'Previously determined, certified here (60, 61, 70)', 14, ink)

out_path = FIG_DIR / 'diagnostic.png'
im.save(out_path, dpi=(300, 300))
print('Saved', out_path)
