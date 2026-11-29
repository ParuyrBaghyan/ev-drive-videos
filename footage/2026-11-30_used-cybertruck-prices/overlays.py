# Overlays for "Tesla Killed the Cybertruck. Now Used Ones Cost More" (runs inside tools/render_footage.py globals).
CX = W / 2
GREY = (210, 214, 230)

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def ov_hook(d, lt, t, s):
    pill(d, CX, 400, "PRODUCTION ENDING", 58, RED, fg=WHITE, k=clamp(pop(lt / 0.3)))
    text(d, CX, 580, "USED PRICES", 130 * clamp(pop(lt / 0.35)), WHITE, stroke=16)
    text(d, CX, 730, "GOING UP?", 150 * clamp(pop((lt - 0.25) / 0.35)), YELLOW, stroke=16)

def ov_winddown(d, lt, t, s):
    pill(d, CX, 400, "NOV 6: \"WIND DOWN\"", 58, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "sells")
    if a > 0: pill(d, CX, 560, "ONLY TRIM LEFT: CYBERBEAST", 50, LIME, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "about")
    if b > 0:
        k = clamp(pop(b / 0.3))
        text(d, CX, 740, "$114,990", 150 * k, YELLOW, stroke=16)
        text(d, CX, 860, "new, from Tesla", 40, GREY, stroke=6, name="Inter-SemiBold.otf")

def ov_index(d, lt, t, s):
    pill(d, CX, 400, "USED CYBERTRUCK, 30 DAYS", 50, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "rose")
    if a > 0:
        k = clamp(pop(a / 0.3))
        text(d, CX, 590, "+9.8%", 170 * k, GREEN, stroke=16)
    b = lt - wt(s, "while")
    if b > 0:
        k = clamp(pop(b / 0.3))
        pill(d, CX, 790, "WHOLE USED MARKET  -1.4%", 50, RED, fg=WHITE, k=k)
        text(d, CX, 900, "Source: CarGurus price index, Nov 2026", 32, GREY, stroke=6, name="Inter-SemiBold.otf")

def ov_listing(d, lt, t, s):
    pill(d, CX, 400, "NEW JERSEY DEALER LISTING", 50, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "over")
    if a > 0:
        text(d, CX, 570, "$150,790", 150 * clamp(pop(a / 0.3)), YELLOW, stroke=16)
        text(d, CX, 680, "2026 Cyberbeast, 4,493 miles (asking)", 36, GREY, stroke=6, name="Inter-SemiBold.otf")
    b = lt - wt(s, "that")
    if b > 0:
        k = clamp(pop(b / 0.3))
        card(d, 140, 770, W - 140, 990)
        text(d, CX, 830, "NEW FROM TESLA  $114,990", 48 * k + 1, WHITE, stroke=6)
        text(d, CX, 925, "+$35,800", 90 * k + 1, RED, stroke=10)

def ov_catch(d, lt, t, s):
    pill(d, CX, 400, "THE CATCH", 64, ORANGE, k=clamp(pop(lt / 0.3)))
    text(d, CX, 560, "ASKING, NOT SOLD", 96 * clamp(pop((lt - 0.3) / 0.35)), WHITE, stroke=16)
    a = lt - wt(s, "many")
    if a > 0:
        pill(d, CX, 740, "MANY USED: ~$70,000", 60, LIME, k=clamp(pop(a / 0.3)))
        text(d, CX, 850, "e.g. 2025 AWD, 22,495 mi: $68,619", 34, GREY, stroke=6, name="Inter-SemiBold.otf")

def ov_ending(d, lt, t, s):
    pill(d, CX, 400, "YOUR CALL", 60, WHITE, k=clamp(pop(lt / 0.3)))
    k1 = clamp(pop((lt - wt(s, "collector")) / 0.3))
    if k1 > 0.02: pill(d, CX, 580, "COLLECTOR CAR?", 72, YELLOW, k=k1)
    k2 = clamp(pop((lt - wt(s, "bubble")) / 0.3))
    if k2 > 0.02: pill(d, CX, 730, "BUBBLE?", 72, RED, fg=WHITE, k=k2)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
