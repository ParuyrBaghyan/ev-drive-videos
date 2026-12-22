# Overlays for the Lucid Air passenger-airbag recall Short (runs inside tools/render_footage.py globals).
# Stock clips are generic cars; no Lucid is shown or implied. Brand named in words only.
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(".?!:'$%,").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def src(d, y, s): text(d, CX, y, s, 38, GREY, stroke=6, name=SEMI)

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "PASSENGER AIRBAG RECALL", 56, WHITE)
    text(d, CX, 620, "27,826", 220, RED, stroke=20)
    a = lt - wt(s, "lucid")
    pill(d, CX, 830, "LUCID AIR SEDANS", 70, YELLOW, k=clamp(pop(a / 0.3)) if a > 0 else 0)

def ov_ota(d, lt, t, s):
    if lt < wt(s, "this"):
        pill(d, CX, 450, "LAST BIG RECALL", 64, WHITE)
        a = lt - wt(s, "software")
        if a > 0:
            pill(d, CX, 640, "FIXED BY SOFTWARE", 80, LIME, k=clamp(pop(a / 0.3)))
            src(d, 780, "August 2026, over the air")
    else:
        a = lt - wt(s, "service")
        pill(d, CX, 440, "THIS TIME", 70, WHITE)
        if a > 0: pill(d, CX, 620, "SERVICE VISIT NEEDED", 76, ORANGE, k=clamp(pop(a / 0.3)))
        b = lt - wt(s, "fifth")
        if b > 0:
            text(d, CX, 840, "RECALL #5", 150 * clamp(pop(b / 0.3), 0.3, 1.1), RED, stroke=16)
            src(d, 960, "for the Air in 2026 (Electrek)")

def ov_stud(d, lt, t, s):
    pill(d, CX, 420, "THE FLAW", 80, ORANGE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "stud")
    if a > 0:
        card(d, 140, 520, 940, 760)
        text(d, CX, 590, "METAL STUD", 80, WHITE)
        text(d, CX, 690, "sticks out too far", 54, GREY, name=SEMI)
    b = lt - wt(s, "crash")
    if b > 0:
        pill(d, CX, 880, "MAY NOT DEPLOY PROPERLY", 62, RED, fg=WHITE, k=clamp(pop(b / 0.3)))

def ov_reveal(d, lt, t, s):
    if lt < wt(s, "it's"):
        pill(d, CX, 420, "THE TWIST", 80, YELLOW, k=clamp(pop(lt / 0.3)))
        a = lt - wt(s, "16")
        if a > 0:
            text(d, CX, 640, "~16%", 230 * clamp(pop(a / 0.3), 0.3, 1.1), LIME, stroke=20)
            src(d, 835, "of recalled cars estimated to have the flaw")
    else:
        pill(d, CX, 440, "RECALLED ANYWAY", 70, WHITE)
        a = lt - wt(s, "every")
        if a > 0:
            card(d, 140, 540, 940, 900)
            text(d, CX, 620, "100%", 170 * clamp(pop(a / 0.3), 0.3, 1.1), ORANGE, stroke=14)
            text(d, CX, 760, "2022\u20132026 models", 56, WHITE, name=SEMI)
            text(d, CX, 840, "built Oct 2021 \u2013 Jul 2026", 44, GREY, name=SEMI)

def ov_fix(d, lt, t, s):
    if lt < wt(s, "owners"):
        pill(d, CX, 460, "CRASHES OR INJURIES", 64, WHITE)
        a = lt - wt(s, "reported")
        if a > 0:
            text(d, CX, 680, "0", 260 * clamp(pop(a / 0.3), 0.3, 1.1), LIME, stroke=20)
            src(d, 850, "reported, per Lucid's NHTSA filing 26V803")
    else:
        a = lt - wt(s, "february")
        pill(d, CX, 430, "OWNER LETTERS", 66, WHITE)
        if a > 0: text(d, CX, 610, "FEB 1, 2027", 140 * clamp(pop(a / 0.3), 0.3, 1.1), YELLOW, stroke=16)
        b = lt - wt(s, "free")
        if b > 0:
            pill(d, CX, 820, "INSPECT + REPLACE: FREE", 66, LIME, k=clamp(pop(b / 0.3)))

def ov_ending(d, lt, t, s):
    text(d, CX, 450, "WOULD YOU...", 100, WHITE, stroke=12)
    for word, y, lab, col in (("wait", 640, "WAIT FOR THE LETTER", YELLOW), ("call", 830, "CALL LUCID TODAY", ORANGE)):
        a = lt - wt(s, word)
        if a > 0: pill(d, CX, y, lab, 70, col, k=clamp(pop(a / 0.3)))
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1530, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
