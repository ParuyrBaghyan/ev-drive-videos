# Overlays for the BYD Denza Z Racing Nurburgring record Short (runs inside tools/render_footage.py globals).
# Stock clips are generic roads, factories and traffic; no Denza, Porsche or Nurburgring footage is shown or implied.
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$%").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "NOT SOLD IN THE US", 60, RED, fg=WHITE)
    text(d, CX, 620, "1,582 HP", 220, YELLOW, stroke=18)
    text(d, CX, 770, "AND IT BEAT PORSCHE", 72, WHITE, stroke=10)

def ov_who(d, lt, t, s):
    a = lt - wt(s, "byd")
    if a > 0: pill(d, CX, 440, "MADE BY BYD", 76, WHITE, k=clamp(pop(a / 0.3)))
    a = lt - wt(s, "denza")
    if a > 0:
        pill(d, CX, 620, "DENZA Z RACING", 84, LIME, k=clamp(pop(a / 0.3)))
        text(d, CX, 745, "3 motors, 0 to 62 mph in 1.96 s (claimed)", 44, WHITE, stroke=8, name=SEMI)

def ov_lap(d, lt, t, s):
    pill(d, CX, 420, "NORDSCHLEIFE, GERMANY", 56, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "almost")
    if a > 0: pill(d, CX, 560, "12.9 MILES, 73 TURNS", 58, LIME, k=clamp(pop(a / 0.3)))
    a = lt - wt(s, "under")
    if a > 0:
        text(d, CX, 750, "6:50.964", 210, YELLOW, stroke=18)
        text(d, CX, 890, "4.6 SEC AHEAD OF PORSCHE", 60, WHITE, stroke=10)
        text(d, CX, 965, "production EV record, confirmed Dec 17, 2026", 40, GREY, stroke=6, name=SEMI)

def ov_half(d, lt, t, s):
    x0, full = 110, 860
    a = lt - wt(s, "last")
    if a > 0:
        text(d, CX, 440, "YANGWANG U9 XTREME, 2025", 50, WHITE, stroke=8)
        rect(d, x0, 490, x0 + full * smooth(a / 0.6), 590, ORANGE, r=20, ol=INK)
        if a > 0.5: text(d, CX, 540, "~3,000 HP    6:59.157", 56, INK, stroke=0)
    a = lt - wt(s, "this")
    if a > 0:
        text(d, CX, 680, "DENZA Z RACING", 50, WHITE, stroke=8)
        rect(d, x0, 730, x0 + full * 0.53 * smooth(a / 0.6), 830, LIME, r=20, ol=INK)
        if a > 0.5: text(d, x0 + full * 0.265, 780, "1,582 HP", 56, INK, stroke=0)
    a = lt - wt(s, "8")
    if a > 0: pill(d, CX, 935, "8 SECONDS FASTER", 72, YELLOW, k=clamp(pop(a / 0.3)))

def ov_catch(d, lt, t, s):
    a = lt - wt(s, "track")
    if a > 0: pill(d, CX, 430, "TRACK VERSION", 70, WHITE, k=clamp(pop(a / 0.3)))
    a = lt - wt(s, "roll")
    if a > 0: pill(d, CX, 575, "+ ROLL CAGE", 70, ORANGE, k=clamp(pop(a / 0.3)))
    a = lt - wt(s, "costs")
    if a > 0:
        text(d, CX, 770, "$176,000", 190, YELLOW, stroke=18)
        text(d, CX, 900, "1,180,000 yuan in China", 50, WHITE, stroke=8, name=SEMI)

def ov_senate(d, lt, t, s):
    a = lt - wt(s, "senate")
    if a > 0: pill(d, CX, 430, "SENATE VOTE, DEC 16", 62, WHITE, k=clamp(pop(a / 0.3)))
    a = lt - wt(s, "until")
    if a > 0:
        text(d, CX, 640, "2042", 250, RED, stroke=18)
        text(d, CX, 790, "AT THE EARLIEST", 60, WHITE, stroke=9)
    a = lt - wt(s, "still")
    if a > 0: pill(d, CX, 920, "NOT LAW YET (DEC 18)", 60, YELLOW, k=clamp(pop(a / 0.3)))

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "LET AMERICANS BUY IT?", 60, YELLOW, k=clamp(pop(lt / 0.3)))
    for word, y, lab, col in (("yes", 620, "YES", LIME), ("no", 810, "NO", RED)):
        a = lt - wt(s, word)
        if a > 0: pill(d, CX, y, lab, 110, col, fg=INK if col == LIME else WHITE, k=clamp(pop(a / 0.3)))
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1530, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
