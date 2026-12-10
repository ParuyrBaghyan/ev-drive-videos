# Overlays for "Is Your Cheap Car Safe in a Crash? One Scored 24%" (runs inside tools/render_footage.py globals).
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"
SRC = "Source: Euro NCAP crash protection scores, Dec 3 2026"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$%").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def bar(d, y, label, val, vmax, col, k, shown):
    if k <= 0.02: return
    x0, x1 = 120, W - 120
    text(d, x0, y - 48, label, 44, WHITE, anchor="lm", stroke=7, name=SEMI)
    w = (x1 - x0) * (val / vmax) * smooth(k)
    rect(d, x0, y, x0 + max(w, 6), y + 70, col)
    if w > 260: text(d, x0 + w - 18, y + 35, shown, 56, INK, anchor="rm", stroke=0)
    else: text(d, x0 + max(w, 6) + 18, y + 35, shown, 56, col, anchor="lm", stroke=7)

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "CRASH PROTECTION SCORE", 54, WHITE, k=1.0)
    text(d, CX, 630, "24%", 260, RED, stroke=16)
    text(d, CX, 790, "ONE SMALL CHEAP CAR", 66, WHITE, stroke=9)
    a = lt - wt(s, "crash")
    if a > 0:
        pill(d, CX, 910, "EURO NCAP TEST, DEC 2026", 46, YELLOW, k=clamp(pop(a / 0.3)))

def ov_test(d, lt, t, s):
    pill(d, CX, 420, "EURO NCAP  ·  DEC 3, 2026", 52, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "sixteen")
    if a > 0:
        text(d, CX, 610, "16", 260 * clamp(pop(a / 0.35)) + 1, LIME, stroke=16)
        text(d, CX, 770, "AFFORDABLE SMALL CARS", 64, WHITE, stroke=9)
        text(d, CX, 850, "average price under 25,000 euros (~$27,000)", 36, GREY, stroke=6, name=SEMI)
        text(d, CX, 960, SRC, 30, GREY, stroke=5, name=SEMI)

def ov_best(d, lt, t, s):
    pill(d, CX, 420, "TOP SCORES  ·  RATED GOOD", 52, GREEN, k=clamp(pop(lt / 0.3)))
    card(d, 80, 490, W - 80, 1000)
    bar(d, 620, "FORD TOURNEO COURIER", 84, 100, GREEN, clamp(pop(lt / 0.5)), "84%")
    bar(d, 780, "BYD DOLPHIN SURF (ELECTRIC)", 83, 100, LIME, clamp(pop((lt - wt(s, "b")) / 0.5)), "83%")
    bar(d, 940, "TOYOTA YARIS", 83, 100, GREEN, clamp(pop((lt - wt(s, "toyota")) / 0.5)), "83%")

def ov_t03(d, lt, t, s):
    pill(d, CX, 420, "LEAPMOTOR T03 (ELECTRIC)", 52, ORANGE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "fifty")
    if a > 0:
        text(d, CX, 600, "56%", 230 * clamp(pop(a / 0.35)) + 1, ORANGE, stroke=16)
        text(d, CX, 745, "RATED WEAK", 66, WHITE, stroke=9)
    b = lt - wt(s, "cabin")
    if b > 0: pill(d, CX, 860, "CABIN UNSTABLE", 50, RED, fg=WHITE, k=clamp(pop(b / 0.3)))
    c = lt - wt(s, "footwell")
    if c > 0: pill(d, CX, 960, "FOOTWELL TORE OPEN", 50, RED, fg=WHITE, k=clamp(pop(c / 0.3)))

def ov_worst(d, lt, t, s):
    pill(d, CX, 420, "WORST: DR 1.0 EV", 56, RED, fg=WHITE, k=clamp(pop(lt / 0.3)))
    text(d, CX, 500, "Italian brand, based on a Chinese Chery; no longer built", 34, GREY, stroke=6, name=SEMI)
    a = lt - wt(s, "twenty")
    if a > 0:
        text(d, CX, 680, "24%", 240 * clamp(pop(a / 0.35)) + 1, RED, stroke=16)
        text(d, CX, 830, "RATED POOR", 66, WHITE, stroke=9)
    b = lt - wt(s, "zero", 1)
    if b > 0: pill(d, CX, 950, "REAR CRASH PROTECTION: 0%", 50, YELLOW, k=clamp(pop(b / 0.3)))

def ov_ending(d, lt, t, s):
    q = lt - wt(s, "would")
    pill(d, CX, 420, "TWO ELECTRIC CARS" if q < 0 else "YOUR CALL", 54, YELLOW, k=clamp(pop(lt / 0.3)))
    if q < 0:
        card(d, 80, 490, W - 80, 1000)
        bar(d, 640, "BYD DOLPHIN SURF", 83, 100, LIME, clamp(pop(lt / 0.5)), "83%")
        bar(d, 860, "DR 1.0 EV", 24, 100, RED, clamp(pop((lt - 0.4) / 0.5)), "24%")
    else:
        pill(d, CX, 620, "PAY MORE FOR SAFETY?", 62, GREEN, k=clamp(pop(q / 0.3)))
        k = clamp(pop((lt - wt(s, "tell")) / 0.3))
        if k > 0.02: pill(d, CX, 800, "OR SAVE THE MONEY?", 62, ORANGE, k=k)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
