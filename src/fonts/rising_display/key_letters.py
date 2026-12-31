"""The six letters that settle the character: n, o, v, H, O and A."""

from fonts.geometry import EAST, NORTH, SOUTH, Contour, Joint, Point, bar, polygon, stroke
from fonts.rising_display.style import CAP_HEIGHT, Style, bowl, glyph, rising_stem
from fonts.typeface import Drawing, Spacing


@glyph(".notdef")
def draw_missing(style: Style) -> Drawing:
    frame = bar(0, 0, 420, CAP_HEIGHT)
    return Drawing([frame, bar(60, 60, 360, CAP_HEIGHT - 60).cut_out()])


@glyph("space", " ")
def draw_space(style: Style) -> Drawing:
    return Drawing(spacing=Spacing(width=style.width * 0.42))


def wedge(width: float, height: float, thickness: float, point: float) -> list[Point]:
    """A `v`: two even strokes that meet in a flat point on the baseline."""
    middle = width / 2
    run = middle - point / 2
    notch = height - (middle - thickness) * height / run
    return [
        (0, height),
        (middle - point / 2, 0),
        (middle + point / 2, 0),
        (width, height),
        (width - thickness, height),
        (middle, notch),
        (thickness, height),
    ]


def arch(style: Style, left: float, width: float, foot_climb: float = 0) -> Contour:
    """The shoulder and the right stem of n, for a letter whose left stem is at `left`."""
    stem, right = left + style.stem, left + width
    top = style.x_height + style.recipe.overshoot
    turn = style.recipe.turn

    counter_right = right - style.stem
    counter_top = top - style.hair
    counter_middle = (stem + counter_right) / 2
    crown = right - (width - style.stem * 0.55) / 2 * turn
    shoulder = top - style.x_height / 2 * turn

    return stroke(
        Joint(
            (stem - 20, style.x_height * 0.8 - 38),
            (stem, counter_top - style.x_height * 0.2),
            left_heading=62,
            right_heading=NORTH,
        ),
        Joint((crown, top), (counter_middle, counter_top), EAST, EAST),
        Joint(
            (right, shoulder),
            (counter_right, counter_top - style.x_height * 0.2),
            SOUTH,
            SOUTH,
            straight=True,
        ),
        Joint((right, foot_climb), (counter_right, 0), SOUTH, SOUTH),
    )


@glyph("n", "n")
def draw_n(style: Style) -> Drawing:
    stem = rising_stem(style, 0, style.stem, style.x_height)
    return Drawing([stem, arch(style, 0, style.width)])


@glyph("o", "o")
def draw_o(style: Style) -> Drawing:
    width = style.width * 1.04
    return Drawing(bowl(style, width, style.x_height, style.stem * 1.02, style.hair))


@glyph("v", "v")
def draw_v(style: Style) -> Drawing:
    width, thickness = style.width * 1.08, style.stem * 1.08
    return Drawing([polygon(*wedge(width, style.x_height, thickness, style.stem * 1.05))])


@glyph("H", "H")
def draw_capital_h(style: Style) -> Drawing:
    stem, right = style.cap_stem, style.cap_width
    middle, half = CAP_HEIGHT * 0.51, style.cap_hair / 2
    return Drawing(
        [
            bar(0, 0, stem, CAP_HEIGHT),
            bar(right - stem, 0, right, CAP_HEIGHT),
            bar(stem / 2, middle - half, right - stem / 2, middle + half),
        ]
    )


@glyph("O", "O")
def draw_capital_o(style: Style) -> Drawing:
    width = style.cap_width * 1.06
    return Drawing(bowl(style, width, CAP_HEIGHT, style.cap_stem * 1.02, style.cap_hair))


@glyph("A", "A")
def draw_capital_a(style: Style) -> Drawing:
    width, thickness, point = style.cap_width * 1.14, style.cap_stem * 1.04, style.cap_stem * 1.15
    legs = [(x, CAP_HEIGHT - y) for x, y in wedge(width, CAP_HEIGHT, thickness, point)]

    bottom = CAP_HEIGHT * 0.15
    top = bottom + style.cap_hair * 0.85
    inset = thickness / 2 + top * (width - point) / 2 / CAP_HEIGHT
    return Drawing([polygon(*legs), bar(inset, bottom, width - inset, top)])
