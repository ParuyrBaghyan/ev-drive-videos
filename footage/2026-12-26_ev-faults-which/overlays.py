# Overlays for the Which? reliability Short (runs inside tools/render_footage.py globals).
# Stock clips show generic cars, roads, chargers and garages; no specific model or brand is shown.
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(".?!:'$%,").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def src(d, y, s): text(d, CX, y, s, 38, GREY, stroke=6, name=SEMI)
def pk(a): return clamp(pop(a / 0.3), 0.3, 1.1)

def bars(d, y, rows, k, maxv=50):
    # rows: (label, value, colour); horizontal bars that grow with k
    for i, (lab, v, col) in enumerate(rows):
        yy = y + i * 120
        text(d, 150, yy, lab, 52, WHITE, anchor="lm", stroke=8)
        x0 = 420; full = 520 * v / maxv * smooth(k)
        rect(d, x0, yy - 34, x0 + max(full, 8), yy + 34, col, r=18)
        text(d, x0 + full + 20, yy, f"{v}%", 60, col, anchor="lm", stroke=8)

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "MAJOR FAULTS, CARS 5-9 YEARS OLD", 46, WHITE)
    text(d, CX - 270, 620, "15%", 165, LIME, stroke=20)
    text(d, CX + 270, 620, "18%", 165, RED, stroke=20)
    text(d, CX, 620, "vs", 70, WHITE, stroke=10)
    text(d, CX - 270, 750, "ELECTRIC", 54, WHITE, stroke=8)
    text(d, CX + 270, 750, "GAS", 54, WHITE, stroke=8)

def ov_survey(d, lt, t, s):
    pill(d, CX, 420, "WHICH? CAR SURVEY 2026", 64, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "british")
    if a > 0: text(d, CX, 580, "UK owners", 80 * pk(a), WHITE, stroke=10)
    b = lt - wt(s, "five")
    if b > 0:
        card(d, 160, 660, 920, 880)
        text(d, CX, 730, "CARS AGED", 54, GREY)
        text(d, CX, 820, "5 TO 9 YEARS", 96 * pk(b), WHITE, stroke=10)
    src(d, 960, "Which?, published December 2026")

def ov_minor(d, lt, t, s):
    pill(d, CX, 420, "ANY FAULT AT ALL", 66, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "41")
    if a > 0: bars(d, 600, (("ELECTRIC", 41, ORANGE), ("GAS", 38, WHITE)), a / 0.8)
    b = lt - wt(s, "gas")
    if b > 0: pill(d, CX, 900, "MOSTLY SMALL STUFF", 58, ORANGE, k=clamp(pop(b / 0.3)))

def ov_battery(d, lt, t, s):
    pill(d, CX, 420, "THE BATTERY?", 72, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "2.6")
    if a > 0:
        text(d, CX, 620, "2.6%", 220 * pk(a), LIME, stroke=22)
        text(d, CX, 770, "had a battery fault", 60, WHITE, stroke=8, name=SEMI)
        src(d, 860, "cars 5-9 years old, Which?")

def ov_phev(d, lt, t, s):
    pill(d, CX, 420, "MAJOR FAULTS BY TYPE", 62, WHITE)
    rows = []
    a = lt - wt(s, "plug")
    b = lt - wt(s, "regular")
    if a > 0: rows.append(("PLUG-IN", 25, RED))
    rows.append(("GAS", 18, WHITE)); rows.append(("ELECTRIC", 15, LIME))
    if b > 0: rows.append(("HYBRID", 9, YELLOW))
    bars(d, 560, rows, max(a, 0.01) / 0.6 if a > 0 else 1, maxv=30)

def ov_fair(d, lt, t, s):
    pill(d, CX, 420, "TO BE FAIR", 76, LIME, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "owners")
    if a > 0:
        card(d, 130, 520, 950, 800)
        text(d, CX, 590, "SELF-REPORTED", 70 * pk(a), YELLOW)
        text(d, CX, 690, "by UK owners, not lab tests", 48, WHITE, name=SEMI)
        text(d, CX, 750, "average repair: \u00a3584 vs \u00a3563", 44, GREY, name=SEMI)

def ov_ending(d, lt, t, s):
    text(d, CX, 450, "USED ELECTRIC CAR?", 92, WHITE, stroke=12)
    a = lt - wt(s, "buy")
    if a > 0:
        pill(d, CX - 200, 640, "YES", 80, LIME, k=clamp(pop(a / 0.3)))
        pill(d, CX + 200, 640, "NO", 80, RED, k=clamp(pop(a / 0.3)))
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1530, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
