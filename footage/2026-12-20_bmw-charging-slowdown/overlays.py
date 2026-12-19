# Overlays for the BMW iX3/iX5 charging-slowdown Short (runs inside tools/render_footage.py globals).
# Stock clips are generic cars and chargers; no BMW is shown or implied.
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$%").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "YOUR CHARGING STOP", 60, WHITE)
    a = lt - wt(s, "35")
    if a < 0:
        text(d, CX, 630, "21", 270, LIME, stroke=20)
        text(d, CX, 800, "MINUTES", 90, WHITE, stroke=12)
    else:
        text(d, CX - 290, 630, "21", 170, LIME, stroke=16)
        d.polygon([(CX - 130, 615), (CX - 55, 615), (CX - 55, 585), (CX + 5, 630), (CX - 55, 675), (CX - 55, 645), (CX - 130, 645)], fill=WHITE, outline=INK)
        text(d, CX + 230, 630, "35", 270 * clamp(pop(a / 0.3), 0.3, 1.1), RED, stroke=20)
        text(d, CX, 800, "MINUTES", 90, WHITE, stroke=12)
    a = lt - wt(s, "won't")
    if a > 0: pill(d, CX, 935, "NO WARNING", 72, RED, fg=WHITE, k=clamp(pop(a / 0.3)))

def ov_who(d, lt, t, s):
    a = lt - wt(s, "bmw")
    if a > 0: pill(d, CX, 430, "BMW iX3", 96, YELLOW, k=clamp(pop(a / 0.3)))
    a = lt - wt(s, "already")
    if a > 0:
        card(d, 130, 560, 950, 900)
        text(d, 190, 625, "BMW's figure", 44, GREY, anchor="lm", name=SEMI)
        rect(d, 190, 660, 190 + 420 * smooth(a / 0.4), 710, LIME, r=14); text(d, 890, 685, "21 min", 58, WHITE, anchor="rm")
        text(d, 190, 765, "Owner reports", 44, GREY, anchor="lm", name=SEMI)
        rect(d, 190, 800, 190 + 470 * smooth(a / 0.5), 850, RED, r=14); text(d, 890, 765, "34-36 min", 58, WHITE, anchor="rm")
        text(d, CX, 950, "10 to 80% charge. Source: EVXL, electrive", 36, GREY, stroke=6, name=SEMI)

def ov_test(d, lt, t, s):
    pill(d, CX, 420, "BMW iX5 ROAD TRIP", 64, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "460")
    if a > 0:
        card(d, 130, 520, 950, 920)
        text(d, 190, 580, "Rated peak", 44, GREY, anchor="lm", name=SEMI); text(d, 890, 580, "460 kW", 66, LIME, anchor="rm")
        rect(d, 190, 625, 190 + 700 * smooth(a / 0.4), 690, LIME, r=16)
    a = lt - wt(s, "100")
    if a > 0:
        text(d, 190, 770, "After many fast charges", 40, GREY, anchor="lm", name=SEMI); text(d, 890, 845, "100-140 kW", 66, RED, anchor="rm")
        rect(d, 190, 812, 190 + 700 * 140 / 460 * smooth(a / 0.4), 877, RED, r=16)
        text(d, CX, 965, "Test: Out of Spec Reviews, Dec 2026", 38, GREY, stroke=6, name=SEMI)

def ov_twist(d, lt, t, s):
    a = lt - wt(s, "not")
    if a > 0: pill(d, CX, 440, "NOT A BUG", 92, WHITE, k=clamp(pop(a / 0.3)))
    a = lt - wt(s, "purpose")
    if a > 0: pill(d, CX, 620, "ON PURPOSE", 108, ORANGE, k=clamp(pop(a / 0.3)))
    a = lt - wt(s, "protect")
    if a > 0: battery(d, CX, 840, 440 * clamp(pop(a / 0.3), 0.3, 1.1), 100, GREEN, "SAFE")

def ov_cure(d, lt, t, s):
    a = lt - wt(s, "few")
    if a > 0: pill(d, CX, 430, "A FEW DAYS", 80, WHITE, k=clamp(pop(a / 0.3)))
    a = lt - wt(s, "100")
    if a > 0:
        text(d, CX, 620, "< 100 kW", 170, YELLOW, stroke=16)
    a = lt - wt(s, "full")
    if a > 0: pill(d, CX, 820, "FULL SPEED BACK", 82, LIME, k=clamp(pop(a / 0.3)))
    if lt - wt(s, "bmw") > 0: text(d, CX, 940, "BMW's statement. One reviewer says up to 3 weeks", 38, GREY, stroke=6, name=SEMI)

def ov_fair(d, lt, t, s):
    a = lt - wt(s, "99")
    if a > 0:
        text(d, CX, 520, "99%+", 230, LIME, stroke=18)
        text(d, CX, 675, "NEVER NOTICE", 80, WHITE, stroke=11)
        text(d, CX, 755, "BMW's figure, about 50,000 cars", 42, GREY, stroke=7, name=SEMI)
    a = lt - wt(s, "warning")
    if a > 0: pill(d, CX, 890, "WARNING FROM MARCH 2027", 56, ORANGE, k=clamp(pop(a / 0.3)))

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "SLOWER CHARGING,", 62, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "longer")
    if a > 0: pill(d, CX, 530, "LONGER BATTERY LIFE?", 62, YELLOW, k=clamp(pop(a / 0.3)))
    for word, y, lab, col in (("yes", 710, "YES", LIME), ("no", 890, "NO", RED)):
        a = lt - wt(s, word)
        if a > 0: pill(d, CX, y, lab, 104, col, fg=INK if col == LIME else WHITE, k=clamp(pop(a / 0.3)))
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1530, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
