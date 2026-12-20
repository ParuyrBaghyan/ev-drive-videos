# Overlays for the Nissan Leaf price-hike Short (runs inside tools/render_footage.py globals).
# Stock clips are generic cars; no Nissan or Chevy car is shown or implied.
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(".?!:'$%").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def src(d, y, s): text(d, CX, y, s, 38, GREY, stroke=6, name=SEMI)

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "CHEAPEST NISSAN LEAF", 60, WHITE)
    text(d, CX, 610, "+$5,200", 210, RED, stroke=18)
    a = lt - wt(s, "cheapest")
    if a > 0: pill(d, CX, 800, "YOU PAY MORE", 80, YELLOW, k=clamp(pop(a / 0.3)))

def ov_prices(d, lt, t, s):
    a = lt - wt(s, "29,990")
    if a > 0:
        pill(d, CX, 420, "STARTING PRICE (MSRP)", 56, WHITE)
        b = lt - wt(s, "35,190")
        card(d, 90, 510, 990, 840)
        for i, (v, lab, col, k) in enumerate(((29990, "2026 Leaf S+", LIME, a / 0.6), (35190, "2027 Leaf SV+", RED, b / 0.6))):
            if k <= 0: continue
            yy = 580 + i * 150
            text(d, 140, yy, lab, 46, WHITE, anchor="lm", name=SEMI)
            rect(d, 140, yy + 35, 940, yy + 85, (70, 76, 100), r=16)
            rect(d, 140, yy + 35, 140 + 800 * (v / 36000) * smooth(k), yy + 85, col, r=16)
            text(d, 940, yy, f"${v:,}", 58, col, anchor="rm")
        src(d, 900, "Before destination fee. Nissan, via Electrek / InsideEVs")
    else:
        pill(d, CX, 520, "LAST YEAR'S BASE LEAF", 70, WHITE, k=clamp(pop(lt / 0.3)))
        a = lt - wt(s, "dropped")
        if a > 0:
            text(d, CX, 680, "DROPPED", 150 * clamp(pop(a / 0.3), 0.3, 1.1), RED, stroke=16)

def ov_range(d, lt, t, s):
    a = lt - wt(s, "twist")
    if lt < wt(s, "303"):
        if a > 0: pill(d, CX, 450, "THE TWIST", 84, ORANGE, k=clamp(pop(a / 0.3)))
        a = lt - wt(s, "farther")
        if a > 0: text(d, CX, 640, "MORE RANGE?", 130, WHITE, stroke=14)
    else:
        pill(d, CX, 420, "EPA RANGE", 64, WHITE)
        b = lt - wt(s, "288")
        card(d, 90, 510, 990, 840)
        for i, (v, lab, col, k) in enumerate(((303, "Old base Leaf ($29,990)", LIME, (lt - wt(s, "303")) / 0.5), (288, "New base Leaf ($35,190)", RED, b / 0.5))):
            if k <= 0: continue
            yy = 580 + i * 150
            text(d, 140, yy, lab, 44, WHITE, anchor="lm", name=SEMI)
            rect(d, 140, yy + 35, 940, yy + 85, (70, 76, 100), r=16)
            rect(d, 140, yy + 35, 140 + 800 * (v / 320) * smooth(k), yy + 85, col, r=16)
            text(d, 940, yy, f"{v} mi", 58, col, anchor="rm")
        if b > 0.6: pill(d, CX, 920, "-15 MILES", 70, ORANGE, k=clamp(pop((b - 0.6) / 0.3)))

def ov_extras(d, lt, t, s):
    a = lt - wt(s, "screen")
    if a > 0:
        card(d, 140, 400, 940, 620)
        text(d, CX, 460, "BASE SCREEN", 52, WHITE, name=SEMI)
        text(d, CX, 550, "14.3\"  >  12.3\"", 96, ORANGE)
    a = lt - wt(s, "heated")
    if a > 0:
        pill(d, CX, 720, "HEATED FRONT SEATS", 64, WHITE, k=clamp(pop(a / 0.3)))
        b = lt - wt(s, "extra")
        if b > 0:
            pill(d, CX, 850, "NOW OPTIONAL", 84, RED, fg=WHITE, k=clamp(pop(b / 0.3)))
            src(d, 950, "On the 2027 Leaf SV+")

def ov_shelved(d, lt, t, s):
    a = lt - wt(s, "streamlined")
    if a > 0:
        text(d, CX, 450, "\u201cSTREAMLINED\u201d", 110, WHITE, stroke=14)
        src(d, 540, "Nissan, on its 2027 Leaf lineup")
    a = lt - wt(s, "cheaper")
    if a > 0:
        card(d, 140, 620, 940, 830)
        text(d, CX, 690, "Cheaper Leaf S", 64, WHITE)
        text(d, CX, 770, "smaller battery", 50, GREY, name=SEMI)
        b = lt - wt(s, "never")
        if b > 0: pill(d, CX, 910, "NEVER CAME TO THE US", 54, RED, fg=WHITE, k=clamp(pop(b / 0.3)))

def ov_bolt(d, lt, t, s):
    a = lt - wt(s, "bolt")
    if a > 0: pill(d, CX, 450, "CHEVY BOLT", 84, WHITE, k=clamp(pop(a / 0.3)))
    a = lt - wt(s, "cheapest")
    if a > 0:
        text(d, CX, 610, "$28,995", 150, LIME, stroke=16)
        src(d, 700, "Starting price incl. destination")
    a = lt - wt(s, "ends")
    if a > 0:
        pill(d, CX, 830, "ENDING: JAN 2027", 70, RED, fg=WHITE, k=clamp(pop(a / 0.3)))
        src(d, 930, "Reported by GM Authority")

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "MORE MONEY, LESS RANGE", 60, YELLOW, k=clamp(pop(lt / 0.3)))
    text(d, CX, 570, "WOULD YOU?", 130, WHITE, stroke=14)
    for word, y, lab, col in (("yes", 740, "YES", LIME), ("no", 900, "NO", RED)):
        a = lt - wt(s, word)
        if a > 0: pill(d, CX, y, lab, 104, col, fg=INK if col == LIME else WHITE, k=clamp(pop(a / 0.3)))
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1530, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
