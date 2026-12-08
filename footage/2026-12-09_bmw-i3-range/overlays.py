# Overlays for "BMW's New Electric Sedan Goes Farther Than Any Tesla" (runs inside tools/render_footage.py globals).
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"
SRC = "Source: EPA via fueleconomy.gov, Dec 2026"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def bar(d, y, label, val, vmax, col, k, big=False):
    if k <= 0.02: return
    x0, x1 = 120, W - 120
    text(d, x0, y - 48, label, 50, WHITE, anchor="lm", stroke=7, name=SEMI)
    w = (x1 - x0) * (val / vmax) * smooth(k)
    rect(d, x0, y, x0 + max(w, 6), y + 74, col)
    text(d, x0 + max(w, 6) - 18, y + 37, f"{val}", 62, INK, anchor="rm", stroke=0)

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "EPA RANGE ON ONE CHARGE", 50, WHITE, k=1.0)
    text(d, CX, 600, "363", 210, RED, stroke=16)
    text(d, CX, 715, "TESLA MODEL 3 (BEST)", 48, WHITE, stroke=7, name=SEMI)
    a = lt - wt(s, "four")
    if a > 0:
        k = clamp(pop(a / 0.35))
        text(d, CX, 870, "468", 230 * k + 1, LIME, stroke=18)
        text(d, CX, 990, "NEW BMW i3", 52 * k + 1, WHITE, stroke=7, name=SEMI)
    else:
        text(d, CX, 870, "VS ?", 150, YELLOW, stroke=14)

def ov_epa(d, lt, t, s):
    k = clamp(pop(lt / 0.3))
    pill(d, CX, 420, "BMW i3 50 xDRIVE", 56, LIME, k=k)
    text(d, CX, 620, "468", 240 * k + 1, LIME, stroke=18)
    text(d, CX, 770, "MILES", 90 * k + 1, WHITE, stroke=10)
    a = lt - wt(s, "official")
    if a > 0:
        pill(d, CX, 900, "OFFICIAL EPA RATING", 54, YELLOW, k=clamp(pop(a / 0.3)))
        text(d, CX, 985, "20-inch summer tires · ~450 on all-seasons", 38, GREY, stroke=6, name=SEMI)

def ov_gap(d, lt, t, s):
    pill(d, CX, 420, "EPA RANGE, MILES", 54, WHITE, k=clamp(pop(lt / 0.3)))
    card(d, 80, 480, W - 80, 1000)
    bar(d, 600, "BMW i3", 468, 520, LIME, clamp(pop(lt / 0.5)))
    bar(d, 790, "TESLA MODEL 3", 363, 520, RED, clamp(pop((lt - 0.4) / 0.5)))
    a = lt - wt(s, "hundred")
    if a > 0:
        pill(d, CX, 940, "+105 MILES", 64, YELLOW, k=clamp(pop(a / 0.3)))

def ov_secret(d, lt, t, s):
    pill(d, CX, 420, "THE SECRET", 60, YELLOW, k=clamp(pop(lt / 0.3)))
    k = clamp(pop((lt - wt(s, "huge")) / 0.35))
    if k > 0.02:
        card(d, 110, 490, W - 110, 1000)
        text(d, CX, 600, "108.7 kWh", 120 * k + 1, LIME, stroke=12)
        text(d, CX, 690, "BATTERY", 46, WHITE, stroke=6, name=SEMI)
    k = clamp(pop((lt - wt(s, "eight")) / 0.35))
    if k > 0.02:
        text(d, CX, 800, "800 V", 110 * k + 1, YELLOW, stroke=12)
    k = clamp(pop((lt - wt(s, "efficient")) / 0.35))
    if k > 0.02:
        text(d, CX, 930, "~27 kWh per 100 mi", 56 * k + 1, WHITE, stroke=7, name=SEMI)

def ov_catch(d, lt, t, s):
    a = lt - wt(s, "lucid")
    if a < 0:
        k = clamp(pop(lt / 0.3))
        pill(d, CX, 420, "THE CATCH", 60, ORANGE, k=k)
        k2 = clamp(pop((lt - wt(s, "sixty")) / 0.35))
        text(d, CX, 660, "$61,500", 190 * max(k2, 0) + 1, ORANGE, stroke=16)
        if k2 > 0.02: text(d, CX, 800, "STARTING PRICE (US)", 50, WHITE, stroke=7, name=SEMI)
    else:
        pill(d, CX, 420, "STILL THE RANGE KING", 54, WHITE, k=clamp(pop(a / 0.3)))
        card(d, 80, 480, W - 80, 1000)
        bar(d, 600, "LUCID AIR GRAND TOURING", 512, 520, YELLOW, clamp(pop(a / 0.5)))
        bar(d, 790, "BMW i3", 468, 520, LIME, clamp(pop((a - 0.3) / 0.5)))
        text(d, CX, 950, SRC, 36, GREY, stroke=6, name=SEMI)

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "YOUR CALL", 60, YELLOW, k=clamp(pop(lt / 0.3)))
    k = clamp(pop((lt - wt(s, "pay")) / 0.3))
    if k > 0.02: pill(d, CX, 620, "PAY MORE, +105 MILES?", 66, LIME, k=k)
    k = clamp(pop((lt - wt(s, "tell")) / 0.3))
    if k > 0.02: pill(d, CX, 800, "OR STICK WITH TESLA?", 66, WHITE, k=k)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
