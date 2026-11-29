# Overlays for "Germany Tested 9.7 Million Cars. Tesla Model Y Came Last" (runs inside tools/render_footage.py globals).
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def bar(d, y, label, pct, maxpct, col, k, val):
    x0, x1 = 150, W - 150
    rect(d, x0, y, x1, y + 70, (255, 255, 255, 40), r=20)
    w = (x1 - x0) * pct / maxpct * smooth(k)
    if w > 30: rect(d, x0, y, x0 + w, y + 70, col, r=20)
    text(d, x0, y - 40, label, 44, WHITE, anchor="lm", stroke=6)
    text(d, x1, y - 40, val, 56, col, anchor="rm", stroke=8)

def ov_hook(d, lt, t, s):
    pill(d, CX, 400, "GERMANY'S CAR INSPECTIONS", 52, WHITE, k=clamp(pop(lt / 0.3)))
    text(d, CX, 560, "9.7 MILLION", 140 * clamp(pop(lt / 0.35)), YELLOW, stroke=16)
    text(d, CX, 670, "cars checked", 44, GREY, stroke=6, name=SEMI)
    a = lt - wt(s, "last")
    if a > 0:
        k = clamp(pop(a / 0.3))
        pill(d, CX, 800, "LAST OF 109", 80, RED, fg=WHITE, k=k)
    b = lt - wt(s, "tesla")
    if b > 0: text(d, CX, 940, "TESLA MODEL Y", 96 * clamp(pop(b / 0.3)), WHITE, stroke=14)

def ov_rate(d, lt, t, s):
    pill(d, CX, 400, "FAILED WITH SERIOUS DEFECTS", 50, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "average")
    if a > 0: bar(d, 560, "AVERAGE CAR", 6.4, 20, LIME, clamp(a / 0.6), "6.4%")
    b = lt - wt(s, "eighteen")
    if b > 0: bar(d, 740, "TESLA MODEL Y", 18.5, 20, RED, clamp(b / 0.6), "18.5%")
    if a > 0: text(d, CX, 890, "Source: TÜV-Report 2027, cars 2–3 years old", 32, GREY, stroke=6, name=SEMI)
    if b > 0.8: pill(d, CX, 970, "WORST IN THIS AGE GROUP SINCE 2015", 40, YELLOW, k=clamp(pop((b - 0.8) / 0.3)))

def ov_joints(d, lt, t, s):
    pill(d, CX, 400, "#1 PROBLEM", 60, ORANGE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "suspension")
    if a > 0: text(d, CX, 550, "SUSPENSION JOINTS", 92 * clamp(pop(a / 0.3)), WHITE, stroke=14)
    b = lt - wt(s, "twenty")
    if b > 0:
        text(d, CX, 740, "24x", 230 * clamp(pop(b / 0.3)), RED, stroke=18)
        text(d, CX, 890, "more often than comparable cars", 42, GREY, stroke=6, name=SEMI)

def ov_brakes(d, lt, t, s):
    pill(d, CX, 400, "BRAKE DISC DEFECTS", 56, WHITE, k=clamp(pop(lt / 0.3)))
    k = clamp(pop((lt - 0.2) / 0.35))
    card(d, 140, 480, W - 140, 700)
    text(d, CX - 200, 560, "3.4%", 110 * k + 1, RED, stroke=10)
    text(d, CX - 200, 650, "Model Y", 40, WHITE, stroke=5, name=SEMI)
    text(d, CX + 200, 560, "1.0%", 110 * k + 1, LIME, stroke=10)
    text(d, CX + 200, 650, "average", 40, WHITE, stroke=5, name=SEMI)
    a = lt - wt(s, "motor")
    if a > 0: pill(d, CX, 800, "MOTOR DOES THE BRAKING", 56, YELLOW, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "idle")
    if b > 0: pill(d, CX, 930, "IDLE DISCS CAN RUST", 56, ORANGE, k=clamp(pop(b / 0.3)))

def ov_fair(d, lt, t, s):
    pill(d, CX, 400, "TO BE FAIR", 60, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "driven")
    if a > 0:
        k = clamp(pop(a / 0.3))
        text(d, CX, 540, "58,000 km", 120 * k + 1, YELLOW, stroke=14)
        text(d, CX, 640, "Model Y average  vs  47,000 km for rivals", 38, GREY, stroke=6, name=SEMI)
    b = lt - wt(s, "best")
    if b > 0:
        k = clamp(pop(b / 0.3))
        card(d, 140, 730, W - 140, 990)
        text(d, CX, 800, "BEST ELECTRIC CAR", 50 * k + 1, WHITE, stroke=6)
        text(d, CX, 900, "MAZDA MX-30  3.0%", 84 * k + 1, GREEN, stroke=10)

def ov_ending(d, lt, t, s):
    pill(d, CX, 400, "YOUR CALL", 60, WHITE, k=clamp(pop(lt / 0.3)))
    k1 = clamp(pop((lt - wt(s, "heavy")) / 0.3))
    if k1 > 0.02: pill(d, CX, 580, "HEAVY BATTERIES?", 72, YELLOW, k=k1)
    k2 = clamp(pop((lt - wt(s, "way")) / 0.3))
    if k2 > 0.02: pill(d, CX, 730, "HOW TESLA BUILDS?", 72, RED, fg=WHITE, k=k2)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
