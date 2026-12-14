# Overlays for "This EV Maker Spent $4 Billion. It Delivered Under 20 Cars" (runs inside tools/render_footage.py globals).
# No Faraday Future footage is shown: stock clips are generic factories, money, screens and roads.
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$%").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "SPENT IN 12 YEARS", 54, RED, fg=WHITE, k=1.0)
    text(d, CX, 610, "$4 BILLION", 165, YELLOW, stroke=16)
    a = lt - wt(s, "delivered")
    if a > 0:
        k = clamp(pop(a / 0.35))
        text(d, CX, 800, "< 20 CARS", 150 * k + 1, WHITE, stroke=14)
        text(d, CX, 910, "delivered to customers", 46, GREY, stroke=7, name=SEMI)

def ov_story(d, lt, t, s):
    pill(d, CX, 420, "FARADAY FUTURE", 60, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "founded")
    if a > 0:
        card(d, 110, 500, W - 110, 700)
        text(d, 330, 570, "2014", 90, LIME, stroke=9)
        text(d, 330, 655, "founded", 40, WHITE, stroke=6, name=SEMI)
    b = lt - wt(s, "revealed")
    if b > 0:
        text(d, W - 330, 570, "2017", 90 * clamp(pop(b / 0.3)) + 1, LIME, stroke=9)
        text(d, W - 330, 655, "FF 91 revealed", 40, WHITE, stroke=6, name=SEMI)
    c = lt - wt(s, "first")
    if c > 0:
        k = clamp(pop(c / 0.35))
        pill(d, CX, 790, "FIRST CUSTOMER CAR: 2023", 50, ORANGE, k=k)
        text(d, CX, 910, "$309,000", 120 * k + 1, YELLOW, stroke=12)

def ov_quit(d, lt, t, s):
    pill(d, CX, 420, "DECEMBER 13, 2026", 56, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "sell")
    if a > 0:
        k = clamp(pop(a / 0.35))
        card(d, 90, 520, W - 90, 760)
        text(d, CX, 600, "CAR BUSINESS", 92 * k + 1, WHITE, stroke=10)
        text(d, CX, 700, "FOR SALE", 92 * k + 1, RED, stroke=10)
    b = lt - wt(s, "stop")
    if b > 0:
        pill(d, CX, 870, "EXITING CARMAKING", 60, RED, fg=WHITE, k=clamp(pop(b / 0.3)))

def ov_cash(d, lt, t, s):
    pill(d, CX, 420, "SEPT 30, 2026", 56, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "seven")
    if a > 0:
        k = clamp(pop(a / 0.35))
        text(d, CX, 590, "$7.2M", 190 * k + 1, YELLOW, stroke=16)
        text(d, CX, 715, "cash left", 50, WHITE, stroke=7, name=SEMI)
    b = lt - wt(s, "four")
    if b > 0:
        k = clamp(pop(b / 0.35))
        text(d, CX, 850, "$4.79B", 130 * k + 1, RED, stroke=12)
        text(d, CX, 955, "total losses so far", 46, WHITE, stroke=7, name=SEMI)

def ov_owners(d, lt, t, s):
    pill(d, CX, 420, "NEW FOCUS: ROBOTS + AI", 56, LIME, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "catch")
    if a > 0:
        pill(d, CX, 580, "THE CATCH: OWNERS", 62, YELLOW, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "partners")
    if b > 0:
        k = clamp(pop(b / 0.35))
        card(d, 90, 660, W - 90, 840)
        text(d, CX, 720, "Service: \"partners\"", 58 * k + 1, WHITE, stroke=8)
        text(d, CX, 795, "names not given", 40, GREY, stroke=6, name=SEMI)
    c = lt - wt(s, "buyer")
    if c > 0:
        pill(d, CX, 920, "BUYER: NOT NAMED YET", 54, RED, fg=WHITE, k=clamp(pop(c / 0.3)))

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "YOUR CALL", 58, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "startup")
    if a > 0: pill(d, CX, 620, "STARTUP?", 80, ORANGE, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "big")
    if b > 0: pill(d, CX, 800, "BIG BRAND?", 80, GREEN, k=clamp(pop(b / 0.3)))
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
