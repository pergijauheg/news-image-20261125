"""Draw THE WEDNESDAY GLOBE — one-page newspaper of world news,
Wednesday 25 November 2026. Deterministic: Pillow only, no network,
no randomness, no timestamps. Run: python3 draw.py -> entry.png."""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (17, 17, 17)
RED = (176, 30, 30)
BLUE = (27, 58, 107)
GREY = (107, 107, 107)
PANEL = (255, 255, 255)
PANEL2 = (239, 233, 216)
LIGHTRED = (246, 226, 222)
LIGHTBLUE = (222, 231, 244)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, lines, f, color=INK, leading=None):
    if leading is None:
        leading = f.size + 4
    for ln in lines:
        d.text((x, y), ln, font=f, fill=color)
        y += leading
    return y


def panel(d, x, y, w, h, fill=PANEL, outline=INK, width=2):
    d.rectangle([x, y, x + w, y + h], fill=fill, outline=outline, width=width)


def kicker(d, x, y, label, color=RED, size=15):
    f = font(SANS_B, size)
    d.text((x, y), label, font=f, fill=color)
    return y + size + 6


def headline(d, x, y, text, max_w, size=22, color=INK):
    f = font(SERIF_B, size)
    lines = wrap(d, text, f, max_w)
    return text_block(d, x, y, lines, f, color, leading=size + 3)


