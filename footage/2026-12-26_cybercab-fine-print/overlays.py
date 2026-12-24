# Overlays for the Cybercab ownership fine-print Short (runs inside tools/render_footage.py globals).
# Stock clips show generic roads, screens, money and garages; no Cybercab or Tesla vehicle is shown. Names in words only.
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(".?!:'$%,").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def src(d, y, s): text(d, CX, y, s, 38, GREY, stroke=6, name=SEMI)

def pk(a): return clamp(pop(a / 0.3), 0.3, 1.1)

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "TESLA CYBERCAB", 62, WHITE)
    text(d, CX, 620, "$32,300", 220, LIME, stroke=22)
    src(d, 760, "first buyer's total with tax and fees")
    a = lt - wt(s, "permission")
    if a > 0: pill(d, CX, 900, "SELL IT? ASK TESLA", 70, RED, k=clamp(pop(a / 0.3)))

def ov_delivery(d, lt, t, s):
    pill(d, CX, 420, "FIRST PRIVATE OWNER", 64, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "december")
    if a > 0:
        card(d, 140, 500, 940, 780)
        text(d, CX, 570, "DELIVERED ITSELF", 58, YELLOW)
        text(d, CX, 690, "DEC 23, 2026", 110 * pk(a), WHITE, stroke=12)
    b = lt - wt(s, "austin")
    if b > 0: text(d, CX, 830, "Austin, Texas", 56, GREY, stroke=8, name=SEMI)
    c = lt - wt(s, "steering")
    if c > 0: pill(d, CX, 950, "NO WHEEL  \u00b7  NO PEDALS", 58, ORANGE, k=clamp(pop(c / 0.3)))

def ov_sub(d, lt, t, s):
    pill(d, CX, 420, "THE FINE PRINT", 70, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "299")
    if a > 0:
        text(d, CX, 600, "$299", 200 * pk(a), YELLOW, stroke=20)
        text(d, CX, 730, "every month", 60, WHITE, stroke=8, name=SEMI)
    b = lt - wt(s, "operate")
    if b > 0:
        card(d, 110, 780, 970, 950)
        text(d, CX, 835, "\u201cwill not operate without", 50, WHITE, name=SEMI)
        text(d, CX, 900, "an active subscription\u201d", 50, WHITE, name=SEMI)
        src(d, 990, "Tesla Cybercab agreement, via Electrek")

def ov_rules(d, lt, t, s):
    pill(d, CX, 420, "TESLA'S RULES", 70, WHITE)
    items = (("ride", "OWNER RIDES ALONG"), ("uber", "NO RIDE-HAILING"), ("tint", "NO TINT, NO WRAPS"), ("shrink", "AREA CAN SHRINK"))
    for i, (w, lab) in enumerate(items):
        a = lt - wt(s, w)
        if a > 0:
            y = 550 + i * 125
            k = pk(a)
            col = RED if i else YELLOW
            text(d, 190, y, "!" if i == 0 else "X", 76 * k, col, stroke=10)
            text(d, 270, y, lab, 64, WHITE, anchor="lm", stroke=10)

def ov_reveal(d, lt, t, s):
    a = lt - wt(s, "disable")
    if a > 0: pill(d, CX, 430, "REMOTE OFF SWITCH", 70, RED, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "sell")
    if b > 0: text(d, CX, 580, "sold without permission?", 56, WHITE, stroke=8, name=SEMI)
    c = lt - wt(s, "50,000")
    if c > 0:
        text(d, CX, 740, "$50,000+", 190 * pk(c), ORANGE, stroke=20)
        src(d, 870, "damages owed under the contract")

def ov_fair(d, lt, t, s):
    pill(d, CX, 420, "TO BE FAIR", 76, LIME, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "tires")
    if a > 0:
        card(d, 140, 500, 940, 720)
        text(d, CX, 570, "FEE INCLUDES", 54, YELLOW)
        text(d, CX, 660, "tires \u00b7 maintenance \u00b7 towing", 50, WHITE, name=SEMI)
    b = lt - wt(s, "musk")
    if b > 0:
        text(d, CX, 820, "MUSK: \u201cTOO HIGH\u201d", 80 * pk(b), WHITE, stroke=12)
        src(d, 920, "he suggested about $115 a month")

def ov_ending(d, lt, t, s):
    text(d, CX, 450, "WHOSE CAR?", 110, WHITE, stroke=12)
    a = lt - wt(s, "your")
    if a > 0: pill(d, CX, 640, "YOURS", 80, LIME, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "tesla")
    if b > 0: pill(d, CX, 800, "TESLA'S", 80, RED, k=clamp(pop(b / 0.3)))
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1530, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
