# Overlays for the Ford Fathom Short (runs inside tools/render_footage.py globals).
# No Ford footage is shown: stock clips are generic roads, chargers, factories and interiors.
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$%").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]
def K(a): return clamp(pop(a / 0.33)) if a > 0 else 0
def note(d, y, s, size=40): text(d, CX, y, s, size, GREY, stroke=7, name=SEMI)

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "FORD'S NEW ELECTRIC TRUCK", 52, WHITE)
    text(d, CX, 610, "$28,350", 235, LIME, stroke=17)
    note(d, 760, "starting price, before delivery", 46)
    a = lt - wt(s, "two")
    if a > 0: pill(d, CX, 900, "2 NUMBERS MISSING", 76, RED, fg=WHITE, k=K(a))

def ov_price(d, lt, t, s):
    pill(d, CX, 420, "FORD FATHOM", 58, WHITE, k=K(lt))
    a = lt - wt(s, "average"); b = lt - wt(s, "even"); e = lt - wt(s, "twenty")
    if a <= 0: return
    card(d, 70, 510, W - 70, 1000)
    for y, l, v, c, q in [(590, "AVERAGE NEW CAR", 51091, ORANGE, a), (755, "FATHOM + DELIVERY", 29945, LIME, b)]:
        if q <= 0: continue
        k = smooth(q / 0.7)
        text(d, 120, y, l, 46, WHITE, anchor="lm", stroke=6); text(d, 960, y, f"${int(v * k):,}", 62, c, anchor="rm", stroke=8)
        rect(d, 120, y + 45, 960, y + 85, (255, 255, 255, 45), r=20)
        rect(d, 120, y + 45, 120 + 840 * v / 51091 * max(0.05, k), y + 85, c, r=20)
    if e > 0: pill(d, CX, 920, "$21,000 LOWER", 58, YELLOW, k=K(e))
    note(d, 1045, "Kelley Blue Book, Nov 2026. Delivery: $1,595", 38)

def ov_gets(d, lt, t, s):
    pill(d, CX, 420, "WHAT FORD PROMISES", 56, LIME, k=K(lt))
    a = lt - wt(s, "more"); b = lt - wt(s, "power")
    if a > 0: pill(d, CX, 600, "ROOMIER THAN A RAV4", 68, WHITE, k=K(a)); note(d, 700, "passenger space", 46)
    if b > 0: pill(d, CX, 840, "POWERS YOUR HOUSE", 72, YELLOW, k=K(b)); note(d, 945, "during an outage", 46)

def ov_range(d, lt, t, s):
    pill(d, CX, 420, "MISSING #1: RANGE", 64, RED, fg=WHITE, k=K(lt))
    a = lt - wt(s, "three"); b = lt - wt(s, "cheap"); e = lt - wt(s, "still")
    if a <= 0: return
    card(d, 70, 510, W - 70, 960)
    text(d, 120, 620, "BATTERY OPTION", 44, WHITE, anchor="lm", stroke=6)
    text(d, 960, 620, "~300 MILES", 62, LIME, anchor="rm", stroke=9)
    if b > 0:
        rect(d, 120, 715, 960, 719, (255, 255, 255, 120))
        text(d, 120, 835, "$28,350 VERSION", 48, WHITE, anchor="lm", stroke=6)
    if e > 0: text(d, 900, 835, "?", 210 * K(e) + 1, RED, stroke=14)

def ov_fee(d, lt, t, s):
    pill(d, CX, 420, "MISSING #2: HANDS-FREE FEE", 54, RED, fg=WHITE, k=K(lt))
    a = lt - wt(s, "hardware"); b = lt - wt(s, "paid"); e = lt - wt(s, "price"); f = lt - wt(s, "fifty")
    if f > 0:
        text(d, CX, 640, "$49.99", 215 * K(f) + 1, YELLOW, stroke=16); text(d, CX, 790, "A MONTH", 80, WHITE, stroke=11)
        note(d, 900, "BlueCruise on today's Fords", 46); return
    if a > 0: pill(d, CX, 580, "HARDWARE: INCLUDED", 66, LIME, k=K(a))
    if b > 0: pill(d, CX, 735, "USING IT: PLAN OR TRIAL", 60, WHITE, k=K(b))
    if e > 0: text(d, CX, 890, "PRICE: ?", 130 * K(e) + 1, RED, stroke=13)

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "ORDERS OPEN EARLY 2027", 56, YELLOW, k=K(lt))
    a = lt - wt(s, "would"); b = lt - wt(s, "before"); e = lt - wt(s, "follow")
    if a > 0: pill(d, CX, 620, "RESERVE IT NOW", 84, LIME, k=K(a))
    if b > 0: pill(d, CX, 810, "WAIT FOR THE RANGE", 76, WHITE, k=K(b))
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=K(e))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
