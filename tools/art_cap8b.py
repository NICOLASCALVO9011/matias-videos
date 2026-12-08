"""Escenas del capítulo 8 (ganó B del cap 7: Matías rechaza el trato de Santi).
1-2 cuartico (Matías dice no · Santi) · 3-4 clínica (abuela · Matías) · 5 Carolina ofrece el adelanto · 6 decisión."""
import os
import sys

sys.path.insert(0, "/home/claude/matias_tools")
import art2
import art_cap7b as A7
import art_cap6 as A6
import art_cap4 as A4
from art2 import *  # noqa
from art_cap2 import pitch_bg, SKIN_C  # noqa

OUT8 = "/home/claude/matias_video8b/frames"
os.makedirs(OUT8, exist_ok=True)
art2.OUT = OUT8
A7.art2.OUT = OUT8


def decision():
    """A) acepta el adelanto del club (firma 3 años)  B) lo rechaza y pide ayuda al barrio (rifa)."""
    c = C()
    pitch_bg(c, 560)
    c.rect(0, 940, W, 1920, (88, 150, 76))
    c.grad(940, 1920, (126, 76, 62), (70, 42, 58))
    c.blur(5)
    c.glow(560, 1460, 760, (255, 200, 120), 0.45)
    # A: Matías y Carolina con el contrato
    c.rr(130, 620, 480, 940, 70, YEL)
    c.rr(300, 630, 480, 940, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 300, 500, 1.05, SKIN, HAIR, "messy", "worry", look=1)
    c.rr(600, 620, 950, 940, 70, (28, 44, 100))
    c.rr(780, 630, 950, 940, 70, (20, 32, 78, 150))
    head(c, 780, 500, 1.0, SKIN_C, (30, 22, 24), "long", "smile")
    c.rr(430, 760, 640, 930, 8, (240, 232, 200))
    c.text(535, 800, "3 AÑOS", 34, (120, 40, 40))
    # B: Matías con la rifa del barrio
    c.rr(130, 1560, 480, 1900, 70, YEL)
    c.rr(300, 1570, 480, 1900, 70, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    head(c, 300, 1420, 1.1, SKIN, HAIR, "messy", "determined", look=1)
    c.rr(560, 1380, 1010, 1640, 24, (250, 204, 21))
    c.text(785, 1450, "RIFA", 90, (30, 30, 30))
    c.text(785, 1550, "POR LA ABUELA", 44, (30, 30, 30))
    c.rect(0, 930, W, 950, (255, 255, 255))
    c.rr(30, 980, 150, 1100, 30, (250, 204, 21))
    c.text(90, 1040, "B", 90, (30, 30, 30))
    c.rr(30, 40, 150, 160, 30, (250, 204, 21))
    c.text(90, 100, "A", 90, (30, 30, 30))
    c.save("s6", shift=0)


scene1 = A7.cuartico("s1", "determined", "worry", "worry")
scene2 = A7.cuartico("s2", "determined", "open", "worry")
scene3 = A7.clinica("s3", "worry", "worry")
scene4 = A7.clinica("s4", "determined", "smile")
scene5 = A6.busts("s5", "determined")
scene6 = decision

if __name__ == "__main__":
    A6.art2.OUT = OUT8
    for i in range(1, 7):
        art2.OUT = OUT8
        globals()[f"scene{i}"]()
    from PIL import Image
    ims = [Image.open(f"{OUT8}/s{i}.png").resize((270, 480)) for i in range(1, 7)]
    sheet = Image.new("RGB", (280 * 6, 480), (20, 20, 20))
    for i, im in enumerate(ims):
        sheet.paste(im, (i * 280, 0))
    sheet.save("/home/claude/matias_video8b/tmp/contact.png")
    print("ok")
