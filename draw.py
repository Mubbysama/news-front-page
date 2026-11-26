"""Compose the THE WORLD front page for Tuesday 24 November 2026.

Build-time script (not part of the entry): draws a 1024x1024 newspaper
front page with PIL and saves it as entry.png inside the entry repo.
Deterministic: same input, same bytes.
"""

import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
OUT = Path(__file__).resolve().parent / "entry" / "entry.png"

W, H = 1024, 1024
MARGIN = 40
INK = (0, 0, 0)
GREY = (90, 90, 90)


def font(name, size):
    return ImageFont.truetype(str(FONT_DIR / name), size)


SERIF_BOLD = font("DejaVuSerif-Bold.ttf", 88)
SANS = font("DejaVuSans.ttf", 26)
SANS_BOLD = font("DejaVuSans-Bold.ttf", 42)
SANS_BOLD_SM = font("DejaVuSans-Bold.ttf", 23)
SANS_SM = font("DejaVuSans.ttf", 21)
SANS_XS = font("DejaVuSans.ttf", 18)
SANS_TINY = font("DejaVuSans.ttf", 17)
SANS_TINY_BOLD = font("DejaVuSans-Bold.ttf", 17)


def wrap(draw, text, fnt, width):
    """Wrap text to fit width, using the font's own measurements."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_centered(draw, lines, fnt, y, color=INK, leading=None):
    """Draw lines centered on the page; return the y after the last line."""
    if leading is None:
        leading = int(fnt.size * 1.25)
    for line in lines:
        w = draw.textlength(line, font=fnt)
        draw.text(((W - w) / 2, y), line, font=fnt, fill=color)
        y += leading
    return y


def draw_left(draw, lines, fnt, x, y, color=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.3)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, y, weight=3):
    draw.line([(MARGIN, y), (W - MARGIN, y)], fill=INK, width=weight)


def main():
    img = Image.new("RGB", (W, H), "white")
    draw = ImageDraw.Draw(img)

    y = 28
    # Masthead
    title = "THE WORLD"
    w = draw.textlength(title, font=SERIF_BOLD)
    draw.text(((W - w) / 2, y), title, font=SERIF_BOLD, fill=INK)
    y = 28 + 88 + 14
    rule(draw, y, 4)
    y += 14

    # Date line
    y = draw_centered(draw, ["Tuesday 24 November 2026"], SANS, y, color=GREY)
    y += 10
    rule(draw, y, 2)
    y += 18

    # Main headline
    head = "ICJ FINDS MYANMAR GUILTY OF GENOCIDE"
    head_lines = wrap(draw, head, SANS_BOLD, W - 2 * MARGIN)
    y = draw_centered(draw, head_lines, SANS_BOLD, y)
    y += 8

    # Main summary
    summary = (
        "The International Court of Justice ruled Myanmar committed genocide "
        "against the Rohingya, a verdict affirmed by 14 countries."
    )
    sum_lines = wrap(draw, summary, SANS_SM, W - 2 * MARGIN - 40)
    y = draw_centered(draw, sum_lines, SANS_SM, y, leading=28)
    y += 16
    rule(draw, y, 2)
    y += 20

    # Four secondary stories, two columns x two rows
    stories = [
        (
            "NATO VOWS SPACE DEFENCE",
            "NATO pledges defence against threats from orbit as Russia is "
            "reportedly readying a nuclear-armed satellite within 60 days.",
        ),
        (
            "COP31 CLIMATE TALKS COLLAPSE",
            "The Antalya summit ends after ~50 hours overtime, with 90+ nations "
            "rejecting a draft that never said \u201cfossil fuels\u201d.",
        ),
        (
            "\u201cEL CHAPO ISIDRO\u201d CAPTURED",
            "A US surveillance drone helped Mexico capture Fausto Isidro Meza "
            "Flores in Sinaloa.",
        ),
        (
            "UKRAINE SINKS RUSSIAN WARSHIP",
            "Naval drones sank the Russian corvette Merkury off Benghazi, Libya; "
            "Tripoli demanded Kyiv explain.",
        ),
    ]
    col_w = (W - 2 * MARGIN - 30) // 2
    col_x = [MARGIN, MARGIN + col_w + 30]
    row_y = [y, y + 205]
    for i, (headline, body) in enumerate(stories):
        x = col_x[i % 2]
        ry = row_y[i // 2]
        h_lines = wrap(draw, headline, SANS_BOLD_SM, col_w)
        ry = draw_left(draw, h_lines, SANS_BOLD_SM, x, ry, leading=29)
        ry += 4
        b_lines = wrap(draw, body, SANS_XS, col_w)
        draw_left(draw, b_lines, SANS_XS, x, ry, leading=24)

    y = row_y[1] + 205
    rule(draw, y, 2)
    y += 14

    # Briefly strip
    brief = (
        "BRIEFLY:  South Korea scrambles jets as Russian warplanes enter its air "
        "defence zone  \u00b7  Nvidia reinstates Jensen Huang as CEO  \u00b7  "
        "Magnitude 5.4 earthquake in Nepal  \u00b7  360,000+ displaced in Yemen "
        "since August  \u00b7  Car bomb at the Meta government HQ in Villavicencio, "
        "Colombia."
    )
    b_lines = wrap(draw, brief, SANS_TINY, W - 2 * MARGIN)
    draw_left(draw, b_lines, SANS_TINY, MARGIN, y, leading=24)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT, "JPEG", quality=92)
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
