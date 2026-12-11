"""Escenas del capítulo 11 (ganó A del cap 10: Matías se va solo a Buenos Aires).
1-2 la abuela empaca (clínica) · 3 Carolina se despide · 4-5 Buenos Aires: Mauro y la regla del celular · 6 decisión."""
import os
import sys

sys.path.insert(0, "/home/claude/matias_tools")
import art2
import art_cap2 as A2
import art_cap6 as A6
import art_cap7b as A7
import art_cap9 as A9
import art_cap10 as A10

OUT11 = "/home/claude/matias_video11/frames"
os.makedirs(OUT11, exist_ok=True)
art2.OUT = OUT11
A7.art2.OUT = OUT11

scene1 = A7.clinica("s1", "smile", "smile")
scene2 = A7.clinica("s2", "worry", "smile")
scene3 = A6.busts("s3", "worry")
scene4 = A10.busts_mauro("s4", "open", "smile")
scene5 = A10.busts_mauro("s5", "worry", "determined")
scene6 = A10.decision

if __name__ == "__main__":
    A6.art2.OUT = OUT11
    for i in range(1, 7):
        art2.OUT = OUT11
        globals()[f"scene{i}"]()
    from PIL import Image
    os.makedirs("/home/claude/matias_video11/tmp", exist_ok=True)
    ims = [Image.open(f"{OUT11}/s{i}.png").resize((270, 480)) for i in range(1, 7)]
    sheet = Image.new("RGB", (280 * 6, 480), (20, 20, 20))
    for i, im in enumerate(ims):
        sheet.paste(im, (i * 280, 0))
    sheet.save("/home/claude/matias_video11/tmp/contact.png")
    print("ok")
