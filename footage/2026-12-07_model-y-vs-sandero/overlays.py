# Overlays for "Europe's Best-Selling Car Isn't a Tesla. Not Yet" (runs inside tools/render_footage.py globals).
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def bar(d, y, label, val, vmin, vmax, col, k, vtxt):
    x0, x1 = 150, W - 150
    rect(d, x0, y, x1, y + 70, (255, 255, 255, 40), r=20)
    w = (x1 - x0) * (val - vmin) / (vmax - vmin) * smooth(k)
    if w > 30: rect(d, x0, y, x0 + w, y + 70, col, r=20)
    text(d, x0, y - 40, label, 42, WHITE, anchor="lm", stroke=6)
    text(d, x1, y - 40, vtxt, 54, col, anchor="rm", stroke=8)

def ov_hook(d, lt, t, s):
    k = clamp(pop(lt / 0.35))
    pill(d, CX, 420, "EUROPE'S No.1 CAR IN 2026?", 52, WHITE, k=k)
    a = lt - wt(s, "so")
    if a < 0:
        text(d, CX, 610, "\"BEST-SELLING", 120 * k + 1, WHITE, stroke=14)
        text(d, CX, 750, "CAR ON EARTH\"", 120 * k + 1, YELLOW, stroke=14)
        text(d, CX, 860, "Elon Musk on X, Nov 29", 44, GREY, stroke=6, name=SEMI)
    else:
        kk = clamp(pop(a / 0.35))
        card(d, 110, 520, W - 110, 990)
        text(d, CX, 640, "IN EUROPE:", 70 * kk + 1, WHITE, stroke=8)
        text(d, CX, 780, "No.2", 190 * kk + 1, ORANGE, stroke=16)
        text(d, CX, 920, "behind a cheap gas car", 50, WHITE, stroke=6, name=SEMI)

def ov_race(d, lt, t, s):
    pill(d, CX, 400, "EUROPE · JAN–OCT 2026", 52, LIME, k=clamp(pop(lt / 0.3)))
    card(d, 110, 470, W - 110, 1000)
    a = lt - wt(s, "dacia")
    if a > 0: bar(d, 590, "1. DACIA SANDERO", 181080, 150000, 181080, ORANGE, clamp(a / 0.9), "181,080")
    b = lt - wt(s, "model")
    if b > 0: bar(d, 740, "2. TESLA MODEL Y", 175862, 150000, 181080, LIME, clamp(b / 0.9), "175,862")
    c = lt - wt(s, "five")
    if c > 0: text(d, CX, 880, "GAP: 5,218", 76 * clamp(pop(c / 0.3)) + 1, YELLOW, stroke=8)
    text(d, CX, 960, "Preliminary Dataforce data (EU, UK, EFTA)", 34, GREY, stroke=6, name=SEMI)

def ov_price(d, lt, t, s):
    pill(d, CX, 420, "STARTING PRICE · GERMANY", 52, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "sandero")
    if a > 0:
        card(d, 110, 500, W - 110, 730)
        text(d, CX, 575, "SANDERO", 50, WHITE, stroke=6)
        text(d, CX, 665, "€13,790", 110 * clamp(pop(a / 0.35)) + 1, ORANGE, stroke=12)
    b = lt - wt(s, "almost")
    if b > 0:
        card(d, 110, 760, W - 110, 990)
        text(d, CX, 835, "MODEL Y", 50, WHITE, stroke=6)
        text(d, CX, 925, "€39,990", 110 * clamp(pop(b / 0.35)) + 1, LIME, stroke=12)

def ov_twist(d, lt, t, s):
    pill(d, CX, 420, "MODEL Y RANK IN EUROPE", 52, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "september")
    if a > 0:
        card(d, 110, 500, W - 110, 730)
        text(d, CX, 575, "SEPTEMBER", 50, WHITE, stroke=6)
        text(d, CX, 665, "#1", 120 * clamp(pop(a / 0.35)) + 1, LIME, stroke=12)
    b = lt - wt(s, "october")
    if b > 0:
        card(d, 110, 760, W - 110, 990)
        text(d, CX, 835, "OCTOBER", 50, WHITE, stroke=6)
        text(d, CX, 925, "#31", 120 * clamp(pop(b / 0.35)) + 1, RED, stroke=12)

def ov_trend(d, lt, t, s):
    pill(d, CX, 420, "2026 vs 2025 · JAN–OCT", 52, WHITE, k=clamp(pop(lt / 0.3)))
    card(d, 110, 500, W - 110, 990)
    a = lt - wt(s, "fifty")
    if a > 0:
        text(d, CX, 590, "MODEL Y", 48, WHITE, stroke=6)
        text(d, CX, 690, "+52%", 130 * clamp(pop(a / 0.35)) + 1, LIME, stroke=12)
    b = lt - wt(s, "sandero")
    if b > 0:
        text(d, CX, 800, "SANDERO", 48, WHITE, stroke=6)
        text(d, CX, 900, "−11%", 130 * clamp(pop(b / 0.35)) + 1, RED, stroke=12)

def ov_ending(d, lt, t, s):
    pill(d, CX, 400, "BY DECEMBER 31?", 60, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "guess")
    pill(d, CX, 600, "MODEL Y TAKES No.1", 62, LIME, k=clamp(pop((lt - wt(s, "overtake")) / 0.3)))
    k2 = clamp(pop((lt - wt(s, "sandero")) / 0.3))
    if k2 > 0.02: pill(d, CX, 760, "SANDERO HOLDS ON", 62, ORANGE, k=k2)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
