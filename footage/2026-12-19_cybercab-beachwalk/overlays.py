# Overlays for the Miami Beach Beachwalk Cybercab Short (runs inside tools/render_footage.py globals).
# Stock clips are generic roads, screens and traffic; no Cybercab or Miami Beach footage is shown or implied.
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$%").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "ON A BEACH WALKING PATH", 54, WHITE)
    text(d, CX, 620, "15 MPH", 220, YELLOW, stroke=18)
    text(d, CX, 755, "the cyclist's estimate", 44, WHITE, stroke=7, name=SEMI)
    a = lt - wt(s, "nobody")
    if a > 0: pill(d, CX, 890, "0 DRIVERS", 84, RED, fg=WHITE, k=clamp(pop(a / 0.3)))

def ov_where(d, lt, t, s):
    pill(d, CX, 420, "MIAMI BEACH, DEC 16", 58, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "robotaxi")
    if a > 0: pill(d, CX, 580, "TESLA CYBERCAB", 70, LIME, k=clamp(pop(a / 0.3)))
    a = lt - wt(s, "steering")
    if a > 0: pill(d, CX, 725, "NO STEERING WHEEL", 64, ORANGE, k=clamp(pop(a / 0.3)))
    a = lt - wt(s, "closed")
    if a > 0: pill(d, CX, 870, "NO CARS ALLOWED", 70, RED, fg=WHITE, k=clamp(pop(a / 0.3)))

def ov_bike(d, lt, t, s):
    pill(d, CX, 420, "ONE MAN, ONE BIKE", 60, WHITE, k=clamp(pop(lt / 0.3)))
    for word, y, lab in (("ahead", 570, "1. GOT AHEAD"), ("turned", 690, "2. TURNED AROUND"), ("hood", 810, "3. BLOCKED THE HOOD")):
        a = lt - wt(s, word)
        if a > 0: pill(d, CX, y, lab, 58, YELLOW, k=clamp(pop(a / 0.3)))
    a = lt - wt(s, "did")
    if a > 0: pill(d, CX, 950, "IT STOPPED", 84, LIME, k=clamp(pop(a / 0.3)))

def ov_close(d, lt, t, s):
    a = lt - wt(s, "almost")
    if a > 0:
        pill(d, CX, 430, "NEAR MISS: A STROLLER", 60, ORANGE, k=clamp(pop(a / 0.3)))
        text(d, CX, 520, "according to the cyclist", 42, WHITE, stroke=7, name=SEMI)
    a = lt - wt(s, "nobody")
    if a > 0 and smooth(a / 0.3) > 0.5:
        text(d, CX, 680, "0", 200, LIME, stroke=18)
        text(d, CX, 810, "PEOPLE HURT", 72, WHITE, stroke=10)
    a = lt - wt(s, "too")
    if a > 0: pill(d, CX, 935, "MIAMI BEACH POLICE", 52, WHITE, k=clamp(pop(a / 0.3)))

def ov_fence(d, lt, t, s):
    a = lt - wt(s, "invisible")
    if a > 0:
        k = clamp(a / 0.5)
        pill(d, CX, 420, "GEOFENCE", 76, LIME, k=clamp(pop(a / 0.3)))
        # dashed fence closing around a walking area
        x0, y0, x1, y1 = 190, 540, 890, 860
        pts = [(x, y0) for x in range(x0, x1, 50)] + [(x1, y) for y in range(y0, y1, 50)] + \
              [(x, y1) for x in range(x1, x0, -50)] + [(x0, y) for y in range(y1, y0, -50)]
        for x, y in pts[:int(len(pts) * k)]:
            d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=LIME)
        if k > 0.5:
            text(d, CX, 650, "WALKERS ONLY", 78, WHITE, stroke=10)
    a = lt - wt(s, "block")
    if a > 0: pill(d, CX, 765, "ROBOTAXIS BLOCKED", 56, RED, fg=WHITE, k=clamp(pop(a / 0.3)))
    if lt - wt(s, "every") > 0: text(d, CX, 950, "Source: Miami Beach Police, via WSVN", 38, GREY, stroke=6, name=SEMI)

def ov_fair(d, lt, t, s):
    a = lt - wt(s, "tesla")
    if a > 0: pill(d, CX, 420, "TESLA'S COUNT", 56, WHITE, k=clamp(pop(a / 0.3)))
    if lt - wt(s, "3.1") > 0: text(d, CX, 530, "3.1 million miles, to Oct 18", 48, WHITE, stroke=8, name=SEMI)
    if lt - wt(s, "zero") > 0: text(d, CX, 640, "0 INJURED", 120, LIME, stroke=14)
    a = lt - wt(s, "news")
    if a > 0: pill(d, CX, 790, "ELECTREK'S COUNT", 56, WHITE, k=clamp(pop(a / 0.3)))
    if lt - wt(s, "two") > 0:
        text(d, CX, 910, "2 INJURY CRASHES", 96, ORANGE, stroke=13)
        text(d, CX, 995, "any crash with injuries, whoever was at fault", 36, GREY, stroke=6, name=SEMI)

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "ROBOTAXIS IN YOUR CITY?", 60, YELLOW, k=clamp(pop(lt / 0.3)))
    for word, y, lab, col in (("yes", 620, "YES", LIME), ("no", 810, "NO", RED)):
        a = lt - wt(s, word)
        if a > 0: pill(d, CX, y, lab, 110, col, fg=INK if col == LIME else WHITE, k=clamp(pop(a / 0.3)))
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1530, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
