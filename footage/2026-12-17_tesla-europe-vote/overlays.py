# Overlays for "Tesla Slowed Down Its Self-Driving to Win Over Europe" (runs inside tools/render_footage.py globals).
# No Tesla footage is shown: stock clips are generic cars, roads and interiors.
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$%").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "TESLA SELF-STEERING", 56, WHITE, k=1.0)
    text(d, CX, 640, "27", 300, YELLOW, stroke=18)
    text(d, CX, 825, "COUNTRIES", 96, WHITE, stroke=12)
    a = lt - wt(s, "slow")
    if a > 0: pill(d, CX, 950, "BUT SLOWER", 64, ORANGE, k=clamp(pop(a / 0.3)))

def ov_vote(d, lt, t, s):
    pill(d, CX, 420, "EU VOTE, DEC 15, 2026", 56, WHITE, k=clamp(pop(lt / 0.3)))
    a, b = lt - wt(s, "twelve"), lt - wt(s, "fifteen")
    y = lt - wt(s, "yes")
    if a < 0:
        if y > 0: text(d, CX, 660, "YES", 250 * clamp(pop(y / 0.35)) + 1, LIME, stroke=16)
        return
    k = clamp(pop(a / 0.35))
    text(d, 300, 640, "12", 230 * k + 1, LIME, stroke=16)
    text(d, 300, 790, "ALREADY OK", 58, WHITE, stroke=9)
    if b > 0:
        text(d, 780, 640, "15", 230 * clamp(pop(b / 0.35)) + 1, ORANGE, stroke=16)
        text(d, 780, 790, "WAITING", 58, WHITE, stroke=9)

def ov_name(d, lt, t, s):
    pill(d, CX, 420, "THE NAME IN EUROPE", 54, WHITE, k=clamp(pop(lt / 0.3)))
    a, b = lt - wt(s, "full"), lt - wt(s, "tesla")
    if a > 0:
        text(d, CX, 590, "FULL SELF-DRIVING", 88, GREY if b > 0 else WHITE, stroke=11)
        m = lt - wt(s, "misleading")
        if m > 0: rect(d, 110, 584, 110 + 860 * smooth(m / 0.35), 598, RED, r=7)
    if b > 0:
        card(d, 90, 690, W - 90, 930)
        k = clamp(pop(b / 0.35))
        text(d, CX, 765, "TESLA", 82 * k + 1, YELLOW, stroke=10)
        text(d, CX, 860, "ASSISTED DRIVING", 82 * k + 1, YELLOW, stroke=10)

def ov_speed(d, lt, t, s):
    pill(d, CX, 420, "MAX OVER THE SPEED LIMIT", 54, WHITE, k=clamp(pop(lt / 0.3)))
    a, b = lt - wt(s, "fifty"), lt - wt(s, "ten")
    if a > 0:
        card(d, 70, 500, W - 70, 960)
        text(d, 120, 560, "BEFORE", 52, WHITE, anchor="lm", stroke=7)
        text(d, 960, 560, "+50%", 88, RED, anchor="rm", stroke=10)
        rect(d, 120, 620, 960, 680, (255, 255, 255, 45), r=30)
        rect(d, 120, 620, 120 + 840 * max(0.08, smooth(a / 0.5)), 680, RED, r=30)
    if b > 0:
        text(d, 120, 780, "NOW", 52, WHITE, anchor="lm", stroke=7)
        text(d, 960, 780, "+10%", 88, LIME, anchor="rm", stroke=10)
        rect(d, 120, 840, 960, 900, (255, 255, 255, 45), r=30)
        rect(d, 120, 840, 120 + 168 * max(0.4, smooth(b / 0.4)), 900, LIME, r=30)

def ov_hands(d, lt, t, s):
    a = lt - wt(s, "eighty-one")
    pill(d, CX, 420, "ABOVE THIS SPEED", 54, WHITE, k=clamp(pop(lt / 0.3)))
    if a > 0:
        text(d, CX, 620, "81 MPH", 190 * clamp(pop(a / 0.35)) + 1, YELLOW, stroke=15)
        text(d, CX, 750, "130 km/h", 60, GREY, stroke=7, name=SEMI)
    b = lt - wt(s, "hands")
    if b > 0: pill(d, CX, 865, "HANDS ON THE WHEEL", 64, ORANGE, k=clamp(pop(b / 0.3)))
    c = lt - wt(s, "watch")
    if c > 0: pill(d, CX, 975, "EYES ON THE ROAD, ALWAYS", 52, WHITE, k=clamp(pop(c / 0.3)))

def ov_twist(d, lt, t, s):
    b = lt - wt(s, "rollout")
    pill(d, CX, 420, "THE TWIST", 58, YELLOW, k=clamp(pop(lt / 0.3)))
    if b < 0:
        a = lt - wt(s, "older")
        if a > 0:
            k = clamp(pop(a / 0.35))
            text(d, CX, 600, "HARDWARE 3", 120 * k + 1, WHITE, stroke=13)
            pill(d, CX, 750, "NOT COVERED", 72, RED, fg=WHITE, k=k)
            text(d, CX, 860, "approval is for Hardware 4 or newer", 44, GREY, stroke=6, name=SEMI)
    else:
        text(d, CX, 590, "FINAL SIGN-OFF", 104 * clamp(pop(b / 0.35)) + 1, WHITE, stroke=12)
        text(d, CX, 685, "European Commission", 50, GREY, stroke=7, name=SEMI)
        c = lt - wt(s, "january")
        if c > 0: pill(d, CX, 820, "EXPECTED JANUARY 2027", 64, ORANGE, k=clamp(pop(c / 0.3)))

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "ON YOUR CAR?", 62, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "ten")
    if a > 0:
        k = clamp(pop(a / 0.35))
        text(d, CX, 640, "+10%", 240 * k + 1, LIME, stroke=16)
        text(d, CX, 800, "SPEED CAP", 90 * k + 1, WHITE, stroke=11)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
