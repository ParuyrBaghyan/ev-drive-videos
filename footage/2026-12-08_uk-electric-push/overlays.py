# Overlays for "1 in 3 New Cars in Britain Is Electric. The Catch" (runs inside tools/render_footage.py globals).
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
    k = clamp(pop(lt / 0.35))
    pill(d, CX, 420, "UK NEW CARS · NOVEMBER 2026", 50, WHITE, k=k)
    a = lt - wt(s, "gas")
    if a < 0:
        text(d, CX, 640, "1 IN 3", 210 * k + 1, LIME, stroke=16)
        text(d, CX, 800, "FULLY ELECTRIC", 90 * k + 1, WHITE, stroke=12)
    else:
        card(d, 110, 500, W - 110, 990)
        bar(d, 640, "PETROL", 34.6, 40, ORANGE, clamp(a / 0.8), "34.6%")
        bar(d, 820, "ELECTRIC", 34.3, 40, LIME, clamp(a / 0.8), "34.3%")
        text(d, CX, 950, "Source: SMMT", 36, GREY, stroke=6, name=SEMI)

def ov_usa(d, lt, t, s):
    pill(d, CX, 420, "FULLY ELECTRIC SHARE", 52, WHITE, k=clamp(pop(lt / 0.3)))
    card(d, 110, 500, W - 110, 990)
    bar(d, 640, "UK · NOV 2026", 34.3, 40, LIME, clamp(lt / 0.6), "34.3%")
    a = lt - wt(s, "six")
    if a > 0: bar(d, 820, "USA · OCT 2026", 6.2, 40, RED, clamp(a / 0.6), "6.2%")
    text(d, CX, 950, "SMMT · Cox Automotive", 36, GREY, stroke=6, name=SEMI)

def ov_rule(d, lt, t, s):
    a = lt - wt(s, "government")
    if a < 0:
        pill(d, CX, 600, "LOVE?", 90, YELLOW, k=clamp(pop(lt / 0.3)))
        b = lt - wt(s, "not")
        if b > 0: pill(d, CX, 780, "NOT EXACTLY", 80, RED, k=clamp(pop(b / 0.3)))
    else:
        pill(d, CX, 420, "ZEV MANDATE · 2026", 56, WHITE, k=clamp(pop(a / 0.3)))
        card(d, 110, 500, W - 110, 990)
        text(d, CX, 640, "REQUIRED", 64, WHITE, stroke=8)
        text(d, CX, 790, "33%", 200 * clamp(pop(a / 0.35)) + 1, YELLOW, stroke=16)
        text(d, CX, 930, "of each carmaker's new cars", 46, WHITE, stroke=6, name=SEMI)

def ov_gap(d, lt, t, s):
    a = lt - wt(s, "carmakers")
    if a < 0:
        pill(d, CX, 420, "UK · JAN–NOV 2026", 52, WHITE, k=clamp(pop(lt / 0.3)))
        card(d, 110, 500, W - 110, 990)
        k = clamp(pop((lt - wt(s, "twenty")) / 0.35))
        bar(d, 640, "TARGET", 33, 40, YELLOW, clamp(lt / 0.6), "33%")
        if k > 0: bar(d, 820, "ACTUAL", 27.2, 40, ORANGE, k, "27.2%")
        text(d, CX, 950, "Source: SMMT", 36, GREY, stroke=6, name=SEMI)
    else:
        pill(d, CX, 420, "AVERAGE DISCOUNT 2026", 52, WHITE, k=clamp(pop(a / 0.3)))
        b = lt - wt(s, "nine")
        if b > 0:
            card(d, 110, 500, W - 110, 990)
            text(d, CX, 610, "ELECTRIC CAR", 52, WHITE, stroke=6)
            text(d, CX, 730, "£9,300", 150 * clamp(pop(b / 0.35)) + 1, LIME, stroke=14)
            text(d, CX, 860, "other cars: £6,700", 56, GREY, stroke=8)
            text(d, CX, 950, "Source: SMMT", 36, GREY, stroke=6, name=SEMI)

def ov_quote(d, lt, t, s):
    a = lt - wt(s, "and")
    if a < 0:
        card(d, 110, 470, W - 110, 990)
        text(d, CX, 590, "\"NO INDUSTRY CAN", 76, WHITE, stroke=10)
        text(d, CX, 690, "SUSTAIN A YEAR-ROUND", 76, WHITE, stroke=10)
        text(d, CX, 800, "BLACK FRIDAY\"", 96 * clamp(pop((lt - wt(s, "black")) / 0.35)) + 1, YELLOW, stroke=12)
        text(d, CX, 920, "Mike Hawes, SMMT chief executive", 40, GREY, stroke=6, name=SEMI)
    else:
        pill(d, CX, 420, "MANDATE TARGET", 56, WHITE, k=clamp(pop(a / 0.3)))
        card(d, 110, 500, W - 110, 990)
        bar(d, 620, "2026", 33, 60, YELLOW, clamp(a / 0.6), "33%")
        bar(d, 760, "2027", 38, 60, ORANGE, clamp((a - 0.3) / 0.6), "38%")
        k = clamp((lt - wt(s, "fifty")) / 0.6)
        if k > 0: bar(d, 900, "2028", 52, 60, RED, k, "52%")

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "YOUR VERDICT?", 60, WHITE, k=clamp(pop(lt / 0.3)))
    pill(d, CX, 600, "SMART PUSH", 70, LIME, k=clamp(pop((lt - wt(s, "smart")) / 0.3)))
    k2 = clamp(pop((lt - wt(s, "fake")) / 0.3))
    if k2 > 0.02: pill(d, CX, 780, "FAKE DEMAND", 70, ORANGE, k=k2)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
