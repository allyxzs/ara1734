#!/usr/bin/env python3
"""Generate logo.svg, print.png and demo.gif (PIL only, deterministic): American Football Play Caller."""
import math, os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = "#a78bfa"; TITLE = 'American Football Play Caller'
SUB = 'Down, distance, decision — think like the sideline.'; N = "1734"; SHAPE = "yard"; SCORE = "69"
METRICS = [('Conversion chance', '63%'), ('Field position', '68'), ('Clock urgency', '47')]
def rgb(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
A = rgb(ACCENT); BG = rgb("#100a24"); CARD = rgb("#1d1438"); TXT = (244, 247, 245); MUT = rgb("#c4b5e8")
def font(s, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, s) if os.path.exists(p) else ImageFont.load_default()
def hero(d, t):
    cx, cy = 600, 430
    if SHAPE == "court":
        d.rounded_rectangle([220, 290, 980, 570], 18, outline=A+(255,), width=4)
        d.line([cx, 290, cx, 570], fill=A+(160,), width=3)
        d.ellipse([cx-70, cy-70, cx+70, cy+70], outline=A+(200,), width=3)
        pts = [(330,430),(470,340),(470,520),(680,375),(830,470)]
    elif SHAPE == "arc":
        d.rounded_rectangle([220, 280, 980, 580], 18, outline=A+(255,), width=4)
        d.arc([180, 300, 520, 560], -80, 80, fill=A+(255,), width=4)
        d.arc([180, 255, 650, 605], -70, 70, fill=A+(170,), width=3)
        d.rectangle([220, 385, 240, 475], fill=A+(255,))
        pts = [(560,320),(640,430),(560,540),(790,350),(790,510),(900,430),(430,430)]
    elif SHAPE == "lineout":
        d.line([220, 565, 980, 565], fill=A+(255,), width=4)
        pts = [(400,360),(600,300),(800,360)]
        for (x, y) in pts:
            d.line([x-34, 565, x-12, y+55], fill=A+(255,), width=7)
            d.line([x+34, 565, x+12, y+55], fill=A+(255,), width=7)
            d.line([x, y+30, x, y+90], fill=A+(255,), width=7)
        d.ellipse([578, 252, 622, 282], fill=A+(255,))
    elif SHAPE == "yard":
        d.rounded_rectangle([180, 300, 1020, 560], 16, outline=A+(255,), width=4)
        for i in range(11):
            x = 180 + i*84
            d.line([x, 300, x, 560], fill=A+(220 if i == 5 else 110,), width=3 if i == 5 else 2)
            d.text((x-12, 572), str(i*10 if i <= 5 else (10-i)*10), font=font(17, True), fill=A)
        mx = 180 + int(84*6.8)
        d.line([mx, 285, mx, 575], fill=(255,255,255,255), width=5)
        pts = [(mx, 430)]
    else:  # diamond
        d.polygon([(cx,275),(880,430),(cx,585),(320,430)], outline=A+(255,), width=4)
        d.polygon([(cx,345),(760,430),(cx,520),(440,430)], outline=A+(160,), width=3)
        pts = [(cx,585),(880,430),(cx,275),(320,430),(cx,440)]
    shown = max(1, int(round(len(pts)*t)))
    for i in range(shown):
        x, y = pts[i]
        d.ellipse([x-30, y-30, x+30, y+30], fill=A+(120+int(i*16),), outline=A+(255,), width=3)
        d.text((x-8, y-14), str(i+1), font=font(24, True), fill=TXT)
    d.text((cx-70, 240), SCORE + " / 100", font=font(34, True), fill=A)
def frame(t=1.0):
    W, H = 1200, 750; im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im, "RGBA")
    for i in range(28):
        d.ellipse([W-420+i*6, -260+i*4, W+80-i*2, 240-i*2], fill=A+(7,))
    d.rounded_rectangle([48, 44, W-48, H-44], 32, fill=CARD+(235,), outline=A+(120,), width=2)
    d.text((88, 76), f"ARA {N}", font=font(26, True), fill=A)
    d.text((88, 112), TITLE, font=font(44, True), fill=TXT)
    d.text((88, 172), SUB, font=font(24), fill=MUT)
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = W-330+i*78; d.rounded_rectangle([x, 74, x+62, 114], 20, fill=A+(255,) if i == 0 else (24, 24, 28, 255))
        d.text((x+16, 83), lab, font=font(20, True), fill=(16, 20, 24) if i == 0 else TXT)
    hero(d, t)
    for i, (lab, val) in enumerate(METRICS):
        x = 88+i*348; d.rounded_rectangle([x, 628, x+316, 700], 20, fill=BG+(255,), outline=A+(110,))
        d.text((x+22, 640), lab[:30], font=font(18), fill=MUT); d.text((x+22, 664), val, font=font(30, True), fill=TXT)
    d.rounded_rectangle([88, 716, 88+int(1024*t), 726], 5, fill=A+(255,))
    return im
LOGO = '<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 240 240"><rect width="240" height="240" rx="52" fill="#100a24"/><circle cx="120" cy="104" r="62" fill="none" stroke="#a78bfa" stroke-width="10"/><circle cx="120" cy="104" r="16" fill="#a78bfa"/><path d="M58 104 H182 M120 42 V166" stroke="#a78bfa" stroke-width="6" opacity=".55"/><text x="120" y="212" fill="#a78bfa" font-size="30" font-weight="800" text-anchor="middle" font-family="sans-serif">1734</text></svg>\n'
if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    with open(os.path.join(ROOT, "assets", "logo.svg"), "w") as f: f.write(LOGO)
    frame(1.0).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(0.15+0.85*i/11) for i in range(12)] + [frame(1.0)]*4
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True, append_images=frames[1:], duration=140, loop=0)
    print("assets ok")
