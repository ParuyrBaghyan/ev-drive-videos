# Overlays for "This Electric Sedan's Airbag Flaw Has No Warning Light" (runs inside tools/render_footage.py globals).
# No Lucid footage is shown: stock clips are generic cars, roads, factories and garages.
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$%").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "LUCID AIR RECALL", 58, RED, fg=WHITE, k=1.0)
    text(d, CX, 610, "27,826", 230, YELLOW, stroke=16)
    text(d, CX, 760, "SEDANS, 2022-2026", 66, WHITE, stroke=9)
    a = lt - wt(s, "passenger")
    if a > 0:
        pill(d, CX, 900, "FRONT PASSENGER AIRBAG", 54, ORANGE, k=clamp(pop(a / 0.3)))

def ov_cause(d, lt, t, s):
    pill(d, CX, 420, "THE CAUSE", 58, YELLOW, k=clamp(pop(lt / 0.3)))
    text(d, CX, 500, "Lucid recall filing, NHTSA 26V803", 38, GREY, stroke=6, name=SEMI)
    a = lt - wt(s, "joyson")
    if a > 0:
        card(d, 110, 560, W - 110, 800)
        text(d, CX, 630, "SUPPLIER: JOYSON", 80 * clamp(pop(a / 0.35)) + 1, WHITE, stroke=10)
        text(d, CX, 730, "built the airbag module", 46, GREY, stroke=6, name=SEMI)
    b = lt - wt(s, "wrong")
    if b > 0:
        pill(d, CX, 900, "JOINT CLAMPED OUT OF SPEC", 52, RED, fg=WHITE, k=clamp(pop(b / 0.3)))

def ov_effect(d, lt, t, s):
    pill(d, CX, 420, "THE RISK", 58, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "deploy")
    if a > 0:
        card(d, 110, 500, W - 110, 700)
        text(d, CX, 600, "MAY DEPLOY IMPROPERLY", 60 * clamp(pop(a / 0.35)) + 1, RED, stroke=10)
    b = lt - wt(s, "nothing")
    if b > 0:
        text(d, CX, 800, "WARNING LIGHT:", 70 * clamp(pop(b / 0.35)) + 1, WHITE, stroke=10)
        text(d, CX, 910, "NONE", 110 * clamp(pop(b / 0.35)) + 1, YELLOW, stroke=12)

def ov_twist(d, lt, t, s):
    pill(d, CX, 420, "THE TWIST", 58, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "crash")
    if a > 0:
        pill(d, CX, 540, "FOUND IN LUCID'S OWN TESTS", 52, LIME, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "sixteen")
    if b > 0:
        k = clamp(pop(b / 0.35))
        text(d, CX, 720, "~16%", 220 * k + 1, ORANGE, stroke=14)
        text(d, CX, 870, "estimated to have the flaw (~4,450 cars)", 42, WHITE, stroke=7, name=SEMI)

def ov_fix(d, lt, t, s):
    pill(d, CX, 420, "THE OTHER SIDE", 58, LIME, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "injuries")
    if a > 0:
        card(d, 100, 490, W - 100, 700)
        text(d, CX, 575, "0 KNOWN", 120 * clamp(pop(a / 0.35)) + 1, GREEN, stroke=12)
        text(d, CX, 660, "crashes or injuries (Lucid)", 42, WHITE, stroke=6, name=SEMI)
    b = lt - wt(s, "free")
    if b > 0: pill(d, CX, 780, "FREE INSPECTION + NEW AIRBAG", 48, WHITE, k=clamp(pop(b / 0.3)))
    c = lt - wt(s, "software")
    if c > 0: pill(d, CX, 880, "SERVICE VISIT, NOT OVER-THE-AIR", 44, ORANGE, k=clamp(pop(c / 0.3)))
    e = lt - wt(s, "update")
    if e > 0: text(d, CX, 975, "Owner letters from Feb 1, 2027", 42, GREY, stroke=6, name=SEMI)

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "YOUR CALL", 58, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "wait")
    if a > 0: pill(d, CX, 620, "WAIT FOR THE LETTER?", 64, WHITE, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "book")
    if b > 0: pill(d, CX, 800, "BOOK A CHECK NOW?", 64, LIME, k=clamp(pop(b / 0.3)))
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
