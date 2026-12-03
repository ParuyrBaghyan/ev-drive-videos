# Overlays for "Tesla's Cheapest Car Won't Move Unless You Pay Monthly" (runs inside tools/render_footage.py globals).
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
    pill(d, CX, 420, "A NEW TESLA FOR", 56, WHITE, k=clamp(pop(lt / 0.3)))
    k = clamp(pop(lt / 0.35))
    text(d, CX, 600, "$29,990", 210 * k + 1, YELLOW, stroke=18)
    a = lt - wt(s, "steering")
    if a > 0: pill(d, CX, 790, "NO STEERING WHEEL", 64, RED, fg=WHITE, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "pedals")
    if b > 0: pill(d, CX, 910, "NO PEDALS", 64, RED, fg=WHITE, k=clamp(pop(b / 0.3)))

def ov_what(d, lt, t, s):
    pill(d, CX, 400, "TESLA CYBERCAB", 64, LIME, k=clamp(pop(lt / 0.3)))
    card(d, 110, 480, W - 110, 990)
    rows = [("seat", "Seats", "2"), ("cheapest", "Price", "$29,990"), ("november", "Orders opened", "Nov 13, 2026"), ("invitation", "Who can buy", "invite only")]
    for i, (w, lab, val) in enumerate(rows):
        a = lt - wt(s, w)
        if a > 0:
            y = 560 + i * 115
            k = clamp(pop(a / 0.3))
            text(d, 170, y, lab, 46, GREY, anchor="lm", stroke=6, name=SEMI)
            text(d, W - 170, y, val, 60 * k + 1, YELLOW if i != 3 else ORANGE, anchor="rm", stroke=8)
    if lt - wt(s, "invitation") > 0:
        text(d, CX, 960, "Deposit $1,000, non-refundable", 34, WHITE, stroke=6, name=SEMI)

def ov_catch(d, lt, t, s):
    pill(d, CX, 400, "THE CATCH", 64, RED, fg=WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "two")
    if a > 0:
        text(d, CX, 590, "$299", 230 * clamp(pop(a / 0.35)) + 1, YELLOW, stroke=18)
        text(d, CX, 740, "EVERY MONTH", 90, WHITE, stroke=12)
    b = lt - wt(s, "autonomy")
    if b > 0:
        pill(d, CX, 880, "\"AUTONOMY SUBSCRIPTION\"", 50, WHITE, k=clamp(pop(b / 0.3)))
        text(d, CX, 970, "required to operate · first month included", 34, GREY, stroke=6, name=SEMI)

def ov_zones(d, lt, t, s):
    pill(d, CX, 400, "WHERE IT DRIVES", 58, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "robotaxi")
    if a > 0: pill(d, CX, 510, "ONLY IN ROBOTAXI ZONES", 56, ORANGE, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "texas")
    if b > 0:
        card(d, 110, 580, W - 110, 990)
        text(d, CX, 650, "TEXAS", 70, LIME, stroke=8)
        text(d, CX, 730, "Austin · Dallas · Houston · Fort Worth · San Antonio", 34, WHITE, stroke=6, name=SEMI)
    c = lt - wt(s, "florida")
    if c > 0:
        text(d, CX, 830, "FLORIDA", 70, LIME, stroke=8)
        text(d, CX, 910, "Miami · Orlando · Tampa", 40, WHITE, stroke=6, name=SEMI)
        text(d, CX, 965, "Source: Electrek, Nov 13, 2026", 30, GREY, stroke=6, name=SEMI)

def ov_reveal(d, lt, t, s):
    pill(d, CX, 400, "5 YEARS OF OWNING ONE", 56, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "forty")
    if a > 0: card(d, 110, 470, W - 110, 900)
    if a > 0: bar(d, 600, "CYBERCAB, 5 YEARS", 47631, 50000, RED, clamp(a / 0.8), "≈ $47,600")
    b = lt - wt(s, "model")
    if b > 0: bar(d, 790, "NEW MODEL 3", 36990, 50000, LIME, clamp(b / 0.8), "$36,990")
    c = lt - wt(s, "musk")
    if c > 0: pill(d, CX, 960, "MUSK: FEE \"TOO HIGH\"", 54, YELLOW, k=clamp(pop(c / 0.3)))

def ov_ending(d, lt, t, s):
    pill(d, CX, 400, "YOUR CALL", 60, WHITE, k=clamp(pop(lt / 0.3)))
    text(d, CX, 540, "$29,990 + $299 a month", 66, WHITE, stroke=8)
    k1 = clamp(pop((lt - wt(s, "cheap")) / 0.3))
    if k1 > 0.02: pill(d, CX, 680, "A CHEAP CAR", 64, LIME, k=k1)
    k2 = clamp(pop((lt - wt(s, "rent")) / 0.3))
    if k2 > 0.02: pill(d, CX, 820, "A CAR YOU RENT FOREVER", 60, ORANGE, k=k2)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
