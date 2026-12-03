# Overlays for "Two Electric Cars Just Made Germany's Most-Stolen List" (runs inside tools/render_footage.py globals).
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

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
    pill(d, CX, 420, "GERMANY'S MOST-STOLEN CARS", 50, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt
    if a > 0:
        text(d, CX, 610, "2", 260 * clamp(pop(a / 0.35)) + 1, YELLOW, stroke=18)
        text(d, CX, 780, "ELECTRIC CARS", 100 * clamp(pop(a / 0.35)) + 1, WHITE, stroke=12)
    b = lt - wt(s, "top")
    if b > 0: pill(d, CX, 910, "IN THE TOP 20", 64, RED, fg=WHITE, k=clamp(pop(b / 0.3)))

def ov_totals(d, lt, t, s):
    pill(d, CX, 400, "GERMANY · 2025 THEFTS", 54, WHITE, k=clamp(pop(lt / 0.3)))
    text(d, CX, 470, "Source: GDV (German insurers), Nov 2026", 32, GREY, stroke=6, name=SEMI)
    a = lt - wt(s, "fourteen")
    if a > 0:
        text(d, CX, 600, "12,211", 150 * clamp(pop(a / 0.35)) + 1, WHITE, stroke=14)
        text(d, CX, 700, "insured cars stolen  (−13.8%)", 46, LIME, stroke=6, name=SEMI)
    b = lt - wt(s, "paid")
    if b > 0:
        text(d, CX, 850, "€254 MILLION", 120 * clamp(pop(b / 0.35)) + 1, YELLOW, stroke=14)
        text(d, CX, 950, "paid out by insurers", 44, WHITE, stroke=6, name=SEMI)

def ov_reveal(d, lt, t, s):
    pill(d, CX, 400, "THEFTS PER 10,000 INSURED", 50, WHITE, k=clamp(pop(lt / 0.3)))
    card(d, 110, 470, W - 110, 990)
    a = lt - wt(s, "kia")
    if a > 0:
        bar(d, 600, "#10  KIA EV6 (1st gen)", 50, 60, YELLOW, clamp(a / 0.8), "50")
    b = lt - wt(s, "one", 0)
    if b > 0: pill(d, CX, 740, "≈ 1 IN 200", 60, RED, fg=WHITE, k=clamp(pop(b / 0.3)))
    c = lt - wt(s, "hyundai")
    if c > 0:
        bar(d, 880, "#13  HYUNDAI IONIQ 5 (1st gen)", 45, 60, ORANGE, clamp(c / 0.8), "45")

def ov_compare(d, lt, t, s):
    pill(d, CX, 400, "ODDS OF BEING STOLEN", 54, WHITE, k=clamp(pop(lt / 0.3)))
    k = clamp(pop(lt / 0.35))
    text(d, CX, 560, "KIA EV6: 1 in 200", 80 * k + 1, YELLOW, stroke=10)
    a = lt - wt(s, "volkswagen")
    if a > 0:
        text(d, CX, 700, "VW (brand): 1 in 5,000", 74 * clamp(pop(a / 0.35)) + 1, WHITE, stroke=10)
    b = lt - wt(s, "thousand")
    if b > 0: pill(d, CX, 870, "~25× MORE LIKELY", 70, RED, fg=WHITE, k=clamp(pop(b / 0.3)))

def ov_how(d, lt, t, s):
    pill(d, CX, 400, "WHY? NO OFFICIAL ANSWER", 52, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "gadget")
    if a > 0:
        card(d, 110, 480, W - 110, 990)
        text(d, CX, 560, "REPORTED SINCE 2024", 44, GREY, stroke=6, name=SEMI)
        text(d, CX, 660, "\"GAME BOY\" HACK", 96 * clamp(pop(a / 0.35)) + 1, YELLOW, stroke=12)
        text(d, CX, 760, "radio gadget in a console shell", 42, WHITE, stroke=6, name=SEMI)
    b = lt - wt(s, "keyless")
    if b > 0: pill(d, CX, 880, "KEYLESS ENTRY → SECONDS", 54, RED, fg=WHITE, k=clamp(pop(b / 0.3)))
    if b > 0: text(d, CX, 960, "Sources: InsideEVs, Hagerty", 30, GREY, stroke=6, name=SEMI)

def ov_fair(d, lt, t, s):
    pill(d, CX, 400, "THE OTHER SIDE", 58, LIME, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "built")
    if a > 0:
        text(d, CX, 540, "KIA: built since Feb 2024", 64 * clamp(pop(a / 0.35)) + 1, WHITE, stroke=8)
        text(d, CX, 620, "\"significantly reduce the risk\"", 44, GREY, stroke=6, name=SEMI)
    b = lt - wt(s, "protected")
    if b > 0:
        card(d, 110, 700, W - 110, 990)
        text(d, CX, 760, "STILL #1 AND #2:", 44, GREY, stroke=6, name=SEMI)
        text(d, CX, 840, "Range Rover Sport  199", 54, WHITE, stroke=8)
        text(d, CX, 920, "Toyota Land Cruiser  163", 54, WHITE, stroke=8)

def ov_ending(d, lt, t, s):
    pill(d, CX, 400, "YOUR CALL", 60, WHITE, k=clamp(pop(lt / 0.3)))
    pill(d, CX, 600, "KEYLESS ENTRY", 70, LIME, k=clamp(pop(lt / 0.3)))
    k2 = clamp(pop((lt - wt(s, "real")) / 0.3))
    if k2 > 0.02: pill(d, CX, 760, "A REAL KEY", 70, ORANGE, k=k2)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
