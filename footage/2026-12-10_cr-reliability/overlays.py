# Overlays for "Electric Cars Have 88% More Problems. One Type Is Worse" (runs inside tools/render_footage.py globals).
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"
SRC = "Source: Consumer Reports 2027 reliability survey, Dec 2026"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$%").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def bar(d, y, label, val, vmax, col, k, shown):
    if k <= 0.02: return
    x0, x1 = 120, W - 120
    text(d, x0, y - 48, label, 46, WHITE, anchor="lm", stroke=7, name=SEMI)
    w = (x1 - x0) * (val / vmax) * smooth(k)
    rect(d, x0, y, x0 + max(w, 6), y + 74, col)
    if w > 230: text(d, x0 + w - 18, y + 37, shown, 58, INK, anchor="rm", stroke=0)
    else: text(d, x0 + max(w, 6) + 18, y + 37, shown, 58, col, anchor="lm", stroke=7)

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "ELECTRIC CARS VS GAS CARS", 50, WHITE, k=1.0)
    text(d, CX, 620, "+88%", 230, RED, stroke=16)
    text(d, CX, 760, "MORE PROBLEMS", 70, WHITE, stroke=9)
    a = lt - wt(s, "gas")
    if a > 0:
        pill(d, CX, 900, "OWNER-REPORTED, ON AVERAGE", 48, YELLOW, k=clamp(pop(a / 0.3)))

def ov_survey(d, lt, t, s):
    k = clamp(pop(lt / 0.3))
    pill(d, CX, 420, "CONSUMER REPORTS", 56, YELLOW, k=k)
    k = clamp(pop((lt - wt(s, "three")) / 0.35))
    if k > 0.02:
        card(d, 110, 490, W - 110, 1000)
        text(d, CX, 640, "~320,000", 170 * k + 1, LIME, stroke=14)
        text(d, CX, 760, "CARS IN THE SURVEY", 52, WHITE, stroke=7, name=SEMI)
    a = lt - wt(s, "released")
    if a > 0:
        pill(d, CX, 890, "RELEASED DEC 3, 2026", 54, WHITE, k=clamp(pop(a / 0.3)))

def ov_phev(d, lt, t, s):
    pill(d, CX, 420, "MORE PROBLEMS THAN GAS CARS", 50, ORANGE, k=clamp(pop(lt / 0.3)))
    card(d, 80, 490, W - 80, 1000)
    k1 = clamp(pop((lt) / 0.5))
    bar(d, 620, "FULLY ELECTRIC", 88, 112, YELLOW, k1, "+88%")
    k2 = clamp(pop((lt - wt(s, "plug")) / 0.5))
    bar(d, 820, "PLUG-IN HYBRID", 112, 112, RED, k2, "+112%")
    if k2 > 0.5: text(d, CX, 955, "battery + gas engine = two systems to fail", 36, GREY, stroke=6, name=SEMI)

def ov_hybrid(d, lt, t, s):
    k = clamp(pop(lt / 0.3))
    pill(d, CX, 420, "REGULAR HYBRIDS", 56, WHITE, k=k)
    k = clamp(pop((lt - wt(s, "about")) / 0.35))
    if k > 0.02:
        text(d, CX, 600, "-9%", 220 * k + 1, LIME, stroke=16)
        text(d, CX, 730, "FEWER PROBLEMS THAN GAS", 54, WHITE, stroke=7)
    a = lt - wt(s, "honda")
    if a > 0:
        pill(d, CX, 870, "#1 HONDA   #2 TOYOTA", 62, YELLOW, k=clamp(pop(a / 0.3)))
        text(d, CX, 960, "brand reliability ranking", 38, GREY, stroke=6, name=SEMI)

def ov_brands(d, lt, t, s):
    pill(d, CX, 420, "EXPERIENCE MATTERS", 56, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "tesla")
    if a > 0:
        card(d, 90, 490, W - 90, 1000)
        k = clamp(pop(a / 0.35))
        text(d, CX, 590, "TESLA", 90 * k + 1, LIME, stroke=10)
        text(d, CX, 680, "10th of 26 brands for reliability", 44, WHITE, stroke=6, name=SEMI)
    b = lt - wt(s, "audi")
    if b > 0:
        k = clamp(pop(b / 0.35))
        text(d, CX, 800, "AUDI Q6 E-TRON", 84 * k + 1, RED, stroke=10)
        text(d, CX, 885, "least reliable electric car in the survey", 42, WHITE, stroke=6, name=SEMI)
        text(d, CX, 960, SRC, 30, GREY, stroke=5, name=SEMI)

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "YOUR CALL", 60, YELLOW, k=clamp(pop(lt / 0.3)))
    k = clamp(pop((lt - wt(s, "buy")) / 0.3))
    if k > 0.02: pill(d, CX, 620, "BUY A BRAND-NEW MODEL?", 64, WHITE, k=k)
    k = clamp(pop((lt - wt(s, "wait")) / 0.3))
    if k > 0.02: pill(d, CX, 800, "OR WAIT A FEW YEARS?", 64, LIME, k=k)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
