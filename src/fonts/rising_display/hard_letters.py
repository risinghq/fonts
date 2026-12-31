"""The letters that strain a heavy style: a, e, g, s, R, S and the figure 2."""

from functools import partial

from fonts.geometry import (
    EAST,
    NORTH,
    SOUTH,
    WEST,
    Contour,
    Edge,
    Node,
    bar,
    diagonal,
    stroke,
)
from fonts.rising_display.style import CAP_HEIGHT, DESCENDER, Style, glyph, rising_stem
from fonts.typeface import Drawing

outer = partial(Node, edge=Edge.RIGHT)
"""A node on the outside of a stroke that turns counter-clockwise."""

outer_clockwise = partial(Node, edge=Edge.LEFT)
"""A node on the outside of a stroke that turns clockwise."""


@glyph("a", "a")
def draw_a(style: Style) -> Drawing:
    right, height = style.width * 0.98, style.x_height
    overshoot, stem, hair = style.recipe.overshoot, style.stem, style.hair

    spine = stroke(
        outer_clockwise(right * 0.05, height * 0.7, NORTH, stem * 0.92),
        outer_clockwise(right * 0.5, height + overshoot, EAST, hair),
        outer_clockwise(right, height * 0.68, SOUTH, stem, straight=True),
        outer_clockwise(right, 0, SOUTH, stem),
    )
    shelf = height * 0.6
    lobe = stroke(
        outer(right - stem / 2, shelf, WEST, hair * 0.78, straight=True),
        outer(right * 0.56, shelf, WEST, hair * 0.78),
        outer(0, height * 0.29, SOUTH, stem * 0.96),
        outer(right * 0.4, -overshoot, EAST, hair * 0.86),
        outer(right - stem / 2, height * 0.2, 60, hair * 0.6),
    )
    return Drawing([spine, lobe])


@glyph("e", "e")
def draw_e(style: Style) -> Drawing:
    width, height = style.width * 1.02, style.x_height
    overshoot, stem, hair = style.recipe.overshoot, style.stem, style.hair
    shelf = height * 0.41

    bowl = stroke(
        outer(width, shelf, NORTH, stem * 0.98, straight=True),
        outer(width, height * 0.62, NORTH, stem * 0.98),
        outer(width / 2, height + overshoot, WEST, hair),
        outer(0, height * 0.62, SOUTH, stem, straight=True),
        outer(0, height * 0.38, SOUTH, stem),
        outer(width / 2, -overshoot, EAST, hair),
        outer(width * 0.98, height * 0.31, NORTH, stem * 0.94),
    )
    return Drawing([bowl, bar(stem / 2, shelf, width - stem / 2, shelf + hair * 0.74)])


@glyph("g", "g")
def draw_g(style: Style) -> Drawing:
    right, height = style.width, style.x_height
    overshoot, stem, hair = style.recipe.overshoot, style.stem, style.hair

    bowl = stroke(
        outer(right - stem / 2, height * 0.84, 125, hair * 0.6),
        outer(right * 0.42, height + overshoot, WEST, hair),
        outer(0, height * 0.64, SOUTH, stem, straight=True),
        outer(0, height * 0.4, SOUTH, stem),
        outer(right * 0.42, height * 0.03, EAST, hair),
        outer(right - stem / 2, height * 0.2, 55, hair * 0.6),
    )
    tail = stroke(
        outer_clockwise(right, height * 0.3, SOUTH, stem, straight=True),
        outer_clockwise(right, 0, SOUTH, stem),
        outer_clockwise(right * 0.5, DESCENDER - overshoot, WEST, hair * 0.9),
        outer_clockwise(right * 0.05, DESCENDER * 0.32, NORTH, stem * 0.9, cut=EAST),
    )
    return Drawing([bowl, rising_stem(style, right - stem, stem, height), tail])


def double_curve(
    width: float, bottom: float, top: float, stem: float, hair: float
) -> list[Contour]:
    """The shape of s, from its upper end to its lower one."""
    height = top - bottom
    return [
        stroke(
            outer(width * 0.96, bottom + height * 0.67, NORTH, stem * 0.94),
            outer(width / 2, top, WEST, hair),
            outer(width * 0.02, bottom + height * 0.73, SOUTH, stem * 0.97),
            Node(width / 2, bottom + height * 0.505, -28, stem * 0.9),
            outer_clockwise(width, bottom + height * 0.27, SOUTH, stem * 0.99),
            outer_clockwise(width / 2, bottom, WEST, hair),
            outer_clockwise(0, bottom + height * 0.33, NORTH, stem * 0.94),
        )
    ]


@glyph("s", "s")
def draw_s(style: Style) -> Drawing:
    overshoot = style.recipe.overshoot
    top = style.x_height + overshoot
    return Drawing(double_curve(style.width * 0.95, -overshoot, top, style.stem, style.hair * 0.92))


@glyph("S", "S")
def draw_capital_s(style: Style) -> Drawing:
    overshoot = style.recipe.overshoot
    top = CAP_HEIGHT + overshoot
    return Drawing(double_curve(style.cap_width, -overshoot, top, style.cap_stem, style.cap_hair))


@glyph("R", "R")
def draw_capital_r(style: Style) -> Drawing:
    right, stem, hair = style.cap_width, style.cap_stem, style.cap_hair
    waist = CAP_HEIGHT * 0.38
    turn = (CAP_HEIGHT - waist) / 2 * 0.86

    lobe = stroke(
        outer_clockwise(stem / 2, CAP_HEIGHT, EAST, hair, straight=True),
        outer_clockwise(right - stem * 1.12, CAP_HEIGHT, EAST, hair),
        outer_clockwise(right, CAP_HEIGHT - turn, SOUTH, stem, straight=True),
        outer_clockwise(right, waist + turn, SOUTH, stem),
        outer_clockwise(right - stem * 1.12, waist, WEST, hair * 0.94, straight=True),
        outer_clockwise(stem / 2, waist, WEST, hair * 0.94),
    )
    leg = diagonal((right - stem * 0.44, 0), (right * 0.56, waist + hair / 2), stem * 0.98)
    return Drawing([bar(0, 0, stem, CAP_HEIGHT), lobe, leg])


def draw_two(style: Style) -> Drawing:
    width, stem, hair = style.cap_width * 0.96, style.cap_stem, style.cap_hair
    top = CAP_HEIGHT + style.recipe.overshoot

    path = stroke(
        outer_clockwise(width * 0.02, CAP_HEIGHT * 0.66, NORTH, stem * 0.94),
        outer_clockwise(width / 2, top, EAST, hair),
        outer_clockwise(width * 0.98, CAP_HEIGHT * 0.72, SOUTH, stem),
        outer_clockwise(width * 0.84, CAP_HEIGHT * 0.45, 238, stem * 0.92, straight=True),
        outer_clockwise(stem * 1.22, hair * 0.5, 238, stem * 0.92, cut=EAST),
    )
    return Drawing([path, bar(0, 0, width, hair)])
