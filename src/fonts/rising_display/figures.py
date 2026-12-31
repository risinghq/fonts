"""The figures. They share one advance, so columns of numbers line up."""

from fonts.geometry import (
    EAST,
    NORTH,
    SOUTH,
    WEST,
    Contour,
    bar,
    half_turn,
    polygon,
    stroke,
)
from fonts.rising_display.hard_letters import draw_two, outer, outer_clockwise
from fonts.rising_display.style import CAP_HEIGHT, Style, bowl, glyph
from fonts.typeface import Drawing, Spacing


def figure_width(style: Style) -> float:
    return style.cap_width * 0.97


def tabular(style: Style, contours: list[Contour]) -> Drawing:
    return Drawing(contours, spacing=Spacing(width=style.cap_width * 1.08))


@glyph("zero", "0")
def draw_zero(style: Style) -> Drawing:
    width = figure_width(style)
    return tabular(style, bowl(style, width, CAP_HEIGHT, style.cap_stem * 0.98, style.cap_hair))


@glyph("one", "1")
def draw_one(style: Style) -> Drawing:
    left, stem, hair = style.cap_stem * 0.72, style.cap_stem, style.cap_hair
    flag = polygon(
        (0, CAP_HEIGHT * 0.84 - hair),
        (left, CAP_HEIGHT - hair * 1.05),
        (left + stem / 2, CAP_HEIGHT - hair * 1.05),
        (left + stem / 2, CAP_HEIGHT),
        (left, CAP_HEIGHT),
        (0, CAP_HEIGHT * 0.84),
    )
    return tabular(style, [bar(left, 0, left + stem, CAP_HEIGHT), flag])


@glyph("two", "2")
def draw_tabular_two(style: Style) -> Drawing:
    return tabular(style, list(draw_two(style).contours))


@glyph("three", "3")
def draw_three(style: Style) -> Drawing:
    width, stem, hair = figure_width(style), style.cap_stem, style.cap_hair
    overshoot, waist = style.recipe.overshoot, CAP_HEIGHT * 0.52
    half = hair * 0.44
    upper = stroke(
        outer_clockwise(width * 0.03, CAP_HEIGHT * 0.68, NORTH, stem * 0.94),
        outer_clockwise(width * 0.49, CAP_HEIGHT + overshoot, EAST, hair),
        outer_clockwise(width * 0.97, CAP_HEIGHT * 0.745, SOUTH, stem * 0.97),
        outer_clockwise(width * 0.55, waist - half, WEST, hair * 0.88, straight=True),
        outer_clockwise(width * 0.34, waist - half, WEST, hair * 0.88),
    )
    lower = stroke(
        outer_clockwise(width * 0.34, waist + half, EAST, hair * 0.88, straight=True),
        outer_clockwise(width * 0.55, waist + half, EAST, hair * 0.88),
        outer_clockwise(width, CAP_HEIGHT * 0.27, SOUTH, stem),
        outer_clockwise(width * 0.49, -overshoot, WEST, hair),
        outer_clockwise(0, CAP_HEIGHT * 0.32, NORTH, stem * 0.94),
    )
    return tabular(style, [upper, lower])


@glyph("four", "4")
def draw_four(style: Style) -> Drawing:
    width, stem, hair = figure_width(style) * 1.04, style.cap_stem, style.cap_hair
    right, bottom = width * 0.86, CAP_HEIGHT * 0.17
    shelf, peak = bottom + hair, right - stem * 1.22

    slope = (CAP_HEIGHT - shelf) / peak
    slash, post_left = stem * 0.8, right - stem
    outside = polygon(
        (0, bottom), (right, bottom), (right, CAP_HEIGHT), (peak, CAP_HEIGHT), (0, shelf)
    )
    counter = polygon(
        (slash, shelf), (post_left, shelf), (post_left, shelf + (post_left - slash) * slope)
    )
    post = bar(post_left, 0, right, CAP_HEIGHT / 2)
    return tabular(style, [outside, counter.cut_out(), bar(0, bottom, width, shelf), post])


