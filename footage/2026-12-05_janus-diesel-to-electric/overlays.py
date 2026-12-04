# Overlays for "This Diesel Truck Became Electric in 6 Days" (runs inside tools/render_footage.py globals).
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
    pill(d, CX, 420, "DIESEL → ELECTRIC", 58, WHITE, k=clamp(pop(lt / 0.3)))
    text(d, CX, 600, "SAME TRUCK", 130 * k + 1, YELLOW, stroke=14)
    text(d, CX, 730, "new heart", 60 * k + 1, WHITE, stroke=8, name=SEMI)
    b = lt - wt(s, "swaps")
    if b > 0: pill(d, CX, 880, "BATTERY SWAP: ~4 MIN", 66, LIME, k=clamp(pop(b / 0.3)))

def ov_convert(d, lt, t, s):
    pill(d, CX, 400, "JANUS ELECTRIC · AUSTRALIA", 52, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "engine")
    if a > 0: card(d, 110, 470, W - 110, 990)
    if a > 0: text(d, CX, 560, "DIESEL ENGINE: OUT", 64 * clamp(pop(a / 0.35)) + 1, RED, stroke=8)
    b = lt - wt(s, "cab")
    if b > 0: text(d, CX, 680, "CAB + CHASSIS: KEPT", 64 * clamp(pop(b / 0.35)) + 1, LIME, stroke=8)
    c = lt - wt(s, "six")
    if c > 0:
        text(d, CX, 840, "~6 DAYS", 140 * clamp(pop(c / 0.35)) + 1, YELLOW, stroke=14)
        text(d, CX, 940, "per conversion (Janus)", 40, GREY, stroke=6, name=SEMI)

def ov_port(d, lt, t, s):
    pill(d, CX, 420, "FIRST IN THE USA", 60, LIME, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "port")
    if a > 0:
        text(d, CX, 600, "PORT OF", 90 * clamp(pop(a / 0.35)) + 1, WHITE, stroke=10)
        text(d, CX, 720, "LOS ANGELES", 110 * clamp(pop(a / 0.35)) + 1, YELLOW, stroke=12)
        text(d, CX, 830, "Class 8 truck · operator Ability Tri-Modal", 38, GREY, stroke=6, name=SEMI)
        text(d, CX, 890, "Dec 1, 2026", 38, GREY, stroke=6, name=SEMI)

def ov_swap(d, lt, t, s):
    pill(d, CX, 400, "SWAP, DON'T WAIT", 58, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "empty")
    if a > 0:
        card(d, 110, 470, W - 110, 990)
        text(d, CX, 580, "~600 kWh", 140 * clamp(pop(a / 0.35)) + 1, YELLOW, stroke=14)
        text(d, CX, 680, "battery per truck", 44, WHITE, stroke=6, name=SEMI)
    b = lt - wt(s, "full")
    if b > 0:
        pill(d, CX, 800, "EMPTY OUT → FULL IN", 60, LIME, k=clamp(pop(b / 0.3)))
        text(d, CX, 910, "empty pack recharges at the station", 38, GREY, stroke=6, name=SEMI)

def ov_money(d, lt, t, s):
    pill(d, CX, 400, "THE PRICE", 60, WHITE, k=clamp(pop(lt / 0.3)))
    card(d, 110, 470, W - 110, 990)
    a = lt - wt(s, "semis")
    if a > 0: bar(d, 590, "NEW ELECTRIC SEMI (avg)", 435, 450, RED, clamp(a / 0.8), "$435K")
    b = lt - wt(s, "conversion")
    if b > 0: bar(d, 740, "JANUS CONVERSION", 175, 450, YELLOW, clamp(b / 0.8), "$175K")
    c = lt - wt(s, "incentives")
    if c > 0:
        pill(d, CX, 880, "FIRST 4 TRUCKS: ~$9K AFTER $166K AID", 42, LIME, k=clamp(pop(c / 0.3)))
    text(d, CX, 960, "Sources: CARB 2024 avg (via Electrek), Interesting Engineering", 28, GREY, stroke=6, name=SEMI)

def ov_catch(d, lt, t, s):
    pill(d, CX, 400, "THE CATCH", 62, RED, fg=WHITE, k=clamp(pop(lt / 0.3)))
    a = lt
    text(d, CX, 540, "NEEDS SWAP STATIONS", 74 * clamp(pop(a / 0.35)) + 1, WHITE, stroke=10)
    b = lt - wt(s, "australia")
    if b > 0:
        card(d, 110, 640, W - 110, 990)
        text(d, CX, 740, "28 TRUCKS", 120 * clamp(pop(b / 0.35)) + 1, YELLOW, stroke=12)
        text(d, CX, 840, "in Australia · 621,000+ miles", 48, WHITE, stroke=6, name=SEMI)
        text(d, CX, 910, "4,500+ battery swaps (Janus, Oct 2026)", 38, GREY, stroke=6, name=SEMI)

def ov_ending(d, lt, t, s):
    pill(d, CX, 400, "YOUR CALL", 60, WHITE, k=clamp(pop(lt / 0.3)))
    pill(d, CX, 600, "REBUILD OLD TRUCKS", 66, LIME, k=clamp(pop(lt / 0.3)))
    k2 = clamp(pop((lt - wt(s, "buy")) / 0.3))
    if k2 > 0.02: pill(d, CX, 760, "BUY NEW ELECTRIC", 66, ORANGE, k=k2)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
