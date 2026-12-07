# Overlays for "Do Teslas Speed Up On Their Own? The Feds Just Answered" (runs inside tools/render_footage.py globals).
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"
SRC = "Source: NHTSA, Dec 4, 2026 (DP23-002)"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def ov_hook(d, lt, t, s):
    k = 1.0
    pill(d, CX, 420, "TESLAS IN THE PETITION", 54, WHITE, k=k)
    text(d, CX, 640, "2.2M", 270 * k + 1, RED, stroke=18)
    text(d, CX, 830, "\"SPEEDING UP ON ITS OWN\"", 66 * k + 1, WHITE, stroke=10)
    text(d, CX, 930, "Model S · 3 · X · Y, 2013–2023", 44, GREY, stroke=6, name=SEMI)

def row(d, y, num, label, col, k):
    if k <= 0.02: return
    text(d, 330, y, num, 130 * k + 1, col, anchor="rm", stroke=12)
    text(d, 370, y, label, 64, WHITE, anchor="lm", stroke=8)

def ov_claims(d, lt, t, s):
    pill(d, CX, 420, "WHAT DRIVERS REPORTED", 54, WHITE, k=clamp(pop(lt / 0.3)))
    card(d, 90, 490, W - 90, 990)
    row(d, 590, "336", "COMPLAINTS", YELLOW, clamp(pop((lt - wt(s, "three")) / 0.35)))
    row(d, 750, "250", "CRASHES", ORANGE, clamp(pop((lt - wt(s, "two")) / 0.35)))
    row(d, 910, "94", "PEOPLE HURT", RED, clamp(pop((lt - wt(s, "ninety")) / 0.35)))

def ov_theory(d, lt, t, s):
    k = clamp(pop(lt / 0.3))
    pill(d, CX, 420, "THE PETITION'S THEORY", 54, YELLOW, k=k)
    a = lt - wt(s, "light")
    if a > 0:
        card(d, 110, 500, W - 110, 990)
        text(d, CX, 590, "PEDAL PRESSED", 50, GREY, stroke=6, name=SEMI)
        text(d, 290, 760, "LIGHT", 120 * clamp(pop(a / 0.35)) + 1, LIME, stroke=12)
        text(d, CX, 760, "→", 120, WHITE, stroke=10)
        b = lt - wt(s, "full")
        if b > 0:
            text(d, W - 270, 760, "FULL", 120 * clamp(pop(b / 0.35)) + 1, RED, stroke=12)
        text(d, CX, 920, "electronics misreading the pedal?", 46, WHITE, stroke=6, name=SEMI)

def ov_verdict(d, lt, t, s):
    a = lt - wt(s, "pedal")
    if a < 0:
        k = clamp(pop(lt / 0.3))
        pill(d, CX, 420, "DECEMBER 4, 2026", 56, WHITE, k=k)
        text(d, CX, 650, "CASE", 200 * k + 1, LIME, stroke=16)
        text(d, CX, 840, "CLOSED", 200 * k + 1, LIME, stroke=16)
    else:
        pill(d, CX, 420, "THE VERDICT", 60, YELLOW, k=clamp(pop(a / 0.3)))
        text(d, CX, 600, "PEDAL", 170 * clamp(pop(a / 0.35)) + 1, RED, stroke=16)
        text(d, CX, 760, "MISAPPLICATION", 96 * clamp(pop((a - 0.15) / 0.35)) + 1, RED, stroke=14)
        b = lt - wt(s, "drivers")
        if b > 0:
            pill(d, CX, 900, "GAS, NOT BRAKE", 60, WHITE, k=clamp(pop(b / 0.3)))
        text(d, CX, 990, SRC, 36, GREY, stroke=6, name=SEMI)

def ov_again(d, lt, t, s):
    a = lt - wt(s, "no")
    if a < 0:
        k = clamp(pop(lt / 0.3))
        pill(d, CX, 420, "SAME ANSWER", 60, WHITE, k=k)
        card(d, 110, 500, W - 110, 990)
        text(d, CX, 640, "2021", 150 * k + 1, YELLOW, stroke=12)
        k2 = clamp(pop((lt - wt(s, "after")) / 0.35))
        text(d, CX, 860, "2026", 150 * max(k2, 0) + 1, YELLOW, stroke=12)
        text(d, CX, 750, "↓", 80, WHITE, stroke=8)
    else:
        pill(d, CX, 420, "RESULT", 60, WHITE, k=clamp(pop(a / 0.3)))
        pill(d, CX, 640, "NO RECALL", 100, RED, k=clamp(pop(a / 0.35)))
        k = clamp(pop((lt - wt(s, "no", 1)) / 0.35))
        if k > 0.02: pill(d, CX, 830, "NO SOFTWARE FIX", 80, ORANGE, k=k)

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "YOUR CALL", 60, YELLOW, k=clamp(pop(lt / 0.3)))
    k = clamp(pop((lt - wt(s, "driver")) / 0.3))
    if k > 0.02: pill(d, CX, 620, "DRIVER ERROR?", 80, WHITE, k=k)
    k = clamp(pop((lt - wt(s, "should")) / 0.3))
    if k > 0.02: pill(d, CX, 800, "CAR SHOULD STOP IT?", 70, LIME, k=k)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
