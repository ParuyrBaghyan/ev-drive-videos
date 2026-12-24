# Overlays for the Slate Truck ($24,950, no touchscreen) Short (runs inside tools/render_footage.py globals).
# Stock clips show generic roads, factories, chargers and screens; no Slate or Ford vehicle is shown or implied. Names in words only.
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(".?!:'$%,").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def src(d, y, s): text(d, CX, y, s, 38, GREY, stroke=6, name=SEMI)

def pk(a): return clamp(pop(a / 0.3), 0.3, 1.1)

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "ELECTRIC PICKUP", 62, WHITE)
    text(d, CX, 620, "$24,950", 220, LIME, stroke=22)
    src(d, 760, "starting price, before delivery fee")
    a = lt - wt(s, "touchscreen")
    if a > 0: pill(d, CX, 900, "NO TOUCHSCREEN", 76, RED, k=clamp(pop(a / 0.3)))

def ov_start(d, lt, t, s):
    pill(d, CX, 420, "SLATE AUTO", 76, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "bezos")
    if a > 0: text(d, CX, 560, "backed by Jeff Bezos", 56, GREY, stroke=8, name=SEMI)
    b = lt - wt(s, "indiana")
    if b > 0:
        card(d, 140, 660, 940, 960)
        text(d, CX, 740, "PRODUCTION STARTED", 58, YELLOW)
        text(d, CX, 860, "DEC 21, 2026", 120 * pk(b), WHITE, stroke=12)

def ov_missing(d, lt, t, s):
    pill(d, CX, 420, "WHAT YOU DON'T GET", 64, WHITE)
    items = (("power", "POWER WINDOWS"), ("screen", "BIG SCREEN"), ("paint", "PAINT"))
    for i, (w, lab) in enumerate(items):
        a = lt - wt(s, w)
        if a > 0:
            y = 560 + i * 130
            k = pk(a)
            text(d, 230, y, "X", 80 * k, RED, stroke=10)
            text(d, 320, y, lab, 70, WHITE, anchor="lm", stroke=10)
    b = lt - wt(s, "gray")
    if b > 0: pill(d, CX, 960, "EVERY TRUCK: GRAY", 60, GREY, k=clamp(pop(b / 0.3)))

def bar(d, y, label, val, col, k, maxv, fmt):
    text(d, 170, y - 42, label, 44, WHITE, anchor="lm", name=SEMI)
    x1 = 170 + int(560 * val / maxv * k) + 16
    rect(d, 170, y, x1, y + 64, col, r=16)
    text(d, x1 + 24, y + 32, fmt, 56, col, anchor="lm", stroke=8)

def ov_parts(d, lt, t, s):
    pill(d, CX, 420, "THE TRICK", 76, LIME, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "800")
    if a > 0:
        card(d, 120, 500, 960, 820)
        bar(d, 600, "SLATE TRUCK", 800, LIME, smooth(clamp(a / 0.7)), 4000, "~800")
    b = lt - wt(s, "4,000")
    if b > 0:
        bar(d, 740, "SOME CARS", 4000, ORANGE, smooth(clamp(b / 0.7)), 4000, "4,000")
    c = lt - wt(s, "paint")
    if c > 0: pill(d, CX, 900, "NO PAINT SHOP", 62, YELLOW, k=clamp(pop(c / 0.3)))
    e = lt - wt(s, "wrap")
    if e > 0: pill(d, CX, 1010, "COLOR = A WRAP", 54, WHITE, k=clamp(pop(e / 0.3)))

def ov_specs(d, lt, t, s):
    a = lt - wt(s, "two")
    if a > 0: pill(d, CX, 420, "2 SEATS", 70, WHITE, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "205")
    if b > 0:
        text(d, CX, 600, "205 mi", 190 * pk(b), LIME, stroke=18)
        src(d, 720, "estimated range (no EPA rating yet)")
    c = lt - wt(s, "20", 1)
    if c > 0:
        card(d, 160, 790, 920, 990)
        text(d, CX, 850, "20 \u2192 80%", 72, WHITE)
        text(d, CX, 940, "about 30 min", 60, YELLOW, name=SEMI)

def ov_ford(d, lt, t, s):
    pill(d, CX, 420, "CHEAPEST ELECTRIC PICKUPS", 54, WHITE)
    card(d, 120, 500, 960, 900)
    a = lt - wt(s, "ford")
    k1 = smooth(clamp(a / 0.7)) if a > 0 else 0
    bar(d, 620, "SLATE TRUCK", 24950, LIME, k1, 28350, "$24,950")
    b = lt - wt(s, "28")
    if b > 0: bar(d, 790, "FORD (NEW)", 28350, ORANGE, smooth(clamp(b / 0.7)), 28350, "$28,350")
    src(d, 960, "base prices before delivery fees")

def ov_ending(d, lt, t, s):
    text(d, CX, 450, "WOULD YOU?", 100, WHITE, stroke=12)
    a = lt - wt(s, "screen")
    if a > 0: pill(d, CX, 640, "NO SCREEN", 76, RED, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "thousands")
    if b > 0: pill(d, CX, 820, "SAVE THOUSANDS", 76, LIME, k=clamp(pop(b / 0.3)))
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1530, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
