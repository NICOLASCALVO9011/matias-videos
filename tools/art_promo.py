"""Promo: Matías hablando a cámara."""
import sys
sys.path.insert(0, "/home/claude/matias_tools")
import art2
import art_cap9 as A9
from art2 import *  # noqa
OUT = "/home/claude/matias_promo/frames"
art2.OUT = OUT


def scene1():
    c = C()
    A9.field(c, 780)
    A9.crowd(c, 560, 700, 11)
    c.blur(5)
    c.glow(540, 1000, 760, (255, 214, 120), 0.45)
    c.rr(190, 1230, 890, 1920, 90, YEL)
    c.rr(540, 1240, 890, 1920, 90, (YEL_SH[0], YEL_SH[1], YEL_SH[2], 150))
    c.rect(500, 1190, 580, 1260, SKIN)
    head(c, 540, 1010, 1.55, SKIN, HAIR, "messy", "smile", look=0)
    c.save("s1", shift=0)
