# Overlays for the "19 of 19 Chinese cars got five Euro NCAP stars" Short (runs inside tools/render_footage.py globals).
# Stock clips show generic traffic, factories, roads and screens; no specific model or brand is shown. Names in words only.
import math
CX = W / 2
GREY = (210, 214, 230)
DIM = (90, 96, 112)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(".?!:'$%,").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def src(d, y, s): text(d, CX, y, s, 38, GREY, stroke=6, name=SEMI)

def pk(a): return clamp(pop(a / 0.3), 0.3, 1.1)

def star(d, x, y, r, col):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((x + rr * math.cos(ang), y + rr * math.sin(ang)))
    d.polygon(pts, fill=INK)
    inner = [(x + (px - x) * 0.82, y + (py - y) * 0.82) for px, py in pts]
    d.polygon(inner, fill=col)

def stars(d, y, n, lit, r=62, gap=150, k=1.0):
    x0 = CX - gap * (n - 1) / 2
    for i in range(n):
        star(d, x0 + i * gap, y, r * k, YELLOW if i < lit else DIM)

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "EURO NCAP 2026", 62, WHITE)
    text(d, CX, 610, "19 / 19", 230, LIME, stroke=22)
    text(d, CX, 760, "Chinese models", 60, WHITE, stroke=8, name=SEMI)
    a = lt - wt(s, "five")
    card(d, 150, 830, 930, 970)
    k = pk(a) if a > 0 else 1.0
    stars(d, 900, 5, 5 if a > 0 else 0, k=min(k, 1.0))

def ov_share(d, lt, t, s):
    a = lt - wt(s, "40")
    if a > 0:
        card(d, 120, 400, 960, 760)
        text(d, CX, 470, "CARS RATED IN 2026", 54, YELLOW)
        # 40 dots: 19 lime (Chinese), 21 white
        for i in range(40):
            r, c = divmod(i, 10)
            x = 220 + c * 71
            y = 560 + r * 52
            k = clamp((a - i * 0.025) / 0.2)
            if k > 0:
                col = LIME if i < 19 else WHITE
                rr = 22 * k
                d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=col)
    b = lt - wt(s, "rules")
    if b > 0: pill(d, CX, 830, "NEW TEST RULES", 56, WHITE, k=clamp(pop(b / 0.3)))
    c = lt - wt(s, "half")
    if c > 0:
        text(d, CX, 950, "19 of 40 = Chinese", 72 * pk(c), LIME, stroke=10)
        src(d, 1040, "Euro NCAP results, tally by Motor.es")

def ov_rivals(d, lt, t, s):
    a = lt - wt(s, "renault")
    if a > 0:
        card(d, 120, 400, 960, 600)
        text(d, CX, 455, "RENAULT TWINGO (NEW)", 54, WHITE)
        stars(d, 540, 5, 2, r=44, gap=110, k=pk(a))
    b = lt - wt(s, "volkswagen")
    if b > 0:
        card(d, 120, 640, 960, 860)
        text(d, CX, 695, "VW ID. CROSS  \u00b7  SKODA EPIQ", 50, WHITE)
        stars(d, 785, 5, 4, r=44, gap=110, k=pk(b))
    c = lt - wt(s, "unless")
    if c > 0: pill(d, CX, 940, "5 ONLY WITH PAID OPTIONS", 54, ORANGE, k=clamp(pop(c / 0.3)))

def ov_catch(d, lt, t, s):
    pill(d, CX, 420, "NOT PERFECT", 70, RED, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "one")
    if a > 0: text(d, CX, 520, "Hongqi EHS4", 60, WHITE, stroke=8, name=SEMI)
    b = lt - wt(s, "94")
    if b > 0:
        text(d, 330, 680, "94%", 150 * pk(b), LIME, stroke=16)
        text(d, 330, 790, "crash protection", 44, WHITE, stroke=6, name=SEMI)
    c = lt - wt(s, "43")
    if c > 0:
        text(d, 750, 680, "43%", 150 * pk(c), RED, stroke=16)
        text(d, 750, 790, "speed limits read", 44, WHITE, stroke=6, name=SEMI)
        src(d, 900, "Euro NCAP, via ChinaEVHome")

def ov_weak(d, lt, t, s):
    a = lt - wt(s, "speed")
    if a > 0:
        # a round speed-limit sign
        k = pk(a)
        r = 170 * k
        d.ellipse((CX - r, 640 - r, CX + r, 640 + r), fill=RED)
        r2 = r * 0.78
        d.ellipse((CX - r2, 640 - r2, CX + r2, 640 + r2), fill=WHITE)
        text(d, CX, 640, "?", 190 * k, INK)
    b = lt - wt(s, "lost")
    if b > 0: pill(d, CX, 900, "WHERE THEY LOST POINTS", 58, YELLOW, k=clamp(pop(b / 0.3)))

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "SOLD IN THE US?", 66, WHITE)
    a = lt - wt(s, "none")
    if a > 0: text(d, CX, 590, "0 of 19", 170 * pk(a), RED, stroke=18)
    b = lt - wt(s, "would")
    if b > 0: text(d, CX, 790, "WOULD YOU BUY ONE?", 76, YELLOW, stroke=10)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1530, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
