# Overlays for "Cybertruck Just Beat the Ford F-150. There's a Catch" (runs inside tools/render_footage.py globals).
# No Cybertruck or F-150 footage is shown: stock clips are generic cars, roads, factories and garages.
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$%").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def bar(d, y, name, val, col, k, size=50, h=46):
    """Score bar; the axis starts at 0 so lengths are honest."""
    x0, x1 = 120, 960
    text(d, x0, y - h // 2 - 20, name, size, WHITE, anchor="lm", stroke=7)
    rect(d, x0, y, x1, y + h, (255, 255, 255, 45), r=h // 2)
    rect(d, x0, y, x0 + (x1 - x0) * val / 100 * max(0.06, k), y + h, col, r=h // 2)
    text(d, x1, y - h // 2 - 20, str(int(round(val * k))), size + 14, col, anchor="rm", stroke=8)

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "OWNER RATINGS, OUT OF 100", 50, WHITE, k=1.0)
    text(d, 290, 640, "83", 250, WHITE, stroke=16)
    text(d, 790, 640, "89", 250, YELLOW, stroke=16)
    text(d, CX, 650, "vs", 70, GREY, stroke=8)
    text(d, 290, 800, "FORD F-150", 58, WHITE, stroke=9)
    text(d, 790, 800, "CYBERTRUCK", 58, YELLOW, stroke=9)

def ov_scores(d, lt, t, s):
    card(d, 70, 380, W - 70, 1000)
    for i, (n, v, c, w) in enumerate([("CYBERTRUCK", 89, YELLOW, None), ("FORD F-150", 83, WHITE, None), ("CHEVY SILVERADO 1500", 82, WHITE, "chevy"), ("TOYOTA TUNDRA", 82, WHITE, "toyota"), ("RAM 1500", 74, WHITE, "ram")]):
        a = lt - (0.15 * i if w is None else wt(s, w))
        if a > 0: bar(d, 462 + i * 120, n, v, c, smooth(a / 0.5), size=42, h=26)
    text(d, CX, 1050, "J.D. Power 2026 consumer ratings", 38, GREY, stroke=6, name=SEMI)

def ov_claim(d, lt, t, s):
    pill(d, CX, 420, "TESLA: \"MOST RELIABLE IN ITS CLASS\"", 44, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "quality")
    if a > 0:
        card(d, 70, 500, W - 70, 810)
        bar(d, 600, "CYBERTRUCK", 89, YELLOW, smooth(a / 0.5))
        bar(d, 735, "FORD F-150", 87, WHITE, smooth(a / 0.5))
        text(d, CX, 860, "J.D. Power quality and reliability score", 38, GREY, stroke=6, name=SEMI)
    b = lt - wt(s, "two")
    if b > 0: pill(d, CX, 950, "JUST 2 POINTS", 64, ORANGE, k=clamp(pop(b / 0.3)))

def ov_recalls(d, lt, t, s):
    pill(d, CX, 420, "CYBERTRUCK SINCE 2024", 54, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "eleven")
    if a > 0:
        k = clamp(pop(a / 0.35))
        text(d, CX, 610, "11", 260 * k + 1, RED, stroke=16)
        text(d, CX, 765, "RECALLS", 90 * k + 1, WHITE, stroke=11)
    b = lt - wt(s, "steel")
    if b > 0:
        pill(d, CX, 890, "LOOSE PANEL: 46,096 TRUCKS", 52, ORANGE, k=clamp(pop(b / 0.3)))
        text(d, CX, 980, "March 2025, free repair", 42, GREY, stroke=6, name=SEMI)

def ov_twist(d, lt, t, s):
    b = lt - wt(s, "study")
    if b < 0:
        pill(d, CX, 420, "THE TWIST", 58, YELLOW, k=clamp(pop(lt / 0.3)))
        a = lt - wt(s, "early")
        if a > 0:
            card(d, 100, 500, W - 100, 740)
            text(d, CX, 575, "EARLY OWNERSHIP", 76 * clamp(pop(a / 0.35)) + 1, WHITE, stroke=10)
            text(d, CX, 675, "problems in the first 90 days", 46, GREY, stroke=6, name=SEMI)
        c = lt - wt(s, "three-year")
        if c > 0: pill(d, CX, 850, "3-YEAR DATA: NOT YET", 60, RED, fg=WHITE, k=clamp(pop(c / 0.3)))
    else:
        pill(d, CX, 420, "2026 INITIAL QUALITY STUDY", 50, YELLOW, k=clamp(pop(b / 0.3)))
        c = lt - wt(s, "ford")
        if c > 0:
            k = clamp(pop(c / 0.35))
            text(d, CX, 620, "#1", 240 * k + 1, LIME, stroke=16)
            text(d, CX, 780, "FORD F-150", 96 * k + 1, WHITE, stroke=12)
            text(d, CX, 875, "large light-duty pickups, J.D. Power", 42, GREY, stroke=6, name=SEMI)

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "FOR 10 YEARS?", 62, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "cybertruck")
    if a > 0: pill(d, CX, 620, "CYBERTRUCK", 84, WHITE, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "ford")
    if b > 0: pill(d, CX, 800, "FORD F-150", 84, LIME, k=clamp(pop(b / 0.3)))
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
