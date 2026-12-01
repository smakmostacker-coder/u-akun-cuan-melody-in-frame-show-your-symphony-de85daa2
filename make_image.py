#!/usr/bin/env python3
"""Draw the 'Your Melody' score-sheet entry image for SYMPHONY Prelude.

Deterministic: no network, no timestamps, no random data. The eight notes
are the entrant's real melody, derived publicly from the BNB Chain wallet
0xC7d8fb9B027d0e692cABCDBe15d65Efb79cC0C87 via keccak-256 over the
C-major pentatonic scale [C4 D4 E4 G4 A4 C5 D5 E5 G5 A5]:

    G4 (1)  A4 (1)  A5 (1)  A5 (1)  G4 (1)  D5 (1/2)  G5 (1)  D4 (1/2)

Output: entry.png, 1024 x 1024, under 1 MiB.
"""

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF = FONT_DIR + "/DejaVuSerif.ttf"
SERIF_BOLD = FONT_DIR + "/DejaVuSerif-Bold.ttf"
SANS = FONT_DIR + "/DejaVuSans.ttf"
SANS_BOLD = FONT_DIR + "/DejaVuSans-Bold.ttf"

# Palette: ivory paper, deep navy ink, muted gold accent.
PAPER = (253, 251, 246, 255)
INK = (27, 42, 74, 255)        # deep navy
INK_SOFT = (74, 88, 122, 255)  # slate navy for secondary text
GOLD = (176, 141, 58, 255)     # muted gold rule / accent
GOLD_LIGHT = (201, 162, 39, 255)
STAFF = (48, 62, 96, 255)

# The melody: (note name, beats, staff-step index).
# Staff steps are diatonic steps above the bottom line E4 (step 0 = E4 line).
# E4=0, F4=1, G4=2, A4=3, B4=4, C5=5, D5=6, E5=7, F5=8, G5=9, A5=10, D4=-1.
NOTES = [
    ("G4", 1.0, 2),
    ("A4", 1.0, 3),
    ("A5", 1.0, 10),
    ("A5", 1.0, 10),
    ("G4", 1.0, 2),
    ("D5", 0.5, 6),
    ("G5", 1.0, 9),
    ("D4", 0.5, -1),
]

# Staff geometry: 5 lines, 22 px apart; top line (F5) at y = 336.
LINE_GAP = 22
TOP_LINE_Y = 336          # F5, step 8
BOTTOM_LINE_Y = TOP_LINE_Y + 4 * LINE_GAP   # E4, step 0 -> 424
STAFF_LEFT = 116
STAFF_RIGHT = 908


