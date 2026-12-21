# Overlays for the Renault Twingo two-star Euro NCAP Short (runs inside tools/render_footage.py globals).
# Stock clips are generic cars; no Renault or Audi is shown or implied. Brands named in words only.
import math
CX = W / 2
GREY = (210, 214, 230); DIM = (90, 96, 120)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(".?!:'$%,").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def src(d, y, s): text(d, CX, y, s, 38, GREY, stroke=6, name=SEMI)

def star(d, x, y, r, col):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    d.polygon(pts, fill=col, outline=INK, width=6)

def stars(d, y, n, lt0, col=YELLOW, r=82):
    for i in range(5):
        x = CX + (i - 2) * 185
        on = i < n
        k = clamp(pop((lt0 - i * 0.12) / 0.3)) if lt0 > 0 else 0
        if k <= 0.02: continue
        star(d, x, y, r * k, col if on else DIM)

def bars(d, rows, y0=500):
    card(d, 90, y0, 990, y0 + 40 + 145 * len(rows))
    for i, (v, lab, col, k) in enumerate(rows):
        if k <= 0: continue
        yy = y0 + 65 + i * 145
        text(d, 140, yy, lab, 46, WHITE, anchor="lm", name=SEMI)
        rect(d, 140, yy + 35, 940, yy + 85, (70, 76, 100), r=16)
        rect(d, 140, yy + 35, 140 + 800 * (v / 100) * smooth(k), yy + 85, col, r=16)
        text(d, 940, yy, f"{v}%", 60, col, anchor="rm")

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "CRASH-TEST SAFETY RATING", 54, WHITE)
    text(d, CX, 610, "2 / 5", 240, RED, stroke=20)
    stars(d, 830, 2, lt + 0.6, r=78)

def ov_twingo(d, lt, t, s):
    if lt < wt(s, "it"):
        pill(d, CX, 430, "EURO NCAP, DEC 2026", 56, WHITE)
        a = lt - wt(s, "renault")
        if a > 0:
            pill(d, CX, 620, "RENAULT TWINGO", 88, YELLOW, k=clamp(pop(a / 0.3)))
            stars(d, 820, 2, a - 0.3, r=70)
    else:
        pill(d, CX, 450, "STARTS AT ABOUT", 60, WHITE)
        a = lt - wt(s, "20")
        if a > 0:
            text(d, CX, 640, "\u20ac20,000", 190 * clamp(pop(a / 0.3), 0.3, 1.1), LIME, stroke=18)
            src(d, 790, "Germany list price from \u20ac19,990")

def ov_crash(d, lt, t, s):
    if lt < wt(s, "but"):
        pill(d, CX, 420, "THE TWIST", 80, ORANGE, k=clamp(pop(lt / 0.3)))
        a = lt - wt(s, "74")
        if a > 0:
            card(d, 140, 520, 940, 900)
            text(d, CX, 590, "CRASH PROTECTION", 54, WHITE, name=SEMI)
            text(d, CX, 740, "74%", 200 * clamp(pop(a / 0.3), 0.3, 1.1), LIME, stroke=16)
            src(d, 850, "Euro NCAP score")
    else:
        pill(d, CX, 440, "SIDE-IMPACT TEST", 70, WHITE)
        a = lt - wt(s, "rear")
        if a > 0:
            pill(d, CX, 640, "REAR DOOR OPENED", 84, RED, fg=WHITE, k=clamp(pop(a / 0.3)))
            src(d, 780, "Euro NCAP flags a risk of being thrown out")

def ov_tech(d, lt, t, s):
    if lt < wt(s, "renault"):
        a = lt - wt(s, "avoids")
        pill(d, CX, 470, "LOST STARS ON", 64, WHITE)
        if a > 0: pill(d, CX, 650, "CRASH-AVOIDANCE TECH", 70, ORANGE, k=clamp(pop(a / 0.3)))
    else:
        a = lt - wt(s, "renault")
        pill(d, CX, 420, "ONLY WHAT THE LAW REQUIRES", 50, YELLOW, k=clamp(pop(a / 0.3)))
        if lt < wt(s, "safe"):
            pill(d, CX, 640, "DRIVER AIDS", 90, WHITE, k=clamp(pop((lt - wt(s, "driver")) / 0.3)) if lt > wt(s, "driver") else 0)
        b = lt - wt(s, "safe")
        c = lt - wt(s, "33")
        if b > 0:
            bars(d, ((43, "Crash avoidance", ORANGE, b / 0.5), (33, "Safe driving", RED, c / 0.5)))
            src(d, 890, "Euro NCAP, Renault Twingo")

def ov_audi(d, lt, t, s):
    if lt < wt(s, "audi"):
        pill(d, CX, 470, "RENAULT'S REASON", 66, WHITE)
        a = lt - wt(s, "price")
        if a > 0: pill(d, CX, 660, "KEEP THE PRICE LOW", 76, LIME, k=clamp(pop(a / 0.3)))
    else:
        card(d, 90, 400, 990, 960)
        text(d, CX, 470, "SAME WEEK, EURO NCAP", 48, GREY, name=SEMI)
        text(d, CX, 560, "Renault Twingo", 60, WHITE, name=SEMI)
        star_y = 650
        for i in range(5):
            star(d, CX + (i - 2) * 150, star_y, 58, YELLOW if i < 2 else DIM)
        a = lt - wt(s, "audi")
        if a > 0:
            text(d, CX, 770, "Audi A2 e-tron", 60, WHITE, name=SEMI)
        b = lt - wt(s, "5")
        if b > 0:
            for i in range(5):
                k = clamp(pop((b - i * 0.1) / 0.3))
                if k > 0.02: star(d, CX + (i - 2) * 150, 870, 58 * k, YELLOW)

def ov_ending(d, lt, t, s):
    text(d, CX, 450, "WOULD YOU...", 100, WHITE, stroke=12)
    for word, y, lab, col in (("safety", 640, "PAY FOR SAFETY TECH", LIME), ("cheaper", 830, "TAKE THE CHEAPER CAR", ORANGE)):
        a = lt - wt(s, word)
        if a > 0: pill(d, CX, y, lab, 70, col, k=clamp(pop(a / 0.3)))
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1530, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
