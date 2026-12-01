# Overlays for "The Chinese EV Brand Jeep's Owner Bet $1.6 Billion On" (runs inside tools/render_footage.py globals).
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
    pill(d, CX, 420, "JEEP'S OWNER PLACED A BET", 52, WHITE, k=clamp(pop(lt / 0.3)))
    k = clamp(pop(lt / 0.35))
    text(d, CX, 600, "€1.5 BILLION", 150 * k + 1, YELLOW, stroke=16)
    text(d, CX, 720, "(about $1.6 billion)", 46, GREY, stroke=6, name=SEMI)
    a = lt - wt(s, "chinese")
    if a > 0: pill(d, CX, 860, "ON A CHINESE EV BRAND", 56, LIME, k=clamp(pop(a / 0.3)))

def ov_who(d, lt, t, s):
    k = clamp(pop(lt / 0.35))
    text(d, CX, 470, "LEAPMOTOR", 150 * k + 1, LIME, stroke=16)
    a = lt - wt(s, "founded")
    if a > 0: pill(d, CX, 640, "FOUNDED 2015", 56, WHITE, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "security")
    if b > 0: text(d, CX, 750, "by a security-camera tycoon", 48, GREY, stroke=6, name=SEMI)
    c = lt - wt(s, "builds")
    if c > 0: pill(d, CX, 880, "OWN MOTORS + CHIPS", 56, YELLOW, k=clamp(pop(c / 0.3)))

def ov_deal(d, lt, t, s):
    pill(d, CX, 420, "OCTOBER 2023", 56, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "twenty")
    if a > 0:
        k = clamp(pop(a / 0.35))
        text(d, CX, 600, "~20%", 200 * k + 1, YELLOW, stroke=18)
        text(d, CX, 740, "of Leapmotor, bought by Stellantis", 44, GREY, stroke=6, name=SEMI)
    b = lt - wt(s, "rights")
    if b > 0: pill(d, CX, 880, "SELLS IT OUTSIDE CHINA", 56, LIME, k=clamp(pop(b / 0.3)))

def ov_reveal(d, lt, t, s):
    pill(d, CX, 400, "LEAPMOTOR · NOVEMBER 2026", 52, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "one")
    if a > 0:
        text(d, CX, 570, "111,823", 190 * clamp(pop(a / 0.35)) + 1, YELLOW, stroke=18)
        text(d, CX, 700, "cars delivered in one month", 46, GREY, stroke=6, name=SEMI)
    b = lt - wt(s, "fifty")
    if b > 0: pill(d, CX - 200, 840, "+59%", 64, LIME, k=clamp(pop(b / 0.3)))
    c = lt - wt(s, "eighth")
    if c > 0: pill(d, CX + 190, 840, "8th RECORD", 56, ORANGE, k=clamp(pop(c / 0.3)))
    if b > 0: text(d, CX, 960, "Source: Leapmotor via CnEVPost, Dec 1 2026", 32, GREY, stroke=6, name=SEMI)

def ov_compare(d, lt, t, s):
    pill(d, CX, 400, "CARS PER MONTH", 56, WHITE, k=clamp(pop(lt / 0.3)))
    card(d, 110, 480, W - 110, 990)
    bar(d, 600, "LEAPMOTOR (Nov)", 111823, 120000, LIME, clamp(lt / 0.8), "111,823")
    a = lt - wt(s, "stellantis")
    if a > 0: bar(d, 790, "STELLANTIS US (Q3 avg)", 108092, 120000, ORANGE, clamp(a / 0.8), "108,092")
    b = lt - wt(s, "brands")
    if b > 0: text(d, CX, 910, "Jeep + Ram + Dodge + Chrysler + more", 38, WHITE, stroke=6, name=SEMI)
    if a > 0: text(d, CX, 960, "Leapmotor worldwide · Stellantis 324,277 in Q3 / 3", 30, GREY, stroke=6, name=SEMI)

def ov_catch(d, lt, t, s):
    pill(d, CX, 400, "THE CATCH", 64, RED, fg=WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "price")
    if a > 0: pill(d, CX, 530, "CHINA'S PRICE WAR", 56, ORANGE, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "profit")
    if b > 0:
        text(d, CX, 700, "-40%", 200 * clamp(pop(b / 0.35)) + 1, RED, stroke=18)
        text(d, CX, 840, "2026 profit target: ~5 → ~3 billion yuan", 42, WHITE, stroke=6, name=SEMI)
        text(d, CX, 910, "Source: Caixin, Aug 2026", 32, GREY, stroke=6, name=SEMI)

def ov_ending(d, lt, t, s):
    pill(d, CX, 400, "YOUR CALL", 60, WHITE, k=clamp(pop(lt / 0.3)))
    k1 = clamp(pop((lt - wt(s, "smart")) / 0.3))
    if k1 > 0.02: pill(d, CX, 580, "SMART BET", 80, LIME, k=k1)
    k2 = clamp(pop((lt - wt(s, "rival")) / 0.3))
    if k2 > 0.02: pill(d, CX, 740, "FUTURE RIVAL", 80, ORANGE, k=k2)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
