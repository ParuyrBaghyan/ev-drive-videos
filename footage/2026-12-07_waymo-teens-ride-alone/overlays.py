# Overlays for "Waymo Now Lets 13-Year-Olds Ride Alone. Is That Safe?" (runs inside tools/render_footage.py globals).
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
    k = clamp(pop(lt / 0.35))
    pill(d, CX, 430, "NO DRIVER · NO PARENT", 54, YELLOW, k=k)
    text(d, CX, 640, "AGE 13", 210 * k + 1, WHITE, stroke=16)
    k2 = clamp(pop((lt - wt(s, "alone")) / 0.35))
    if k2 > 0.02: text(d, CX, 820, "RIDING ALONE?", 110 * k2 + 1, YELLOW, stroke=14)

def ov_cities(d, lt, t, s):
    pill(d, CX, 400, "WAYMO TEEN ACCOUNTS", 54, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "six")
    if a > 0:
        card(d, 110, 480, W - 110, 1000)
        text(d, CX, 545, "NEW (DEC 2, 2026)", 40, LIME, stroke=6, name=SEMI)
        cities = ["DALLAS", "HOUSTON", "MIAMI", "ORLANDO", "SAN ANTONIO", "TAMPA"]
        for i, c in enumerate(cities):
            kk = clamp(pop((a - i * 0.18) / 0.3))
            if kk > 0.02:
                x = CX - 230 if i % 2 == 0 else CX + 230
                text(d, x, 630 + (i // 2) * 95, c, 58 * kk + 1, WHITE, stroke=8)
    b = lt - wt(s, "eight")
    if b > 0:
        text(d, CX, 935, "+ PHOENIX & NASHVILLE = 8 CITIES", 46 * clamp(pop(b / 0.3)) + 1, YELLOW, stroke=8)

def ov_rules(d, lt, t, s):
    k = clamp(pop(lt / 0.35))
    card(d, 110, 400, W - 110, 1000)
    text(d, CX, 520, "13–17", 170 * k + 1, LIME, stroke=14)
    text(d, CX, 630, "years old, hailing rides themselves", 42, WHITE, stroke=6, name=SEMI)
    a = lt - wt(s, "parent")
    if a > 0: pill(d, CX, 760, "PARENT LINKS THE ACCOUNT", 46, WHITE, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "three")
    if b > 0: pill(d, CX, 900, "+ UP TO 3 TEEN FRIENDS", 50, YELLOW, k=clamp(pop(b / 0.3)))

def ov_reveal(d, lt, t, s):
    a = lt - wt(s, "ninety")
    if a < 0:
        pill(d, CX, 560, "THE TWIST", 80, YELLOW, k=clamp(pop(lt / 0.3)))
    b = lt - wt(s, "teen")
    if a > 0 and b < 0:
        card(d, 110, 430, W - 110, 990)
        text(d, CX, 610, "−94%", 220 * clamp(pop(a / 0.35)) + 1, LIME, stroke=16)
        text(d, CX, 770, "serious-injury crashes vs human drivers", 40, WHITE, stroke=6, name=SEMI)
        text(d, CX, 840, "220M+ driverless miles to March 2026", 38, GREY, stroke=6, name=SEMI)
        text(d, CX, 920, "Source: Waymo (its own data)", 36, GREY, stroke=6, name=SEMI)
    if b > 0:
        card(d, 110, 430, W - 110, 990)
        text(d, CX, 500, "FATAL CRASH RATE PER MILE", 44, WHITE, stroke=6)
        bar(d, 620, "DRIVERS 20+", 1, 3, GREY, clamp(b / 0.6), "1x")
        c = lt - wt(s, "three")
        bar(d, 790, "TEEN DRIVERS 16–19", 2.9, 3, RED, clamp(c / 0.8), "~3x")
        text(d, CX, 930, "Source: CDC", 36, GREY, stroke=6, name=SEMI)

def ov_flaws(d, lt, t, s):
    pill(d, CX, 420, "NOT PERFECT", 60, RED, fg=WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "december")
    if a > 0:
        card(d, 110, 500, W - 110, 990)
        text(d, CX, 610, "RECALL · DEC 2025", 50, ORANGE, stroke=8)
        text(d, CX, 740, "3,067", 170 * clamp(pop(a / 0.35)) + 1, WHITE, stroke=14)
        text(d, CX, 860, "robotaxis: software fix after", 42, WHITE, stroke=6, name=SEMI)
        text(d, CX, 920, "passing stopped school buses", 42, YELLOW, stroke=6, name=SEMI)

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "YOUR CALL", 60, WHITE, k=clamp(pop(lt / 0.3)))
    pill(d, CX, 600, "YES, SAFER THAN A TEEN DRIVER", 52, LIME, k=clamp(pop((lt - 0.4) / 0.3)))
    k2 = clamp(pop((lt - 0.8) / 0.3))
    if k2 > 0.02: pill(d, CX, 760, "NO WAY", 66, ORANGE, k=k2)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
