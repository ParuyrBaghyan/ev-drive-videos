# Overlays for "Pressing This Window Switch Could Unlatch Your Door" (runs inside tools/render_footage.py globals).
# No Rivian footage is shown: stock clips are generic cars, roads and garages.
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$%").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "RIVIAN R1S & R1T RECALL", 54, RED, fg=WHITE, k=1.0)
    text(d, CX, 620, "114", 260, YELLOW, stroke=16)
    text(d, CX, 780, "VEHICLES", 72, WHITE, stroke=9)
    a = lt - wt(s, "window")
    if a > 0:
        pill(d, CX, 910, "WINDOW SWITCH = DOOR OPENS?", 50, ORANGE, k=clamp(pop(a / 0.3)))

def ov_cause(d, lt, t, s):
    pill(d, CX, 420, "THE CAUSE", 58, YELLOW, k=clamp(pop(lt / 0.3)))
    text(d, CX, 500, "Rivian recall filing, NHTSA 26V790", 38, GREY, stroke=6, name=SEMI)
    a = lt - wt(s, "ground")
    if a > 0:
        card(d, 110, 560, W - 110, 800)
        text(d, CX, 630, "1 GROUND BOLT", 92 * clamp(pop(a / 0.35)) + 1, WHITE, stroke=10)
        text(d, CX, 730, "on a body controller", 46, GREY, stroke=6, name=SEMI)
    b = lt - wt(s, "tight")
    if b > 0:
        pill(d, CX, 900, "NOT TIGHT ENOUGH", 60, RED, fg=WHITE, k=clamp(pop(b / 0.3)))

def ov_effect(d, lt, t, s):
    pill(d, CX, 420, "WHAT CAN HAPPEN", 56, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "press")
    if a > 0:
        card(d, 110, 500, W - 110, 690)
        text(d, CX, 595, "WINDOW SWITCH", 84 * clamp(pop(a / 0.35)) + 1, YELLOW, stroke=10)
    b = lt - wt(s, "door")
    if b > 0:
        text(d, CX, 760, "DOOR UNLATCHES", 76 * clamp(pop(b / 0.35)) + 1, RED, stroke=10)
    c = lt - wt(s, "trunk")
    if c > 0:
        text(d, CX, 850, "or the front trunk", 50, WHITE, stroke=7, name=SEMI)
    e = lt - wt(s, "driving")
    if e > 0:
        pill(d, CX, 950, "EVEN WHILE MOVING", 54, ORANGE, k=clamp(pop(e / 0.3)))

def ov_twist(d, lt, t, s):
    pill(d, CX, 420, "THE TWIST", 58, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "five")
    if a > 0:
        k = clamp(pop(a / 0.35))
        text(d, CX, 620, "5 STARS", 200 * k + 1, GREEN, stroke=14)
        text(d, CX, 770, "overall, NHTSA crash rating", 46, WHITE, stroke=7, name=SEMI)
    b = lt - wt(s, "twenty")
    if b > 0:
        pill(d, CX, 900, "2026 R1S & R1T", 56, WHITE, k=clamp(pop(b / 0.3)))

def ov_context(d, lt, t, s):
    pill(d, CX, 420, "BOTH SIDES", 58, LIME, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "one")
    if a > 0:
        card(d, 100, 490, W - 100, 700)
        text(d, CX, 575, "~1 IN 5", 120 * clamp(pop(a / 0.35)) + 1, YELLOW, stroke=12)
        text(d, CX, 660, "expected to have the fault (Rivian)", 40, WHITE, stroke=6, name=SEMI)
    b = lt - wt(s, "crashes")
    if b > 0: pill(d, CX, 770, "0 KNOWN CRASHES", 52, GREEN, k=clamp(pop(b / 0.3)))
    c = lt - wt(s, "warns")
    if c > 0: pill(d, CX, 860, "ALERT ON SCREEN + SOUND", 48, WHITE, k=clamp(pop(c / 0.3)))
    e = lt - wt(s, "fix")
    if e > 0: pill(d, CX, 950, "FREE INSPECTION & REPAIR", 48, LIME, k=clamp(pop(e / 0.3)))

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "YOUR CALL", 58, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "progress")
    if a > 0: pill(d, CX, 620, "PROGRESS?", 76, GREEN, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "risk")
    if b > 0: pill(d, CX, 800, "RISK?", 76, RED, fg=WHITE, k=clamp(pop(b / 0.3)))
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
