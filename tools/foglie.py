# genera una tessera SVG di foglie d'acero marroni per lo sfondo del sito
import math, random, sys
def leaf_path():
    pts = []
    N = 400
    for i in range(N):
        t = 2 * math.pi * i / N          # 0 = in alto, verso orario
        a = t
        # cinque lobi: in alto, in alto a lato, in basso a lato; niente lobo in basso (picciolo)
        lobes = [(0, 1.0), (math.radians(62), .92), (math.radians(-62), .92), (math.radians(128), .62), (math.radians(-128), .62)]
        r = .40
        for c, h in lobes:
            d = math.atan2(math.sin(a - c), math.cos(a - c))
            r = max(r, .40 + (h - .40) * max(0, 1 - abs(d) / .62) ** 1.1)
        # dentini sul bordo dei lobi
        r += .05 * abs(math.sin(11 * a)) * (r > .5)
        x = 50 + 48 * r * math.sin(a); y = 50 - 48 * r * math.cos(a)
        pts.append((x, y))
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts[::2]) + " Z"
    # picciolo
    d += " M49 62 L51 62 L52 97 L48 97 Z"
    return d
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
W = 640
cols = ["#8a5a3b", "#a0673f", "#6e4329", "#b5783f", "#7c4a2d", "#c08a52", "#5c3a24"]
out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{W}" viewBox="0 0 {W} {W}">',
       f'<defs><path id="f" d="{leaf_path()}"/></defs>']
placed = []
tries = 0
while len(placed) < 14 and tries < 5000:
    tries += 1
    s = random.choice([.4, .55, .7, .9, 1.15, 1.5])
    x, y = random.uniform(0, W), random.uniform(0, W)
    rr = 50 * s
    if any(math.hypot((x - px + W/2) % W - W/2, (y - py + W/2) % W - W/2) < rr + pr + 18 for px, py, pr in placed):
        continue
    placed.append((x, y, rr))
    rot = random.uniform(0, 360); col = random.choice(cols); op = random.choice([.12, .15, .18, .22])
    for dx in (-W, 0, W):          # ripete ai bordi perché la tessera si chiuda senza tagli
        for dy in (-W, 0, W):
            cx, cy = x + dx, y + dy
            if -rr < cx < W + rr and -rr < cy < W + rr:
                out.append(f'<use href="#f" fill="{col}" fill-opacity="{op}" transform="translate({cx-50*s:.1f} {cy-50*s:.1f}) rotate({rot:.0f} {50*s:.1f} {50*s:.1f}) scale({s})"/>')
out.append("</svg>")
open("leaves.svg", "w").write("\n".join(out))
print(len(placed))
