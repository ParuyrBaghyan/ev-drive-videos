# Overlays for "Your New EV Loses Half Its Value in 3 Years. Here's Why" (runs inside tools/render_footage.py globals).
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"
SRC = "Source: Berylls / DAT study, Germany, Dec 2026"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$%").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def bar(d, y, label, val, vmax, col, k, shown):
    if k <= 0.02: return
    x0, x1 = 120, W - 120
    text(d, x0, y - 48, label, 44, WHITE, anchor="lm", stroke=7, name=SEMI)
    w = (x1 - x0) * (val / vmax) * smooth(k)
    rect(d, x0, y, x0 + max(w, 6), y + 70, col)
    if w > 300: text(d, x0 + w - 18, y + 35, shown, 52, INK, anchor="rm", stroke=0)
    else: text(d, x0 + max(w, 6) + 18, y + 35, shown, 52, col, anchor="lm", stroke=7)

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "YOUR NEW ELECTRIC CAR", 54, WHITE, k=1.0)
    text(d, CX, 620, "-52%", 250, RED, stroke=16)
    text(d, CX, 770, "VALUE IN 3 YEARS", 70, WHITE, stroke=9)

def ov_study(d, lt, t, s):
    pill(d, CX, 420, "NEW STUDY: GERMANY", 54, YELLOW, k=clamp(pop(lt / 0.3)))
    text(d, CX, 500, "real dealer resale prices", 40, GREY, stroke=6, name=SEMI)
    a = lt - wt(s, "average")
    if a > 0:
        card(d, 140, 560, W - 140, 960)
        text(d, CX, 630, "AVERAGE ELECTRIC CAR LOST", 46, WHITE, stroke=7, name=SEMI)
        k = clamp(pop((lt - wt(s, "twenty")) / 0.35))
        if k > 0.02: text(d, CX, 770, "€26,615", 160 * k + 1, RED, stroke=14)
        text(d, CX, 905, SRC, 30, GREY, stroke=5, name=SEMI)

def ov_gas(d, lt, t, s):
    pill(d, CX, 420, "AFTER 3 YEARS", 56, WHITE, k=clamp(pop(lt / 0.3)))
    card(d, 80, 490, W - 80, 960)
    bar(d, 640, "ELECTRIC CAR", 52.3, 60, RED, 1.0, "-52%  €26,615")
    bar(d, 840, "GAS CAR", 41.2, 60, ORANGE, clamp(pop((lt - wt(s, "forty")) / 0.5)), "-41%  €17,767")

def ov_why(d, lt, t, s):
    pill(d, CX, 420, "WHY?", 64, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "subsidies")
    if a > 0: pill(d, CX, 560, "SUBSIDIES ON NEW ONES", 52, WHITE, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "chinese")
    if b > 0: pill(d, CX, 680, "CHEAP CHINESE RIVALS", 52, ORANGE, k=clamp(pop(b / 0.3)))
    c = lt - wt(s, "sixty")
    if c > 0:
        text(d, CX, 850, "~65% LEASED", 110 * clamp(pop(c / 0.35)) + 1, LIME, stroke=12)
        text(d, CX, 950, "leasing firms absorb the loss", 40, GREY, stroke=6, name=SEMI)

def ov_twist(d, lt, t, s):
    pill(d, CX, 420, "THE TWIST", 58, LIME, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "buy")
    if a > 0:
        card(d, 80, 490, W - 80, 990)
        text(d, CX, 545, "€50,000 ELECTRIC CAR, VALUE LOST", 40, WHITE, stroke=6, name=SEMI)
        bar(d, 680, "1ST OWNER, YEARS 1-3", 710, 760, RED, clamp(pop(a / 0.5)), "~€710/mo")
        bar(d, 860, "2ND OWNER, YEARS 4-6", 250, 760, GREEN, clamp(pop((lt - wt(s, "third")) / 0.5)), "~€250/mo")
        text(d, CX, 960, "Berylls / DAT example", 30, GREY, stroke=5, name=SEMI)

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "YOUR CALL", 58, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "brand")
    if a > 0: pill(d, CX, 620, "BRAND NEW?", 70, RED, fg=WHITE, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "three")
    if b > 0: pill(d, CX, 800, "OR 3 YEARS OLD?", 70, GREEN, k=clamp(pop(b / 0.3)))
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
