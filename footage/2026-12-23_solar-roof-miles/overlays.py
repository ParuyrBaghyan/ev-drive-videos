# Overlays for the solar-panel-on-an-EV Short (runs inside tools/render_footage.py globals).
# Stock clips are generic roads, labs and a solar farm; the test car is not shown (it was never named).
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(".?!:'$%,").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def src(d, y, s): text(d, CX, y, s, 38, GREY, stroke=6, name=SEMI)

def bars(d, rows, y0=500, unit="%", vmax=40.0):
    card(d, 90, y0, 990, y0 + 40 + 145 * len(rows))
    for i, (v, lab, col, k) in enumerate(rows):
        if k <= 0: continue
        yy = y0 + 65 + i * 145
        text(d, 140, yy, lab, 46, WHITE, anchor="lm", name=SEMI)
        rect(d, 140, yy + 35, 940, yy + 85, (70, 76, 100), r=16)
        rect(d, 140, yy + 35, 140 + 800 * (v / vmax) * smooth(clamp(k)), yy + 85, col, r=16)
        text(d, 940, yy, f"{v:g}{unit}", 60, col, anchor="rm")

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "FREE MILES FROM THE SUN", 54, WHITE)
    if lt < wt(s, "real"):
        text(d, CX, 620, "12 MILES", 200, YELLOW, stroke=20)
        text(d, CX, 790, "A DAY?", 110, WHITE, stroke=14)
    else:
        a = lt - wt(s, "real")
        card(d, 120, 500, 960, 940)
        text(d, CX, 570, "REAL TEST", 60, WHITE, name=SEMI)
        text(d, CX, 730, "< 2 MILES", 180 * clamp(pop(a / 0.3), 0.3, 1.1), RED, stroke=16)
        src(d, 870, "per day, on a real electric car")

def ov_study(d, lt, t, s):
    pill(d, CX, 430, "NATURE STUDY, DEC 2026", 54, WHITE)
    a = lt - wt(s, "double")
    if a > 0:
        pill(d, CX, 600, "PEROVSKITE", 80, LIME, k=clamp(pop(a / 0.3)))
        text(d, CX, 700, "+", 90, WHITE, stroke=10)
        pill(d, CX, 800, "SILICON", 80, LIME, k=clamp(pop((a - 0.2) / 0.3)))
    b = lt - wt(s, "winter")
    if b > 0:
        src(d, 930, "Tsinghua & Beihang universities, Ordos, Inner Mongolia")

def ov_lab(d, lt, t, s):
    pill(d, CX, 420, "SOLAR CELL EFFICIENCY", 58, WHITE)
    a = lt - wt(s, "35")
    b = lt - wt(s, "silicon")
    bars(d, ((34.6, "New double-layer cell", LIME, a / 0.5 if a > 0 else 0),
             (29.4, "Silicon alone (limit)", ORANGE, b / 0.5 if b > 0 else 0)), y0=520)
    if a > 0: src(d, 900, "lab cell, certified 34.63%")

def ov_reveal(d, lt, t, s):
    if lt < wt(s, "that"):
        pill(d, CX, 420, "ON THE CAR", 76, ORANGE, k=clamp(pop(lt / 0.3)))
        a = lt - wt(s, "half")
        if a > 0:
            card(d, 120, 510, 960, 960)
            text(d, CX, 580, "0.48 m\u00b2 panel", 60, WHITE, name=SEMI)
            b = lt - wt(s, "kilowatt")
            if b > 0:
                text(d, CX, 740, "0.56 kWh", 170 * clamp(pop(b / 0.3), 0.3, 1.1), YELLOW, stroke=16)
                text(d, CX, 880, "PER DAY", 60, WHITE, name=SEMI)
    else:
        a = lt - wt(s, "that")
        card(d, 120, 470, 960, 940)
        text(d, CX, 540, "THAT'S ABOUT", 56, WHITE, name=SEMI)
        text(d, CX, 700, "1.75 mi", 200 * clamp(pop(a / 0.3), 0.3, 1.1), RED, stroke=18)
        src(d, 860, "a day, for a typical electric SUV")

def ov_sim(d, lt, t, s):
    if lt < wt(s, "and", 1):
        pill(d, CX, 420, "THE 12 MILES = SIMULATION", 52, YELLOW, k=clamp(pop(lt / 0.3)))
        for i, (word, lab) in enumerate((("roof", "ROOF"), ("hood", "HOOD"), ("doors", "DOORS"))):
            a = lt - wt(s, word)
            if a > 0: pill(d, CX, 600 + i * 150, lab, 84, LIME, k=clamp(pop(a / 0.3)))
    else:
        a = lt - wt(s, "8")
        pill(d, CX, 420, "THE REAL PANEL", 66, WHITE)
        if a > 0:
            battery(d, CX, 660, 560, 100 - 8.5 * clamp(a / 0.6), ORANGE, "91.5%")
            src(d, 840, "of its starting power left")
        b = lt - wt(s, "51")
        if b > 0: pill(d, CX, 930, "AFTER 51 DAYS", 66, RED, fg=WHITE, k=clamp(pop(b / 0.3)))

def ov_ending(d, lt, t, s):
    text(d, CX, 450, "WOULD YOU...", 100, WHITE, stroke=12)
    for word, y, lab, col in (("pay", 640, "PAY FOR A SOLAR ROOF", LIME), ("roof", 830, "OR JUST PLUG IN", ORANGE)):
        a = lt - wt(s, word)
        if a > 0: pill(d, CX, y, lab, 70, col, k=clamp(pop(a / 0.3)))
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1530, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
