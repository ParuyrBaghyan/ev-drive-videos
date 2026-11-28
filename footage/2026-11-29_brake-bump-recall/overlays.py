# Overlays for "A Driveway Bump Can Fool the Brakes on 67,000 EVs" (runs inside tools/render_footage.py globals).
CX = W / 2
GREY = (210, 214, 230)

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def ov_hook(d, lt, t, s):
    pill(d, CX, 400, "BRAKE RECALL", 60, RED, fg=WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "bump")
    if a > 0:
        text(d, CX, 560, "ONE BUMP", 150 * clamp(pop(a / 0.3)), YELLOW, stroke=16)
    b = lt - wt(s, "sixty")
    if b > 0:
        text(d, CX, 770, "67,380", 170 * clamp(pop(b / 0.3)), WHITE, stroke=16)
        text(d, CX, 900, "ELECTRIC SUVs", 64, WHITE, stroke=10)

def ov_trap(d, lt, t, s):
    pill(d, CX, 400, "GM RECALL 26V717", 52, WHITE, k=clamp(pop(lt / 0.3)))
    text(d, CX, 480, "Lyriq · Vistiq · Celestiq · Blazer EV (performance AWD)", 30, GREY, stroke=6, name="Inter-SemiBold.otf")
    steps = [("gently", "1  LIGHT BRAKING", WHITE), ("turn", "2  SLOW, SHARP TURN", WHITE), ("dip", "3  BUMP OR DIP", YELLOW)]
    for i, (w, label, col) in enumerate(steps):
        k = clamp(pop((lt - wt(s, w)) / 0.3))
        if k > 0.02: pill(d, CX, 610 + i * 130, label, 56, col, k=k)

def ov_computer(d, lt, t, s):
    pill(d, CX, 400, "BRAKE SOFTWARE", 56, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "slipping")
    if a > 0: pill(d, CX, 540, "\"WHEEL SLIPPING!\"", 64, YELLOW, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "eases")
    if b > 0:
        k = clamp(smooth(b / 0.9))
        card(d, 140, 640, 940, 820)
        text(d, 180, 690, "BRAKE PRESSURE", 36, WHITE, anchor="lm", stroke=6)
        rect(d, 180, 730, 900, 790, (60, 64, 80), r=16)
        rect(d, 180, 730, 180 + 720 * (1 - 0.7 * k), 790, ORANGE, r=16)
    c = lt - wt(s, "rolling")
    if c > 0: pill(d, CX, 920, "CAR KEEPS ROLLING", 58, RED, fg=WHITE, k=clamp(pop(c / 0.3)))

def ov_crashes(d, lt, t, s):
    a = lt - wt(s, "twenty")
    if a > 0:
        text(d, CX, 470, "20", 190 * clamp(pop(a / 0.3)), ORANGE, stroke=16)
        text(d, CX, 590, "MINOR CRASHES", 64, WHITE, stroke=10)
        text(d, CX, 650, "+ 2 minor injuries reported · GM filing via autoevolution", 28, GREY, stroke=6, name="Inter-SemiBold.otf")
    b = lt - wt(s, "garage")
    if b > 0: pill(d, CX, 790, "LYRIQ HIT A GARAGE", 56, WHITE, k=clamp(pop(b / 0.3)))
    c = lt - wt(s, "earlier")
    if c > 0: pill(d, CX, 910, "AFTER AN EARLIER FIX", 52, RED, fg=WHITE, k=clamp(pop(c / 0.3)))

def ov_cure(d, lt, t, s):
    pill(d, CX, 420, "THE FIX", 60, LIME, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "free")
    if a > 0:
        text(d, CX, 590, "FREE", 150 * clamp(pop(a / 0.3)), LIME, stroke=16)
        text(d, CX, 710, "SOFTWARE UPDATE", 70, WHITE, stroke=10)
    b = lt - wt(s, "air")
    if b > 0: pill(d, CX, 860, "OVER THE AIR (OR AT A DEALER)", 46, WHITE, k=clamp(pop(b / 0.3)))

def ov_ending(d, lt, t, s):
    pill(d, CX, 430, "BRAKES + UPDATES", 60, WHITE, k=clamp(pop(lt / 0.3)))
    k = clamp(pop((lt - wt(s, "smarter")) / 0.3))
    if k > 0.02: pill(d, CX, 600, "SMARTER?", 72, LIME, k=k)
    k2 = clamp(pop((lt - wt(s, "scarier")) / 0.3))
    if k2 > 0.02: pill(d, CX, 760, "OR SCARIER? ↓", 72, RED, fg=WHITE, k=k2)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
