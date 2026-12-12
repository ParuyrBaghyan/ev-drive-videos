# Overlays for "Gas Cars Just Lost in China. America Isn't Even Close" (runs inside tools/render_footage.py globals).
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"
SRC = "Source: Ember, new car registrations, 12 months to Nov 2026"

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
    pill(d, CX, 420, "NEW CARS IN CHINA", 54, WHITE, k=1.0)
    text(d, CX, 620, "40%", 260, ORANGE, stroke=16)
    text(d, CX, 780, "STILL BURN FUEL", 76, WHITE, stroke=9)

def ov_milestone(d, lt, t, s):
    pill(d, CX, 420, "FIRST TIME OVER 12 MONTHS", 50, YELLOW, k=clamp(pop(lt / 0.3)))
    card(d, 80, 490, W - 80, 990)
    bar(d, 640, "FULLY ELECTRIC", 41, 45, LIME, clamp(pop((lt - wt(s, "fully")) / 0.5)), "41%")
    bar(d, 840, "GAS, DIESEL + HYBRID", 40, 45, ORANGE, clamp(pop((lt - wt(s, "forty", 1)) / 0.5)), "40%")
    text(d, CX, 950, SRC, 28, GREY, stroke=5, name=SEMI)

def ov_fine(d, lt, t, s):
    pill(d, CX, 420, "THE FINE PRINT", 56, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "regular")
    if a > 0: pill(d, CX, 580, "40% INCLUDES REGULAR HYBRIDS", 48, ORANGE, k=clamp(pop(a / 0.3)))
    if a > 0.5:
        text(d, CX, 740, "PLUG-IN HYBRIDS ~20%", 70, YELLOW, stroke=9)
        text(d, CX, 830, "counted separately", 44, GREY, stroke=6, name=SEMI)

def ov_november(d, lt, t, s):
    pill(d, CX, 420, "NOVEMBER 2026", 56, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "half")
    if a > 0:
        text(d, CX, 600, ">50%", 220 * clamp(pop(a / 0.35)) + 1, LIME, stroke=14)
        text(d, CX, 740, "FULLY ELECTRIC", 70, WHITE, stroke=9)
    b = lt - wt(s, "first")
    if b > 0:
        text(d, CX, 860, "899,000 electric vs 471,000 fuel", 44, WHITE, stroke=7, name=SEMI)
        text(d, CX, 930, "Ember", 30, GREY, stroke=5, name=SEMI)

def ov_usa(d, lt, t, s):
    pill(d, CX, 420, "FULLY ELECTRIC SHARE", 54, WHITE, k=clamp(pop(lt / 0.3)))
    card(d, 80, 490, W - 80, 960)
    bar(d, 640, "CHINA", 41, 45, LIME, 1.0, "41%")
    bar(d, 840, "USA", 6, 45, RED, clamp(pop((lt - wt(s, "about")) / 0.5)), "~6%")

def ov_catch(d, lt, t, s):
    pill(d, CX, 420, "THE CATCH", 58, RED, fg=WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "twenty")
    if a > 0:
        text(d, CX, 590, "-22%", 200 * clamp(pop(a / 0.35)) + 1, RED, stroke=14)
        text(d, CX, 720, "ALL CAR SALES, JAN-NOV", 56, WHITE, stroke=8)
    b = lt - wt(s, "three")
    if b > 0:
        text(d, CX, 860, "ELECTRIC: -2.7%", 90 * clamp(pop(b / 0.35)) + 1, LIME, stroke=10)
        text(d, CX, 950, "Ember", 30, GREY, stroke=5, name=SEMI)

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "YOUR CALL", 58, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "falling")
    if a > 0: pill(d, CX, 620, "FALLING BEHIND?", 70, RED, fg=WHITE, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "smart")
    if b > 0: pill(d, CX, 800, "OR SMART TO WAIT?", 70, GREEN, k=clamp(pop(b / 0.3)))
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
