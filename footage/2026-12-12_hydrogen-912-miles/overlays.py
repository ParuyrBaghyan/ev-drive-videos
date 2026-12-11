# Overlays for "This Hyundai Drove 912 Miles on One Fill. There's a Problem" (runs inside tools/render_footage.py globals).
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$%").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def bar(d, y, label, val, vmax, col, k, shown):
    if k <= 0.02: return
    x0, x1 = 120, W - 120
    text(d, x0, y - 48, label, 44, WHITE, anchor="lm", stroke=7, name=SEMI)
    w = (x1 - x0) * (val / vmax) * smooth(k)
    rect(d, x0, y, x0 + max(w, 6), y + 70, col)
    if w > 300: text(d, x0 + w - 18, y + 35, shown, 52, INK, anchor="rm", stroke=0)
    else: text(d, x0 + max(w, 6) + 18, y + 35, shown, 52, col, anchor="lm", stroke=7)

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "ONE FILL-UP. ZERO STOPS", 54, WHITE, k=1.0)
    text(d, CX, 630, "912", 280, LIME, stroke=16)
    text(d, CX, 790, "MILES", 80, WHITE, stroke=9)
    a = lt - wt(s, "this")
    if a > 0:
        pill(d, CX, 920, "NEVER REFUELED", 52, YELLOW, k=clamp(pop(a / 0.3)))

def ov_nexo(d, lt, t, s):
    pill(d, CX, 420, "HYUNDAI NEXO  ·  HYDROGEN FUEL CELL", 48, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "crossed")
    if a > 0:
        text(d, CX, 600, "1,469 km", 170 * clamp(pop(a / 0.35)) + 1, LIME, stroke=14)
        text(d, CX, 740, "ACROSS JAPAN, NOV 4-6, 2026", 54, WHITE, stroke=9)
    b = lt - wt(s, "heavy")
    if b > 0:
        pill(d, CX, 860, "RAIN + STEEP CLIMBS", 50, ORANGE, k=clamp(pop(b / 0.3)))
        text(d, CX, 960, "Guinness World Records, announced Dec 9, 2026", 32, GREY, stroke=5, name=SEMI)

def ov_record(d, lt, t, s):
    pill(d, CX, 420, "LONGEST DRIVE ON ONE HYDROGEN FILL", 46, GREEN, k=clamp(pop(lt / 0.3)))
    card(d, 80, 490, W - 80, 1000)
    bar(d, 650, "TOYOTA MIRAI (2021)", 845, 912, ORANGE, clamp(pop((lt - wt(s, "toyota")) / 0.5)), "845 mi")
    bar(d, 860, "HYUNDAI NEXO (2026)", 912, 912, LIME, clamp(pop(lt / 0.5)), "912 mi")

def ov_rated(d, lt, t, s):
    pill(d, CX, 420, "OFFICIAL RANGE (KOREA)", 54, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "four")
    if a > 0:
        text(d, CX, 620, "~447", 240 * clamp(pop(a / 0.35)) + 1, YELLOW, stroke=16)
        text(d, CX, 780, "MILES (720 km)", 66, WHITE, stroke=9)
        text(d, CX, 880, "The record run went about twice as far. Hyundai gave no average speed.", 34, GREY, stroke=6, name=SEMI)

def ov_catch(d, lt, t, s):
    pill(d, CX, 420, "THE CATCH  ·  CALIFORNIA", 54, RED, fg=WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "fifty")
    p = lt - wt(s, "hydrogen", 1)
    if a > 0 and p < 0:
        text(d, CX, 610, "50", 250 * clamp(pop(a / 0.35)) + 1, ORANGE, stroke=16)
        text(d, CX, 760, "OPEN HYDROGEN STATIONS", 62, WHITE, stroke=9)
        b = lt - wt(s, "sixty")
        if b > 0: pill(d, CX, 880, "WORKING ~60% OF THE TIME", 50, YELLOW, k=clamp(pop(b / 0.3)))
    if p > 0:
        text(d, CX, 610, "$35", 250 * clamp(pop(p / 0.35)) + 1, RED, stroke=16)
        text(d, CX, 760, "PER KILOGRAM OF HYDROGEN", 60, WHITE, stroke=9)
        text(d, CX, 860, "(average, Q2 2025; was $14.95 in 2022)", 36, GREY, stroke=6, name=SEMI)
    if a > 0:
        text(d, CX, 970, "Source: California Energy Commission / CARB, 2025", 30, GREY, stroke=5, name=SEMI)

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "YOUR CALL", 54, YELLOW, k=clamp(pop(lt / 0.3)))
    pill(d, CX, 620, "HYDROGEN: 912 MI, FEW PUMPS", 54, LIME, k=clamp(pop((lt - 0.2) / 0.3)))
    k = clamp(pop((lt - wt(s, "battery")) / 0.3))
    if k > 0.02: pill(d, CX, 780, "BATTERY: CHARGE AT HOME", 54, ORANGE, k=k)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
