# Tilmo rasmidan (public/mascot.png) Speaking sahifasi uchun nuqtalar yasaydi: src/assets/tilmo-dots.bin
# Har nuqta 8 bayt: x, y (uint16, 0..65535 = rasm qutisi), r, g, b, qism. Nuqtalar shunday tartibda: istalgan bosh qismi ham butun shaklni tekis qoplaydi.
# Ishga tushirish: python -X utf8 scripts/tilmo/nuqtalar.py [korish.png]
import os, sys
import numpy as np
from PIL import Image, ImageDraw
ROOT = os.path.dirname(os.path.abspath(__file__)) + '/../../'
OUT = ROOT + 'src/assets/tilmo-dots.bin'
N, K, ROUNDS, R = 5200, 2, 45, 17          # nuqta soni, kattalashtirish, tekislash davrlari, qidiruv radiusi
BOX = (48, 278, 364, 710)                  # Tilmo turgan joy (mascot.png ichida)
BODY, ARM_L, ARM_R, LEGS, EYE_L, EYE_R, MOUTH, BROW = range(8)

img = Image.open(ROOT + 'public/mascot.png').convert('RGBA').crop(BOX)
img = img.resize((img.width * K, img.height * K), Image.LANCZOS)
px = np.asarray(img).astype(float) / 255
H, W = px.shape[:2]
rgb, alpha = px[..., :3], px[..., 3]
lum = rgb @ [.3, .59, .11]
yy, xx = np.mgrid[0:H, 0:W]
X, Y = xx / K + BOX[0], yy / K + BOX[1]    # asl rasm koordinatalari

