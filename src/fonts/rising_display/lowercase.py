"""The small letters that make Rising Display a neo-grotesque."""

import math

from fonts.geometry import (
    EAST,
    NORTH,
    SOUTH,
    WEST,
    Contour,
    Joint,
    Node,
    bar,
    diagonal,
    half_turn,
    ring,
    stroke,
)
from fonts.rising_display.style import (
    BOTTOM,
    LEVEL,
    arch,
    glyph,
    left_bowl,
    right_bowl,
    stem,
)
from fonts.rising_sans.figures import place
from fonts.rising_sans.lowercase import tittle
from fonts.rising_sans.style import ASCENDER, DESCENDER, OVERSHOOT, Style, outer, outer_clockwise
from fonts.typeface import Drawing


def arch_width(style: Style) -> float:
    return style.at(424, 502)


def bowl_width(style: Style) -> float:
    return style.at(468, 548)


def a_width(style: Style) -> float:
    return style.at(420, 502)


def e_width(style: Style) -> float:
    return style.at(464, 540)


@glyph("a")
def draw_a(style: Style) -> Drawing:
    right = a_width(style)
    inside = right - style.stem * 0.88
    x_height = style.x_height
    waist = x_height * 0.58
    return Drawing(
        [
            stroke(
                outer_clockwise(
                    style.at(26, 14), x_height * style.opened(0.7), 80, style.hair * 1.08, cut=LEVEL
                ),
                outer_clockwise(right * 0.5, style.x_top, EAST, style.hair),
                outer_clockwise(right, x_height * 0.67, SOUTH, style.stem, straight=True),
                outer_clockwise(right, 0, SOUTH, style.stem),
            ),
            stroke(
                Joint(
                    (inside, waist - style.hair * 0.72),
                    (inside, waist + x_height * 0.045),
                    192,
                    192,
                ),
                outer(right * 0.46, waist, 183, style.hair * 0.94),
                outer(0, x_height * 0.27, SOUTH, style.stem),
                outer(right * 0.41, BOTTOM, EAST, style.hair),
                Joint((inside, x_height * 0.31), (inside, x_height * 0.13), 78, 48),
            ),
        ],
        anchors={"top": (right * 0.5, x_height)},
    )


@glyph("b")
def draw_b(style: Style) -> Drawing:
    return Drawing([stem(style, 0, 0, ASCENDER), right_bowl(style, bowl_width(style))])


@glyph("c")
def draw_c(style: Style) -> Drawing:
    width = style.at(438, 508)
    crown = width * 0.52
    end = style.stem * 0.94
    return Drawing(
        [
            stroke(
                outer(width, style.x_height * style.opened(0.68), 101, end, cut=LEVEL),
                outer(crown, style.x_top, WEST, style.hair),
                outer(0, style.x_height / 2, SOUTH, style.stem),
                outer(crown, BOTTOM, EAST, style.hair),
                outer(width, style.x_height * style.opened(0.32), 79, end, cut=LEVEL),
            )
        ],
        anchors={"top": (crown, style.x_height), "bottom": (crown, 0)},
    )


@glyph("d")
def draw_d(style: Style) -> Drawing:
    width = bowl_width(style)
    return Drawing([left_bowl(style, width), stem(style, width - style.stem, 0, ASCENDER)])


@glyph("e")
def draw_e(style: Style) -> Drawing:
    width = e_width(style)
    crown = width * 0.505
    shelf = style.x_height * 0.52 - style.hair / 2
    return Drawing(
        [
            stroke(
                outer(width, shelf, NORTH, style.stem),
                outer(crown, style.x_top, WEST, style.hair),
                outer(0, style.x_height / 2, SOUTH, style.stem),
                outer(crown, BOTTOM, EAST, style.hair),
                outer(
                    width * 0.985,
                    style.x_height * style.opened(0.29),
                    78,
                    style.stem * 0.94,
                    cut=LEVEL,
                ),
            ),
            bar(style.stem / 2, shelf, width - style.stem / 2, shelf + style.hair * 0.88),
        ],
        anchors={"top": (crown, style.x_height)},
    )


@glyph("g")
def draw_g(style: Style) -> Drawing:
    width = bowl_width(style)
    return Drawing(
        [
            left_bowl(style, width),
            stem(style, width - style.stem, style.x_height * 0.3, style.x_height),
            stroke(
                outer_clockwise(width, style.x_height * 0.4, SOUTH, style.stem, straight=True),
                outer_clockwise(width, -style.at(24, 8), SOUTH, style.stem),
                outer_clockwise(width * 0.49, DESCENDER - OVERSHOOT, WEST, style.hair),
                outer_clockwise(
                    style.at(26, 14), DESCENDER * 0.3, 100, style.stem * 0.94, cut=LEVEL
                ),
            ),
        ],
        anchors={"top": (width * 0.5, style.x_height)},
    )


@glyph("h")
def draw_h(style: Style) -> Drawing:
    return Drawing([stem(style, 0, 0, ASCENDER), arch(style, arch_width(style))])


def hooked_stem(style: Style) -> Contour:
    """The stem of j, which turns left under the line."""
    turn = style.stem - style.at(104, 196)
    return stroke(
        outer_clockwise(style.stem, style.x_height, SOUTH, style.stem, straight=True),
        outer_clockwise(style.stem, DESCENDER + style.at(134, 200), SOUTH, style.stem),
        outer_clockwise(turn, DESCENDER, WEST, style.hair, straight=True),
        outer_clockwise(turn - 34, DESCENDER, WEST, style.hair),
    )


