# Overlays for "BYD Is Losing Buyers in China. So Where Are Its Cars Going?" (runs inside tools/render_footage.py globals).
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
    k = clamp(pop(lt / 0.35))
    pill(d, CX, 420, "BYD · CHINA'S EV GIANT", 52, WHITE, k=k)
    a = lt - wt(s, "half")
    if a < 0:
        text(d, CX, 600, "LOSING", 170 * k + 1, WHITE, stroke=16)
        text(d, CX, 760, "CHINA?", 190 * k + 1, YELLOW, stroke=16)
    else:
        card(d, 110, 500, W - 110, 990)
        text(d, CX, 660, "500,170", 170 * clamp(pop(a / 0.35)) + 1, YELLOW, stroke=14)
        text(d, CX, 790, "cars sold in ONE month", 54, WHITE, stroke=6)
        text(d, CX, 890, "November 2026 · company data", 40, GREY, stroke=6, name=SEMI)

def ov_home(d, lt, t, s):
    pill(d, CX, 420, "SALES IN CHINA", 56, RED, fg=WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "down")
    if a > 0:
        card(d, 110, 500, W - 110, 990)
        text(d, CX, 670, "−25%", 220 * clamp(pop(a / 0.35)) + 1, RED, stroke=16)
        text(d, CX, 830, "Jan–Nov 2026 vs 2025", 50, WHITE, stroke=6, name=SEMI)
        text(d, CX, 910, "2.44 million cars sold at home", 42, GREY, stroke=6, name=SEMI)

def ov_abroad(d, lt, t, s):
    pill(d, CX, 400, "SOLD OUTSIDE CHINA · NOVEMBER", 50, LIME, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "two")
    if a > 0:
        card(d, 110, 470, W - 110, 990)
        bar(d, 600, "NOV 2024", 30977, 172834, GREY, clamp(a / 0.8), "30,977")
    b = lt - wt(s, "one")
    if b > 0:
        bar(d, 760, "NOV 2026", 172834, 172834, LIME, clamp(b / 1.0), "172,834")
        text(d, CX, 900, "5.6x in two years", 64 * clamp(pop((b - 0.6) / 0.3)) + 1, YELLOW, stroke=8)
        text(d, CX, 960, "Source: BYD via CnEVPost", 34, GREY, stroke=6, name=SEMI)

def ov_share(d, lt, t, s):
    k = clamp(pop(lt / 0.35))
    card(d, 110, 400, W - 110, 1000)
    text(d, CX, 500, "41%", 160 * k + 1, LIME, stroke=14)
    text(d, CX, 600, "of BYD's cars now sold abroad (Jan–Nov)", 40, WHITE, stroke=6, name=SEMI)
    a = lt - wt(s, "goal")
    if a > 0:
        pill(d, CX, 665, "2026 OVERSEAS GOAL", 42, WHITE, k=clamp(pop(a / 0.3)))
        bar(d, 790, "START OF YEAR", 1.3, 1.8, GREY, clamp((lt - wt(s, "three")) / 0.6), "1.3M")
    b = lt - wt(s, "eight")
    if b > 0:
        bar(d, 912, "RAISED IN NOVEMBER", 1.8, 1.8, YELLOW, clamp(b / 0.6), "1.8M")

def ov_factories(d, lt, t, s):
    pill(d, CX, 420, "BUILDING CARS ABROAD", 54, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "brazil")
    if a > 0: pill(d, CX, 540, "BRAZIL: PLANT ONLINE", 58, LIME, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "hungary")
    if b > 0: pill(d, CX, 650, "HUNGARY: NEXT", 58, YELLOW, k=clamp(pop(b / 0.3)))
    c = lt - wt(s, "brutal")
    if c > 0:
        card(d, 110, 730, W - 110, 990)
        text(d, CX, 820, "PRICE WAR AT HOME", 60 * clamp(pop(c / 0.3)) + 1, RED, stroke=8)
        text(d, CX, 920, "Q1 2026 profit: −55%", 58, WHITE, stroke=6)

def ov_ending(d, lt, t, s):
    pill(d, CX, 400, "YOUR CALL", 60, WHITE, k=clamp(pop(lt / 0.3)))
    pill(d, CX, 600, "YES, I'D BUY ONE", 66, LIME, k=clamp(pop((lt - wt(s, "would")) / 0.3)))
    k2 = clamp(pop((lt - wt(s, "would") - 0.4) / 0.3))
    if k2 > 0.02: pill(d, CX, 760, "NO WAY", 66, ORANGE, k=k2)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