def deck(d, x, y, text, max_w, size=14):
    f = font(SANS, size)
    lines = wrap(d, text, f, max_w)
    return text_block(d, x, y, lines, f, INK, leading=size + 5)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    f_title = font(SERIF_B, 64)
    title = "THE WEDNESDAY GLOBE"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 18), title, font=f_title, fill=INK)
    d.rectangle([28, 92, 996, 96], fill=INK)
    d.rectangle([28, 99, 996, 101], fill=RED)
    f_date = font(SANS_B, 17)
    date = "Wednesday, 25 November 2026  •  THE WORLD'S NEWS IN ONE PAGE"
    dw = d.textlength(date, font=f_date)
    d.text(((W - dw) / 2, 108), date, font=f_date, fill=INK)

    # ---- Lead row: tariffs (left) + space (right) ----
    y0 = 138
    lh = 246
    # Tariffs panel
    panel(d, 28, y0, 596, lh, fill=LIGHTRED)
    y = y0 + 12
    y = kicker(d, 44, y, "TRADE  •  LEAD STORY", RED, 16)
    y = headline(d, 44, y, "US proposes new tariffs on 14 trading partners", 560, 33)
    y = deck(d, 44, y + 4,
             "A Section 301 probe targets China, the EU, India and Japan. "
             "Nothing takes effect before a hearing on 25 January.",
             560, 15)
    # bar chart
    bx, by = 44, y0 + 170
    bars = [("CHINA", "20%", 20, RED), ("EU", "15%", 15, BLUE),
            ("JAPAN", "15%", 15, BLUE)]
    x = bx
    for name, pct, val, col in bars:
        bh = int(val * 2.5)  # 50 / 38 px
        d.rectangle([x, by + 52 - bh, x + 62, by + 52], fill=col)
        f_pct = font(SANS_B, 15)
        d.text((x, by + 52 - bh - 20), pct, font=f_pct, fill=INK)
        f_nm = font(SANS_B, 12)
        d.text((x + 2, by + 56), name, font=f_nm, fill=INK)
        x += 88
    f_cap = font(SANS, 13)
    d.text((330, by + 8), "Headline tariff rates\nproposed on 25 Nov", font=f_cap, fill=INK)

    # Space panel
    panel(d, 640, y0, 356, lh, fill=LIGHTBLUE)
    y = y0 + 12
    y = kicker(d, 656, y, "SPACE", BLUE, 16)
    y = headline(d, 656, y, "China launches Shenzhou-24", 324, 27)
    y = deck(d, 656, y + 4,
             "First foreign astronaut aboard Tiangong: Pakistan's "
             "Muhammad Zeeshan Ali, with two Chinese crew.",
             324, 14)
    # rocket + orbit graphic (clear of the deck text, which ends above y 300)
    cx, cy = 830, 348
    # orbit ring first, behind everything
    d.ellipse([cx - 105, cy - 26, cx + 105, cy + 26], outline=BLUE, width=3)
    # small planet on the ring, left side
    d.ellipse([cx - 102, cy - 10, cx - 82, cy + 10], fill=BLUE)
    # stars, kept inside the graphic zone only
    for sx, sy in [(690, 320), (720, 362), (950, 312), (965, 358),
                   (700, 352), (930, 360)]:
        d.ellipse([sx, sy, sx + 5, sy + 5], fill=BLUE)
    # vertical rocket, centred on the ring
    d.polygon([(cx - 11, cy - 34), (cx, cy - 52), (cx + 11, cy - 34)],
              fill=RED)  # nose cone
    d.rectangle([cx - 11, cy - 34, cx + 11, cy + 8], fill=INK)  # body
    d.ellipse([cx - 5, cy - 22, cx + 5, cy - 12], fill=PAPER)  # window
    d.polygon([(cx - 11, cy + 8), (cx - 22, cy + 20), (cx - 11, cy + 14)],
              fill=RED)  # left fin
    d.polygon([(cx + 11, cy + 8), (cx + 22, cy + 20), (cx + 11, cy + 14)],
              fill=RED)  # right fin
    d.polygon([(cx - 6, cy + 8), (cx, cy + 26), (cx + 6, cy + 8)],
              fill=(255, 170, 0))  # flame

    # ---- Markets strip ----
    my = 396
    d.rectangle([28, my, 996, my + 44], fill=BLUE)
    f_m = font(SANS_B, 19)
    d.text((44, my + 11), "MARKETS", font=f_m, fill=(255, 255, 255))
    f_m2 = font(SANS_B, 19)
    d.text((190, my + 11), "S&P 500  -2.2%      Nasdaq  -3.2%", font=f_m2,
           fill=(255, 210, 120))
    f_m3 = font(SANS, 15)
    d.text((640, my + 13), "Wall St slides on AI, inflation, tariff fears",
           font=f_m3, fill=(255, 255, 255))

    # ---- Middle row: 3 panels ----
    y1 = 452
    mh = 196
    pw = 308
    xs = [28, 358, 688]
    # Cairo fire
    panel(d, xs[0], y1, pw, mh)
    y = y1 + 10
    y = kicker(d, xs[0] + 14, y, "DISASTER  •  CAIRO", RED, 14)
    y = headline(d, xs[0] + 14, y, "Fuel tanker fire kills at least 30 on Cairo ring road",
                 pw - 28, 20)
    y = deck(d, xs[0] + 14, y + 3,
             "About 25 injured and 27 vehicles burned after a tanker "
             "overturned and caught fire.", pw - 28, 13)
    # flame
    fx, fy = xs[0] + 150, y1 + 158
    d.polygon([(fx - 26, fy + 22), (fx - 6, fy - 18), (fx + 4, fy + 2),
               (fx + 14, fy - 12), (fx + 28, fy + 22)], fill=(230, 90, 20))
    d.polygon([(fx - 10, fy + 22), (fx, fy + 2), (fx + 10, fy + 22)],
              fill=(255, 200, 40))
    # Riyadh / Houthis
    panel(d, xs[1], y1, pw, mh)
    y = y1 + 10
    y = kicker(d, xs[1] + 14, y, "CONFLICT  •  RIYADH", RED, 14)
    y = headline(d, xs[1] + 14, y, "Houthis strike Riyadh tower; 11 hurt",
                 pw - 28, 20)
    y = deck(d, xs[1] + 14, y + 3,
             "The PIF tower is hit again. Houthis also claim an attack "
             "on the Ras Tanura refinery.", pw - 28, 13)
    # tower graphic
    tx = xs[1] + 150
    d.rectangle([tx - 16, y1 + 138, tx + 16, y1 + 186], fill=BLUE)
    for wy in range(y1 + 144, y1 + 184, 10):
        d.rectangle([tx - 10, wy, tx + 10, wy + 4], fill=(255, 210, 120))
    d.polygon([(tx - 26, y1 + 138), (tx, y1 + 118), (tx + 26, y1 + 138)],
              fill=RED)
    # Poland
    panel(d, xs[2], y1, pw, mh)
    y = y1 + 10
    y = kicker(d, xs[2] + 14, y, "EUROPE  •  POLAND", BLUE, 14)
    y = headline(d, xs[2] + 14, y, "Poland to set up no-fly zone on Ukraine border",
                 pw - 28, 20)
    y = deck(d, xs[2] + 14, y + 3,
             "After Russian airspace incursions, Polish forces could "
             "shoot down intruding aircraft.", pw - 28, 13)
    # no-fly symbol: circle + slash over a plane shape
    px, py = xs[2] + 150, y1 + 160
    d.ellipse([px - 26, py - 26, px + 26, py + 26], outline=RED, width=4)
    d.line([px - 19, py + 19, px + 19, py - 19], fill=RED, width=4)
    d.polygon([(px - 14, py - 2), (px + 12, py - 2), (px + 18, py + 2),
               (px - 14, py + 2)], fill=INK)

    # ---- Row 2: 4 panels ----
    y2 = 660
    rh = 128
    pw2 = 232
    xs2 = [28, 268, 508, 748]
    stories2 = [
        ("COURTS  •  ISRAEL", RED,
         "Judges urge dropping key Netanyahu bribery case",
         "Case 4000: conviction chances low, judges say."),
        ("GULF  •  IRAN", RED,
         "Iran says four tankers hit mines near Hormuz",
         "Tehran's claim. US tells citizens to leave Iran."),
        ("WAR  •  SUDAN", RED,
         "RSF drone attacks kill 19 in Blue Nile",
         "Strikes hit homes, power and a dam in Damazin."),
        ("TECH  •  USA", BLUE,
         "Huawei convicted on 10 of 12 counts",
         "Bank fraud, sanctions and trade-secret theft."),
    ]
    for (kick, col, head, dk), x in zip(stories2, xs2):
        panel(d, x, y2, pw2, rh, fill=PANEL2)
        y = y2 + 8
        y = kicker(d, x + 12, y, kick, col, 12)
        y = headline(d, x + 12, y, head, pw2 - 24, 16)
        deck(d, x + 12, y + 2, dk, pw2 - 24, 12)

    # ---- Row 3: 3 panels ----
    y3 = 800
    rh3 = 96
    pw3 = 308
    stories3 = [
        ("CHINA", BLUE, "Shanghai party chief Chen Jining investigated",
         "Graft probe hits a Politburo member."),
        ("VENEZUELA", RED, "Venezuela discloses $237.5bn public debt",
         "One of history's biggest restructurings looms."),
        ("HEALTH", RED, "DR Congo Ebola cases pass 12,000",
         "Worst outbreak on record."),
    ]
    for (kick, col, head, dk), x in zip(stories3, xs):
        panel(d, x, y3, pw3, rh3, fill=PANEL)
        y = y3 + 8
        y = kicker(d, x + 14, y, kick, col, 12)
        y = headline(d, x + 14, y, head, pw3 - 28, 16)
        deck(d, x + 14, y + 2, dk, pw3 - 28, 12)

    # ---- In brief footer ----
    y4 = 904
    d.rectangle([28, y4, 996, y4 + 88], fill=INK)
    f_b = font(SANS_B, 14)
    d.text((44, y4 + 7), "IN BRIEF  —  WEDNESDAY 25 NOVEMBER 2026",
           font=f_b, fill=(255, 210, 120))
    f_bi = font(SANS, 11)
    brief_left = [
        "• Bangladesh garment wage up 36% to 17,000 taka",
        "• Malaysia to return 6,803 refugees to Myanmar",
        "• Ukraine needs €115bn in external financing for 2027",
        "• Leaked data: at least 490,334 Russian soldiers died",
        "• Colombia rescues all hostages in Cartagena siege",
    ]
    brief_right = [
        "• Miners trapped in flooded Indonesian gold mine",
        "• US Army detonates lead-azide stockpile in Iowa",
        "• North Korea expels Swiss diplomat from Pyongyang",
        "• FCC approves SpaceX plan for one million satellites",
        "• Solomon Islands signs security treaty with Australia",
    ]
    yy = y4 + 28
    for ln in brief_left:
        d.text((44, yy), ln, font=f_bi, fill=(255, 255, 255))
        yy += 12
    yy = y4 + 28
    for ln in brief_right:
        d.text((540, yy), ln, font=f_bi, fill=(255, 255, 255))
        yy += 12

    # ---- Footer line ----
    f_ft = font(SANS, 11)
    foot = "THE WEDNESDAY GLOBE  •  Wednesday, 25 November 2026  •  All stories dated 25 November 2026"
    fw = d.textlength(foot, font=f_ft)
    d.text(((W - fw) / 2, 997), foot, font=f_ft, fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
