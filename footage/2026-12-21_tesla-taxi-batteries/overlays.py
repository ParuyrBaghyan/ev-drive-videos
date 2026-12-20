# Overlays for the Tesla taxi battery Short (runs inside tools/render_footage.py globals).
# Stock clips are generic cars; no Tesla or Current Taxi car is shown or implied.
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$%").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def src(d, y, s): text(d, CX, y, s, 38, GREY, stroke=6, name=SEMI)

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "YOUR DRIVING", 60, WHITE)
    text(d, CX, 600, "45 YEARS", 190, LIME, stroke=18)
    a = lt - wt(s, "one")
    if a > 0: pill(d, CX, 775, "= 1 TESLA TAXI", 76, YELLOW, k=clamp(pop(a / 0.3)))
    a = lt - wt(s, "621")
    if a > 0:
        text(d, CX, 890, "621,000 miles", 100, WHITE, stroke=12)
        src(d, 975, "Average US driver: 13,735 miles a year (FHWA, 2024)")

def ov_where(d, lt, t, s):
    a = lt - wt(s, "nine")
    if a > 0: text(d, CX, 450, "9 YEARS", 150 * clamp(pop(a / 0.3), 0.3, 1.1), WHITE, stroke=16)
    a = lt - wt(s, "kelowna")
    if a > 0: pill(d, CX, 620, "KELOWNA, CANADA", 72, YELLOW, k=clamp(pop(a / 0.3)))
    a = lt - wt(s, "million")
    if a > 0:
        card(d, 110, 720, 970, 920)
        text(d, CX, 820, f"{int(1000000 * smooth(a / 0.9)):,} km", 124, LIME)

def ov_fleet(d, lt, t, s):
    q = lt - wt(s, "how")
    if q < 0:
        a = lt - wt(s, "45")
        if a > 0:
            card(d, 130, 400, 950, 900)
            text(d, CX, 500, "~45 Teslas", 120, WHITE)
            for i in range(45):
                if a > i * 0.02:
                    x = 235 + (i % 15) * 43.5; y = 600 + (i // 15) * 42
                    rect(d, x - 15, y - 11, x + 15, y + 11, YELLOW, r=8)
        a = lt - wt(s, "9")
        if a > 0: text(d, CX, 800, "9 million miles", 100, LIME)
    else:
        pill(d, CX, 450, "BATTERIES REPLACED", 72, WHITE, k=clamp(pop(q / 0.3)))
        text(d, CX, 720, "?", 400 * clamp(pop(q / 0.3), 0.3, 1.1), YELLOW, stroke=22)

def ov_four(d, lt, t, s):
    text(d, CX, 640, "4", 480 * clamp(pop(lt / 0.3), 0.3, 1.1), LIME, stroke=24)
    if lt - wt(s, "just") > 0: pill(d, CX, 890, "NEW BATTERIES", 80, WHITE)
    if lt - wt(s, "according") > 0: src(d, 985, "Current Taxi, via Kelowna Capital News")

def ov_crash(d, lt, t, s):
    a = lt - wt(s, "what")
    pill(d, CX, 430, "WHAT ENDED MOST OF THEM?", 56, WHITE, k=clamp(pop(a / 0.3)) if a > 0 else 0.01)
    a = lt - wt(s, "not")
    if a > 0:
        text(d, CX, 610, "BATTERIES", 110, GREY, stroke=14)
        rect(d, CX - 330, 602, CX - 330 + 660 * smooth(a / 0.35), 620, RED, r=9)
    a = lt - wt(s, "collisions")
    if a > 0:
        pill(d, CX, 800, "COLLISIONS", 120, RED, fg=WHITE, k=clamp(pop(a / 0.3)))
        src(d, 930, "According to the company's founder")

def ov_catch(d, lt, t, s):
    if lt < wt(s, "taxis"):
        pill(d, CX, 430, "THE CATCH", 84, ORANGE, k=clamp(pop(lt / 0.3)))
        a = lt - wt(s, "needed")
        if a > 0: pill(d, CX, 600, "ITS BATTERY WAS REPLACED", 58, WHITE, k=clamp(pop(a / 0.3)))
        a = lt - wt(s, "186")
        if a > 0:
            card(d, 110, 700, 970, 930)
            rect(d, 170, 765, 910, 815, (90, 96, 120), r=14)
            rect(d, 170, 765, 170 + 740 * 0.3 * smooth(a / 0.5), 815, ORANGE, r=14)
            text(d, 170, 870, "186,000", 58, ORANGE, anchor="lm"); text(d, 910, 870, "621,000 mi", 58, WHITE, anchor="rm")
            src(d, 985, "Reported by Híbridos y Eléctricos, not verified")
    else:
        a = lt - wt(s, "pile")
        if a > 0: pill(d, CX, 470, "MANY MILES", 100, LIME, k=clamp(pop(a / 0.3)))
        a = lt - wt(s, "less")
        if a > 0: pill(d, CX, 660, "FEW YEARS", 100, ORANGE, k=clamp(pop(a / 0.3)))

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "WOULD YOU BUY IT?", 72, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "200")
    if a > 0: text(d, CX, 560, "200,000 miles", 125, WHITE, stroke=14)
    for word, y, lab, col in (("yes", 730, "YES", LIME), ("no", 900, "NO", RED)):
        a = lt - wt(s, word)
        if a > 0: pill(d, CX, y, lab, 104, col, fg=INK if col == LIME else WHITE, k=clamp(pop(a / 0.3)))
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1530, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