@glyph("five", "5")
def draw_five(style: Style) -> Drawing:
    width, stem, hair = figure_width(style), style.cap_stem, style.cap_hair
    left = width * 0.05
    belly = stroke(
        outer_clockwise(left + stem * 0.5, CAP_HEIGHT * 0.52, 52, hair * 0.7),
        outer_clockwise(width * 0.56, CAP_HEIGHT * 0.65, EAST, hair),
        outer_clockwise(width, CAP_HEIGHT * 0.36, SOUTH, stem, straight=True),
        outer_clockwise(width, CAP_HEIGHT * 0.29, SOUTH, stem),
        outer_clockwise(width * 0.49, -style.recipe.overshoot, WEST, hair),
        outer_clockwise(0, CAP_HEIGHT * 0.31, NORTH, stem * 0.94),
    )
    return tabular(
        style,
        [
            belly,
            bar(left, CAP_HEIGHT * 0.42, left + stem * 0.88, CAP_HEIGHT),
            bar(left, CAP_HEIGHT - hair, width * 0.94, CAP_HEIGHT),
        ],
    )


def six(style: Style) -> list[Contour]:
    width, stem, hair = figure_width(style), style.cap_stem, style.cap_hair
    overshoot = style.recipe.overshoot
    back = stroke(
        outer(width * 0.97, CAP_HEIGHT * 0.7, NORTH, stem * 0.94),
        outer(width * 0.51, CAP_HEIGHT + overshoot, WEST, hair),
        outer(0, CAP_HEIGHT * 0.67, SOUTH, stem, straight=True),
        outer(0, CAP_HEIGHT * 0.31, SOUTH, stem),
        outer(width / 2, -overshoot, EAST, hair),
        outer(width, CAP_HEIGHT * 0.29, NORTH, stem, straight=True),
        outer(width, CAP_HEIGHT * 0.35, NORTH, stem),
        outer(width * 0.56, CAP_HEIGHT * 0.62, WEST, hair * 0.9),
        outer(stem * 0.5, CAP_HEIGHT * 0.5, 232, hair * 0.6),
    )
    return [back]


@glyph("six", "6")
def draw_six(style: Style) -> Drawing:
    return tabular(style, six(style))


@glyph("seven", "7")
def draw_seven(style: Style) -> Drawing:
    width, stem, hair = figure_width(style) * 0.96, style.cap_stem, style.cap_hair
    slash = polygon(
        (width * 0.16, 0),
        (width * 0.16 + stem * 1.04, 0),
        (width, CAP_HEIGHT - hair),
        (width, CAP_HEIGHT - hair * 0.5),
        (width - stem * 1.04, CAP_HEIGHT - hair * 0.5),
    )
    return tabular(style, [slash, bar(0, CAP_HEIGHT - hair, width, CAP_HEIGHT)])


@glyph("eight", "8")
def draw_eight(style: Style) -> Drawing:
    width, stem, hair = figure_width(style), style.cap_stem, style.cap_hair
    waist, half = CAP_HEIGHT * 0.52, hair * 0.42
    overshoot = style.recipe.overshoot

    lower = bowl(style, width, waist + half - overshoot, stem * 0.97, hair * 0.92)
    inset, lift = width * 0.03, waist - half + overshoot
    upper = bowl(style, width - 2 * inset, CAP_HEIGHT - lift, stem * 0.93, hair * 0.92)
    return tabular(
        style,
        [*lower, *(part.map(lambda place: (place[0] + inset, place[1] + lift)) for part in upper)],
    )


@glyph("nine", "9")
def draw_nine(style: Style) -> Drawing:
    centre = figure_width(style) / 2, CAP_HEIGHT / 2
    return tabular(style, [half_turn(contour, centre) for contour in six(style)])
