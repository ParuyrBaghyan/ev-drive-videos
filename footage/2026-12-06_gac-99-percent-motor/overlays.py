# Overlays for "This Electric Motor Is 99% Efficient. Here's the Catch" (runs inside tools/render_footage.py globals).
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
    text(d, CX, 560, "99%", 300 * k + 1, YELLOW, stroke=18)
    text(d, CX, 740, "EFFICIENT?", 110 * k + 1, WHITE, stroke=12)
    a = lt - wt(s, "gas")
    if a > 0 and lt < wt(s, "this"):
        pill(d, CX, 900, "GAS CAR: ~30%", 62, ORANGE, k=clamp(pop(a / 0.3)))
        text(d, CX, 980, "Source: U.S. Dept. of Energy", 38, GREY, stroke=6, name=SEMI)
    b = lt - wt(s, "this")
    if b > 0:
        pill(d, CX, 900, "ONE ELECTRIC MOTOR: 99%", 58, LIME, k=clamp(pop(b / 0.3)))
        text(d, CX, 980, "maker's claim", 38, GREY, stroke=6, name=SEMI)

def ov_factory(d, lt, t, s):
    pill(d, CX, 420, "GAC QUARK 2.0 ELECTRIC DRIVE", 50, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "one")
    if a > 0:
        card(d, 110, 500, W - 110, 990)
        text(d, CX, 650, "100,000th", 150 * clamp(pop(a / 0.35)) + 1, YELLOW, stroke=14)
        text(d, CX, 770, "unit built · Nov 20, 2026", 48, WHITE, stroke=6, name=SEMI)
        text(d, CX, 880, "in Aion i60, N60, RT (China)", 42, GREY, stroke=6, name=SEMI)

def ov_core(d, lt, t, s):
    pill(d, CX, 400, "THE SECRET: AMORPHOUS METAL", 50, LIME, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "five")
    if a > 0:
        card(d, 110, 470, W - 110, 990)
        text(d, CX, 570, "0.025 mm", 120 * clamp(pop(a / 0.35)) + 1, YELLOW, stroke=12)
        text(d, CX, 660, "sheets · ~5x thinner than thin silicon steel", 36, WHITE, stroke=6, name=SEMI)
    b = lt - wt(s, "wastes")
    if b > 0:
        bar(d, 790, "SILICON STEEL CORE LOSS", 100, 100, RED, clamp(b / 0.8), "100%")
        bar(d, 910, "AMORPHOUS METAL", 50, 100, LIME, clamp((b - 0.2) / 0.8), "~50%")

def ov_rpm(d, lt, t, s):
    k = clamp(pop(lt / 0.35))
    pill(d, CX, 420, "MAX SPEED", 56, WHITE, k=k)
    a = lt - wt(s, "thirty")
    if a > 0:
        text(d, CX, 570, "30,000", 170 * clamp(pop(a / 0.35)) + 1, YELLOW, stroke=14)
        text(d, CX, 680, "RPM", 80 * clamp(pop(a / 0.35)) + 1, WHITE, stroke=10)
    b = lt - wt(s, "whole")
    if b > 0:
        pill(d, CX, 840, "WHOLE DRIVE UNIT: 59 kg (130 lb)", 52, LIME, k=clamp(pop(b / 0.3)))
        text(d, CX, 920, "12 parts in one: motor, inverter, gearbox, charger", 34, GREY, stroke=6, name=SEMI)

def ov_catch(d, lt, t, s):
    pill(d, CX, 400, "THE CATCH", 62, RED, fg=WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "ninety")
    if a > 0:
        card(d, 110, 470, W - 110, 990)
        bar(d, 600, "MOTOR PEAK", 99.03, 100, YELLOW, clamp(a / 0.8), "99.03%")
    b = lt - wt(s, "over")
    if b > 0:
        bar(d, 760, "WHOLE DRIVE, TEST CYCLE", 94.184, 100, ORANGE, clamp(b / 0.8), "94.2%")
        text(d, CX, 900, "China CLTC cycle · certified by CATARC (GAC)", 34, GREY, stroke=6, name=SEMI)

def ov_range(d, lt, t, s):
    pill(d, CX, 420, "SAME BATTERY", 58, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "adds")
    if a > 0:
        card(d, 110, 500, W - 110, 990)
        text(d, CX, 640, "+20–30 mi", 140 * clamp(pop(a / 0.35)) + 1, LIME, stroke=14)
        text(d, CX, 760, "(+30–50 km, China CLTC)", 46, WHITE, stroke=6, name=SEMI)
        text(d, CX, 860, "~4% less energy used · GAC claim", 42, GREY, stroke=6, name=SEMI)

def ov_ending(d, lt, t, s):
    pill(d, CX, 400, "YOUR CALL", 60, WHITE, k=clamp(pop(lt / 0.3)))
    pill(d, CX, 600, "REAL BREAKTHROUGH", 66, LIME, k=clamp(pop(lt / 0.3)))
    k2 = clamp(pop((lt - wt(s, "just")) / 0.3))
    if k2 > 0.02: pill(d, CX, 760, "JUST A BETTER NUMBER", 66, ORANGE, k=k2)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
