"""Figures, all of one advance so columns of numbers line up."""

from collections.abc import Sequence

from fonts.geometry import (
    EAST,
    SOUTH,
    WEST,
    Contour,
    bar,
    diagonal,
    half_turn,
    polygon,
    ring,
    stroke,
)
from fonts.rising_sans.style import (
    CAP_HEIGHT,
    GLYPHS,
    OVERSHOOT,
    Style,
    glyph,
    outer,
    outer_clockwise,
)
from fonts.typeface import Drawing, Spacing

TOP = CAP_HEIGHT + OVERSHOOT
BOTTOM = -OVERSHOOT


def advance(style: Style) -> float:
    return style.at(584, 660) + style.recipe.figure_space


def tabular(style: Style, contours: list[Contour]) -> Drawing:
    return Drawing(contours, spacing=Spacing(width=advance(style)))


def figure_width(style: Style) -> float:
    return style.at(470, 566)


@glyph("zero", "0")
def draw_zero(style: Style) -> Drawing:
    width = style.at(474, 566)
    return tabular(style, ring(0, BOTTOM, width, TOP, style.cap_stem, style.cap_hair))


@glyph("one", "1")
def draw_one(style: Style) -> Drawing:
    left = style.at(170, 176)
    right = left + style.cap_stem
    drop = style.cap_hair * 1.12
    return tabular(
        style,
        [
            bar(left, 0, right, CAP_HEIGHT),
            polygon(
                (0, CAP_HEIGHT * 0.79 - drop),
                (left + 4, CAP_HEIGHT - drop),
                (left + 4, CAP_HEIGHT),
                (0, CAP_HEIGHT * 0.79),
            ),
        ],
    )


@glyph("two", "2")
def draw_two(style: Style) -> Drawing:
    width = figure_width(style) * 0.97
    return tabular(
        style,
        [
            stroke(
                outer_clockwise(style.at(14, 4), CAP_HEIGHT * 0.7, 80, style.cap_hair, cut=170),
                outer_clockwise(width * 0.5, TOP, EAST, style.cap_hair),
                outer_clockwise(width * 0.97, CAP_HEIGHT * 0.715, SOUTH, style.cap_stem),
                outer_clockwise(
                    width * 0.76, CAP_HEIGHT * 0.41, 227, style.cap_stem * 0.95, straight=True
                ),
                outer_clockwise(
                    style.cap_stem * 1.34, style.cap_hair * 0.55, 227, style.cap_stem * 0.95, cut=0
                ),
            ),
            bar(0, 0, width, style.cap_hair),
        ],
    )


@glyph("three", "3")
def draw_three(style: Style) -> Drawing:
    width = figure_width(style)
    waist = CAP_HEIGHT * 0.53
    hair = style.cap_hair * 0.94
    return tabular(
        style,
        [
            stroke(
                outer_clockwise(width * 0.06, CAP_HEIGHT * 0.77, 66, style.cap_hair, cut=156),
                outer_clockwise(width * 0.5, TOP, EAST, style.cap_hair),
                outer_clockwise(width * 0.95, CAP_HEIGHT * 0.745, SOUTH, style.cap_stem * 0.95),
                outer_clockwise(width * 0.52, waist - hair / 2, WEST, hair, straight=True),
                outer_clockwise(width * 0.33, waist - hair / 2, WEST, hair),
            ),
            stroke(
                outer_clockwise(width * 0.33, waist + hair / 2, EAST, hair, straight=True),
                outer_clockwise(width * 0.52, waist + hair / 2, EAST, hair),
                outer_clockwise(width, CAP_HEIGHT * 0.275, SOUTH, style.cap_stem),
                outer_clockwise(width * 0.5, BOTTOM, WEST, style.cap_hair),
                outer_clockwise(0, CAP_HEIGHT * 0.225, 114, style.cap_hair, cut=24),
            ),
        ],
    )


@glyph("four", "4")
def draw_four(style: Style) -> Drawing:
    width = style.at(500, 602)
    stem_left = style.at(330, 342)
    shelf = CAP_HEIGHT * 0.2
    thickness = style.cap_stem * 0.92
    half = thickness * 0.6
    return tabular(
        style,
        [
            bar(stem_left, 0, stem_left + style.cap_stem, CAP_HEIGHT),
            bar(0, shelf, width, shelf + style.cap_hair),
            diagonal(
                (half, shelf + style.cap_hair / 2),
                (stem_left + style.cap_stem - half, CAP_HEIGHT),
                thickness,
            ),
        ],
    )


