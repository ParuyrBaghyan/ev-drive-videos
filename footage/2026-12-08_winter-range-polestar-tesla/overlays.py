# Overlays for "Your EV Loses Range in the Cold. One Brand Beat Tesla" (runs inside tools/render_footage.py globals).
CX = W / 2
GREY = (210, 214, 230)
ICE = (150, 210, 255)
SEMI = "Inter-SemiBold.otf"
SRC = "Source: Recurrent, Nov 2026"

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
    k = clamp(pop(lt / 0.3))
    pill(d, CX, 420, "AT FREEZING · 32°F", 54, ICE, k=k)
    text(d, CX, 650, "-22%", 260 * k + 1, RED, stroke=18)
    text(d, CX, 830, "RANGE", 100 * k + 1, WHITE, stroke=12)

def ov_study(d, lt, t, s):
    a = lt - wt(s, "at")
    if a < 0:
        k = clamp(pop(lt / 0.35))
        pill(d, CX, 420, "THE STUDY", 54, WHITE, k=k)
        text(d, CX, 650, "59,000+", 190 * k + 1, LIME, stroke=16)
        text(d, CX, 820, "ELECTRIC CARS · 43 MODELS", 56, WHITE, stroke=8)
        text(d, CX, 920, SRC, 38, GREY, stroke=6, name=SEMI)
    else:
        pill(d, CX, 420, "RANGE KEPT · FLEET AVERAGE", 50, WHITE, k=clamp(pop(a / 0.3)))
        card(d, 110, 500, W - 110, 990)
        bar(d, 640, "32°F", 78, 100, YELLOW, clamp(a / 0.6), "78%")
        k = clamp((lt - wt(s, "sixty")) / 0.6)
        bar(d, 820, "20°F", 69, 100, ORANGE, k, "69%" if k > 0 else "")
        text(d, CX, 950, SRC, 36, GREY, stroke=6, name=SEMI)

def ov_tesla(d, lt, t, s):
    pill(d, CX, 420, "RANGE KEPT AT 32°F", 54, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "eighty")
    text(d, CX, 620, "TESLA", 110, WHITE, stroke=12)
    if a > 0:
        battery(d, CX, 820, 440, 85 * smooth(clamp(a / 0.8)), LIME, label="85%")

def ov_polestar(d, lt, t, s):
    a = lt - wt(s, "catch")
    if a < 0:
        pill(d, CX, 420, "BEST BRAND · 32°F", 54, WHITE, k=clamp(pop(lt / 0.3)))
        card(d, 110, 500, W - 110, 990)
        bar(d, 640, "TESLA", 85, 100, ORANGE, clamp(lt / 0.6), "85%")
        k = clamp((lt - wt(s, "polestar")) / 0.6)
        bar(d, 820, "POLESTAR", 88, 100, LIME, k, "88%" if k > 0 else "")
        text(d, CX, 950, SRC, 36, GREY, stroke=6, name=SEMI)
    else:
        pill(d, CX, 420, "THE CATCH", 60, YELLOW, k=clamp(pop(a / 0.3)))
        k = clamp(pop((lt - wt(s, "one", 1)) / 0.35))
        if k > 0:
            text(d, CX, 650, "1", 260 * k + 1, YELLOW, stroke=18)
            text(d, CX, 830, "MODEL: POLESTAR 2", 70, WHITE, stroke=10)
            text(d, CX, 930, "Tesla had 5 models in the study", 44, GREY, stroke=6, name=SEMI)

def ov_bottom(d, lt, t, s):
    pill(d, CX, 420, "BOTTOM OF THE LIST · 32°F", 52, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "older")
    if a > 0:
        card(d, 110, 500, W - 110, 990)
        bar(d, 640, "MERCEDES EQS", 71, 100, ORANGE, clamp(a / 0.6), "71%")
        k = clamp((lt - wt(s, "seventy")) / 0.6)
        bar(d, 820, "TOYOTA bZ4X (OLDER)", 70, 100, RED, k, "70%" if k > 0 else "")
        text(d, CX, 950, SRC, 36, GREY, stroke=6, name=SEMI)

def ov_tips(d, lt, t, s):
    a = lt - wt(s, "warm")
    if a < 0:
        k = clamp(pop(lt / 0.3))
        pill(d, CX, 420, "HEAT PUMP", 60, ICE, k=k)
        b = lt - wt(s, "eight")
        if b > 0:
            text(d, CX, 650, "+8%", 240 * clamp(pop(b / 0.35)) + 1, LIME, stroke=18)
            text(d, CX, 820, "UP TO, AT FREEZING", 60, WHITE, stroke=8)
    else:
        pill(d, CX, 420, "TIP", 60, YELLOW, k=clamp(pop(a / 0.3)))
        pill(d, CX, 640, "PRE-HEAT", 90, LIME, k=clamp(pop((a - 0.2) / 0.3)))
        k = clamp(pop((lt - wt(s, "plugged")) / 0.3))
        if k > 0.02: pill(d, CX, 820, "WHILE PLUGGED IN", 70, WHITE, k=k)

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "YOUR WINTER?", 60, ICE, k=clamp(pop(lt / 0.3)))
    k = clamp(pop((lt - wt(s, "city")) / 0.3))
    if k > 0.02: pill(d, CX, 650, "TELL ME YOUR CITY", 76, YELLOW, k=k)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