@glyph("dotlessj")
def draw_dotless_j(style: Style) -> Drawing:
    return Drawing([hooked_stem(style)], anchors={"top": (style.stem / 2, style.x_height)})


@glyph("j")
def draw_j(style: Style) -> Drawing:
    return Drawing([hooked_stem(style), tittle(style)])


@glyph("l")
def draw_l(style: Style) -> Drawing:
    return Drawing([stem(style, 0, 0, ASCENDER)])


@glyph("m")
def draw_m(style: Style) -> Drawing:
    span = style.at(396, 456)
    shoulder = arch(style, span)
    return Drawing(
        [
            stem(style, 0, 0, style.x_height),
            shoulder,
            *place([shoulder], span - style.stem, 0),
        ]
    )


@glyph("n")
def draw_n(style: Style) -> Drawing:
    width = arch_width(style)
    return Drawing(
        [stem(style, 0, 0, style.x_height), arch(style, width)],
        anchors={"top": (width * 0.52, style.x_height)},
    )


@glyph("p")
def draw_p(style: Style) -> Drawing:
    return Drawing(
        [stem(style, 0, DESCENDER, style.x_height), right_bowl(style, bowl_width(style))]
    )


@glyph("q")
def draw_q(style: Style) -> Drawing:
    width = bowl_width(style)
    return Drawing(
        [left_bowl(style, width), stem(style, width - style.stem, DESCENDER, style.x_height)]
    )


@glyph("r")
def draw_r(style: Style) -> Drawing:
    right = style.at(262, 336)
    top = style.x_top - 4
    inside = style.stem * 0.88
    hair = style.hair * 1.12
    return Drawing(
        [
            stem(style, 0, 0, style.x_height),
            stroke(
                Joint((inside, style.x_height * 0.82), (inside, style.x_height * 0.6), 58, 80),
                outer_clockwise(right - 30, top, EAST, hair, straight=True),
                outer_clockwise(right, top, EAST, hair),
            ),
        ],
        anchors={"top": (right * 0.55, style.x_height)},
    )


def double_curve(
    style: Style, width: float, bottom: float, top: float, thickness: float, hair: float
) -> Contour:
    """The path of s, from its upper end to its lower one, both cut level."""
    height = top - bottom
    crown = width * 0.5
    end = thickness * 0.92
    return stroke(
        outer(width * 0.955, bottom + height * style.opened(0.7), 101, end, cut=LEVEL),
        outer(crown, top, WEST, hair),
        outer(width * 0.03, bottom + height * 0.73, SOUTH, thickness * 0.96),
        Node(crown, bottom + height * 0.508, -15, thickness * 0.92),
        outer_clockwise(width, bottom + height * 0.27, SOUTH, thickness * 0.98),
        outer_clockwise(crown, bottom, WEST, hair),
        outer_clockwise(0, bottom + height * style.opened(0.31), 101, end, cut=LEVEL),
    )


@glyph("s")
def draw_s(style: Style) -> Drawing:
    width = style.at(404, 482)
    return Drawing(
        [double_curve(style, width, BOTTOM, style.x_top, style.stem, style.hair)],
        anchors={"top": (width / 2, style.x_height), "bottom": (width / 2, 0)},
    )


@glyph("t")
def draw_t(style: Style) -> Drawing:
    left = style.at(82, 74)
    right = left + style.at(204, 262)
    foot = -4
    return Drawing(
        [
            stem(style, left, style.x_height * 0.4, style.x_height + style.at(134, 140)),
            stroke(
                outer(left, style.x_height * 0.5, SOUTH, style.stem, straight=True),
                outer(left, style.at(132, 172), SOUTH, style.stem),
                outer(right - 34, foot, EAST, style.hair, straight=True),
                outer(right, foot, EAST, style.hair),
            ),
            bar(0, style.x_height - style.hair, right - 4, style.x_height),
        ]
    )


@glyph("u")
def draw_u(style: Style) -> Drawing:
    width = arch_width(style)
    centre = (width / 2, style.x_height / 2)
    return Drawing(
        [
            half_turn(arch(style, width), centre),
            stem(style, width - style.stem, 0, style.x_height),
        ],
        anchors={"top": (width / 2, style.x_height)},
    )


@glyph("y")
def draw_y(style: Style) -> Drawing:
    width = style.at(444, 540)
    thickness = style.stem * 0.95
    half = thickness * 0.53
    right, middle = width - half, width / 2 + style.at(6, 2)
    slope = (right - middle) / style.x_height
    down = 270 - math.degrees(math.atan(slope))
    turn_y = -style.at(56, 40)
    tail_end = middle - style.at(196, 236)
    return Drawing(
        [
            diagonal((middle, 0), (half, style.x_height), thickness),
            stroke(
                Node(right, style.x_height, down, thickness, cut=0, straight=True),
                Node(middle + slope * turn_y, turn_y, down, thickness),
                outer_clockwise(tail_end + 34, DESCENDER, WEST, style.hair, straight=True),
                outer_clockwise(tail_end, DESCENDER, WEST, style.hair),
            ),
        ],
        anchors={"top": (width / 2, style.x_height)},
    )


@glyph("ae")
def draw_ae(style: Style) -> Drawing:
    seam = a_width(style) - style.stem
    return Drawing([*draw_a(style).contours, *place(draw_e(style).contours, seam, 0)])


@glyph("oe")
def draw_oe(style: Style) -> Drawing:
    width = style.at(476, 556)
    letter_o = ring(0, BOTTOM, width, style.x_top, style.stem, style.hair)
    return Drawing([*letter_o, *place(draw_e(style).contours, width - style.stem, 0)])
