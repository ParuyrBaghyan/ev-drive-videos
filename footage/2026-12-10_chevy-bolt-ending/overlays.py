# Overlays for "GM Is Ending America's Cheapest Electric Car. Here's Why" (runs inside tools/render_footage.py globals).
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"
SRC = "Sources: GM Authority, Electrek, Dec 2026"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$").startswith(word.lower())]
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
    pill(d, CX, 420, "AMERICA'S CHEAPEST NEW EV", 50, WHITE, k=1.0)
    text(d, CX, 610, "$28,995", 200, LIME, stroke=16)
    text(d, CX, 730, "2027 CHEVY BOLT · STARTING PRICE", 44, WHITE, stroke=7, name=SEMI)
    a = lt - wt(s, "not")
    if a > 0:
        pill(d, CX, 890, "NOT FOR LONG", 76, RED, fg=WHITE, k=clamp(pop(a / 0.3)))

def ov_specs(d, lt, t, s):
    pill(d, CX, 420, "WHAT YOU GET", 56, YELLOW, k=clamp(pop(lt / 0.3)))
    k = clamp(pop((lt - wt(s, "two")) / 0.35))
    if k > 0.02:
        card(d, 110, 490, W - 110, 1000)
        text(d, CX, 610, "262 MI", 150 * k + 1, LIME, stroke=14)
        text(d, CX, 710, "EPA RANGE", 46, WHITE, stroke=6, name=SEMI)
    k = clamp(pop((lt - wt(s, "ten")) / 0.35))
    if k > 0.02:
        text(d, CX, 840, "10-80% IN 26 MIN", 82 * k + 1, YELLOW, stroke=10)
        text(d, CX, 935, "DC fast charging · Tesla-style NACS plug", 38, GREY, stroke=6, name=SEMI)

def ov_timeline(d, lt, t, s):
    pill(d, CX, 420, "BUILT IN KANSAS", 56, WHITE, k=clamp(pop(lt / 0.3)))
    card(d, 80, 490, W - 80, 1000)
    x0, x1, y = 190, W - 190, 690
    k1 = clamp(pop((lt - wt(s, "november")) / 0.35))
    if k1 > 0.02:
        rect(d, x0 - 22, y - 22, x0 + 22, y + 22, LIME, r=22)
        text(d, x0, y - 85, "START", 44, LIME, stroke=6)
        text(d, x0, y + 80, "NOV 2025", 50, WHITE, stroke=7, name=SEMI)
    a = lt - wt(s, "reports")
    if a > 0:
        k = smooth(clamp(a / 0.9))
        rect(d, x0, y - 8, x0 + (x1 - x0) * k, y + 8, WHITE)
        if k > 0.95:
            rect(d, x1 - 22, y - 22, x1 + 22, y + 22, RED, r=22)
            text(d, x1, y - 85, "END", 44, RED, stroke=6)
            text(d, x1, y + 80, "JAN 15, 2027", 50, WHITE, stroke=7, name=SEMI)
    b = lt - wt(s, "fourteen")
    if b > 0:
        pill(d, CX, 880, "JUST 14 MONTHS", 64, YELLOW, k=clamp(pop(b / 0.3)))
        text(d, CX, 965, "Reported date; GM hasn't confirmed it", 36, GREY, stroke=6, name=SEMI)

def ov_sales(d, lt, t, s):
    pill(d, CX, 420, "THE PROBLEM: SALES", 56, ORANGE, k=clamp(pop(lt / 0.3)))
    card(d, 80, 490, W - 80, 1000)
    k1 = clamp(pop((lt - wt(s, "general")) / 0.5))
    bar(d, 620, "NEW BOLT · JAN-SEP 2026", 8000, 62000, RED, k1, "8,000+")
    k2 = clamp(pop((lt - wt(s, "old")) / 0.5))
    bar(d, 820, "OLD BOLT · ALL OF 2023", 62000, 62000, LIME, k2, "~62,000")
    if k2 > 0.5: text(d, CX, 950, SRC, 34, GREY, stroke=6, name=SEMI)

def ov_gas(d, lt, t, s):
    k = clamp(pop(lt / 0.3))
    pill(d, CX, 420, "FEDERAL TAX CREDIT", 54, WHITE, k=k)
    text(d, CX, 600, "$7,500", 190 * k + 1, ORANGE, stroke=16)
    a = lt - wt(s, "gone")
    if a > 0:
        kk = clamp(pop(a / 0.25))
        rect(d, 230, 590, 230 + (W - 460) * smooth(kk), 612, RED)
        text(d, CX, 730, "GONE SINCE SEPT 2025", 52, RED, stroke=7)
    b = lt - wt(s, "plant")
    if b > 0:
        pill(d, CX, 880, "PLANT NEXT: GAS EQUINOX", 58, YELLOW, k=clamp(pop(b / 0.3)))
        text(d, CX, 965, "from mid-2027, per GM Authority", 38, GREY, stroke=6, name=SEMI)

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "YOUR CALL", 60, YELLOW, k=clamp(pop(lt / 0.3)))
    k = clamp(pop((lt - wt(s, "dead")) / 0.3))
    if k > 0.02: pill(d, CX, 620, "CHEAP EVs ARE DEAD?", 66, RED, fg=WHITE, k=k)
    k = clamp(pop((lt - wt(s, "nobody")) / 0.3))
    if k > 0.02: pill(d, CX, 800, "OR NOBODY WANTED IT?", 66, WHITE, k=k)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
