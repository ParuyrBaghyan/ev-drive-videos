# Overlays for the US ban on Chinese cars Short (runs inside tools/render_footage.py globals).
# Stock clips are generic cars/roads; no Chinese brand or specific model is shown. Brands named in words only.
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(".?!:'$%,").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def src(d, y, s): text(d, CX, y, s, 38, GREY, stroke=6, name=SEMI)

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "CHINESE CARS IN THE US", 58, WHITE)
    text(d, CX, 630, "2042", 260, RED, stroke=22)
    a = lt - wt(s, "until")
    pill(d, CX, 850, "BANNED UNTIL AT LEAST", 64, YELLOW, k=clamp(pop(a / 0.3)) if a > 0 else 0)

def ov_vote(d, lt, t, s):
    pill(d, CX, 420, "CONNECTED VEHICLE SECURITY ACT", 50, WHITE)
    a = lt - wt(s, "senate")
    if a > 0:
        pill(d, CX, 560, "SENATE: UNANIMOUS", 66, LIME, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "405")
    if b > 0:
        card(d, 140, 650, 940, 990)
        text(d, CX, 710, "HOUSE VOTE", 54, GREY, name=SEMI)
        k = smooth(clamp(b / 0.8))
        rect(d, 200, 780, 200 + int(680 * k), 850, GREEN, r=18)
        text(d, 230, 815, "405 YES", 52, INK, anchor="lm")
        rect(d, 200, 880, 200 + int(680 * 7 / 405 * k) + 12, 950, RED, r=12)
        text(d, 250, 915, "7 NO", 52, WHITE, anchor="lm")

def ov_scope(d, lt, t, s):
    pill(d, CX, 420, "BLOCKED", 80, RED, fg=WHITE, k=clamp(pop(lt / 0.3)))
    for i, (w, lab) in enumerate((("china", "CHINA"), ("russia", "RUSSIA"), ("iran", "IRAN"), ("north", "NORTH KOREA"))):
        a = lt - wt(s, w)
        if a > 0:
            x = CX - 230 if i % 2 == 0 else CX + 230
            y = 570 if i < 2 else 690
            pill(d, x, y, lab, 58, WHITE, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "software")
    if b > 0:
        pill(d, CX, 850, "+ CONNECTED-CAR SOFTWARE", 58, YELLOW, k=clamp(pop(b / 0.3)))
        src(d, 950, "Cars from Jan 1, 2027 \u00b7 software from model year 2027")

def ov_owner(d, lt, t, s):
    pill(d, CX, 420, "BUILT IN THE US?", 70, WHITE)
    a = lt - wt(s, "25")
    if a > 0:
        text(d, CX, 640, "25%+", 230 * clamp(pop(a / 0.3), 0.3, 1.1), ORANGE, stroke=20)
        src(d, 800, "foreign ownership limit through 2029, then 20%")
    b = lt - wt(s, "build")
    if b > 0:
        pill(d, CX, 910, "CAN'T BUILD OR SELL HERE", 62, RED, fg=WHITE, k=clamp(pop(b / 0.3)))

def ov_price(d, lt, t, s):
    if lt < wt(s, "catch"):
        pill(d, CX, 440, "SUPPORTERS SAY", 62, WHITE)
        a = lt - wt(s, "rolling")
        if a > 0:
            card(d, 120, 540, 960, 800)
            text(d, CX, 620, "\u201cROLLING DATA", 76, YELLOW)
            text(d, CX, 715, "COLLECTION DEVICES\u201d", 66, YELLOW)
            src(d, 860, "Rep. John Moolenaar, bill sponsor")
    else:
        pill(d, CX, 420, "THE CATCH", 76, ORANGE, k=clamp(pop((lt - wt(s, "catch")) / 0.3)))
        a = lt - wt(s, "seagull")
        if a > 0:
            card(d, 120, 510, 960, 1000)
            k = smooth(clamp(a / 0.7))
            text(d, 170, 570, "BYD SEAGULL (CHINA)", 44, WHITE, anchor="lm", name=SEMI)
            rect(d, 170, 610, 170 + int(740 * 9.4 / 51.1 * k) + 20, 690, LIME, r=16)
            text(d, 170 + int(740 * 9.4 / 51.1 * k) + 50, 650, "<$10K", 60, LIME, anchor="lm", stroke=8)
        b = lt - wt(s, "average")
        if b > 0:
            k = smooth(clamp(b / 0.8))
            text(d, 170, 770, "AVERAGE NEW CAR (US)", 44, WHITE, anchor="lm", name=SEMI)
            rect(d, 170, 810, 170 + int(740 * k), 890, RED, r=16)
            if k > 0.5: text(d, 860, 850, "$51K", 60, WHITE, anchor="rm", stroke=8, scol=INK)
            src(d, 950, "Seagull from 65,900 yuan \u00b7 Kelley Blue Book, Nov 2026")

def ov_ending(d, lt, t, s):
    text(d, CX, 450, "IS IT PROTECTING...", 92, WHITE, stroke=12)
    for word, y, lab, col in (("you", 640, "YOU (JOBS + DATA)", LIME), ("your", 830, "YOUR CARMAKER", ORANGE)):
        a = lt - wt(s, word, 1 if word == "your" else 0)
        if a > 0: pill(d, CX, y, lab, 70, col, k=clamp(pop(a / 0.3)))
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1530, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