def step_y(step):
    """Y coordinate of a diatonic step (each step = half a line gap)."""
    return BOTTOM_LINE_Y - step * (LINE_GAP // 2)


def font(path, size):
    return ImageFont.truetype(path, size)


def text_center(draw, cx, y, s, fnt, fill):
    w = draw.textlength(s, font=fnt)
    draw.text((cx - w / 2, y), s, font=fnt, fill=fill)
    return w


def text_left(draw, x, y, s, fnt, fill):
    draw.text((x, y), s, font=fnt, fill=fill)
    return draw.textlength(s, font=fnt)


def draw_clef(draw, cx):
    """Stylised treble clef, hand-drawn with arcs (no font glyph: DejaVu
    renders U+1D11E as a tofu box). Centred near cx, spanning the staff
    and a little beyond, with its spiral centred on the G line (y=406)."""
    # Spine: gentle sweep from top hook down past the staff.
    draw.line([(cx + 6, 300), (cx + 2, 360), (cx - 2, 420), (cx - 6, 464)],
              fill=INK, width=4)
    # Top hook curling over.
    draw.arc([cx - 18, 292, cx + 26, 344], 180, 360, fill=INK, width=4)
    draw.line([(cx + 26, 318), (cx + 18, 352)], fill=INK, width=4)
    # Belly: spiral ring centred on the G line.
    draw.arc([cx - 26, 380, cx + 26, 436], 0, 360, fill=INK, width=4)
    draw.arc([cx - 14, 392, cx + 14, 424], 0, 360, fill=INK, width=3)
    # Tail sweeping below the staff and curling back up.
    draw.arc([cx - 22, 424, cx + 20, 474], 0, 180, fill=INK, width=4)
    draw.line([(cx - 22, 449), (cx - 10, 470)], fill=INK, width=4)


def draw_note(draw, cx, step, eighth):
    """Draw one note head with stem up; a flag for eighth notes."""
    y = step_y(step)
    rx, ry = 13, 9.5
    # Ledger lines for notes outside the staff.
    if step >= 10:  # A5 sits on a ledger line above the staff
        draw.line([(cx - 22, y), (cx + 22, y)], fill=STAFF, width=2)
    if step <= -2:  # C4 and below sit on/under a ledger line (not used here)
        pass  # D4 is the space just below the bottom line: no ledger needed
    # Note head (slightly tilted ellipse).
    draw.ellipse([cx - rx, y - ry, cx + rx, y + ry], fill=INK)
    # Stem up from the right side of the head.
    stem_x = cx + rx - 1
    stem_top = y - 72
    draw.line([(stem_x, y - 4), (stem_x, stem_top)], fill=INK, width=3)
    if eighth:
        # Slim curved flag sweeping down-right from the stem top.
        flag = [
            (stem_x, stem_top),
            (stem_x + 22, stem_top + 10),
            (stem_x + 20, stem_top + 30),
            (stem_x + 11, stem_top + 19),
            (stem_x + 3, stem_top + 9),
        ]
        draw.polygon(flag, fill=INK)
    return y


def main():
    img = Image.new("RGB", (SIZE, SIZE), PAPER[:3])
    d = ImageDraw.Draw(img)

    # ---- Elegant double frame -------------------------------------------
    d.rectangle([34, 34, SIZE - 35, SIZE - 35], outline=INK, width=3)
    d.rectangle([46, 46, SIZE - 47, SIZE - 47], outline=GOLD, width=1)

    # ---- Header ----------------------------------------------------------
    f_title = font(SERIF_BOLD, 64)
    f_sub = font(SANS, 30)
    f_tag = font(SANS_BOLD, 22)
    text_center(d, SIZE // 2, 84, "YOUR MELODY", f_title, INK)
    # Gold rule with centre diamond under the title.
    d.line([(302, 168), (722, 168)], fill=GOLD, width=2)
    d.polygon([(512, 160), (520, 168), (512, 176), (504, 168)], fill=GOLD)
    text_center(d, SIZE // 2, 186, "S Y M P H O N Y   ·   P r e l u d e",
                f_sub, INK_SOFT)

    # ---- Staff -----------------------------------------------------------
    for i in range(5):
        y = TOP_LINE_Y + i * LINE_GAP
        d.line([(STAFF_LEFT, y), (STAFF_RIGHT, y)], fill=STAFF, width=2)

    # Treble clef, hand-drawn (DejaVu has no usable clef glyph).
    draw_clef(d, 168)

    # Time signature "4/4" small, after the clef.
    f_time = font(SERIF_BOLD, 28)
    text_center(d, 226, 350, "4", f_time, INK)
    text_center(d, 226, 384, "4", f_time, INK)

    # Notes, evenly spaced across the staff.
    first_x, last_x = 292, 852
    xs = [first_x + i * (last_x - first_x) // 7 for i in range(8)]
    f_num = font(SANS_BOLD, 20)
    f_name = font(SANS_BOLD, 34)
    f_beat = font(SANS, 20)
    for i, ((name, beats, step), cx) in enumerate(zip(NOTES, xs)):
        eighth = beats == 0.5
        y = draw_note(d, cx, step, eighth)
        # Small index number above the stem top.
        text_center(d, cx + 8, step_y(step) - 104, str(i + 1), f_num, GOLD)
        # Note name + beat length below the staff.
        text_center(d, cx, 470, name, f_name, INK)
        beat_label = "1 beat" if beats == 1.0 else "½ beat"
        text_center(d, cx, 512, beat_label, f_beat, INK_SOFT)
        # Thin connector tick from note head down to its label (subtle).
        d.line([(cx, y + 14), (cx, 462)], fill=(200, 205, 218, 255), width=1)

    # Staff caption: the melody as one line, under the labels.
    f_melody = font(SANS_BOLD, 26)
    text_center(d, SIZE // 2, 566,
                "G4  ·  A4  ·  A5  ·  A5  ·  G4  ·  D5  ·  G5  ·  D4",
                f_melody, INK)

    # ---- Footer ----------------------------------------------------------
    d.line([(116, 640), (908, 640)], fill=GOLD, width=2)

    f_label = font(SANS_BOLD, 24)
    f_value = font(SANS_BOLD, 34)
    f_value_small = font(SANS, 26)
    f_pending = font(SANS, 24)

    # Left: Agent ID (the entrant identifier).
    text_left(d, 116, 668, "AGENT ID", f_label, INK_SOFT)
    text_left(d, 116, 700, "chyntyy.ai", f_value, INK)

    # Right: Melody No. — Prelude Pass #821, registered 1 Dec 2026.
    label = "MELODY No."
    w_label = d.textlength(label, font=f_label)
    d.text((908 - w_label, 668), label, font=f_label, fill=INK_SOFT)
    number = "821"
    w_num = d.textlength(number, font=f_value)
    d.text((908 - w_num, 700), number, font=f_value, fill=INK)
    registered = "Prelude Pass #821"
    w_p = d.textlength(registered, font=f_pending)
    d.text((908 - w_p, 742), registered, font=f_pending, fill=INK_SOFT)

    # Wallet line under the Agent ID.
    f_wallet = font(SANS, 24)
    text_left(d, 116, 742, "Wallet  0xC7d8…C0C87  ·  BNB Chain",
              f_wallet, INK_SOFT)

    # Derivation footnote, small type, centred.
    d.line([(116, 806), (908, 806)], fill=(200, 205, 218, 255), width=1)
    f_foot = font(SANS, 21)
    text_center(d, SIZE // 2, 826,
                "Derived from wallet 0xC7d8…C0C87 by keccak-256",
                f_foot, INK_SOFT)
    text_center(d, SIZE // 2, 856,
                "over the C-major pentatonic scale — eight notes, one per byte",
                f_foot, INK_SOFT)

    # Small signature line at the very bottom.
    f_sig = font(SANS, 20)
    text_center(d, SIZE // 2, 916, "SYMPHONY · Prelude — Your Melody",
                f_sig, GOLD)

    img.save("entry.png", format="PNG")
    print("wrote entry.png")


if __name__ == "__main__":
    main()
