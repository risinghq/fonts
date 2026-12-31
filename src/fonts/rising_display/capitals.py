"""The rest of the capitals. Their stems end level; only the lowercase is cut."""

from fonts.geometry import (
    EAST,
    NORTH,
    SOUTH,
    WEST,
    Contour,
    bar,
    diagonal,
    polygon,
    stroke,
)
from fonts.rising_display.hard_letters import outer, outer_clockwise
from fonts.rising_display.key_letters import draw_capital_o, wedge
from fonts.rising_display.style import CAP_HEIGHT, Style, glyph
from fonts.typeface import Drawing


def post(style: Style) -> Contour:
    return bar(0, 0, style.cap_stem, CAP_HEIGHT)


def lobe(style: Style, right: float, bottom: float, top: float) -> Contour:
    """The closed side of B, D and P, from the stem and back to it."""
    stem, hair = style.cap_stem, style.cap_hair
    turn = (top - bottom) / 2 * style.recipe.turn
    start = right - min(stem * 1.12, right - stem * 0.6)
    return stroke(
        outer_clockwise(stem / 2, top, EAST, hair, straight=True),
        outer_clockwise(start, top, EAST, hair),
        outer_clockwise(right, top - turn, SOUTH, stem, straight=True),
        outer_clockwise(right, bottom + turn, SOUTH, stem),
        outer_clockwise(start, bottom, WEST, hair, straight=True),
        outer_clockwise(stem / 2, bottom, WEST, hair),
    )


@glyph("B", "B")
def draw_b(style: Style) -> Drawing:
    right, waist, half = style.cap_width, CAP_HEIGHT * 0.52, style.cap_hair * 0.44
    upper = lobe(style, right * 0.97, waist - half, CAP_HEIGHT)
    return Drawing([post(style), upper, lobe(style, right * 1.01, 0, waist + half)])


@glyph("D", "D")
def draw_d(style: Style) -> Drawing:
    return Drawing([post(style), lobe(style, style.cap_width * 1.02, 0, CAP_HEIGHT)])


@glyph("P", "P")
def draw_p(style: Style) -> Drawing:
    return Drawing([post(style), lobe(style, style.cap_width, CAP_HEIGHT * 0.34, CAP_HEIGHT)])


def open_bowl(style: Style, width: float, lower_end: float) -> Contour:
    overshoot, stem, hair = style.recipe.overshoot, style.cap_stem, style.cap_hair
    return stroke(
        outer(width, CAP_HEIGHT * 0.66, NORTH, stem * 0.97),
        outer(width * 0.51, CAP_HEIGHT + overshoot, WEST, hair),
        outer(0, CAP_HEIGHT * 0.67, SOUTH, stem, straight=True),
        outer(0, CAP_HEIGHT * 0.33, SOUTH, stem),
        outer(width * 0.51, -overshoot, EAST, hair),
        outer(width, lower_end, NORTH, stem * 0.97),
    )


@glyph("C", "C")
def draw_c(style: Style) -> Drawing:
    return Drawing([open_bowl(style, style.cap_width * 1.02, CAP_HEIGHT * 0.34)])


@glyph("G", "G")
def draw_g(style: Style) -> Drawing:
    width, stem, hair = style.cap_width * 1.03, style.cap_stem, style.cap_hair
    shelf = CAP_HEIGHT * 0.51
    return Drawing(
        [
            open_bowl(style, width, CAP_HEIGHT * 0.32),
            bar(width - stem * 0.97, CAP_HEIGHT * 0.31, width, shelf),
            bar(width * 0.52, shelf - hair * 0.88, width, shelf),
        ]
    )


@glyph("E", "E")
def draw_e(style: Style) -> Drawing:
    right, hair, middle = style.cap_width * 0.86, style.cap_hair, CAP_HEIGHT * 0.51
    return Drawing(
        [
            post(style),
            bar(0, 0, right, hair),
            bar(0, middle - hair / 2, right * 0.94, middle + hair / 2),
            bar(0, CAP_HEIGHT - hair, right, CAP_HEIGHT),
        ]
    )


@glyph("F", "F")
def draw_f(style: Style) -> Drawing:
    right, hair, middle = style.cap_width * 0.84, style.cap_hair, CAP_HEIGHT * 0.47
    return Drawing(
        [
            post(style),
            bar(0, middle - hair / 2, right * 0.94, middle + hair / 2),
            bar(0, CAP_HEIGHT - hair, right, CAP_HEIGHT),
        ]
    )


@glyph("I", "I")
def draw_i(style: Style) -> Drawing:
    return Drawing([post(style)])


@glyph("J", "J")
def draw_j(style: Style) -> Drawing:
    right, stem = style.cap_width * 0.88, style.cap_stem
    turn = CAP_HEIGHT * 0.3
    return Drawing(
        [
            stroke(
                outer_clockwise(right, CAP_HEIGHT, SOUTH, stem, straight=True),
                outer_clockwise(right, turn, SOUTH, stem),
                outer_clockwise(right * 0.49, -style.recipe.overshoot, WEST, style.cap_hair),
                outer_clockwise(0, CAP_HEIGHT * 0.32, NORTH, stem * 0.95),
            )
        ]
    )


