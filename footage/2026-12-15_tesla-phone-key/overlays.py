# Overlays for "Your Tesla Now Checks If Your Phone Has Moved" (runs inside tools/render_footage.py globals).
# No Tesla footage is shown: stock clips are generic cars, screens and roads.
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$%").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "PHONE-KEY RELAY THEFT", 54, RED, fg=WHITE, k=1.0)
    text(d, CX, 620, "25 m", 250, YELLOW, stroke=16)
    text(d, CX, 780, "(~80 FEET) AWAY", 68, WHITE, stroke=9)
    a = lt - wt(s, "thief")
    if a > 0:
        pill(d, CX, 910, "...AND THE CAR STILL DRIVES OFF", 46, ORANGE, k=clamp(pop(a / 0.3)))

def ov_relay(d, lt, t, s):
    pill(d, CX, 420, "THE RELAY ATTACK", 58, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "gadget")
    if a > 0:
        k = clamp(pop(a / 0.35))
        card(d, 90, 500, W - 90, 760)
        pill(d, 270, 580, "PHONE", 52 * k + 1, WHITE)
        pill(d, W - 270, 580, "CAR", 52 * k + 1, WHITE)
        text(d, 270, 690, "gadget 1", 44, GREY, stroke=6, name=SEMI)
        text(d, W - 270, 690, "gadget 2", 44, GREY, stroke=6, name=SEMI)
    b = lt - wt(s, "passing")
    if b > 0:
        p = clamp(b / 0.8)
        x0, x1 = 420, W - 400
        xm = x0 + (x1 - x0) * p
        rect(d, x0, 572, xm, 588, LIME, r=8)
        text(d, CX, 640, "Bluetooth", 40, LIME, stroke=6, name=SEMI)
    c = lt - wt(s, "researchers")
    if c > 0:
        pill(d, CX, 860, "MODEL 3 UNLOCKED & DRIVEN, 2022", 44, ORANGE, k=clamp(pop(c / 0.3)))
        text(d, CX, 950, "Test by security firm NCC Group", 38, WHITE, stroke=6, name=SEMI)

def ov_adac(d, lt, t, s):
    pill(d, CX, 420, "ADAC TESTS, GERMANY", 56, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "eight")
    if a > 0:
        card(d, 110, 500, W - 110, 720)
        text(d, CX, 585, "850+", 150 * clamp(pop(a / 0.35)) + 1, YELLOW, stroke=12)
        text(d, CX, 675, "keyless cars tested over 10 years", 40, WHITE, stroke=6, name=SEMI)
    b = lt - wt(s, "almost")
    if b > 0:
        k = clamp(pop(b / 0.35))
        text(d, CX, 820, "~1 IN 2", 130 * k + 1, RED, stroke=12)
        text(d, CX, 930, "could be unlocked by relay", 46, WHITE, stroke=7, name=SEMI)

def ov_reveal(d, lt, t, s):
    pill(d, CX, 420, "THE SURPRISE", 58, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "seventeen")
    if a > 0:
        k = clamp(pop(a / 0.35))
        text(d, CX, 620, "17", 260 * k + 1, RED, stroke=16)
        text(d, CX, 780, "BRANDS, NO PROTECTED MODEL", 56, WHITE, stroke=8)
    b = lt - wt(s, "tesla")
    if b > 0:
        pill(d, CX, 900, "TESLA IS ONE OF THEM", 56, ORANGE, k=clamp(pop(b / 0.3)))

def ov_fix(d, lt, t, s):
    pill(d, CX, 420, "NEW TESLA CHECK", 58, LIME, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "phone")
    if a > 0:
        k = clamp(pop(a / 0.35))
        card(d, 90, 500, W - 90, 740)
        text(d, CX, 575, "Phone key detected", 64 * k + 1, WHITE, stroke=8)
        text(d, CX, 660, "as stationary", 64 * k + 1, WHITE, stroke=8)
        text(d, CX, 715, "on-screen alert", 34, GREY, stroke=5, name=SEMI)
    b = lt - wt(s, "pick")
    if b > 0:
        pill(d, CX, 840, "PICK UP PHONE = DRIVE", 58, GREEN, k=clamp(pop(b / 0.3)))
        text(d, CX, 940, "no need to unlock it", 44, WHITE, stroke=7, name=SEMI)

def ov_catch(d, lt, t, s):
    pill(d, CX, 420, "THE CATCH", 58, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "unlocking")
    if a > 0:
        pill(d, CX, 580, "DOORS CAN STILL OPEN", 60, RED, fg=WHITE, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "spare")
    if b > 0:
        pill(d, CX, 720, "SPARE PHONE IN CAR = NO DRIVE", 48, ORANGE, k=clamp(pop(b / 0.3)))
    c = lt - wt(s, "anymore")
    if c > 0:
        text(d, CX, 850, "Best extra lock: PIN to Drive", 50, LIME, stroke=8, name=SEMI)
        text(d, CX, 925, "Controls > Safety", 40, WHITE, stroke=6, name=SEMI)

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "YOUR CALL", 58, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "smart")
    if a > 0: pill(d, CX, 620, "SMART FIX?", 76, GREEN, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "hassle")
    if b > 0: pill(d, CX, 800, "ONE MORE HASSLE?", 70, RED, fg=WHITE, k=clamp(pop(b / 0.3)))
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
