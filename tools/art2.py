"""Escenas de Matías v2: más luz, profundidad de campo y un niño parecido al de la referencia. Ambientadas en Medellín."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, S = 1080, 1920, 2
FB = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
OUT = "/home/claude/matias_video/frames"


def font(size):
    return ImageFont.truetype(FB, int(size * S))


class C:
    def __init__(self):
        self.im = Image.new("RGB", (W * S, H * S), (0, 0, 0))
        self.d = ImageDraw.Draw(self.im, "RGBA")

    def _redraw(self):
        self.d = ImageDraw.Draw(self.im, "RGBA")

    def ell(self, x, y, rx, ry, fill):
        self.d.ellipse([(x - rx) * S, (y - ry) * S, (x + rx) * S, (y + ry) * S], fill=fill)

    def rect(self, x0, y0, x1, y1, fill):
        self.d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=fill)

    def rr(self, x0, y0, x1, y1, r, fill):
        self.d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius=r * S, fill=fill)

    def poly(self, pts, fill):
        self.d.polygon([(x * S, y * S) for x, y in pts], fill=fill)

    def line(self, pts, fill, w):
        P = [(x * S, y * S) for x, y in pts]
        self.d.line(P, fill=fill, width=int(w * S), joint="curve")
        for x, y in (pts[0], pts[-1]):
            self.ell(x, y, w / 2, w / 2, fill)

    def arc(self, x, y, rx, ry, a0, a1, fill, w):
        self.d.arc([(x - rx) * S, (y - ry) * S, (x + rx) * S, (y + ry) * S], a0, a1, fill=fill, width=int(w * S))

    def grad(self, y0, y1, c0, c1):
        for y in range(int(y0), int(y1)):
            t = (y - y0) / max(1, (y1 - y0))
            col = tuple(int(c0[i] + (c1[i] - c0[i]) * t) for i in range(3)) + (255,)
            self.d.rectangle([0, y * S, W * S, (y + 1) * S], fill=col)

    def text(self, x, y, s, size, fill, anchor="mm"):
        self.d.text((x * S, y * S), s, font=font(size), fill=fill, anchor=anchor)

    def blur(self, r):
        self.im = self.im.filter(ImageFilter.GaussianBlur(r * S))
        self._redraw()

    def glow(self, cx, cy, r, color, alpha=0.6, power=1.6):
        x0, y0 = int((cx - r) * S), int((cy - r) * S)
        n = int(2 * r * S)
        yy, xx = np.mgrid[0:n, 0:n]
        dd = np.sqrt((xx - n / 2) ** 2 + (yy - n / 2) ** 2) / (n / 2)
        m = (np.clip(1 - dd, 0, 1) ** power * alpha * 255).astype(np.uint8)
        layer = Image.new("RGB", (n, n), color)
        self.im.paste(layer, (x0, y0), Image.fromarray(m))
        self._redraw()

    def save(self, name, shift=150, vignette=0.45):
        im = self.im.resize((W, H), Image.LANCZOS).convert("RGB")
        a = np.asarray(im).astype(np.float32)
        yy, xx = np.mgrid[0:H, 0:W]
        d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / 1.4
        a *= (1 - vignette * np.clip(d, 0, 1) ** 2.2)[..., None]
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
        if shift:
            out = Image.new("RGB", (W, H))
            out.paste(im.crop((0, shift, W, H)), (0, 0))
            out.paste(im.crop((0, H - 1, W, H)).resize((W, shift)), (0, H - shift))
            im = out
        im.save(f"{OUT}/{name}.png")
        return im


SKIN = (226, 172, 134)
SKIN_SH = (190, 130, 98)
SKIN_HL = (244, 198, 162)
HAIR = (22, 20, 26)
HAIR_HL = (70, 76, 110)
YEL = (250, 204, 21)
YEL_SH = (214, 164, 10)
NAVY = (24, 30, 66)
WHITE = (246, 246, 246)


def shade(col, k):
    return tuple(max(0, min(255, int(v * k))) for v in col)


def limb(c, pts, col, w):
    c.line(pts, shade(col, 0.82), w)
    c.line([(x - w * 0.12, y - w * 0.12) for x, y in pts], col, w * 0.78)
    c.line([(x - w * 0.22, y - w * 0.2) for x, y in pts], shade(col, 1.12), w * 0.22)


def head(c, cx, cy, sc, skin=SKIN, hair=HAIR, style="messy", mood="determined", look=0, old=False, tone=None, mouth=None, blink=False):
    r = 90 * sc
    sh = shade(skin, 0.82)
    hl = shade(skin, 1.08)
    if style == "long":
        c.rr(cx - r * 1.08, cy - r * 0.95, cx + r * 1.08, cy + r * 2.1, 46 * sc, hair)
    # cuello
    c.rr(cx - 34 * sc, cy + r * 0.6, cx + 34 * sc, cy + r * 1.4, 14 * sc, sh)
    # orejas
    for sgn in (-1, 1):
        c.ell(cx + sgn * r * 0.97, cy + 10 * sc, 18 * sc, 26 * sc, sh)
        c.ell(cx + sgn * r * 0.97, cy + 10 * sc, 11 * sc, 17 * sc, shade(skin, 0.95))
    if style == "bun":
        c.ell(cx, cy - r * 1.12, r * 0.45, r * 0.4, (214, 214, 220))
        c.ell(cx - 8 * sc, cy - r * 1.18, r * 0.3, r * 0.2, (240, 240, 246, 140))
    # pelo trasero (detrás de la cara)
    if style == "messy":
        c.ell(cx, cy - 30 * sc, r * 1.03, r * 0.98, hair)
    elif style == "long":
        c.ell(cx, cy - 26 * sc, r * 1.04, r * 0.98, hair)
    elif style == "bun":
        c.ell(cx, cy - 26 * sc, r * 1.03, r * 0.96, (204, 204, 212))
    # cara con sombra
    c.ell(cx + 6 * sc, cy + 14 * sc, r * 0.97, r * 1.02, sh)
    c.ell(cx, cy + 8 * sc, r * 0.95, r * 1.0, skin)
    c.ell(cx - 24 * sc, cy - 20 * sc, r * 0.55, r * 0.45, (hl[0], hl[1], hl[2], 80))
    # flequillo y mechones
    def fringe(col, deep=1.0):
        c.poly([(cx - r * 0.95, cy + 2 * sc), (cx - r * 0.82, cy - 28 * sc * deep), (cx - r * 0.5, cy - 34 * sc * deep),
                (cx - r * 0.22, cy - 52 * sc * deep), (cx + 2 * sc, cy - 40 * sc * deep), (cx + r * 0.3, cy - 56 * sc * deep),
                (cx + r * 0.55, cy - 38 * sc * deep), (cx + r * 0.82, cy - 28 * sc * deep), (cx + r * 0.95, cy + 2 * sc),
                (cx + r * 1.0, cy - r * 0.6), (cx, cy - r * 1.08), (cx - r * 1.0, cy - r * 0.6)], col)
    if style == "messy":
        fringe(hair)
        tufts = [(-0.7, -0.78, -0.95, -1.22), (-0.35, -0.92, -0.42, -1.32), (0.0, -0.96, 0.12, -1.4), (0.35, -0.92, 0.68, -1.3),
                 (0.7, -0.76, 1.04, -1.02), (-0.92, -0.52, -1.22, -0.74)]
        for bx, by, tx, ty in tufts:
            c.poly([(cx + bx * r - 0.22 * r, cy + by * r + 24 * sc), (cx + tx * r, cy + ty * r), (cx + bx * r + 0.24 * r, cy + by * r + 24 * sc)], hair)
        c.line([(cx - r * 0.5, cy - r * 0.8), (cx - r * 0.1, cy - r * 0.96)], HAIR_HL, 6 * sc)
        c.line([(cx + r * 0.2, cy - r * 0.94), (cx + r * 0.55, cy - r * 0.86)], HAIR_HL, 6 * sc)
    elif style == "long":
        fringe(hair, 0.9)
        for sgn in (-1, 1):
            c.rr(cx + sgn * r * 0.78 - 20 * sc, cy - r * 0.5, cx + sgn * r * 0.78 + 28 * sc, cy + r * 1.5, 22 * sc, hair)
        c.line([(cx - r * 0.4, cy - r * 0.84), (cx + r * 0.2, cy - r * 0.9)], (96, 86, 108), 7 * sc)
    elif style == "bun":
        fringe((214, 214, 222), 0.9)
    elif style == "cap":
        c.ell(cx, cy - 74 * sc, r * 1.04, r * 0.6, (170, 36, 40))
        c.rr(cx - r * 0.35, cy - 46 * sc, cx + r * 1.4, cy - 24 * sc, 12 * sc, (140, 26, 30))
        c.ell(cx - 30 * sc, cy - 92 * sc, 30 * sc, 12 * sc, (230, 90, 90, 120))
    # ojos
    ex = 34 * sc
    for sgn in (-1, 1):
        ox = cx + sgn * ex
        if blink:
            c.ell(ox, cy + 14 * sc, 21 * sc, 14 * sc, shade(skin, 0.97))
            c.arc(ox, cy + 8 * sc, 19 * sc, 10 * sc, 20, 160, (30, 18, 16), 6 * sc)
        else:
            c.ell(ox, cy + 12 * sc, 19 * sc, 22 * sc, WHITE)
            c.ell(ox + look * 5 * sc, cy + 14 * sc, 13 * sc, 16 * sc, (74, 44, 30))
            c.ell(ox + look * 5 * sc, cy + 14 * sc, 7 * sc, 9 * sc, (12, 8, 8))
            c.ell(ox + look * 5 * sc - 5 * sc, cy + 7 * sc, 4.5 * sc, 4.5 * sc, (255, 255, 255))
            c.arc(ox, cy + 12 * sc, 19 * sc, 22 * sc, 195, 345, (30, 18, 16), 5 * sc)
        # cejas
        inner_up = mood in ("worry",)
        inner_low = mood in ("determined",)
        y_in = cy - 20 * sc - (10 * sc if inner_up else 0) + (6 * sc if inner_low else 0)
        y_out = cy - 24 * sc + (4 * sc if inner_up else 0) - (6 * sc if inner_low else 0)
        if mood == "open":
            y_in = y_out = cy - 34 * sc
        xi, xo = ox - sgn * 12 * sc, ox + sgn * 20 * sc
        c.line([(xi, y_in), (xo, y_out)], shade(hair, 1.0) if style != "bun" else (150, 150, 158), 9 * sc)
    # nariz
    c.ell(cx, cy + 40 * sc, 10 * sc, 7 * sc, shade(skin, 0.86))
    c.ell(cx - 2 * sc, cy + 36 * sc, 5 * sc, 3 * sc, (hl[0], hl[1], hl[2], 200))
    # boca
    if mouth == "small":
        c.ell(cx, cy + 66 * sc, 15 * sc, 9 * sc, (90, 28, 34))
    elif mouth == "wide":
        c.ell(cx, cy + 68 * sc, 18 * sc, 17 * sc, (90, 28, 34))
        c.ell(cx, cy + 75 * sc, 10 * sc, 6 * sc, (200, 90, 100))
    elif mood == "smile":
        c.arc(cx, cy + 56 * sc, 28 * sc, 16 * sc, 15, 165, (110, 40, 40), 6 * sc)
    elif mood == "worry":
        c.arc(cx, cy + 84 * sc, 22 * sc, 12 * sc, 200, 340, (110, 40, 40), 6 * sc)
    elif mood == "open":
        c.ell(cx, cy + 68 * sc, 17 * sc, 15 * sc, (90, 28, 34))
        c.ell(cx, cy + 74 * sc, 10 * sc, 6 * sc, (200, 90, 100))
    else:  # determined
        c.line([(cx - 15 * sc, cy + 68 * sc), (cx + 15 * sc, cy + 66 * sc)], (110, 40, 40), 6 * sc)
    c.ell(cx - 58 * sc, cy + 50 * sc, 17 * sc, 11 * sc, (236, 120, 110, 80))
    c.ell(cx + 58 * sc, cy + 50 * sc, 17 * sc, 11 * sc, (236, 120, 110, 80))
    if old:
        for dy in (-6, 2):
            c.arc(cx - ex - 18 * sc, cy + 24 * sc + dy * sc, 14 * sc, 8 * sc, 20, 160, (150, 100, 80, 150), 3 * sc)
            c.arc(cx + ex + 18 * sc, cy + 24 * sc + dy * sc, 14 * sc, 8 * sc, 20, 160, (150, 100, 80, 150), 3 * sc)
        c.arc(cx, cy + 10 * sc, 50 * sc, 20 * sc, 200, 340, (150, 100, 80, 120), 3 * sc)
    if tone == "mustache":
        c.poly([(cx - 40 * sc, cy + 52 * sc), (cx, cy + 46 * sc), (cx + 40 * sc, cy + 52 * sc), (cx + 24 * sc, cy + 66 * sc), (cx, cy + 58 * sc), (cx - 24 * sc, cy + 66 * sc)], (190, 190, 196))


def ball(c, x, y, r):
    c.ell(x + 6, y + r * 0.9, r * 1.0, r * 0.25, (0, 0, 0, 70))
    c.ell(x, y, r, r, (244, 244, 250))
    c.ell(x - r * 0.25, y - r * 0.3, r * 0.5, r * 0.4, (255, 255, 255, 110))
    for a in range(-90, 270, 72):
        cxp, cyp = x + r * 0.55 * math.cos(math.radians(a)), y + r * 0.55 * math.sin(math.radians(a))
        c.poly([(cxp + r * 0.22 * math.cos(math.radians(a + k)), cyp + r * 0.22 * math.sin(math.radians(a + k))) for k in range(0, 360, 72)], (40, 60, 120))
    c.d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], outline=(80, 80, 100), width=int(2.5 * S))


def kit(c, cx, ty, sc, arms="relaxed", mood_shirt=YEL, number=True, gy=None):
    """Camiseta amarilla, short azul oscuro con el 14. ty = parte alta del torso."""
    tw = 92 * sc
    c.rr(cx - tw, ty, cx + tw, ty + 235 * sc, 40 * sc, mood_shirt)
    c.rr(cx + tw * 0.25, ty + 10 * sc, cx + tw, ty + 235 * sc, 40 * sc, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    c.poly([(cx - 34 * sc, ty), (cx, ty + 52 * sc), (cx + 34 * sc, ty)], SKIN_SH)
    c.line([(cx - 40 * sc, ty + 2 * sc), (cx, ty + 58 * sc), (cx + 40 * sc, ty + 2 * sc)], (30, 64, 175), 9 * sc)
    c.rr(cx - tw, ty + 215 * sc, cx + tw, ty + 245 * sc, 8 * sc, NAVY)
    # short
    c.rr(cx - tw * 0.97, ty + 220 * sc, cx + tw * 0.97, ty + 330 * sc, 28 * sc, NAVY)
    c.line([(cx, ty + 232 * sc), (cx, ty + 330 * sc)], (12, 16, 40), 4 * sc)
    if number:
        c.d.text(((cx + tw * 0.5) * S, (ty + 285 * sc) * S), "14", font=font(34 * sc), fill=(255, 255, 255, 235), anchor="mm")


def matias_run(c, cx, gy, sc=1.4, mood="determined"):
    ty = gy - 640 * sc
    hip_y = ty + 270 * sc
    # pierna trasera (derecha del niño), levantada
    kx, ky = cx - 95 * sc, hip_y + 110 * sc
    fx, fy = cx - 175 * sc, gy - 130 * sc
    limb(c, [(cx - 36 * sc, hip_y + 40 * sc), (kx, ky)], SKIN, 58 * sc)
    c.line([(kx, ky), (fx, fy)], (22, 22, 26), 52 * sc)
    c.line([(kx - 6 * sc, ky - 6 * sc), (fx - 6 * sc, fy - 6 * sc)], (50, 50, 60), 14 * sc)
    c.ell(fx - 26 * sc, fy + 14 * sc, 50 * sc, 26 * sc, (18, 18, 22))
    # pierna delantera (izquierda del niño)
    kx2, ky2 = cx + 70 * sc, hip_y + 150 * sc
    limb(c, [(cx + 36 * sc, hip_y + 40 * sc), (kx2, ky2)], SKIN, 58 * sc)
    c.line([(kx2, ky2), (cx + 96 * sc, gy - 40 * sc)], (22, 22, 26), 52 * sc)
    c.line([(kx2 - 8 * sc, ky2 + 10 * sc), (cx + 90 * sc, gy - 48 * sc)], (60, 60, 72), 12 * sc)
    c.ell(cx + 120 * sc, gy - 22 * sc, 56 * sc, 26 * sc, (18, 18, 22))
    # brazos
    limb(c, [(cx - 84 * sc, ty + 50 * sc), (cx - 150 * sc, ty + 130 * sc), (cx - 118 * sc, ty + 60 * sc)], SKIN, 46 * sc)
    c.ell(cx - 116 * sc, ty + 52 * sc, 24 * sc, 24 * sc, SKIN)
    kit(c, cx, ty, sc)
    limb(c, [(cx + 84 * sc, ty + 50 * sc), (cx + 150 * sc, ty + 130 * sc), (cx + 120 * sc, ty + 200 * sc)], SKIN, 46 * sc)
    c.ell(cx + 118 * sc, ty + 205 * sc, 24 * sc, 24 * sc, SKIN)
    c.rr(cx - 100 * sc, ty + 18 * sc, cx - 60 * sc, ty + 84 * sc, 18 * sc, YEL)
    c.rr(cx + 60 * sc, ty + 18 * sc, cx + 100 * sc, ty + 84 * sc, 18 * sc, YEL_SH)
    head(c, cx + 8 * sc, ty - 90 * sc, 1.02 * sc, SKIN, HAIR, "messy", mood, look=1)


def matias_stand(c, cx, gy, sc=1.3, mood="open", arms_down=True):
    ty = gy - 640 * sc
    hip_y = ty + 270 * sc
    for sgn in (-1, 1):
        limb(c, [(cx + sgn * 40 * sc, hip_y + 40 * sc), (cx + sgn * 46 * sc, gy - 70 * sc)], SKIN, 58 * sc)
        c.line([(cx + sgn * 46 * sc, gy - 170 * sc), (cx + sgn * 46 * sc, gy - 36 * sc)], (22, 22, 26), 54 * sc)
        c.line([(cx + sgn * 46 * sc - 8 * sc, gy - 164 * sc), (cx + sgn * 46 * sc - 8 * sc, gy - 46 * sc)], (62, 62, 74), 10 * sc)
        c.ell(cx + sgn * 62 * sc, gy - 18 * sc, 54 * sc, 26 * sc, (18, 18, 22))
    for sgn in (-1, 1):
        limb(c, [(cx + sgn * 86 * sc, ty + 52 * sc), (cx + sgn * 128 * sc, ty + 150 * sc), (cx + sgn * 120 * sc, ty + 230 * sc)], SKIN, 46 * sc)
        c.ell(cx + sgn * 120 * sc, ty + 238 * sc, 23 * sc, 23 * sc, SKIN)
    kit(c, cx, ty, sc)
    c.rr(cx - 104 * sc, ty + 18 * sc, cx - 62 * sc, ty + 90 * sc, 18 * sc, YEL)
    c.rr(cx + 62 * sc, ty + 18 * sc, cx + 104 * sc, ty + 90 * sc, 18 * sc, YEL_SH)
    head(c, cx, ty - 92 * sc, 1.02 * sc, SKIN, HAIR, "messy", mood)


def hill_houses(c, base_y, top_y, seed=3, warm=1.0):
    """Ladera de Medellín con casas de ladrillo apiladas (se desenfoca después)."""
    rng = np.random.default_rng(seed)
    cols = [(196, 98, 64), (222, 150, 80), (178, 70, 56), (232, 190, 120), (120, 150, 170), (210, 120, 90), (240, 220, 170)]
    c.poly([(-50, base_y), (200, top_y + 80), (520, top_y), (820, top_y + 120), (1130, top_y + 40), (1130, base_y + 40), (-50, base_y + 40)], (70, 110, 70))
    for row in range(7):
        y = top_y + 60 + row * ((base_y - top_y - 60) / 7)
        x = rng.integers(-40, 60)
        while x < 1100:
            w = int(rng.integers(70, 130))
            h = int(rng.integers(55, 100))
            col = cols[int(rng.integers(0, len(cols)))]
            col = tuple(int(v * (0.8 + 0.12 * row) * warm) for v in col)
            c.rect(x, y - h, x + w, y, col)
            c.rect(x + 8, y - h + 12, x + 24, y - h + 32, (255, 230, 150, 200))
            c.poly([(x - 4, y - h), (x + w / 2, y - h - 18), (x + w + 4, y - h)], (140, 70, 50))
            x += w + int(rng.integers(4, 20))


def tree(c, x, y, s):
    c.rect(x - 8 * s, y - 90 * s, x + 8 * s, y, (70, 46, 30))
    c.ell(x, y - 130 * s, 80 * s, 70 * s, (46, 120, 60))
    c.ell(x - 40 * s, y - 100 * s, 55 * s, 45 * s, (60, 140, 70))


def scene1():
    c = C()
    c.grad(0, 700, (252, 214, 170), (255, 236, 205))
    c.grad(700, 1100, (255, 236, 205), (200, 220, 170))
    c.ell(760, 640, 220, 220, (255, 245, 210, 160))
    hill_houses(c, 940, 560, seed=3)
    tree(c, 120, 980, 1.6)
    tree(c, 960, 960, 1.4)
    # hinchada difusa a la derecha
    for i, x in enumerate(range(700, 1100, 70)):
        col = [(120, 130, 160), (170, 110, 100), (90, 100, 120), (200, 170, 120)][i % 4]
        c.ell(x, 1050 - (i % 3) * 20, 34, 40, (200, 150, 120))
        c.rr(x - 40, 1090 - (i % 3) * 20, x + 40, 1230 - (i % 3) * 20, 24, col)
    c.rect(0, 1000, W, 1920, (92, 158, 70))
    c.grad(1000, 1300, (140, 180, 90), (80, 150, 62))
    c.grad(1300, 1920, (80, 150, 62), (46, 110, 46))
    c.rect(0, 1020, W, 1030, (255, 255, 255, 120))
    for x in range(-40, 1100, 140):
        c.rect(x, 940, x + 12, 1040, (210, 200, 190))
    c.rect(0, 960, W, 972, (210, 200, 190))
    c.poly([(0, 1180), (480, 1160), (1100, 1260), (1100, 1330), (0, 1250)], (176, 130, 86))
    # niños atrás
    for (x, y, col) in ((150, 1160, (240, 240, 240)), (330, 1180, (240, 240, 240))):
        c.ell(x, y - 150, 36, 40, (200, 150, 120))
        c.ell(x, y - 160, 36, 28, (30, 26, 28))
        c.rr(x - 44, y - 112, x + 44, y + 20, 22, (130, 170, 220))
        c.rr(x - 38, y + 12, x + 38, y + 70, 16, NAVY)
    c.blur(7)
    c.glow(800, 640, 600, (255, 220, 150), 0.35)
    # polvo
    c.ell(520, 1470, 130, 38, (210, 180, 130, 130))
    c.ell(650, 1450, 110, 30, (220, 190, 140, 120))
    c.ell(380, 1480, 90, 26, (220, 190, 140, 110))
    c.ell(540, 1500, 250, 36, (0, 0, 0, 55))
    matias_run(c, 540, 1500, 1.12)
    ball(c, 745, 1480, 42)
    c.glow(300, 1000, 500, (255, 210, 140), 0.22)
    c.save("s1")


def scene2():
    c = C()
    c.grad(0, 800, (172, 208, 240), (250, 226, 190))
    c.ell(240, 220, 170, 56, (255, 255, 255, 190))
    c.ell(820, 330, 220, 56, (255, 255, 255, 160))
    hill_houses(c, 900, 520, seed=7)
    c.rect(0, 900, W, 1920, (96, 156, 76))
    c.grad(900, 1400, (130, 176, 90), (86, 150, 66))
    c.grad(1400, 1920, (86, 150, 66), (52, 112, 48))
    for x in range(-40, 1100, 110):
        c.rect(x, 860, x + 10, 960, (200, 188, 170))
    c.rect(0, 880, W, 892, (200, 188, 170))
    c.blur(6)
    c.glow(900, 420, 650, (255, 226, 170), 0.3)
    # Carolina
    cx, gy, sc = 250, 1500, 1.4
    c.ell(cx, gy + 4, 150, 26, (0, 0, 0, 60))
    ty = gy - 640 * sc
    hip = ty + 270 * sc
    for sgn in (-1, 1):
        limb(c, [(cx + sgn * 30 * sc, hip + 30 * sc), (cx + sgn * 34 * sc, gy - 34 * sc)], (52, 74, 140), 50 * sc)
        c.ell(cx + sgn * 40 * sc, gy - 16 * sc, 46 * sc, 24 * sc, (242, 242, 246))
    c.rr(cx - 88 * sc, ty, cx + 88 * sc, ty + 250 * sc, 38 * sc, (28, 44, 100))
    c.rr(cx + 20 * sc, ty + 10 * sc, cx + 88 * sc, ty + 250 * sc, 38 * sc, (20, 32, 78, 160))
    c.ell(cx + 46 * sc, ty + 70 * sc, 17 * sc, 17 * sc, (250, 204, 21))
    skin_c = (200, 146, 110)
    limb(c, [(cx - 80 * sc, ty + 50 * sc), (cx - 138 * sc, ty + 150 * sc), (cx - 66 * sc, ty + 210 * sc)], skin_c, 36 * sc)
    limb(c, [(cx + 80 * sc, ty + 50 * sc), (cx + 150 * sc, ty + 140 * sc), (cx + 110 * sc, ty + 190 * sc)], skin_c, 36 * sc)
    c.rr(cx + 50 * sc, ty + 130 * sc, cx + 190 * sc, ty + 270 * sc, 8, (240, 232, 200))
    c.rr(cx + 50 * sc, ty + 130 * sc, cx + 190 * sc, ty + 148 * sc, 6, (120, 90, 50))
    for i in range(4):
        c.line([(cx + 66 * sc, ty + 180 * sc + i * 22 * sc), (cx + 172 * sc, ty + 180 * sc + i * 22 * sc)], (130, 130, 130), 4)
    head(c, cx, ty - 92 * sc, 1.0 * sc, skin_c, (30, 22, 24), "long", "smile")
    # Matías
    c.ell(800, 1512, 190, 28, (0, 0, 0, 60))
    matias_stand(c, 800, 1500, 1.25, mood="open")
    ball(c, 970, 1480, 40)
    c.save("s2")


def scene3():
    c = C()
    c.grad(0, 1920, (36, 26, 40), (92, 56, 50))
    # luces tipo bokeh y pared
    rng = np.random.default_rng(5)
    for i in range(26):
        x, y, r = rng.integers(0, W), rng.integers(80, 900), rng.integers(30, 80)
        col = [(255, 200, 110), (255, 150, 90), (255, 230, 160)][i % 3]
        c.ell(x, y, r, r, col + (70,))
    c.rect(0, 1000, W, 1500, (122, 76, 44))
    c.blur(14)
    c.glow(540, 520, 520, (255, 190, 110), 0.45)
    # bombilla
    c.line([(540, 0), (540, 180)], (24, 18, 18), 6)
    c.ell(540, 206, 32, 40, (255, 232, 170))
    # mostrador
    c.rr(40, 1170, 1040, 1500, 18, (126, 78, 46))
    c.rect(40, 1170, 1040, 1214, (176, 118, 70))
    for y in (1270, 1370, 1450):
        c.rect(50, y, 1030, y + 6, (92, 58, 36))
    # bandeja de empanadas
    c.rr(100, 1120, 580, 1180, 14, (176, 176, 182))
    for x in (170, 250, 330, 410, 490):
        c.poly([(x - 44, 1118), (x - 20, 1060), (x + 20, 1060), (x + 44, 1118)], (218, 150, 62))
        c.ell(x, 1062, 24, 8, (240, 188, 100))
        c.ell(x - 10, 1090, 18, 8, (248, 210, 140, 140))
        c.poly([(x - 44, 1118), (x - 20, 1060), (x + 20, 1060), (x + 44, 1118)], (200, 120, 40, 60))
    # abuela
    cx, cy = 720, 760
    skin_a = (196, 140, 106)
    c.rr(cx - 150, cy + 110, cx + 150, 1190, 60, (204, 90, 112))
    c.rr(cx - 120, cy + 200, cx + 120, 1190, 30, (244, 238, 224))
    c.rr(cx + 40, cy + 120, cx + 150, 1190, 60, (160, 60, 82, 120))
    head(c, cx, cy, 1.45, skin_a, HAIR, "bun", "worry", look=-1, old=True)
    limb(c, [(cx + 125, cy + 200), (cx + 70, cy + 310), (cx + 14, cy + 290)], skin_a, 44)
    c.ell(cx, cy + 282, 34, 28, skin_a)
    limb(c, [(cx - 125, cy + 200), (cx - 165, cy + 340), (cx - 112, cy + 450)], skin_a, 44)
    for a in (-30, 0, 30):
        c.line([(cx + 195 + 20 * math.cos(math.radians(a)), cy + 260 + 20 * math.sin(math.radians(a))),
                (cx + 255 + 20 * math.cos(math.radians(a)), cy + 260 + 50 * math.sin(math.radians(a)))], (255, 222, 130, 220), 8)
    # Matías (busto)
    mx, my = 240, 840
    c.rr(mx - 112, my + 100, mx + 112, 1190, 44, YEL)
    c.rr(mx + 30, my + 110, mx + 112, 1190, 44, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    c.poly([(mx - 30, my + 98), (mx, my + 150), (mx + 30, my + 98)], SKIN_SH)
    c.line([(mx - 36, my + 100), (mx, my + 156), (mx + 36, my + 100)], (30, 64, 175), 8)
    head(c, mx, my, 1.08, SKIN, HAIR, "messy", "worry", look=1)
    c.save("s3")


def scene4():
    c = C()
    c.grad(0, 1920, (30, 40, 84), (64, 78, 124))
    rng = np.random.default_rng(9)
    for i in range(30):
        x, y, r = rng.integers(0, W), rng.integers(300, 1000), rng.integers(12, 40)
        c.ell(x, y, r, r, [(255, 220, 140), (255, 180, 100), (180, 210, 255)][i % 3] + (90,))
    c.ell(880, 300, 140, 140, (255, 244, 205, 235))
    c.rect(0, 1130, W, 1920, (120, 82, 54))
    c.blur(12)
    c.glow(880, 300, 500, (210, 220, 255), 0.25)
    c.glow(540, 1100, 520, (255, 196, 120), 0.3)
    # mesa
    c.rr(30, 1180, 1050, 1290, 22, (176, 124, 76))
    c.rr(30, 1180, 1050, 1210, 14, (206, 150, 96))
    c.rect(100, 1290, 152, 1800, (140, 96, 60))
    c.rect(930, 1290, 982, 1800, (140, 96, 60))
    # frasco la vaca del barrio
    c.rr(110, 950, 350, 1182, 36, (196, 228, 240, 150))
    c.rr(130, 918, 330, 966, 14, (190, 60, 60))
    for i in range(9):
        c.ell(156 + (i % 3) * 66, 1148 - (i // 3) * 42, 26, 26, (236, 196, 70))
        c.ell(150 + (i % 3) * 66, 1142 - (i // 3) * 42, 10, 8, (255, 238, 160))
    c.rr(120, 1020, 340, 1100, 8, (255, 255, 255, 60))
    # billetes y pasaje
    for bx, by, col in ((430, 1135, (122, 172, 124)), (520, 1114, (196, 156, 96)), (612, 1138, (148, 124, 196))):
        c.rr(bx, by, bx + 230, by + 102, 8, col)
        c.ell(bx + 115, by + 51, 28, 28, (255, 255, 255, 120))
    c.rr(790, 1098, 1010, 1190, 8, (250, 250, 240))
    c.rect(790, 1128, 1010, 1142, (190, 60, 60))
    c.text(900, 1168, "BUS · BOGOTÁ", 24, (60, 60, 60))
    # Matías busto
    mx, my = 560, 720
    c.rr(mx - 172, my + 130, mx + 172, 1190, 64, YEL)
    c.rr(mx + 40, my + 140, mx + 172, 1190, 64, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    c.poly([(mx - 36, my + 128), (mx, my + 190), (mx + 36, my + 128)], SKIN_SH)
    c.line([(mx - 42, my + 130), (mx, my + 196), (mx + 42, my + 130)], (30, 64, 175), 10)
    limb(c, [(mx - 150, my + 270), (mx - 100, 1170)], SKIN, 52)
    limb(c, [(mx + 150, my + 270), (mx + 190, 1170)], SKIN, 52)
    head(c, mx, my, 1.6, SKIN, HAIR, "messy", "worry")
    c.rr(60, 1360, 1020, 1560, 30, (0, 0, 0, 130))
    c.text(540, 1420, "Pasaje   $120.000", 62, (255, 255, 255))
    c.text(540, 1505, "Vaca del barrio   $120.000", 58, (255, 220, 120))
    c.save("s4")


def scene5():
    c = C()
    # ---- Panel A: bus de noche
    c.grad(0, 940, (14, 20, 46), (44, 56, 104))
    rng = np.random.default_rng(11)
    for i in range(40):
        x, y = rng.integers(0, W), rng.integers(60, 700)
        c.ell(x, y, 3, 3, (255, 255, 255, 190))
    c.ell(900, 170, 66, 66, (255, 244, 205))
    for i in range(14):
        y = int(rng.integers(140, 760))
        c.line([(int(rng.integers(-100, 900)), y), (int(rng.integers(300, 1200)), y)], (255, 214, 130, 90), 5)
    c.blur(6)
    # marco de ventana del bus
    c.rr(70, 90, 1010, 900, 60, (0, 0, 0, 0))
    c.rect(0, 0, 60, 940, (22, 24, 34))
    c.rect(1020, 0, W, 940, (22, 24, 34))
    c.rect(0, 0, W, 60, (22, 24, 34))
    c.rect(0, 840, W, 940, (30, 32, 44))
    # Don Hernán (derecha) y Matías (izquierda)
    skin_h = (190, 138, 104)
    c.rr(560, 560, 960, 940, 70, (70, 90, 120))
    head(c, 760, 470, 1.1, skin_h, (170, 170, 176), "cap", "smile", tone="mustache", old=True)
    c.rr(130, 620, 480, 940, 70, YEL)
    c.rr(300, 630, 480, 940, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 300, 500, 1.05, SKIN, HAIR, "messy", "determined", look=1)
    c.rr(180, 770, 420, 900, 26, (180, 60, 60))
    c.rr(250, 750, 350, 776, 12, (120, 30, 30))
    c.rr(30, 40, 150, 160, 30, (250, 204, 21))
    c.text(90, 100, "A", 90, (30, 30, 30))
    # ---- Panel B: cuarto de la abuela
    c.grad(940, 1920, (84, 52, 46), (56, 34, 32))
    c.ell(900, 1120, 40, 40, (255, 236, 180))
    c.glow(900, 1120, 520, (255, 200, 120), 0.45)
    c.rect(850, 1160, 950, 1180, (110, 76, 50))
    c.rr(40, 1420, 1040, 1700, 36, (196, 116, 126))
    for i in range(8):
        c.line([(120 + i * 120, 1440), (80 + i * 120, 1680)], (226, 156, 166), 9)
    c.rr(40, 1340, 640, 1470, 54, (244, 238, 228))
    head(c, 330, 1290, 1.12, (196, 140, 106), HAIR, "bun", "smile", old=True)
    # ojos cerrados de la abuela
    c.rect(280, 1296, 380, 1316, (196, 140, 106))
    for sgn in (-1, 1):
        c.arc(330 + sgn * 38, 1306, 20, 12, 20, 160, (50, 30, 26), 5)
    c.rr(40, 1420, 1040, 1700, 36, (196, 116, 126, 0))
    c.rr(690, 1300, 910, 1560, 46, YEL)
    c.rr(800, 1310, 910, 1560, 46, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 800, 1190, 1.0, SKIN, HAIR, "messy", "smile", look=-1)
    limb(c, [(700, 1400), (610, 1470)], SKIN, 40)
    c.ell(584, 1476, 28, 24, SKIN)
    c.rect(0, 930, W, 950, (255, 255, 255))
    c.rr(30, 980, 150, 1100, 30, (250, 204, 21))
    c.text(90, 1040, "B", 90, (30, 30, 30))
    c.save("s5", shift=0)


if __name__ == "__main__":
    scene1(); scene2(); scene3(); scene4(); scene5()
    ims = [Image.open(f"{OUT}/s{i}.png").resize((324, 576)) for i in range(1, 6)]
    sheet = Image.new("RGB", (324 * 5 + 40, 576), (20, 20, 20))
    for i, im in enumerate(ims):
        sheet.paste(im, (i * 334, 0))
    sheet.save("/home/claude/matias_video/tmp/contact2.png")
    print("ok")