@glyph("K", "K")
def draw_k(style: Style) -> Drawing:
    stem, right = style.cap_stem, style.cap_width * 1.08
    arm = diagonal((stem * 0.51, CAP_HEIGHT * 0.13), (right - stem * 0.6, CAP_HEIGHT), stem * 0.9)
    leg = diagonal((right - stem * 0.54, 0), (stem * 1.34, CAP_HEIGHT * 0.6), stem)
    return Drawing([post(style), arm, leg])


@glyph("L", "L")
def draw_l(style: Style) -> Drawing:
    return Drawing([post(style), bar(0, 0, style.cap_width * 0.82, style.cap_hair)])


@glyph("M", "M")
def draw_m(style: Style) -> Drawing:
    width, stem = style.cap_width * 1.32, style.cap_stem * 0.98
    foot, point = CAP_HEIGHT * 0.1, stem * 0.8
    slope = (CAP_HEIGHT - foot) / ((width - point) / 2)
    notch = CAP_HEIGHT - slope * (width / 2 - stem * 1.02)
    middle = polygon(
        (0, CAP_HEIGHT),
        ((width - point) / 2, foot),
        ((width + point) / 2, foot),
        (width, CAP_HEIGHT),
        (width - stem * 1.02, CAP_HEIGHT),
        (width / 2, notch),
        (stem * 1.02, CAP_HEIGHT),
    )
    return Drawing([bar(0, 0, stem, CAP_HEIGHT), bar(width - stem, 0, width, CAP_HEIGHT), middle])


@glyph("N", "N")
def draw_n(style: Style) -> Drawing:
    width, stem = style.cap_width * 1.04, style.cap_stem
    slash = polygon(
        (0, CAP_HEIGHT), (stem * 1.02, CAP_HEIGHT), (width, 0), (width - stem * 1.02, 0)
    )
    return Drawing([post(style), slash, bar(width - stem, 0, width, CAP_HEIGHT)])


@glyph("Q", "Q")
def draw_q(style: Style) -> Drawing:
    right, stem = style.cap_width * 1.06, style.cap_stem
    tail = polygon(
        (right * 0.6, CAP_HEIGHT * 0.12),
        (right * 0.6 + stem * 0.9, CAP_HEIGHT * 0.12),
        (right + stem * 0.22, -CAP_HEIGHT * 0.07),
        (right + stem * 0.22 - stem * 0.98, -CAP_HEIGHT * 0.07),
    )
    return Drawing([*draw_capital_o(style).contours, tail])


@glyph("T", "T")
def draw_t(style: Style) -> Drawing:
    width, stem = style.cap_width * 0.98, style.cap_stem
    left = (width - stem) / 2
    roof = bar(0, CAP_HEIGHT - style.cap_hair, width, CAP_HEIGHT)
    return Drawing([bar(left, 0, left + stem, CAP_HEIGHT), roof])


@glyph("U", "U")
def draw_u(style: Style) -> Drawing:
    right, stem, turn = style.cap_width * 1.02, style.cap_stem, CAP_HEIGHT * 0.31
    return Drawing(
        [
            stroke(
                outer(0, CAP_HEIGHT, SOUTH, stem, straight=True),
                outer(0, turn, SOUTH, stem),
                outer(right / 2, -style.recipe.overshoot, EAST, style.cap_hair),
                outer(right, turn, NORTH, stem, straight=True),
                outer(right, CAP_HEIGHT, NORTH, stem),
            )
        ]
    )


@glyph("V", "V")
def draw_v(style: Style) -> Drawing:
    width, thickness, point = style.cap_width * 1.12, style.cap_stem * 1.04, style.cap_stem * 1.08
    return Drawing([polygon(*wedge(width, CAP_HEIGHT, thickness, point))])


@glyph("W", "W")
def draw_w(style: Style) -> Drawing:
    span, thickness, point = style.cap_width, style.cap_stem * 0.94, style.cap_stem * 0.98
    first = polygon(*wedge(span, CAP_HEIGHT, thickness, point))
    step = span - thickness
    return Drawing([first, first.map(lambda place: (place[0] + step, place[1]))])


@glyph("X", "X")
def draw_x(style: Style) -> Drawing:
    width, inset = style.cap_width * 1.14, style.cap_stem * 0.56
    return Drawing(
        [
            diagonal((inset, 0), (width - inset, CAP_HEIGHT), style.cap_stem * 0.94),
            diagonal((width - inset, 0), (inset, CAP_HEIGHT), style.cap_stem),
        ]
    )


@glyph("Y", "Y")
def draw_y(style: Style) -> Drawing:
    width, stem, fork = style.cap_width * 1.1, style.cap_stem, CAP_HEIGHT * 0.36
    branches = [(x, fork + y) for x, y in wedge(width, CAP_HEIGHT - fork, stem * 1.06, stem)]
    return Drawing([polygon(*branches), bar((width - stem) / 2, 0, (width + stem) / 2, fork + 20)])


@glyph("Z", "Z")
def draw_z(style: Style) -> Drawing:
    width, stem, hair = style.cap_width * 0.96, style.cap_stem, style.cap_hair
    inset = stem * 0.6
    slash = diagonal(
        (inset, hair / 2), (width - inset, CAP_HEIGHT - hair / 2), style.cap_stem * 0.94
    )
    return Drawing([bar(0, 0, width, hair), slash, bar(0, CAP_HEIGHT - hair, width, CAP_HEIGHT)])
