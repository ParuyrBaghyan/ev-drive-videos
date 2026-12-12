# Overlays for "A Tesla Robotaxi, a Doll and a Milk Crate. What's Going On?" (runs inside tools/render_footage.py globals).
# No footage of the actual Cybercab video is shown: the stock clips are generic streets and roads.
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$%").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "TESLA CYBERCAB TEST?", 54, WHITE, k=1.0)
    text(d, CX, 610, "18 SEC", 230, YELLOW, stroke=16)
    text(d, CX, 760, "OF VIDEO", 70, WHITE, stroke=9)
    a = lt - wt(s, "doll")
    if a > 0:
        pill(d, CX, 900, "A DOLL ON A MILK CRATE", 56, RED, fg=WHITE, k=clamp(pop(a / 0.3)))

def ov_phoenix(d, lt, t, s):
    pill(d, CX, 420, "PHOENIX, ARIZONA", 56, YELLOW, k=clamp(pop(lt / 0.3)))
    text(d, CX, 500, "posted on X by a Tesla fan, Dec 2026", 38, GREY, stroke=6, name=SEMI)
    a = lt - wt(s, "testing")
    if a > 0:
        card(d, 120, 560, W - 120, 760)
        text(d, CX, 620, "FAN'S CLAIM:", 44, GREY, stroke=6, name=SEMI)
        text(d, CX, 700, "STOPS FOR KIDS?", 80 * clamp(pop(a / 0.35)) + 1, WHITE, stroke=10)
    b = lt - wt(s, "hasn")
    if b > 0:
        pill(d, CX, 880, "TESLA: NO EXPLANATION", 56, RED, fg=WHITE, k=clamp(pop(b / 0.3)))

def ov_waymo(d, lt, t, s):
    pill(d, CX, 420, "WAYMO'S WAY", 58, LIME, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "hundred")
    if a > 0:
        card(d, 100, 490, W - 100, 980)
        text(d, CX, 600, "113 ACRES", 130 * clamp(pop(a / 0.35)) + 1, LIME, stroke=12)
        text(d, CX, 690, "private closed test track", 42, WHITE, stroke=6, name=SEMI)
    b = lt - wt(s, "forty")
    if b > 0:
        text(d, CX, 810, "40,000+", 130 * clamp(pop(b / 0.35)) + 1, YELLOW, stroke=12)
        text(d, CX, 900, "structured test scenarios", 42, WHITE, stroke=6, name=SEMI)
    if a > 0: text(d, CX, 950, "Source: Waymo, 2020", 30, GREY, stroke=5, name=SEMI)

def ov_twist(d, lt, t, s):
    pill(d, CX, 420, "THE TWIST", 58, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "twenty")
    if a > 0:
        text(d, CX, 580, "2022", 200 * clamp(pop(a / 0.35)) + 1, WHITE, stroke=14)
    b = lt - wt(s, "mannequins")
    if b > 0:
        pill(d, CX, 730, "CRITIC'S AD: CHILD MANNEQUIN TEST", 46, ORANGE, k=clamp(pop(b / 0.3)))
    c = lt - wt(s, "called")
    if c > 0:
        card(d, 110, 800, W - 110, 990)
        text(d, CX, 860, "TESLA'S LETTER:", 40, GREY, stroke=6, name=SEMI)
        text(d, CX, 935, "\"LIKELY FRAUDULENT\"", 72 * clamp(pop(c / 0.35)) + 1, RED, stroke=10)

def ov_musk(d, lt, t, s):
    pill(d, CX, 420, "MUSK, DEC 3 MEETING", 54, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "zero")
    if a > 0:
        text(d, CX, 620, "0", 260 * clamp(pop(a / 0.35)) + 1, GREEN, stroke=16)
        text(d, CX, 780, "INJURIES SO FAR", 72, WHITE, stroke=9)
        text(d, CX, 850, "(Tesla's own claim)", 38, GREY, stroke=6, name=SEMI)
    b = lt - wt(s, "arizona")
    if b > 0:
        pill(d, CX, 950, "NEXT: ARIZONA", 56, LIME, k=clamp(pop(b / 0.3)))

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "YOUR CALL", 58, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "smart")
    if a > 0: pill(d, CX, 620, "SMART & CHEAP?", 70, GREEN, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "not")
    if b > 0: pill(d, CX, 800, "NOT ENOUGH?", 70, RED, fg=WHITE, k=clamp(pop(b / 0.3)))
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
