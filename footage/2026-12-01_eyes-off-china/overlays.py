# Overlays for "Mercedes and BMW Quit Eyes-Off Driving. China Didn't" (runs inside tools/render_footage.py globals).
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def bar(d, y, label, v, vmax, col, k, val):
    x0, x1 = 150, W - 150
    rect(d, x0, y, x1, y + 70, (255, 255, 255, 40), r=20)
    w = (x1 - x0) * v / vmax * smooth(k)
    if w > 30: rect(d, x0, y, x0 + w, y + 70, col, r=20)
    text(d, x0, y - 40, label, 44, WHITE, anchor="lm", stroke=6)
    text(d, x1, y - 40, val, 56, col, anchor="rm", stroke=8)

def ov_hook(d, lt, t, s):
    pill(d, CX, 400, "EYES-OFF DRIVING", 60, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "mercedes")
    k = clamp(pop(a / 0.3))
    text(d, CX, 560, "MERCEDES + BMW", 104 * k + 1, WHITE, stroke=14)
    b = lt - wt(s, "gave")
    if b > 0: pill(d, CX, 690, "GAVE UP", 84, RED, fg=WHITE, k=clamp(pop(b / 0.3)))
    c = lt - wt(s, "china")
    if c > 0:
        text(d, CX, 850, "CHINA", 150 * clamp(pop(c / 0.3)) + 1, YELLOW, stroke=16)
        if lt - wt(s, "opposite") > 0: pill(d, CX, 975, "SPEEDING UP", 60, LIME, k=clamp(pop((lt - wt(s, "opposite")) / 0.3)))

def ov_mercedes(d, lt, t, s):
    pill(d, CX, 400, "MERCEDES DRIVE PILOT", 56, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "shelved")
    if a > 0: pill(d, CX, 520, "SHELVED IN 2026", 64, ORANGE, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "forty")
    if b > 0:
        k = clamp(pop(b / 0.3))
        text(d, CX, 700, "40 MPH", 200 * k + 1, YELLOW, stroke=18)
        text(d, CX, 840, "US top speed, select CA & NV highways", 40, GREY, stroke=6, name=SEMI)

def ov_bmw(d, lt, t, s):
    pill(d, CX, 400, "BMW PERSONAL PILOT L3", 56, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "dropped")
    if a > 0: pill(d, CX, 520, "DROPPED IN 2026", 64, RED, fg=WHITE, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "thirty")
    if b > 0:
        k = clamp(pop(b / 0.3))
        text(d, CX, 700, "37 MPH", 200 * k + 1, YELLOW, stroke=18)
        text(d, CX, 840, "about 60 km/h top speed", 40, GREY, stroke=6, name=SEMI)

def ov_china(d, lt, t, s):
    pill(d, CX, 400, "CHINA, NOV 17, 2026", 56, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "minivan")
    if a > 0: text(d, CX, 520, "STELATO V8 + HUAWEI", 72 * clamp(pop(a / 0.3)) + 1, WHITE, stroke=12)
    b = lt - wt(s, "seventy")
    if b > 0:
        bar(d, 660, "MERCEDES (US)", 40, 75, ORANGE, clamp(b / 0.6), "40 mph")
        bar(d, 830, "CHINA TEST", 75, 75, LIME, clamp((b - 0.3) / 0.6), "75 mph")
        text(d, CX, 960, "120 km/h on highways, road test", 38, GREY, stroke=6, name=SEMI)

def ov_rules(d, lt, t, s):
    pill(d, CX, 400, "CHINA'S PLAN", 60, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "permits")
    if a > 0:
        k = clamp(pop(a / 0.3))
        card(d, 140, 480, W - 140, 680)
        text(d, CX, 545, "FIRST L3 PERMITS", 50 * k + 1, WHITE, stroke=6)
        text(d, CX, 625, "DEC 2025", 76 * k + 1, LIME, stroke=10)
    b = lt - wt(s, "national")
    if b > 0:
        k = clamp(pop(b / 0.3))
        card(d, 140, 720, W - 140, 920)
        text(d, CX, 785, "NATIONAL RULES", 50 * k + 1, WHITE, stroke=6)
        text(d, CX, 865, "JULY 1, 2027", 76 * k + 1, YELLOW, stroke=10)

def ov_catch(d, lt, t, s):
    pill(d, CX, 400, "THE CATCH", 64, ORANGE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "road")
    if a > 0: pill(d, CX, 580, "ROAD TESTS", 76, WHITE, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "pilots")
    if b > 0: pill(d, CX, 720, "SMALL PILOTS", 76, WHITE, k=clamp(pop(b / 0.3)))
    c = lt - wt(s, "feature")
    if c > 0: text(d, CX, 900, "NOT IN EVERY CAR YET", 76 * clamp(pop(c / 0.3)) + 1, RED, stroke=12)

def ov_ending(d, lt, t, s):
    pill(d, CX, 400, "YOUR CALL", 60, WHITE, k=clamp(pop(lt / 0.3)))
    k1 = clamp(pop((lt - wt(s, "look")) / 0.3))
    if k1 > 0.02: text(d, CX, 600, "EYES OFF", 130 * k1 + 1, YELLOW, stroke=16)
    k2 = clamp(pop((lt - wt(s, "seventy")) / 0.3))
    if k2 > 0.02: text(d, CX, 760, "AT 75 MPH?", 130 * k2 + 1, WHITE, stroke=16)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
