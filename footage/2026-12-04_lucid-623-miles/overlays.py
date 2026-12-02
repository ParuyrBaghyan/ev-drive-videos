# Overlays for "This Electric SUV Went 623 Miles on One Charge. The Catch" (runs inside tools/render_footage.py globals).
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def bar(d, y, label, val, vmax, col, k, vtxt):
    x0, x1 = 150, W - 150
    rect(d, x0, y, x1, y + 70, (255, 255, 255, 40), r=20)
    w = (x1 - x0) * val / vmax * smooth(k)
    if w > 30: rect(d, x0, y, x0 + w, y + 70, col, r=20)
    text(d, x0, y - 40, label, 42, WHITE, anchor="lm", stroke=6)
    text(d, x1, y - 40, vtxt, 54, col, anchor="rm", stroke=8)

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "ONE CHARGE. ZERO STOPS.", 54, WHITE, k=clamp(pop(lt / 0.3)))
    k = clamp(pop(lt / 0.35))
    text(d, CX, 610, "623", 230 * k + 1, YELLOW, stroke=18)
    text(d, CX, 760, "MILES", 110 * k + 1, WHITE, stroke=12)
    a = lt - wt(s, "speed")
    if a > 0: pill(d, CX, 900, "BUT THE SPEED…", 60, ORANGE, k=clamp(pop(a / 0.3)))

def ov_route(d, lt, t, s):
    pill(d, CX, 400, "NOV 21–23, 2026 · FRANCE", 52, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "lucid")
    if a > 0: text(d, CX, 540, "LUCID GRAVITY", 110 * clamp(pop(a / 0.35)) + 1, LIME, stroke=12)
    b = lt - wt(s, "mountains")
    if b > 0:
        card(d, 110, 640, W - 110, 980)
        text(d, CX, 710, "Dienne (Massif Central)", 50, WHITE, stroke=6, name=SEMI)
        text(d, CX, 800, "↓", 70, YELLOW, stroke=8)
    c = lt - wt(s, "atlantic")
    if c > 0:
        text(d, CX, 890, "Beauvoir-sur-Mer (Atlantic)", 50, WHITE, stroke=6, name=SEMI)
        text(d, CX, 950, "public roads · Grand Touring trim, 123 kWh", 30, GREY, stroke=6, name=SEMI)

def ov_record(d, lt, t, s):
    pill(d, CX, 400, "GUINNESS WORLD RECORD", 56, YELLOW, k=clamp(pop(lt / 0.3)))
    text(d, CX, 480, "longest journey by an electric SUV, one charge", 34, WHITE, stroke=6, name=SEMI)
    card(d, 110, 540, W - 110, 990)
    bar(d, 650, "LUCID GRAVITY (2026)", 623, 650, LIME, clamp(lt / 0.8), "623 mi")
    a = lt - wt(s, "polestar")
    if a > 0: bar(d, 840, "POLESTAR 3 (2025)", 581, 650, ORANGE, clamp(a / 0.8), "581 mi")
    if a > 0: text(d, CX, 950, "Sources: Guinness via ArenaEV, Notebookcheck", 30, GREY, stroke=6, name=SEMI)

def ov_reveal(d, lt, t, s):
    pill(d, CX, 400, "THE CATCH", 64, RED, fg=WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "twenty")
    if a > 0:
        text(d, CX, 560, "~27 HOURS", 120 * clamp(pop(a / 0.35)) + 1, WHITE, stroke=14)
        text(d, CX, 660, "behind the wheel", 46, GREY, stroke=6, name=SEMI)
    b = lt - wt(s, "average")
    if b > 0:
        text(d, CX, 820, "24 MPH", 190 * clamp(pop(b / 0.35)) + 1, YELLOW, stroke=18)
        text(d, CX, 950, "average speed (about 38 km/h)", 44, WHITE, stroke=6, name=SEMI)

def ov_why(d, lt, t, s):
    pill(d, CX, 400, "HOW IT WENT SO FAR", 56, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "drag")
    if a > 0: pill(d, CX, 510, "SLOW = LESS AIR DRAG", 54, LIME, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "below")
    if b > 0: pill(d, CX, 620, "FINISH ~3,600 FT LOWER", 54, YELLOW, k=clamp(pop(b / 0.3)))
    c = lt - wt(s, "official")
    if c > 0:
        card(d, 110, 670, W - 110, 1000)
        bar(d, 770, "OFFICIAL (WLTP)", 459, 650, WHITE, clamp(c / 0.8), "459 mi")
        bar(d, 910, "RECORD RUN", 623, 650, LIME, clamp(c / 0.8), "623 mi")

def ov_ending(d, lt, t, s):
    pill(d, CX, 400, "YOUR CALL", 60, WHITE, k=clamp(pop(lt / 0.3)))
    text(d, CX, 540, "623 miles at 24 mph", 70, WHITE, stroke=8)
    k1 = clamp(pop(lt / 0.3))
    pill(d, CX, 680, "REAL-WORLD WIN", 64, LIME, k=k1)
    k2 = clamp(pop((lt - wt(s, "stunt")) / 0.3))
    if k2 > 0.02: pill(d, CX, 820, "SLOW-MOTION STUNT", 64, ORANGE, k=k2)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
