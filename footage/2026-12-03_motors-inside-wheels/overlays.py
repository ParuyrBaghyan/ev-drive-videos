# Overlays for "This Renault Hides Its Motors Inside the Wheels" (runs inside tools/render_footage.py globals).
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def wheel(d, x, y, r, k, col):
    # simple wheel ring with a motor core
    rr = r * smooth(k)
    if rr < 4: return
    d.ellipse([x - rr, y - rr, x + rr, y + rr], outline=WHITE, width=max(2, int(18 * k)))
    rc = rr * 0.48
    d.ellipse([x - rc, y - rc, x + rc, y + rc], fill=col)

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "NO MOTOR UP FRONT", 52, WHITE, k=clamp(pop(lt / 0.3)))
    k = clamp(pop(lt / 0.35))
    text(d, CX, 580, "MOTORS", 150 * k + 1, YELLOW, stroke=16)
    text(d, CX, 720, "INSIDE THE WHEELS", 84 * k + 1, WHITE, stroke=12)
    a = lt - wt(s, "rear")
    if a > 0:
        wheel(d, CX - 170, 880, 95, clamp(a / 0.5), LIME)
        wheel(d, CX + 170, 880, 95, clamp((a - 0.15) / 0.5), LIME)
    b = lt - wt(s, "century")
    if b > 0: pill(d, CX, 1010, "A 100-YEAR-OLD DREAM", 46, ORANGE, k=clamp(pop(b / 0.3)))

def ov_history(d, lt, t, s):
    k = clamp(pop(lt / 0.35))
    text(d, CX, 560, "1900", 220 * k + 1, YELLOW, stroke=18)
    pill(d, CX, 740, "LOHNER-PORSCHE: HUB MOTORS", 50, WHITE, k=clamp(pop((lt - 0.4) / 0.3)))
    a = lt - wt(s, "never")
    if a > 0: pill(d, CX, 880, "NEVER WENT MAINSTREAM", 54, ORANGE, k=clamp(pop(a / 0.3)))

def ov_why(d, lt, t, s):
    pill(d, CX, 400, "WHY PUT IT IN THE WHEEL?", 54, LIME, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "drive")
    if a > 0: text(d, CX, 540, "NO DRIVE SHAFTS", 80 * clamp(pop(a / 0.3)) + 1, WHITE, stroke=10)
    b = lt - wt(s, "gearbox")
    if b > 0: text(d, CX, 650, "NO GEARBOX", 80 * clamp(pop(b / 0.3)) + 1, WHITE, stroke=10)
    c = lt - wt(s, "freeing")
    if c > 0: pill(d, CX, 790, "+ SPACE", 60, YELLOW, k=clamp(pop(c / 0.3)))
    e = lt - wt(s, "wasting")
    if e > 0:
        pill(d, CX, 910, "LESS ENERGY LOST", 60, GREEN, k=clamp(pop(e / 0.3)))
        text(d, CX, 990, "Source: Exedy / Protean Electric", 32, GREY, stroke=6, name=SEMI)

def ov_reveal(d, lt, t, s):
    pill(d, CX, 400, "RENAULT 5 TURBO 3E", 60, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "five", 1)
    if a > 0:
        k = clamp(pop(a / 0.35))
        text(d, CX, 570, "~540 HP", 170 * k + 1, YELLOW, stroke=18)
        text(d, CX, 680, "0–62 mph in under 3.5 s", 50, WHITE, stroke=6, name=SEMI)
    b = lt - wt(s, "only")
    if b > 0:
        card(d, 160, 760, W - 160, 990)
        text(d, CX, 850, "1,980", 120 * clamp(pop(b / 0.35)) + 1, LIME, stroke=12)
        text(d, CX, 945, "cars only · deliveries from 2027", 40, WHITE, stroke=6, name=SEMI)

def ov_catch(d, lt, t, s):
    pill(d, CX, 400, "THE CATCH", 64, RED, fg=WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "bump")
    if a > 0: text(d, CX, 560, "EVERY BUMP", 110 * clamp(pop(a / 0.35)) + 1, YELLOW, stroke=14)
    b = lt - wt(s, "heavy")
    if b > 0: pill(d, CX, 710, "HEAVIER WHEELS = HARDER TO CONTROL", 44, WHITE, k=clamp(pop(b / 0.3)))
    c = lt - wt(s, "ford")
    if c > 0:
        card(d, 110, 800, W - 110, 990)
        text(d, CX, 870, "Ford dropped in-wheel motors", 46, WHITE, stroke=6, name=SEMI)
        text(d, CX, 935, "over durability concerns (2021)", 46, ORANGE, stroke=6, name=SEMI)

def ov_ending(d, lt, t, s):
    pill(d, CX, 400, "YOUR CALL", 60, WHITE, k=clamp(pop(lt / 0.3)))
    k1 = clamp(pop((lt - wt(s, "future")) / 0.3))
    if k1 > 0.02: pill(d, CX, 600, "THE FUTURE", 72, LIME, k=k1)
    k2 = clamp(pop((lt - wt(s, "century")) / 0.3))
    if k2 > 0.02: pill(d, CX, 760, "STILL WON'T WORK", 72, ORANGE, k=k2)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
