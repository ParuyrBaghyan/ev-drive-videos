# Overlays for the Rivian Point to Point limits Short (runs inside tools/render_footage.py globals).
# Stock clips are generic roads, screens and traffic; no Rivian footage is shown or implied.
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$%").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "HANDS-FREE DRIVING", 56, WHITE)
    text(d, CX, 610, "$2,500", 220, YELLOW, stroke=18)
    text(d, CX, 745, "or $49.99 a month", 48, WHITE, stroke=7, name=SEMI)
    a = lt - wt(s, "run")
    if a > 0: pill(d, CX, 890, "MAY RUN A RED LIGHT", 66, RED, fg=WHITE, k=clamp(pop(a / 0.3)))

def ov_who(d, lt, t, s):
    pill(d, CX, 420, "RIVIAN POINT TO POINT", 56, WHITE, k=clamp(pop(lt / 0.3)))
    for word, y, lab in (("steers", 570, "STEERS"), ("brakes", 690, "BRAKES"), ("stops", 810, "STOPS AT LIGHTS")):
        a = lt - wt(s, word)
        if a > 0: pill(d, CX, y, lab, 60, LIME, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "first")
    if b > 0:
        text(d, CX, 925, "Early access: some owners in", 42, WHITE, stroke=7, name=SEMI)
        text(d, CX, 980, "California and Florida", 42, WHITE, stroke=7, name=SEMI)

def ov_limits(d, lt, t, s):
    pill(d, CX, 420, "LIMITS IN THE GUIDE", 60, YELLOW, k=clamp(pop(lt / 0.3)))
    for word, y, lab in (("ambulance", 570, "WON'T PULL OVER"), ("potholes", 710, "WON'T DODGE POTHOLES"), ("wet", 850, "NOT FOR WET OR SNOW")):
        a = lt - wt(s, word)
        if a > 0: pill(d, CX, y, lab, 60, RED, fg=WHITE, k=clamp(pop(a / 0.3)))
    text(d, CX, 965, "Source: Rivian owner guides, Dec 2026", 36, GREY, stroke=6, name=SEMI)

def ov_quote(d, lt, t, s):
    a = lt - wt(s, "doesn't")
    if a > 0:
        k = smooth(a / 0.3)
        pill(d, CX, 450, "RIVIAN'S R2 GUIDE", 52, WHITE, k=clamp(pop(a / 0.3)))
        if k > 0.5:
            text(d, CX, 620, "NOT", 190, RED, stroke=16)
            text(d, CX, 770, "SELF-DRIVING", 118, WHITE, stroke=13)
    b = lt - wt(s, "watch")
    if b > 0: pill(d, CX, 920, "YOU WATCH THE ROAD", 62, YELLOW, k=clamp(pop(b / 0.3)))

def ov_fair(d, lt, t, s):
    pill(d, CX, 420, "THE OTHER SIDE", 60, WHITE, k=clamp(pop(lt / 0.3)))
    for word, y, lab, col in (("early", 570, "EARLY VERSION", ORANGE), ("smooth", 720, "SMOOTH RIDE", LIME), ("careful", 870, "TOO CAREFUL AT STOPS", LIME)):
        a = lt - wt(s, word)
        if a > 0: pill(d, CX, y, lab, 62, col, k=clamp(pop(a / 0.3)))

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "WOULD YOU PAY $2,500?", 62, YELLOW, k=clamp(pop(lt / 0.3)))
    for word, y, lab, col in (("yes", 620, "YES", LIME), ("no", 810, "NO", RED)):
        a = lt - wt(s, word)
        if a > 0: pill(d, CX, y, lab, 110, col, fg=INK if col == LIME else WHITE, k=clamp(pop(a / 0.3)))
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1530, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
