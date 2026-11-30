# Overlays for "Electric Cars Just Got $10,000 Cheaper. There's a Catch" (runs inside tools/render_footage.py globals).
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def bar(d, y, label, pct, maxpct, col, k, val):
    x0, x1 = 150, W - 150
    rect(d, x0, y, x1, y + 70, (255, 255, 255, 40), r=20)
    w = (x1 - x0) * pct / maxpct * smooth(k)
    if w > 30: rect(d, x0, y, x0 + w, y + 70, col, r=20)
    text(d, x0, y - 40, label, 44, WHITE, anchor="lm", stroke=6)
    text(d, x1, y - 40, val, 56, col, anchor="rm", stroke=8)

def price_row(d, y, name, old, new, k):
    text(d, 180, y - 45, name, 50, WHITE, anchor="lm", stroke=6)
    text(d, 180, y + 40, old, 60, GREY, anchor="lm", stroke=6)
    rect(d, 175, y + 36, 175 + 230 * smooth(k), y + 46, RED)
    text(d, W - 180, y + 30, new, 100 * clamp(pop(k)) + 1, YELLOW, anchor="rm", stroke=12)

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "NEW ELECTRIC CAR DEALS", 54, WHITE, k=clamp(pop(lt / 0.3)))
    k = clamp(pop(lt / 0.35))
    if True:
        text(d, CX, 620, "-$10,000", 190 * k + 1, YELLOW, stroke=18)
        text(d, CX, 760, "off the sticker price", 46, GREY, stroke=6, name=SEMI)

def ov_deals(d, lt, t, s):
    pill(d, CX, 400, "KIA, UNTIL JAN 4, 2027", 54, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "niro")
    if a > 0:
        card(d, 130, 470, W - 130, 940)
        price_row(d, 570, "NIRO EV", "$39,700", "$29,700", clamp(a / 0.5))
    b = lt - wt(s, "big")
    if b > 0: price_row(d, 810, "EV9 (3 rows)", "$54,900", "$44,900", clamp(b / 0.5))
    if a > 0: text(d, CX, 980, "Prices before fees · source: Electrek, Kia offers", 32, GREY, stroke=6, name=SEMI)

def ov_why(d, lt, t, s):
    a = lt - wt(s, "federal")
    if a > 0: pill(d, CX, 420, "$7,500 TAX CREDIT ENDED SEP 2025", 50, ORANGE, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "six")
    if b > 0:
        text(d, CX, 640, "6.2%", 220 * clamp(pop(b / 0.35)) + 1, YELLOW, stroke=18)
        text(d, CX, 800, "of new car sales are electric", 46, WHITE, stroke=6, name=SEMI)
        text(d, CX, 870, "Source: Cox Automotive, October 2026", 32, GREY, stroke=6, name=SEMI)

def ov_reveal(d, lt, t, s):
    pill(d, CX, 400, "AVERAGE DISCOUNT", 56, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "six")
    if a > 0:
        text(d, CX, 540, "$6,375", 150 * clamp(pop(a / 0.35)) + 1, YELLOW, stroke=16)
        text(d, CX, 640, "per new electric car", 42, GREY, stroke=6, name=SEMI)
    b = lt - wt(s, "eleven")
    if b > 0: bar(d, 760, "ELECTRIC CARS", 11.3, 13, LIME, clamp(b / 0.6), "11.3%")
    c = lt - wt(s, "seven")
    if c > 0: bar(d, 900, "ALL NEW CARS", 6.8, 13, ORANGE, clamp(c / 0.6), "6.8%")
    if b > 0: text(d, CX, 1010, "of the price · Cox Automotive / KBB, Oct 2026", 32, GREY, stroke=6, name=SEMI)

def ov_catch(d, lt, t, s):
    pill(d, CX, 400, "THE CATCH", 64, RED, fg=WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "last")
    if a > 0: pill(d, CX, 520, "SAME $10,000 OFF · NOV 2025", 50, YELLOW, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "sales")
    if b > 0:
        k = clamp(pop(b / 0.35))
        card(d, 140, 590, W - 140, 930)
        text(d, CX, 660, "KIA EV6 + EV9 SALES", 46, WHITE, stroke=6)
        text(d, CX - 210, 780, "3,042", 96 * k + 1, GREY, stroke=10)
        text(d, CX, 780, "→", 80 * k + 1, WHITE, stroke=8)
        text(d, CX + 210, 780, "1,521", 96 * k + 1, RED, stroke=10)
        text(d, CX, 870, "Nov 2024 vs Nov 2025 · Kia US sales", 34, GREY, stroke=6, name=SEMI)
    c = lt - wt(s, "half")
    if c > 0: text(d, CX, 1000, "-50%", 120 * clamp(pop(c / 0.3)) + 1, RED, stroke=14)

def ov_ending(d, lt, t, s):
    pill(d, CX, 400, "YOUR CALL", 60, WHITE, k=clamp(pop(lt / 0.3)))
    k1 = clamp(pop((lt - wt(s, "switch")) / 0.3))
    if k1 > 0.02: pill(d, CX, 580, "BUY NOW", 80, LIME, k=k1)
    k2 = clamp(pop((lt - wt(s, "switch") - 0.4) / 0.3))
    if k2 > 0.02: pill(d, CX, 740, "STILL WAIT", 80, ORANGE, k=k2)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
