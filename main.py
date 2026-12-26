#!/usr/bin/env python3
"""Eight Arms, One Ramen Pot

An octopus chef running a ramen counter with all eight arms.
Original flat illustration drawn with Pillow shapes.
"""
import math, os, random
from PIL import Image, ImageDraw

W = H = 1024
random.seed(20261227)

def bowl(d, x, y, s=1.0):
    d.pieslice([x - 90 * s, y - 46 * s, x + 90 * s, y + 74 * s], 0, 180,
               fill=(44, 62, 96))
    d.ellipse([x - 90 * s, y - 46 * s, x + 90 * s, y - 6 * s],
              fill=(250, 238, 206))
    for i in range(4):                                          # noodles
        d.arc([x - 62 * s + i * 30 * s, y - 44 * s,
               x - 22 * s + i * 30 * s, y - 12 * s], 180, 360,
              fill=(240, 198, 110), width=max(2, int(6 * s)))
    d.ellipse([x + 18 * s, y - 44 * s, x + 62 * s, y - 14 * s],
              fill=(252, 250, 240))                             # egg
    d.ellipse([x + 30 * s, y - 36 * s, x + 50 * s, y - 20 * s],
              fill=(246, 166, 60))
    for i in range(6):                                          # spring onion
        ex, ey = x - 58 * s + i * 18 * s, y - 30 * s + (i % 2) * 10 * s
        d.ellipse([ex, ey, ex + 11 * s, ey + 7 * s], fill=(96, 168, 88))

def steam(d, x, y, s=1.0):
    for dx in (-34, 0, 34):
        pts = [(x + dx * s + 14 * s * math.sin(t / 26), y - t)
               for t in range(0, 110, 8)]
        d.line(pts, fill=(235, 240, 244), width=max(2, int(7 * s)))

def main():
    img = Image.new("RGB", (W, H), (58, 44, 52))                # warm night kitchen
    d = ImageDraw.Draw(img)
    for x in range(90, W, 190):                                 # paper lanterns
        d.line([x, 0, x, 70], fill=(30, 24, 28), width=5)
        d.ellipse([x - 52, 66, x + 52, 168], fill=(244, 120, 72))
        d.ellipse([x - 52, 96, x + 52, 138], fill=(250, 150, 88))
    d.rectangle([0, 760, W, H], fill=(122, 82, 54))             # counter
    d.rectangle([0, 760, W, 792], fill=(150, 104, 66))
    skin, dark = (238, 128, 110), (206, 96, 84)
    # eight arms first, each busy
    arms = [((430, 560), (250, 430), (170, 470)),               # ladling pot
            ((440, 610), (270, 640), (185, 700)),               # lifting noodles
            ((590, 560), (770, 430), (850, 470)),               # serving bowl
            ((580, 610), (760, 650), (845, 705)),               # chopsticks
            ((420, 660), (300, 800), (250, 850)),               # wiping counter
            ((600, 660), (720, 810), (775, 855)),               # egg tray
            ((460, 520), (380, 340), (330, 300)),               # ringing bell
            ((560, 520), (650, 340), (700, 300))]               # spice shaker
    for (x0, y0), (x1, y1), (x2, y2) in arms:
        pts = []
        for t in range(21):
            u = t / 20
            pts.append(((1 - u) ** 2 * x0 + 2 * (1 - u) * u * x1 + u * u * x2,
                        (1 - u) ** 2 * y0 + 2 * (1 - u) * u * y1 + u * u * y2))
        d.line(pts, fill=skin, width=44)
        d.ellipse([x2 - 27, y2 - 27, x2 + 27, y2 + 27], fill=skin)
        for t in range(3, 20, 4):                               # suckers
            x, y = pts[t]
            d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(250, 196, 178))
    # head with headband
    d.ellipse([392, 300, 632, 600], fill=skin)
    d.ellipse([430, 500, 594, 610], fill=(250, 196, 178))
    d.rectangle([392, 356, 632, 416], fill=(250, 248, 240))     # hachimaki
    d.ellipse([488, 364, 536, 408], fill=(206, 52, 48))        # red disc
    d.polygon([(632, 366), (716, 330), (700, 396), (632, 406)],
              fill=(250, 248, 240))                             # knot tails
    d.polygon([(632, 396), (706, 420), (668, 462), (632, 430)],
              fill=(238, 234, 224))
    d.ellipse([452, 446, 492, 492], fill=(34, 28, 30))          # focused eyes
    d.ellipse([532, 446, 572, 492], fill=(34, 28, 30))
    d.ellipse([464, 454, 478, 470], fill=(255, 255, 255))
    d.ellipse([544, 454, 558, 470], fill=(255, 255, 255))
    d.line([444, 430, 496, 444], fill=dark, width=10)           # brows
    d.line([580, 430, 528, 444], fill=dark, width=10)
    d.arc([486, 512, 538, 552], 200, 340, fill=dark, width=8)   # determined mouth
    d.ellipse([420, 500, 466, 530], fill=(246, 160, 140))       # cheeks
    d.ellipse([558, 500, 604, 530], fill=(246, 160, 140))
    # big pot left, bowls on counter
    d.rectangle([70, 520, 280, 700], fill=(70, 76, 88))
    d.ellipse([70, 492, 280, 548], fill=(96, 104, 118))
    d.ellipse([86, 500, 264, 540], fill=(238, 196, 128))
    steam(d, 175, 480)
    d.line([170, 470, 196, 400], fill=(150, 104, 66), width=12)  # ladle handle
    bowl(d, 850, 470, 0.95); steam(d, 850, 420, 0.8)
    bowl(d, 300, 872, 1.05); steam(d, 300, 818, 0.9)
    bowl(d, 512, 892, 1.15); steam(d, 512, 834)
    bowl(d, 724, 872, 1.05); steam(d, 724, 818, 0.9)
    d.line([845, 705, 900, 640], fill=(150, 104, 66), width=8)  # chopsticks
    d.line([858, 712, 918, 656], fill=(150, 104, 66), width=8)
    d.ellipse([306, 268, 356, 306], fill=(246, 198, 92))        # service bell
    d.rectangle([322, 252, 340, 272], fill=(200, 150, 60))
    d.rectangle([682, 238, 720, 302], fill=(206, 52, 48))       # spice shaker
    for _ in range(26):                                         # spice flecks
        x, y = random.gauss(700, 42), random.gauss(360, 60)
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(240, 120, 70))
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    img.save(os.path.join(out, "entry.png"))

if __name__ == "__main__":
    main()

# Revision 2026-12-26 afternoon: re-ran locally, output verified.
