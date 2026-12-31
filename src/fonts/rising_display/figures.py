"""The figures whose open ends are cut level."""

from fonts.geometry import EAST, SOUTH, WEST, Contour, bar, half_turn, ring, stroke
from fonts.rising_display.style import BOTTOM, LEVEL, glyph
from fonts.rising_sans.capitals import TOP
from fonts.rising_sans.figures import figure_width, tabular
from fonts.rising_sans.style import CAP_HEIGHT, Style, outer, outer_clockwise
from fonts.typeface import Drawing


def end(style: Style) -> float:
    return style.cap_stem * 0.93


@glyph("two")
def draw_two(style: Style) -> Drawing:
    width = figure_width(style) * 0.98
    neck = style.cap_stem * 0.92
    return tabular(
        style,
        [
            stroke(
                outer_clockwise(style.at(10, 0), CAP_HEIGHT * 0.67, 84, end(style), cut=LEVEL),
                outer_clockwise(width * 0.5, TOP, EAST, style.cap_hair),
                outer_clockwise(width * 0.975, CAP_HEIGHT * 0.71, SOUTH, style.cap_stem),
                outer_clockwise(width * 0.76, CAP_HEIGHT * 0.41, 226, neck, straight=True),
                outer_clockwise(style.cap_stem * 1.34, style.cap_hair * 0.55, 226, neck, cut=0),
            ),
            bar(0, 0, width, style.cap_hair),
        ],
    )


@glyph("three")
def draw_three(style: Style) -> Drawing:
    width = figure_width(style)
    waist = CAP_HEIGHT * 0.525
    hair = style.cap_hair * 0.92
    return tabular(
        style,
        [
            stroke(
                outer_clockwise(width * 0.03, CAP_HEIGHT * 0.7, 82, end(style), cut=LEVEL),
                outer_clockwise(width * 0.49, TOP, EAST, style.cap_hair),
                outer_clockwise(width * 0.955, CAP_HEIGHT * 0.74, SOUTH, style.cap_stem * 0.95),
                outer_clockwise(width * 0.52, waist - hair / 2, WEST, hair, straight=True),
                outer_clockwise(width * 0.35, waist - hair / 2, WEST, hair),
            ),
            stroke(
                outer_clockwise(width * 0.35, waist + hair / 2, EAST, hair, straight=True),
                outer_clockwise(width * 0.52, waist + hair / 2, EAST, hair),
                outer_clockwise(width, CAP_HEIGHT * 0.27, SOUTH, style.cap_stem),
                outer_clockwise(width * 0.49, BOTTOM, WEST, style.cap_hair),
                outer_clockwise(0, CAP_HEIGHT * 0.29, 98, end(style), cut=LEVEL),
            ),
        ],
    )


@glyph("five")
def draw_five(style: Style) -> Drawing:
    width = figure_width(style)
    left = width * 0.08
    upright = style.cap_stem * 0.86
    return tabular(
        style,
        [
            bar(left, CAP_HEIGHT - style.cap_hair, width * 0.93, CAP_HEIGHT),
            bar(left, CAP_HEIGHT * style.at(0.37, 0.4), left + upright, CAP_HEIGHT),
            stroke(
                outer_clockwise(
                    left + upright * 0.5, CAP_HEIGHT * 0.525, 40, style.cap_hair * 0.86
                ),
                outer_clockwise(width * 0.53, CAP_HEIGHT * 0.645, EAST, style.cap_hair),
                outer_clockwise(width, CAP_HEIGHT * 0.32, SOUTH, style.cap_stem),
                outer_clockwise(width * 0.49, BOTTOM, WEST, style.cap_hair),
                outer_clockwise(0, CAP_HEIGHT * 0.27, 98, end(style), cut=LEVEL),
            ),
        ],
    )


def six(style: Style) -> list[Contour]:
    width = style.at(482, 578)
    return [
        *ring(0, BOTTOM, width, CAP_HEIGHT * 0.63, style.cap_stem, style.cap_hair),
        stroke(
            outer(width * 0.96, CAP_HEIGHT * 0.735, 101, end(style), cut=LEVEL),
            outer(width * 0.52, TOP, WEST, style.cap_hair),
            outer(0, CAP_HEIGHT * 0.41, SOUTH, style.cap_stem, straight=True),
            outer(0, CAP_HEIGHT * 0.3, SOUTH, style.cap_stem),
        ),
    ]


@glyph("six")
def draw_six(style: Style) -> Drawing:
    return tabular(style, six(style))


@glyph("nine")
def draw_nine(style: Style) -> Drawing:
    centre = (style.at(482, 578) / 2, CAP_HEIGHT / 2)
    return tabular(style, [half_turn(contour, centre) for contour in six(style)])
