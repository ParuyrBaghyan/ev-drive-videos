# Overlays for "Tesla's Self-Driving Computer Is Running Out of Room" (runs inside tools/render_footage.py globals).
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def meter(d, y, frac, k, col):
    x0, x1 = 150, W - 150
    rect(d, x0, y, x1, y + 80, (255, 255, 255, 40), r=24)
    w = (x1 - x0) * frac * smooth(k)
    if w > 30: rect(d, x0, y, x0 + w, y + 80, col, r=24)

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "TESLA FULL SELF-DRIVING", 52, WHITE, k=clamp(pop(lt / 0.3)))
    k = clamp(pop(lt / 0.35))
    text(d, CX, 590, "COMPUTER", 140 * k + 1, YELLOW, stroke=16)
    text(d, CX, 730, "NEARLY MAXED OUT?", 84 * k + 1, WHITE, stroke=12)
    a = lt - wt(s, "maxed")
    if a > 0:
        meter(d, 850, 0.95, clamp(a / 0.8), RED)

def ov_update(d, lt, t, s):
    pill(d, CX, 400, "FSD VERSION 15", 60, LIME, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "november")
    if a > 0: text(d, CX, 520, "rollout began Nov 21, 2026", 48, WHITE, stroke=6, name=SEMI)
    b = lt - wt(s, "claims")
    if b > 0:
        text(d, CX, 680, "25x", 220 * clamp(pop(b / 0.35)) + 1, YELLOW, stroke=18)
        text(d, CX, 810, "\"better handling of safety-critical cases\"", 40, WHITE, stroke=6, name=SEMI)
    c = lt - wt(s, "never")
    if c > 0:
        pill(d, CX, 920, "BASELINE: NOT GIVEN", 52, ORANGE, k=clamp(pop(c / 0.3)))
        text(d, CX, 1000, "Source: Tesla release notes via Electrek", 32, GREY, stroke=6, name=SEMI)

def ov_limit(d, lt, t, s):
    pill(d, CX, 420, "NEW: LIVE 3D ROAD VIEW", 54, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "lags")
    if a > 0:
        k = clamp(pop(a / 0.35))
        text(d, CX, 600, "LAG", 190 * k + 1, ORANGE, stroke=18)
    b = lt - wt(s, "computing")
    if b > 0:
        card(d, 110, 740, W - 110, 980)
        text(d, CX, 800, "Musk: latency \"a bit high", 46, WHITE, stroke=6, name=SEMI)
        text(d, CX, 860, "due to compute constraints\"", 46, WHITE, stroke=6, name=SEMI)
        text(d, CX, 935, "Musk on X, via Electrek, Nov 23 2026", 32, GREY, stroke=6, name=SEMI)

def ov_reveal(d, lt, t, s):
    pill(d, CX, 400, "NEXT CHIP: AI5", 60, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "robot")
    if a > 0: pill(d, CX, 540, "→ OPTIMUS ROBOT", 64, LIME, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "cars")
    if b > 0:
        card(d, 110, 650, W - 110, 960)
        text(d, CX, 740, "\"Cars will remain", 70 * clamp(pop(b / 0.35)) + 1, WHITE, stroke=8)
        text(d, CX, 840, "at AI4\"", 110 * clamp(pop(b / 0.35)) + 1, YELLOW, stroke=12)
        text(d, CX, 925, "Elon Musk, Nov 2026", 36, GREY, stroke=6, name=SEMI)

def ov_hw3(d, lt, t, s):
    pill(d, CX, 400, "HARDWARE 3 CARS", 60, ORANGE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "2019")
    if a > 0: text(d, CX, 560, "2019 – 2023", 140 * clamp(pop(a / 0.35)) + 1, YELLOW, stroke=16)
    b = lt - wt(s, "computer")
    if b > 0: pill(d, CX, 720, "NEW COMPUTER + CAMERAS", 54, WHITE, k=clamp(pop(b / 0.3)))
    c = lt - wt(s, "upgrade")
    if c > 0:
        pill(d, CX, 860, "UPGRADE DATE: NONE", 58, RED, fg=WHITE, k=clamp(pop(c / 0.3)))
        text(d, CX, 950, "Musk, Tesla earnings call, Apr 2026", 32, GREY, stroke=6, name=SEMI)

def ov_ending(d, lt, t, s):
    pill(d, CX, 400, "YOUR CALL", 60, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "enough")
    if a > 0: text(d, CX, 530, "\"AI4 is enough\"", 70, WHITE, stroke=8)
    k1 = clamp(pop((lt - wt(s, "believe")) / 0.3))
    if k1 > 0.02:
        pill(d, CX - 200, 700, "BELIEVE IT", 64, LIME, k=k1)
        pill(d, CX + 210, 700, "NO WAY", 64, ORANGE, k=k1)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