@glyph("five", "5")
def draw_five(style: Style) -> Drawing:
    width = figure_width(style)
    left = width * 0.09
    return tabular(
        style,
        [
            bar(left, CAP_HEIGHT - style.cap_hair, width * 0.93, CAP_HEIGHT),
            bar(left, CAP_HEIGHT * 0.4, left + style.cap_stem * 0.9, CAP_HEIGHT),
            stroke(
                outer_clockwise(
                    left + style.cap_stem * 0.45, CAP_HEIGHT * 0.545, 32, style.cap_hair * 0.9
                ),
                outer_clockwise(width * 0.53, CAP_HEIGHT * 0.64, EAST, style.cap_hair),
                outer_clockwise(width, CAP_HEIGHT * 0.32, SOUTH, style.cap_stem),
                outer_clockwise(width * 0.49, BOTTOM, WEST, style.cap_hair),
                outer_clockwise(0, CAP_HEIGHT * 0.21, 118, style.cap_hair, cut=28),
            ),
        ],
    )


def six(style: Style) -> list[Contour]:
    width = style.at(482, 578)
    bowl_top = CAP_HEIGHT * 0.63
    return [
        *ring(0, BOTTOM, width, bowl_top, style.cap_stem, style.cap_hair),
        stroke(
            outer(width * 0.93, CAP_HEIGHT * 0.79, 118, style.cap_hair, cut=208),
            outer(width * 0.54, TOP, WEST, style.cap_hair),
            outer(0, CAP_HEIGHT * 0.4, SOUTH, style.cap_stem, straight=True),
            outer(0, CAP_HEIGHT * 0.3, SOUTH, style.cap_stem),
        ),
    ]


@glyph("six", "6")
def draw_six(style: Style) -> Drawing:
    return tabular(style, six(style))


@glyph("seven", "7")
def draw_seven(style: Style) -> Drawing:
    width = figure_width(style) * 0.98
    thickness = style.cap_stem * 0.97
    half = thickness * 0.58
    return tabular(
        style,
        [
            bar(0, CAP_HEIGHT - style.cap_hair, width, CAP_HEIGHT),
            diagonal((width * 0.3, 0), (width - half, CAP_HEIGHT), thickness),
        ],
    )


@glyph("eight", "8")
def draw_eight(style: Style) -> Drawing:
    width = style.at(484, 582)
    inset = width * 0.05
    waist = CAP_HEIGHT * 0.53
    hair = style.cap_hair * 0.92
    return tabular(
        style,
        [
            *ring(inset, waist - hair / 2, width - inset, TOP, style.cap_stem * 0.93, hair),
            *ring(0, BOTTOM, width, waist + hair / 2, style.cap_stem, hair),
        ],
    )


@glyph("nine", "9")
def draw_nine(style: Style) -> Drawing:
    centre = (style.at(482, 578) / 2, CAP_HEIGHT / 2)
    return tabular(style, [half_turn(contour, centre) for contour in six(style)])


SMALL = 0.6
"""The size of a superior or fraction figure beside a full one."""

SMALL_FIGURES = {"one": "¹", "two": "²", "three": "³", "four": None}


def small_figure(style: Style, name: str) -> list[Contour]:
    """A figure drawn heavier, then scaled, so its strokes match the full size."""
    return [
        contour.map(lambda point: (point[0] * SMALL, point[1] * SMALL))
        for contour in GLYPHS[name](style.heavier(1.45, limit=900)).contours
    ]


def place(contours: Sequence[Contour], x: float, y: float) -> list[Contour]:
    return [contour.map(lambda point: (point[0] + x, point[1] + y)) for contour in contours]


def register_small_figures() -> None:
    for name, character in SMALL_FIGURES.items():

        def draw(style: Style, name: str = name) -> Drawing:
            return Drawing(place(small_figure(style, name), 0, CAP_HEIGHT * (1 - SMALL)))

        glyph(f"{name}superior", character)(draw)


def register_fractions() -> None:
    fractions = {
        "onequarter": ("¼", "one", "four"),
        "onehalf": ("½", "one", "two"),
        "threequarters": ("¾", "three", "four"),
    }
    for name, (character, above, below) in fractions.items():

        def draw(style: Style, above: str = above, below: str = below) -> Drawing:
            slash = style.at(330, 380)
            start = style.at(230, 300) if above == "one" else style.at(310, 380)
            return Drawing(
                [
                    *place(small_figure(style, above), 0, CAP_HEIGHT * (1 - SMALL)),
                    diagonal((start, 0), (start + slash, CAP_HEIGHT), style.cap_hair * 0.85),
                    *place(small_figure(style, below), start + slash * 0.75, 0),
                ]
            )

        glyph(name, character)(draw)


register_small_figures()
register_fractions()
