# Overlays for "Charging Your EV Can Cost More Than Gas. Here's When" (runs inside tools/render_footage.py globals).
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"
SRC = "Source: Paren, US fast-charging report Q3 2026"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$%").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def bar(d, y, label, val, vmax, col, k, shown):
    if k <= 0.02: return
    x0, x1 = 120, W - 120
    text(d, x0, y - 48, label, 44, WHITE, anchor="lm", stroke=7, name=SEMI)
    w = (x1 - x0) * (val / vmax) * smooth(k)
    rect(d, x0, y, x0 + max(w, 6), y + 70, col)
    if w > 260: text(d, x0 + w - 18, y + 35, shown, 56, INK, anchor="rm", stroke=0)
    else: text(d, x0 + max(w, 6) + 18, y + 35, shown, 56, col, anchor="lm", stroke=7)

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "TESLA SUPERCHARGERS", 54, WHITE, k=1.0)
    text(d, CX, 620, "+15%", 240, RED, stroke=16)
    text(d, CX, 765, "IN ONE YEAR", 70, WHITE, stroke=9)
    a = lt - wt(s, "tesla")
    if a > 0:
        pill(d, CX, 900, "IF YOU DON'T DRIVE A TESLA", 48, YELLOW, k=clamp(pop(a / 0.3)))

def ov_prices(d, lt, t, s):
    pill(d, CX, 420, "PRICE PER KILOWATT-HOUR", 50, YELLOW, k=clamp(pop(lt / 0.3)))
    card(d, 80, 490, W - 80, 1000)
    bar(d, 620, "NON-TESLA DRIVERS (+15%)", 57, 60, RED, clamp(pop(lt / 0.5)), "$0.57")
    bar(d, 820, "TESLA OWNERS & MEMBERS (+9%)", 40, 60, YELLOW, clamp(pop((lt - wt(s, "tesla", 1)) / 0.5)), "$0.40")
    if lt - wt(s, "tesla", 1) > 0.4: text(d, CX, 955, SRC, 32, GREY, stroke=5, name=SEMI)

def ov_home(d, lt, t, s):
    pill(d, CX, 420, "COST OF 100 MILES", 56, WHITE, k=clamp(pop(lt / 0.3)))
    k = clamp(pop((lt - wt(s, "thirty")) / 0.35))
    if k > 0.02:
        text(d, CX, 560, "~30 kWh", 110 * k + 1, LIME, stroke=12)
    a = lt - wt(s, "home")
    if a > 0:
        card(d, 140, 650, W - 140, 1000)
        k = clamp(pop(a / 0.35))
        text(d, CX, 715, "AT HOME", 54, WHITE, stroke=7, name=SEMI)
        b = lt - wt(s, "five")
        if b > 0: text(d, CX, 840, "$5.50", 170 * clamp(pop(b / 0.35)) + 1, GREEN, stroke=14)
        text(d, CX, 955, "US avg home power 18.2 cents/kWh (EIA, Sept 2026)", 30, GREY, stroke=5, name=SEMI)

def ov_super(d, lt, t, s):
    pill(d, CX, 420, "SUPERCHARGER, NO MEMBERSHIP", 50, RED, fg=WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "seventeen")
    if a > 0:
        text(d, CX, 640, "$17", 260 * clamp(pop(a / 0.35)) + 1, RED, stroke=16)
        text(d, CX, 800, "FOR 100 MILES", 66, WHITE, stroke=9)
        text(d, CX, 880, "30 kWh x $0.57", 40, GREY, stroke=6, name=SEMI)

def ov_gas(d, lt, t, s):
    pill(d, CX, 420, "GAS CAR, 27 MPG", 56, ORANGE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "three")
    if a > 0:
        pill(d, CX, 540, "$3.50 / GALLON", 54, WHITE, k=clamp(pop(a / 0.3)))
        text(d, CX, 615, "US average, AAA, Dec 3 2026", 34, GREY, stroke=5, name=SEMI)
    b = lt - wt(s, "thirteen")
    if b > 0:
        text(d, CX, 790, "$13", 240 * clamp(pop(b / 0.35)) + 1, ORANGE, stroke=16)
        text(d, CX, 940, "FOR 100 MILES", 66, WHITE, stroke=9)

def ov_ending(d, lt, t, s):
    q = lt - wt(s, "tell")
    pill(d, CX, 420, "100 MILES COSTS YOU" if q < 0 else "YOUR CALL", 54, YELLOW, k=clamp(pop(lt / 0.3)))
    if q < 0:
        card(d, 80, 490, W - 80, 1000)
        bar(d, 600, "HOME CHARGING", 5.5, 17, GREEN, clamp(pop(lt / 0.5)), "$5.50")
        bar(d, 760, "GAS CAR", 13, 17, ORANGE, clamp(pop((lt - 0.4) / 0.5)), "$13")
        bar(d, 920, "SUPERCHARGER, NON-MEMBER", 17, 17, RED, clamp(pop((lt - 0.8) / 0.5)), "$17")
    else:
        pill(d, CX, 620, "MOSTLY AT HOME?", 64, GREEN, k=clamp(pop(q / 0.3)))
        k = clamp(pop((lt - wt(s, "fast", 1)) / 0.3))
        if k > 0.02: pill(d, CX, 800, "OR FAST CHARGERS?", 64, RED, fg=WHITE, k=k)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
