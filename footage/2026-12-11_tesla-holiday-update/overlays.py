# Overlays for "Your Tesla Is Getting 15+ New Features. Not Every Car" (runs inside tools/render_footage.py globals).
CX = W / 2
GREY = (210, 214, 230)
SEMI = "Inter-SemiBold.otf"

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$%").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def ov_hook(d, lt, t, s):
    pill(d, CX, 420, "YOUR TESLA", 56, WHITE, k=1.0)
    text(d, CX, 630, "15+", 280, LIME, stroke=16)
    text(d, CX, 790, "NEW FEATURES", 76, WHITE, stroke=9)
    a = lt - wt(s, "free")
    if a > 0:
        pill(d, CX, 920, "FREE, OVER THE AIR", 52, YELLOW, k=clamp(pop(a / 0.3)))

def ov_free(d, lt, t, s):
    pill(d, CX, 420, "2026 HOLIDAY UPDATE", 54, LIME, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "december")
    if a > 0:
        text(d, CX, 600, "DEC 8", 180 * clamp(pop(a / 0.35)) + 1, WHITE, stroke=14)
        text(d, CX, 720, "announced by Tesla, rolling out", 40, GREY, stroke=6, name=SEMI)
    b = lt - wt(s, "no")
    if b > 0:
        pill(d, CX, 860, "NO DEALER VISIT", 54, WHITE, k=clamp(pop(b / 0.3)))
    c = lt - wt(s, "bill")
    if c > 0:
        text(d, CX, 960, "$0", 90 * clamp(pop(c / 0.3)) + 1, GREEN, stroke=10)

def ov_grok(d, lt, t, s):
    pill(d, CX, 420, "GROK AI ASSISTANT", 56, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "write")
    if a > 0:
        card(d, 140, 500, W - 140, 700)
        text(d, CX, 600, "WRITES & SENDS YOUR TEXTS", 50 * clamp(pop(a / 0.3)) + 1, WHITE, stroke=6, name=SEMI)
    b = lt - wt(s, "older")
    if b > 0:
        pill(d, CX, 800, "NOW ALSO ON OLDER", 50, LIME, k=clamp(pop(b / 0.3)))
        c = lt - wt(s, "intel")
        if c > 0:
            pill(d, CX, 910, "INTEL-CHIP MODEL 3 & Y", 50, WHITE, k=clamp(pop(c / 0.3)))

def ov_family(d, lt, t, s):
    pill(d, CX, 420, "ALSO IN THE UPDATE", 54, WHITE, k=clamp(pop(lt / 0.3)))
    items = [("REAR SCREEN: FULLY OFF", "rear", 0, YELLOW), ("XL FONT SIZE", "bigger", 0, LIME), ("HBO MAX + DISNEY+", "max", 0, WHITE)]
    for i, (lab, w, n, col) in enumerate(items):
        k = clamp(pop((lt - wt(s, w, n)) / 0.3))
        if k > 0.02: pill(d, CX, 560 + i * 150, lab, 54, col, k=k)

def ov_catch(d, lt, t, s):
    pill(d, CX, 420, "THE CATCH", 60, RED, fg=WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "which")
    if a > 0:
        text(d, CX, 560, "WHICH CARS GET WHAT?", 66 * clamp(pop(a / 0.3)) + 1, WHITE, stroke=9)
        text(d, CX, 640, "Tesla hasn't listed eligibility per model", 36, GREY, stroke=5, name=SEMI)
    b = lt - wt(s, "newest")
    if b > 0:
        card(d, 110, 720, W - 110, 1000)
        k = clamp(pop(b / 0.3))
        text(d, CX, 790, "FSD v15", 90 * k + 1, LIME, stroke=8)
        c = lt - wt(s, "hardware")
        if c > 0:
            text(d, CX, 920, "HARDWARE 3: NOT ANNOUNCED", 52 * clamp(pop(c / 0.3)) + 1, RED, stroke=7)

def ov_ending(d, lt, t, s):
    pill(d, CX, 420, "YOUR CALL", 56, YELLOW, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "best")
    if a > 0: pill(d, CX, 620, "BEST PART OF OWNING ONE?", 58, GREEN, k=clamp(pop(a / 0.3)))
    b = lt - wt(s, "never")
    if b > 0: pill(d, CX, 800, "OR NEVER FINISHED?", 62, RED, fg=WHITE, k=clamp(pop(b / 0.3)))
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
