# Overlays for the Consumer Reports charging-network reliability Short (runs inside tools/render_footage.py globals).
# Stock clips show generic chargers and cars; no Tesla, Ionna or other network's station is shown or implied. Names in words only.
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(".?!:'$%,").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def src(d, y, s): text(d, CX, y, s, 38, GREY, stroke=6, name=SEMI)

def bar(d, y, label, pct, col, k, maxp=45):
    text(d, 170, y - 42, label, 44, WHITE, anchor="lm", name=SEMI)
    x1 = 170 + int(600 * pct / maxp * k) + 16
    rect(d, 170, y, x1, y + 64, col, r=16)
    text(d, x1 + 24, y + 32, f"{pct}%", 56, col, anchor="lm", stroke=8)

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "PUBLIC CHARGING STOPS", 58, WHITE)
    text(d, CX, 630, "1 IN 6", 250, RED, stroke=22)
    a = lt - wt(s, "goes")
    pill(d, CX, 850, "STILL GO WRONG", 70, YELLOW, k=clamp(pop(a / 0.3)) if a > 0 else 0)

def ov_study(d, lt, t, s):
    pill(d, CX, 420, "CONSUMER REPORTS", 64, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "12")
    if a > 0:
        text(d, CX, 620, "11,737", 200 * clamp(pop(a / 0.3), 0.3, 1.1), LIME, stroke=18)
        text(d, CX, 760, "CHARGING ATTEMPTS", 60, WHITE, stroke=8)
    b = lt - wt(s, "august")
    if b > 0:
        src(d, 870, "Members' reports, Feb 2024 \u2013 Aug 2026")

def ov_tesla(d, lt, t, s):
    if lt < sent(s, 1):
        pill(d, CX, 440, "THE FAVORITE", 70, WHITE)
        a = lt - wt(s, "tesla")
        if a > 0: text(d, CX, 640, "TESLA?", 180 * clamp(pop(a / 0.3), 0.3, 1.1), WHITE, stroke=18)
    else:
        pill(d, CX, 420, "TESLA SUPERCHARGERS", 60, WHITE)
        a = lt - wt(s, "7")
        if a > 0:
            text(d, CX, 640, "7%", 260 * clamp(pop(a / 0.3), 0.3, 1.1), ORANGE, stroke=22)
            src(d, 830, "of attempts had a problem (2026)")

def ov_winner(d, lt, t, s):
    pill(d, CX, 420, "THE WINNER", 76, LIME, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "network")
    if a > 0:
        card(d, 120, 510, 960, 1000)
        text(d, CX, 580, "IONNA", 110, WHITE)
        text(d, CX, 660, "built by 8 carmakers", 50, GREY, name=SEMI)
    b = lt - wt(s, "just")
    if b > 0:
        k = smooth(clamp(b / 0.7))
        bar(d, 790, "IONNA", 5, LIME, k, maxp=8)
        bar(d, 910, "TESLA", 7, ORANGE, k, maxp=8)

def ov_rest(d, lt, t, s):
    pill(d, CX, 420, "EVERYONE ELSE", 66, WHITE)
    card(d, 120, 500, 960, 1000)
    for i, (w, lab, p, col) in enumerate((("rivian", "RIVIAN", 13, YELLOW), ("electrify", "ELECTRIFY AMERICA", 20, ORANGE), ("blink", "BLINK", 41, RED))):
        a = lt - wt(s, w)
        if a > 0: bar(d, 600 + i * 135, lab, p, col, smooth(clamp(a / 0.7)))

def ov_better(d, lt, t, s):
    pill(d, CX, 420, "THE GOOD NEWS", 70, LIME, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "27")
    if a > 0:
        text(d, CX - 260, 650, "27%", 150 * clamp(pop(a / 0.3), 0.3, 1.1), RED, stroke=16)
    b = lt - wt(s, "16")
    if b > 0:
        text(d, CX, 650, "\u2192", 110, WHITE, stroke=10)
        text(d, CX + 260, 650, "16%", 150 * clamp(pop(b / 0.3), 0.3, 1.1), GREEN, stroke=16)
        src(d, 820, "all networks: first data vs 2026")

def ov_ending(d, lt, t, s):
    text(d, CX, 450, "WHO DO YOU TRUST?", 86, WHITE, stroke=12)
    a = lt - wt(s, "new")
    if a > 0: pill(d, CX, 640, "NEW NETWORK", 76, LIME, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "tesla")
    if b > 0: pill(d, CX, 820, "TESLA", 76, ORANGE, k=clamp(pop(b / 0.3)))
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1530, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
