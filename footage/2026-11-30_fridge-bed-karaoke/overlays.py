# Overlays for "Why Chinese EVs Come With Fridges, Beds and Karaoke" (runs inside tools/render_footage.py globals).
CX = W / 2
GREY = (210, 214, 230)
BLUE = (120, 200, 255)

def wt(s, word, n=0):
    hits = [w["s"] for se in s["sentences"] for w in se["words"] if w["w"].lower().strip(",.?!:'$").startswith(word.lower())]
    return (hits[min(n, len(hits) - 1)] if hits else s["start"]) - s["vs"]

def ov_hook(d, lt, t, s):
    pill(d, CX, 400, "MADE FOR CHINA", 58, YELLOW, k=clamp(pop(lt / 0.3)))
    text(d, CX, 580, "A FRIDGE", 150 * clamp(pop(lt / 0.35)), WHITE, stroke=16)
    text(d, CX, 730, "SELLS CARS?", 130 * clamp(pop((lt - 0.25) / 0.35)), YELLOW, stroke=16)
    a = lt - wt(s, "real")
    if a > 0: pill(d, CX, 900, "A REAL SALES PITCH", 54, WHITE, k=clamp(pop(a / 0.3)))

def ov_liauto(d, lt, t, s):
    pill(d, CX, 400, "LI AUTO FAMILY SUVs", 56, WHITE, k=clamp(pop(lt / 0.3)))
    items = [("fridge", "1  FRIDGE", BLUE), ("screen", "2  BIG REAR SCREEN", WHITE), ("sofa", "3  SOFA-LIKE SEATS", YELLOW)]
    for i, (w, label, col) in enumerate(items):
        k = clamp(pop((lt - wt(s, w)) / 0.3))
        if k > 0.02: pill(d, CX, 560 + i * 140, label, 60, col, k=k)

def ov_icecream(d, lt, t, s):
    pill(d, CX, 400, "LI AUTO PRODUCT MANAGER", 46, WHITE, k=clamp(pop(lt / 0.3)))
    a = lt - wt(s, "ice")
    if a > 0:
        k = clamp(pop(a / 0.3))
        text(d, CX, 590, "ICE CREAM", 140 * k, BLUE, stroke=16)
        text(d, CX, 720, "WON'T MELT", 120 * k, WHITE, stroke=14)
    b = lt - wt(s, "drive")
    if b > 0:
        text(d, CX, 860, "Tang Jing, interview with 36Kr (2024)", 32, GREY, stroke=6, name="Inter-SemiBold.otf")

def ov_bed(d, lt, t, s):
    a = lt - wt(s, "xpeng")
    if a >= -0.2: pill(d, CX, 400, "XPENG G9", 60, WHITE, k=clamp(pop((a + 0.2) / 0.3)))
    b = lt - wt(s, "double")
    if b > 0:
        text(d, CX, 560, "DOUBLE BED", 130 * clamp(pop(b / 0.3)), YELLOW, stroke=16)
        text(d, CX, 660, "seats fold flat + air mattress kit", 34, GREY, stroke=6, name="Inter-SemiBold.otf")
    c = lt - wt(s, "volkswagen")
    if c > 0:
        k = clamp(pop(c / 0.3))
        pill(d, CX, 820, "EVEN VW'S JETTA M6", 56, LIME, k=k)
        if lt - wt(s, "folds") > 0:
            pill(d, CX, 950, "FOLDS INTO A BED", 52, WHITE, k=clamp(pop((lt - wt(s, "folds")) / 0.3)))

def ov_passe(d, lt, t, s):
    a = lt - wt(s, "bloomberg")
    pill(d, CX, 400, "BLOOMBERG, MARCH 2024", 48, WHITE, k=clamp(pop(lt / 0.3)))
    if a > 0:
        k = clamp(pop(a / 0.3))
        text(d, CX, 560, "FRIDGES", 110 * k, BLUE, stroke=14)
        text(d, CX, 670, "+ KARAOKE", 110 * clamp(pop((lt - wt(s, "karaoke")) / 0.3)), YELLOW, stroke=14)
    b = lt - wt(s, "old")
    if b > 0: pill(d, CX, 800, "= \"PASSÉ\"", 64, RED, fg=WHITE, k=clamp(pop(b / 0.3)))
    c = lt - wt(s, "comfort")
    if c > 0: pill(d, CX, 940, "COMFORT > HORSEPOWER", 54, LIME, k=clamp(pop(c / 0.3)))

def ov_ending(d, lt, t, s):
    pill(d, CX, 400, "YOU PICK ONE", 60, WHITE, k=clamp(pop(lt / 0.3)))
    for i, (w, label, col) in enumerate([("fridge", "FRIDGE?", BLUE), ("bed", "BED?", YELLOW), ("karaoke", "KARAOKE?", LIME)]):
        k = clamp(pop((lt - wt(s, w)) / 0.3))
        if k > 0.02: pill(d, CX, 560 + i * 140, label, 72, col, k=k)
    e = lt - wt(s, "follow")
    if e > 0: pill(d, CX, 1560, "FOLLOW EV DRIVE", 44, WHITE, k=clamp(pop(e / 0.3)))

OV.update({k[3:]: v for k, v in list(globals().items()) if k.startswith("ov_") and callable(v)})
