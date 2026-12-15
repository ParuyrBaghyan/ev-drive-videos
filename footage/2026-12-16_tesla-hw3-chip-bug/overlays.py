# Overlays for the Tesla HW3 chip-bug Short (runs inside tools/render_footage.py globals).
# Stock clips are generic roads, screens and factories; no Tesla footage is shown or implied.
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$%").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "PAID FOR SELF-DRIVING", 54, RED, fg=WHITE)
    text(d, CX, 610, "$15,000", 210, YELLOW, stroke=18)
    text(d, CX, 745, "Tesla's peak price, 2022", 46, WHITE, stroke=7, name=SEMI)
    a = lt - wt(s, "never")
    if a > 0: pill(d, CX, 880, "MAY NEVER DRIVE ALONE", 58, WHITE, k=clamp(pop(a / 0.3)))

def ov_who(d, lt, t, s):
    pill(d, CX, 420, "TESLAS BUILT 2019–2023", 56, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "around")
    if a > 0:
        k = clamp(pop(a / 0.35))
        text(d, CX, 630, "~4 MILLION", 160 * k + 1, YELLOW, stroke=16)
        text(d, CX, 755, "cars with Hardware 3", 50, WHITE, stroke=7, name=SEMI)
        text(d, CX, 825, "Estimate: Electrek", 36, GREY, stroke=6, name=SEMI)

def ov_bug(d, lt, t, s):
    pill(d, CX, 420, "MUSK, DECEMBER 3, 2026", 50, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "bug")
    b = lt - wt(s, "memory")
    if 0 < a and b <= 0: pill(d, CX, 640, "HARDWARE BUG", 96, RED, fg=WHITE, k=clamp(pop(a / 0.3)))
    if b > 0:
        card(d, 90, 520, W - 90, 960)
        text(d, 140, 580, "MEMORY SPEED (BANDWIDTH)", 42, GREY, anchor="lm", stroke=0, name=SEMI)
        g = smooth(b / 0.7)
        text(d, 140, 655, "Newer computer (AI4)", 44, WHITE, anchor="lm", name=SEMI)
        rect(d, 140, 690, 140 + 800 * g, 755, LIME, r=16)
        text(d, 140, 825, "Older one (HW3)", 44, WHITE, anchor="lm", name=SEMI)
        rect(d, 140, 860, 140 + 100 * g, 925, RED, r=16)
        c = lt - wt(s, "eighth")
        if c > 0: text(d, 280, 893, "1/8", 84 * clamp(pop(c / 0.3)) + 1, YELLOW, anchor="lm", stroke=6)

def ov_software(d, lt, t, s):
    pill(d, CX, 420, "ON THE OLDER COMPUTER", 52, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "lighter")
    if a > 0: pill(d, CX, 580, "V14 LITE: YES", 76, GREEN, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "driver")
    if b > 0: pill(d, CX, 740, "DRIVER MUST WATCH", 62, YELLOW, k=clamp(pop(b / 0.3)))
    c = lt - wt(s, "newest")
    if c > 0: pill(d, CX, 900, "V15: NOT ANNOUNCED", 66, RED, fg=WHITE, k=clamp(pop(c / 0.3)))

def ov_deal(d, lt, t, s):
    pill(d, CX, 420, "MOVE IT TO A NEW TESLA?", 54, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "yes")
    if a > 0: text(d, CX, 580, "“YES”", 170 * clamp(pop(a / 0.35)) + 1, LIME, stroke=16)
    b = lt - wt(s, "price")
    if b > 0: pill(d, 310, 760, "PRICE: ?", 64, ORANGE, k=clamp(pop(b / 0.3)))
    c = lt - wt(s, "date")
    if c > 0: pill(d, W - 310, 760, "DATE: ?", 64, ORANGE, k=clamp(pop(c / 0.3)))
    e = lt - wt(s, "another")
    if e > 0: pill(d, CX, 920, "CATCH: BUY ANOTHER CAR", 56, RED, fg=WHITE, k=clamp(pop(e / 0.3)))

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "WHAT'S FAIR?", 64, YELLOW, k=clamp(pop(lt / 0.3)))
    for word, y, lab, col in (("discount", 590, "A: DISCOUNT", ORANGE), ("new", 750, "B: NEW COMPUTER", LIME), ("full", 910, "C: FULL REFUND", WHITE)):
        a = lt - wt(s, word)
        if a > 0: pill(d, CX, y, lab, 74, col, k=clamp(pop(a / 0.3)))
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1530, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
