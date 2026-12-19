# Overlays for the CMT.AI "EV drivers crash less" Short (runs inside tools/render_footage.py globals).
# Stock clips are generic roads, cars and traffic; no Tesla and no crash is shown or implied.
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$%").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "ELECTRIC VS GAS: UP TO", 60, WHITE)
    text(d, CX, 630, "-42%", 290, YELLOW, stroke=20)
    text(d, CX, 810, "CRASHES", 84, WHITE, stroke=10)

def ov_study(d, lt, t, s):
    a = lt - wt(s, "american")
    if a > 0: pill(d, CX, 430, "US DRIVERS, 2024 TO 2026", 58, WHITE, k=clamp(pop(a / 0.3)))
    a = lt - wt(s, "600")
    if a > 0:
        text(d, CX, 620, "639,638", 220, YELLOW, stroke=18)
        text(d, CX, 760, "CARS (73,226 ELECTRIC)", 62, WHITE, stroke=10)
        text(d, CX, 840, "Source: CMT.AI, December 2026", 44, GREY, stroke=7, name=SEMI)

def ov_odd(d, lt, t, s):
    a = lt - wt(s, "speed")
    if a > 0:
        text(d, CX, 470, "+40%", 180, ORANGE, stroke=16)
        text(d, CX, 585, "SPEEDING RISK", 58, WHITE, stroke=9)
    a = lt - wt(s, "accelerate")
    if a > 0:
        text(d, CX, 760, "4.2x", 200, RED, stroke=16)
        text(d, CX, 885, "HARD ACCELERATION RISK", 58, WHITE, stroke=9)

def ov_same(d, lt, t, s):
    pill(d, CX, 420, "SAME LEVEL OF HARD ACCELERATION", 46, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "crashed")
    if a > 0:
        text(d, CX, 525, "electric car crash rate vs gas", 46, WHITE, stroke=8, name=SEMI)
        # bars hang down from a zero line; length = how much lower the rate is
        for i, (v, lab) in enumerate(((8, "CALMEST"), (25, ""), (33, ""), (42, "HARDEST"))):
            k = smooth((a - i * 0.18) / 0.5); x = 195 + i * 230; h = 300 * v / 42 * k
            rect(d, x - 85, 590, x + 85, 590 + h, LIME if v < 42 else YELLOW, r=16, ol=INK)
            if k > 0.8: text(d, x, 590 + h + 42, f"-{v}%", 64, WHITE, stroke=9)
            if lab and k > 0.8: text(d, x, 590 + h + 98, lab, 36, GREY, stroke=6)
        rect(d, 90, 582, 990, 592, WHITE)

def ov_tesla(d, lt, t, s):
    a = lt - wt(s, "same")
    if a > 0: pill(d, CX, 430, "SAME DRIVER, TWO CARS", 62, WHITE, k=clamp(pop(a / 0.3)))
    a = lt - wt(s, "19")
    if a > 0:
        text(d, CX, 620, "-19%", 230, LIME, stroke=18)
        text(d, CX, 765, "CRASHES IN THE TESLA", 60, WHITE, stroke=9)
    a = lt - wt(s, "2022")
    if a > 0: pill(d, CX, 905, "IN 2022: -48%", 70, ORANGE, k=clamp(pop(a / 0.3)))

def ov_fair(d, lt, t, s):
    a = lt - wt(s, "older")
    if a > 0: pill(d, CX, 430, "OLDER INSURANCE STUDY", 60, WHITE, k=clamp(pop(a / 0.3)))
    a = lt - wt(s, "claims")
    if a > 0:
        text(d, CX, 630, "+14%", 240, RED, stroke=18)
        text(d, CX, 780, "CLAIMS AFTER GOING ELECTRIC", 54, WHITE, stroke=9)
        text(d, CX, 860, "LexisNexis, via CNN, January 2024", 44, GREY, stroke=7, name=SEMI)

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "WHICH FEELS SAFER?", 66, YELLOW, k=clamp(pop(lt / 0.3)))
    for word, y, lab, col in (("gas", 620, "GAS", ORANGE), ("electric", 810, "ELECTRIC", LIME)):
        a = lt - wt(s, word)
        if a > 0: pill(d, CX, y, lab, 110, col, k=clamp(pop(a / 0.3)))
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1530, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