def inside(cx, cy, rx, ry): return ((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2 < 1
green = (rgb[..., 1] > rgb[..., 0] * .72) & (rgb[..., 1] > rgb[..., 2] * 1.35)
brown = (alpha > .5) & (rgb[..., 0] > rgb[..., 1] * 1.45) & (lum < .5)
part = np.zeros((H, W), int)
part[(Y > 528) & ((X < 82) | (brown & (X < 101)) | ((X < 98) & (Y > 560) & ~green))] = ARM_L
part[(Y > 520) & ((X > 334) | (brown & (X > 322)))] = ARM_R
part[(X > 135) & (X < 280) & ((Y > 624) | (brown & (Y > 606)))] = LEGS
part[inside(171, 473, 32, 30) & ~green] = EYE_L
part[inside(249, 470, 32, 30) & ~green] = EYE_R
part[inside(215, 518, 34, 19) & ~green] = MOUTH
brow = (inside(155, 434, 23, 15) | inside(250, 414, 23, 15)) & (lum < .3); part[brow] = BROW
throat = (part == MOUTH) & (lum < .3)
face = (X > 132) & (X < 288) & (Y > 402) & (Y < 542)

# zichlik: chekka va mayda joylarda ko'proq nuqta, qora joylar (qorachiq, qosh, og'iz ichi) bo'sh qoladi
gy, gx = np.gradient(lum * alpha)
edge = np.clip(np.hypot(gx, gy) * 7, 0, 1)
for _ in range(3): edge = (edge + np.roll(edge, 1, 0) + np.roll(edge, -1, 0) + np.roll(edge, 1, 1) + np.roll(edge, -1, 1)) / 5
weight = (.45 + 1.1 * edge) * (alpha > .6)
weight[np.isin(part, (EYE_L, EYE_R, MOUTH))] *= 2.1
weight[face & (lum < .3)] = 0                # qorachiqlar bo'sh qoladi
weight[brow], weight[throat] = 1.1, 1.7

rng = np.random.default_rng(7)
flat = weight.ravel() / weight.sum()
idx = rng.choice(flat.size, N, replace=False, p=flat)
sx, sy = (idx % W).astype(float), (idx // W).astype(float)
off = [(dx, dy) for dy in range(-R, R + 1) for dx in range(-R, R + 1) if dx * dx + dy * dy <= R * R]
for _ in range(ROUNDS):                     # vaznli Voronoi: har nuqta o'z bo'lagining og'irlik markaziga suriladi
    best, owner = np.full((H, W), 1e9), np.full((H, W), -1)
    ix, iy = np.rint(sx).astype(int), np.rint(sy).astype(int)
    for dx, dy in off:
        cx, cy = ix + dx, iy + dy
        ok = (cx >= 0) & (cx < W) & (cy >= 0) & (cy < H)
        i, a, b = np.nonzero(ok)[0], cx[ok], cy[ok]
        d = (a - sx[i]) ** 2 + (b - sy[i]) ** 2
        nearer = d < best[b, a]
        best[b[nearer], a[nearer]], owner[b[nearer], a[nearer]] = d[nearer], i[nearer]
    own = owner.ravel(); w = weight.ravel(); good = own >= 0
    mass = np.bincount(own[good], w[good], N)
    mx = np.bincount(own[good], (w * xx.ravel())[good], N); my = np.bincount(own[good], (w * yy.ravel())[good], N)
    m = mass > 0
    sx[m], sy[m] = mx[m] / mass[m], my[m] / mass[m]

ix, iy = np.clip(np.rint(sx).astype(int), 0, W - 1), np.clip(np.rint(sy).astype(int), 0, H - 1)
keep = weight[iy, ix] > 0
sx, sy, ix, iy = sx[keep], sy[keep], ix[keep], iy[keep]
p, c = part[iy, ix], rgb[iy, ix].copy()
limb = np.isin(p, (ARM_L, ARM_R, LEGS))
c[limb] = np.clip(c[limb] * [1.75, 1.85, 1.6] + [.06, .05, .03], 0, 1)      # jigarrang qo'l-oyoq qora fonda ko'rinsin
c[brow[iy, ix]], c[throat[iy, ix]] = (.80, .40, .15), (.62, .13, .15)          # qosh va og'iz ichi rangli, fonda yo'qolmaydi
grey = c.mean(1, keepdims=True)
c = np.clip(grey + (c - grey) * 1.18 + .03, 0, 1)
lift = np.where(throat[iy, ix], 1, np.maximum(1, .5 / np.maximum(c @ [.3, .59, .11], .05)) ** .8)
c = np.clip(c * lift[:, None], 0, 1)   # xira joylar yoritiladi
near = np.sqrt(weight[iy, ix]); far = np.full(len(p), 1e9); order = [0]      # eng uzoq nuqtadan tartiblash
for _ in range(len(p) - 1):
    j = order[-1]; far = np.minimum(far, np.hypot(sx - sx[j], sy - sy[j]) * near); far[j] = -1; order.append(int(far.argmax()))
order = np.array(order)
sx, sy, p, c = sx[order], sy[order], p[order], c[order]
out = np.zeros(len(p), dtype=[('x', '<u2'), ('y', '<u2'), ('c', 'u1', 3), ('p', 'u1')])
out['x'], out['y'], out['c'], out['p'] = sx / (W - 1) * 65535, sy / (H - 1) * 65535, np.rint(c * 255), p
out.tofile(OUT)
print(len(p), 'nuqta,', os.path.getsize(OUT) // 1024, 'KB, qismlar', np.bincount(p, minlength=7).tolist())
if len(sys.argv) > 1:
    s = 2; view = Image.new('RGB', (W * s + 80, H * s + 80), (24, 28, 58)); d = ImageDraw.Draw(view)
    tint = np.array([(1, 1, 1), (1, .4, 1), (.4, 1, 1), (1, .5, .5), (1, 1, .3), (.5, 1, 1), (1, .4, .4), (1, 1, 1)])
    for a, b, q, k in zip(sx * s + 40, sy * s + 40, c, p): d.ellipse((a - 4.6, b - 4.6, a + 4.6, b + 4.6), fill=tuple(int(v * 255) for v in (q * tint[k] if 'qism' in sys.argv else q)))
    a = view.resize((view.width // 2, view.height // 2), Image.LANCZOS); b = view.resize((view.width * 200 // view.height, 200), Image.LANCZOS)
    sheet = Image.new('RGB', (a.width + 220, a.height), (24, 28, 58)); sheet.paste(a, (0, 0)); sheet.paste(b, (a.width + 20, 300)); sheet.save(sys.argv[1])
