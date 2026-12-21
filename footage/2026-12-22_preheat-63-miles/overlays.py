# Overlays for the Green NCAP preheating Short (runs inside tools/render_footage.py globals).
# Stock clips are generic cars; no Tesla, Mercedes or Dacia is shown or implied.
CX = W / 2
GREY = (210, 214, 230); BLUE = (110, 200, 255)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(".?!:'$%,").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def src(d, y, s): text(d, CX, y, s, 38, GREY, stroke=6, name=SEMI)

def bars(d, rows, y0=510):
    card(d, 90, y0, 990, y0 + 40 + 145 * len(rows))
    for i, (v, lab, col, k) in enumerate(rows):
        if k <= 0: continue
        yy = y0 + 65 + i * 145
        text(d, 140, yy, lab, 44, WHITE, anchor="lm", name=SEMI)
        rect(d, 140, yy + 35, 940, yy + 85, (70, 76, 100), r=16)
        rect(d, 140, yy + 35, 140 + 800 * (v / 310) * smooth(k), yy + 85, col, r=16)
        text(d, 940, yy, f"{v} mi", 58, col, anchor="rm")

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "TESLA, FREEZING DAY", 60, WHITE)
    text(d, CX, 600, "-63", 260, RED, stroke=20)
    text(d, CX, 770, "MILES", 120, WHITE, stroke=14)
    a = lt - wt(s, "skipping")
    if a > 0: pill(d, CX, 920, "ONE SKIPPED TAP", 68, YELLOW, k=clamp(pop(a / 0.3)))

def ov_cold(d, lt, t, s):
    if lt < wt(s, "on"):
        a = lt - wt(s, "21")
        if a > 0: pill(d, CX, 450, "21 ELECTRIC CARS", 76, WHITE, k=clamp(pop(a / 0.3)))
        a = lt - wt(s, "19")
        if a > 0:
            text(d, CX, 650, "19\u00b0F", 230 * clamp(pop(a / 0.3), 0.3, 1.1), BLUE, stroke=18)
            src(d, 810, "Lab test: Green NCAP, Dec 2026")
    else:
        if lt < wt(s, "299"):
            pill(d, CX, 460, "SHORT COLD TRIPS", 80, BLUE)
            a = lt - wt(s, "tesla")
            if a > 0: pill(d, CX, 650, "TESLA MODEL Y", 84, WHITE, k=clamp(pop(a / 0.3)))
            return
        pill(d, CX, 420, "TESLA MODEL Y", 64, WHITE)
        bars(d, ((299, "Mild day (73\u00b0F)", LIME, (lt - wt(s, "299")) / 0.5), (144, "Cold short trips (19\u00b0F)", RED, (lt - wt(s, "144")) / 0.5)))
        src(d, 895, "Lab test, short trips added up. Green NCAP")

def ov_preheat(d, lt, t, s):
    if lt < wt(s, "tesla"):
        a = lt - wt(s, "warmed")
        if a > 0: pill(d, CX, 480, "PREHEAT", 110, ORANGE, k=clamp(pop(a / 0.3)))
        a = lt - wt(s, "plugged")
        if a > 0: pill(d, CX, 680, "STILL PLUGGED IN", 80, LIME, k=clamp(pop(a / 0.3)))
    else:
        pill(d, CX, 420, "TESLA MODEL Y AT 19\u00b0F", 60, WHITE)
        b = lt - wt(s, "207")
        bars(d, ((144, "Started cold", RED, 1), (207, "Preheated", LIME, b / 0.5)))
        if b > 0.5: pill(d, CX, 930, "+63 MILES", 80, YELLOW, k=clamp(pop((b - 0.5) / 0.3)))

def ov_why(d, lt, t, s):
    if lt < wt(s, "preheat"):
        a = lt - wt(s, "first")
        if a > 0:
            card(d, 110, 400, 970, 850)
            text(d, CX, 460, "POWER USED FOR HEATING", 48, WHITE, name=SEMI)
            for i, v in enumerate((1.0, 0.72, 0.42, 0.26, 0.2, 0.17)):
                x = 175 + i * 125; h = 250 * v * smooth((a - i * 0.12) / 0.4)
                rect(d, x, 770 - h, x + 95, 770, ORANGE if i < 2 else (120, 128, 150), r=12)
            text(d, 175, 808, "start", 38, GREY, anchor="lm", name=SEMI)
            text(d, 895, 808, "later (illustration)", 38, GREY, anchor="rm", name=SEMI)
    else:
        a = lt - wt(s, "wall")
        if a > 0: pill(d, CX, 460, "HEAT FROM THE WALL", 76, LIME, k=clamp(pop(a / 0.3)))
        a = lt - wt(s, "battery")
        if a > 0: battery(d, CX, 700, 480, 100 * smooth(a / 0.4), GREEN, "SAVED")

def ov_reveal(d, lt, t, s):
    if lt < wt(s, "a"):
        pill(d, CX, 520, "NOT EVERY CAR WINS", 74, ORANGE, k=clamp(pop(lt / 0.3)))
        return
    pill(d, CX, 420, "MILES GAINED BY PREHEATING", 50, WHITE)
    a = lt - wt(s, "88")
    card(d, 90, 500, 990, 690)
    text(d, 140, 595, "Mercedes EQE", 56, WHITE, anchor="lm", name=SEMI)
    if a > 0: text(d, 940, 595, "+88", 130 * clamp(pop(a / 0.3), 0.3, 1.1), LIME, anchor="rm")
    if lt > wt(s, "tiny"):
        card(d, 90, 720, 990, 910)
        text(d, 140, 790, "Dacia Spring", 56, WHITE, anchor="lm", name=SEMI)
        text(d, 140, 850, "weak insulation", 40, GREY, anchor="lm", name=SEMI)
        b = lt - wt(s, "3")
        if b > 0: text(d, 940, 815, "+3", 130 * clamp(pop(b / 0.3), 0.3, 1.1), RED, anchor="rm")
        src(d, 960, "At 19\u00b0F. Green NCAP")

def ov_catch(d, lt, t, s):
    if lt < wt(s, "start"):
        pill(d, CX, 420, "THE CATCH", 80, ORANGE, k=clamp(pop(lt / 0.3)))
        a = lt - wt(s, "plug")
        if a > 0: pill(d, CX, 620, "PLUG WHERE YOU PARK", 66, WHITE, k=clamp(pop(a / 0.3)))
        a = lt - wt(s, "electricity")
        if a > 0: pill(d, CX, 790, "NOT FREE", 90, RED, fg=WHITE, k=clamp(pop(a / 0.3)))
    else:
        pill(d, CX, 450, "START PREHEATING", 66, WHITE)
        a = lt - wt(s, "15")
        if a > 0:
            text(d, CX, 640, "15\u201320 MIN", 160 * clamp(pop(a / 0.3), 0.3, 1.1), LIME, stroke=16)
            text(d, CX, 780, "before you leave", 60, WHITE, stroke=8, name=SEMI)

def ov_ending(d, lt, t, s):
    text(d, CX, 460, "ARE YOU...", 100, WHITE, stroke=12)
    for word, y, lab, col in (("preheat", 640, "PREHEATER", ORANGE), ("freeze", 830, "FREEZER", BLUE)):
        a = lt - wt(s, word)
        if a > 0: pill(d, CX, y, lab, 100, col, k=clamp(pop(a / 0.3)))
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1530, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
