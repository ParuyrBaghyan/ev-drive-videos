# Overlays for "This EV Got $7,350 Cheaper. You Might Not Save a Cent" (runs inside tools/render_footage.py globals).
# No Hyundai or Honda footage is shown: stock clips are generic cars, roads, chargers and factories.
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$%").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]
def K(a): return clamp(pop(a / 0.33)) if a > 0 else 0
def note(d, y, s, size=40): text(d, CX, y, s, size, GREY, stroke=7, name=SEMI)

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "HYUNDAI IONIQ 5", 56, WHITE)
    text(d, CX, 620, "-$7,350", 235, LIME, stroke=17)
    note(d, 775, "starting price, Sept 2025 vs now", 46)
    a = lt - wt(s, "might")
    if a > 0: pill(d, CX, 910, "YOU SAVE: $0?", 84, RED, fg=WHITE, k=K(a))

def ov_cut(d, lt, t, s):
    pill(d, CX, 420, "51 ELECTRIC CARS COMPARED", 52, WHITE, k=K(lt))
    a = lt - wt(s, "ioniq")
    if a > 0:
        card(d, 70, 510, W - 70, 950)
        for i, (n, v, c) in enumerate([("IONIQ 5", 17.3, LIME), ("HONDA PROLOGUE", 15.8, WHITE), ("VINFAST VF 8", 12.2, WHITE)]):
            k = smooth((a - 0.25 * i) / 0.6); y = 610 + i * 130
            if k <= 0: continue
            text(d, 120, y - 42, n, 46, c, anchor="lm", stroke=7)
            text(d, 960, y - 42, f"-{v * k:.1f}%", 56, c, anchor="rm", stroke=8)
            rect(d, 120, y, 960, y + 34, (255, 255, 255, 45), r=17)
            rect(d, 120, y, 120 + 840 * v / 20 * max(0.05, k), y + 34, c, r=17)
        note(d, 1000, "Starting prices, Sept 2025 vs Nov 2026. Rerev", 38)

def ov_catch(d, lt, t, s):
    pill(d, CX, 420, "HYUNDAI IONIQ 5, BASE PRICE", 48, YELLOW, k=K(lt))
    b = lt - wt(s, "last"); c = lt - wt(s, "seventy"); e = lt - wt(s, "subtract"); f = lt - wt(s, "hundred", 1)
    if b <= 0: return
    card(d, 70, 500, W - 70, 1000)
    def row(y, l, v, col, sz=66):
        text(d, 120, y, l, 46, WHITE, anchor="lm", stroke=6); text(d, 960, y, v, sz, col, anchor="rm", stroke=8)
    row(560, "SEPT 2025", "$42,600", WHITE)
    if c > 0: row(645, "TAX CREDIT", "-$7,500", ORANGE)
    if e > 0:
        rect(d, 120, 694, 960, 699, (255, 255, 255, 150)); row(752, "WITH CREDIT", "$35,100", LIME, 78)
    if f > 0:
        row(845, "TODAY", "$35,250", YELLOW, 78)
        pill(d, CX, 940, "$150 MORE", 58, RED, fg=WHITE, k=K(f))
    if e > 0: note(d, 1045, "before destination fee", 38)

def ov_honda(d, lt, t, s):
    pill(d, CX, 420, "HONDA PROLOGUE", 58, WHITE, k=K(lt))
    a = lt - wt(s, "seventy"); b = lt - wt(s, "size")
    if a > 0:
        text(d, CX, 560, "PRICE CUT", 52, GREY, stroke=8); text(d, CX, 655, "$7,500", 150 * K(a) + 1, LIME, stroke=14)
    if b > 0:
        text(d, CX, 762, "=", 70, WHITE, stroke=9)
        text(d, CX, 870, "$7,500", 150 * K(b) + 1, ORANGE, stroke=14); text(d, CX, 975, "OLD TAX CREDIT", 52, GREY, stroke=8)

def ov_winner(d, lt, t, s):
    pill(d, CX, 420, "WHO REALLY WINS?", 58, LIME, k=K(lt))
    a = lt - wt(s, "hundred"); b = lt - wt(s, "no"); c = lt - wt(s, "now")
    if a > 0 and c <= 0:
        text(d, CX, 600, "$150,000+", 165 * K(a) + 1, WHITE, stroke=14); note(d, 715, "income, single buyer", 50)
    if b > 0 and c <= 0:
        pill(d, CX, 850, "OLD CREDIT: $0", 76, RED, fg=WHITE, k=K(b)); note(d, 960, "IRS income limit when buying new", 42)
    if c > 0:
        text(d, CX, 620, "$35,250", 200 * K(c) + 1, LIME, stroke=16); pill(d, CX, 800, "NO INCOME LIMIT", 72, WHITE, k=K(c - 0.4))

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "YOUR VERDICT?", 58, YELLOW, k=K(lt))
    a = lt - wt(s, "real"); b = lt - wt(s, "old"); e = lt - wt(s, "follow")
    if a > 0: pill(d, CX, 620, "REAL DISCOUNT", 84, LIME, k=K(a))
    if b > 0: pill(d, CX, 810, "JUST A NEW STICKER", 76, WHITE, k=K(b))
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=K(e))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
