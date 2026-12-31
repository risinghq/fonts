"""Punctuation, currency, mathematics and arrows."""

import math
from collections.abc import Callable, Sequence

from fonts.geometry import (
    EAST,
    NORTH,
    SOUTH,
    WEST,
    Contour,
    Point,
    bar,
    diagonal,
    ellipse,
    half_turn,
    mirror,
    polygon,
    ring,
    stroke,
)
from fonts.rising_sans.capitals import draw_c as draw_capital_c
from fonts.rising_sans.capitals import draw_r as draw_capital_r
from fonts.rising_sans.capitals import draw_s as draw_capital_s
from fonts.rising_sans.figures import place, tabular
from fonts.rising_sans.lowercase import double_curve_nodes, open_bowl
from fonts.rising_sans.lowercase import draw_a as draw_lowercase_a
from fonts.rising_sans.lowercase import draw_o as draw_lowercase_o
from fonts.rising_sans.style import (
    ASCENDER,
    CAP_HEIGHT,
    OVERSHOOT,
    Style,
    glyph,
    outer,
    outer_clockwise,
)
from fonts.typeface import Drawing, Spacing

MATH_AXIS = CAP_HEIGHT * 0.47
TOP = CAP_HEIGHT + OVERSHOOT
FENCE_TOP, FENCE_BOTTOM = ASCENDER + 10, -120


def dot(style: Style, x: float, bottom: float) -> Contour:
    """A dot whose left edge is at `x`."""
    size = dot_size(style)
    return style.dot(x, bottom, x + size, bottom + size)


def dot_size(style: Style) -> float:
    if style.recipe.square_dots:
        return style.stem * style.at(1.22, 1.06)
    return style.stem * style.at(1.3, 1.14)


def tail(style: Style, x: float, bottom: float) -> Contour:
    """The slanted mark of a comma, `bottom` being where its dot would sit."""
    size = dot_size(style)
    if style.recipe.square_dots:
        return polygon(
            (x, bottom),
            (x + size * 0.46, bottom),
            (x + size * 0.1, bottom - size * 0.95),
            (x + size * 0.52, bottom - size * 0.95),
            (x + size, bottom + size * 0.12),
            (x + size, bottom + size),
            (x, bottom + size),
        )
    return polygon(
        (x - size * 0.12, bottom - size * 1.05),
        (x + size * 0.42, bottom - size * 1.05),
        (x + size, bottom + size),
        (x + size * 0.12, bottom + size),
    )


@glyph("space", " ")
def draw_space(style: Style) -> Drawing:
    return Drawing(spacing=Spacing(width=style.at(236, 220) + style.recipe.word_space))


@glyph("nbspace", "\u00a0")
def draw_no_break_space(style: Style) -> Drawing:
    return draw_space(style)


@glyph("softhyphen", "\u00ad")
def draw_soft_hyphen(style: Style) -> Drawing:
    return draw_hyphen(style)


@glyph("period", ".")
def draw_period(style: Style) -> Drawing:
    return Drawing([dot(style, 0, 0)])


@glyph("comma", ",")
def draw_comma(style: Style) -> Drawing:
    return Drawing([tail(style, 0, 0)])


@glyph("colon", ":")
def draw_colon(style: Style) -> Drawing:
    return Drawing([dot(style, 0, 0), dot(style, 0, style.x_height - dot_size(style) - 20)])


@glyph("semicolon", ";")
def draw_semicolon(style: Style) -> Drawing:
    return Drawing([tail(style, 0, 0), dot(style, 0, style.x_height - dot_size(style) - 20)])


@glyph("ellipsis", "…")
def draw_ellipsis(style: Style) -> Drawing:
    step = dot_size(style) + style.at(110, 86)
    return Drawing([dot(style, index * step, 0) for index in range(3)])


@glyph("periodcentered", "·")
def draw_middle_dot(style: Style) -> Drawing:
    return Drawing([dot(style, 0, MATH_AXIS - dot_size(style) / 2)])


@glyph("bullet", "•")
def draw_bullet(style: Style) -> Drawing:
    size = style.at(190, 260)
    bottom = MATH_AXIS - size / 2
    return Drawing([ellipse(0, bottom, size, bottom + size, 0.5523)])


def exclamation(style: Style) -> list[Contour]:
    size = dot_size(style)
    top_inset, bottom_inset = size * 0.02, size * 0.17
    return [
        polygon(
            (bottom_inset, CAP_HEIGHT * 0.28),
            (size - bottom_inset, CAP_HEIGHT * 0.28),
            (size - top_inset, CAP_HEIGHT),
            (top_inset, CAP_HEIGHT),
        ),
        dot(style, 0, 0),
    ]


@glyph("exclam", "!")
def draw_exclamation(style: Style) -> Drawing:
    return Drawing(exclamation(style))


def inverted(style: Style, contours: list[Contour]) -> list[Contour]:
    """Turn a mark over so it hangs from the x-height, as Spanish sets it."""
    return [half_turn(contour, (0, style.x_height / 2)) for contour in contours]


@glyph("exclamdown", "¡")
def draw_inverted_exclamation(style: Style) -> Drawing:
    return Drawing(inverted(style, exclamation(style)))


def question(style: Style) -> list[Contour]:
    width = style.at(400, 486)
    middle = width * 0.5
    neck = style.cap_stem * 0.94
    return [
        stroke(
            outer_clockwise(0, CAP_HEIGHT * 0.74, 78, style.cap_hair, cut=168),
            outer_clockwise(middle, TOP, EAST, style.cap_hair),
            outer_clockwise(width, CAP_HEIGHT * 0.725, SOUTH, style.cap_stem),
            outer_clockwise(width * 0.8, CAP_HEIGHT * 0.5, 225, neck),
            outer(middle - neck / 2, CAP_HEIGHT * 0.33, SOUTH, neck, straight=True),
            outer(middle - neck / 2, CAP_HEIGHT * 0.28, SOUTH, neck),
        ),
        dot(style, middle - dot_size(style) / 2, 0),
    ]


@glyph("question", "?")
def draw_question(style: Style) -> Drawing:
    return Drawing(question(style))


@glyph("questiondown", "¿")
def draw_inverted_question(style: Style) -> Drawing:
    return Drawing(inverted(style, question(style)))


def quote_tail(style: Style, x: float) -> Contour:
    return tail(style, x, CAP_HEIGHT - dot_size(style))


def quote_step(style: Style) -> float:
    return dot_size(style) + style.at(66, 50)


@glyph("quoteright", "’")
def draw_right_quote(style: Style) -> Drawing:
    return Drawing([quote_tail(style, 0)])


@glyph("quotedblright", "”")
def draw_right_quotes(style: Style) -> Drawing:
    return Drawing([quote_tail(style, 0), quote_tail(style, quote_step(style))])


def opening(style: Style, contours: list[Contour]) -> list[Contour]:
    centre: Point = (0, CAP_HEIGHT - dot_size(style) * 1.025)
    return [half_turn(contour, centre) for contour in contours]


@glyph("quoteleft", "‘")
def draw_left_quote(style: Style) -> Drawing:
    return Drawing(opening(style, [quote_tail(style, 0)]))


@glyph("quotedblleft", "“")
def draw_left_quotes(style: Style) -> Drawing:
    return Drawing(opening(style, [quote_tail(style, 0), quote_tail(style, quote_step(style))]))


@glyph("quotesinglbase", "‚")
def draw_low_quote(style: Style) -> Drawing:
    return Drawing([tail(style, 0, 0)])


@glyph("quotedblbase", "„")
def draw_low_quotes(style: Style) -> Drawing:
    return Drawing([tail(style, 0, 0), tail(style, quote_step(style), 0)])


def straight_quote(style: Style, x: float) -> Contour:
    width = style.stem * 1.08
    return polygon(
        (x + width * 0.14, CAP_HEIGHT * 0.65),
        (x + width * 0.86, CAP_HEIGHT * 0.65),
        (x + width, CAP_HEIGHT),
        (x, CAP_HEIGHT),
    )


@glyph("quotesingle", "'")
def draw_straight_quote(style: Style) -> Drawing:
    return Drawing([straight_quote(style, 0)])


@glyph("quotedbl", '"')
def draw_straight_quotes(style: Style) -> Drawing:
    return Drawing([straight_quote(style, 0), straight_quote(style, style.at(136, 230))])


def dash(style: Style, width: float) -> Drawing:
    middle = style.x_height * 0.52
    half = style.hair * 0.5
    return Drawing([bar(0, middle - half, width, middle + half)])


@glyph("hyphen", "-")
def draw_hyphen(style: Style) -> Drawing:
    return dash(style, style.at(250, 270))


@glyph("endash", "–")
def draw_en_dash(style: Style) -> Drawing:
    return dash(style, style.at(440, 450))


@glyph("emdash", "—")
def draw_em_dash(style: Style) -> Drawing:
    return dash(style, style.at(800, 810))


@glyph("underscore", "_")
def draw_underscore(style: Style) -> Drawing:
    width = style.at(500, 520)
    return Drawing([bar(0, -70 - style.hair, width, -70)], spacing=Spacing(width=width))


def slash(style: Style) -> Contour:
    return diagonal((0, FENCE_BOTTOM), (style.at(290, 330), FENCE_TOP), style.hair * 1.02)


@glyph("slash", "/")
def draw_slash(style: Style) -> Drawing:
    return Drawing([slash(style)])


@glyph("backslash", "\\")
def draw_backslash(style: Style) -> Drawing:
    return Drawing([mirror(slash(style), 0)])


@glyph("bar", "|")
def draw_bar(style: Style) -> Drawing:
    return Drawing([bar(0, FENCE_BOTTOM - 40, style.hair, FENCE_TOP + 40)])


@glyph("brokenbar", "¦")
def draw_broken_bar(style: Style) -> Drawing:
    middle = (FENCE_BOTTOM + FENCE_TOP) / 2
    return Drawing(
        [
            bar(0, FENCE_BOTTOM - 40, style.hair, middle - 60),
            bar(0, middle + 60, style.hair, FENCE_TOP + 40),
        ]
    )


def parenthesis(style: Style) -> Contour:
    right = style.at(180, 226)
    return stroke(
        outer(right, FENCE_TOP, 222, style.hair * 0.74, cut=0, tension=0.7),
        outer(0, (FENCE_TOP + FENCE_BOTTOM) / 2, SOUTH, style.stem, tension=0.7),
        outer(right, FENCE_BOTTOM, 318, style.hair * 0.74, cut=0),
    )


@glyph("parenleft", "(")
def draw_left_parenthesis(style: Style) -> Drawing:
    return Drawing([parenthesis(style)])


@glyph("parenright", ")")
def draw_right_parenthesis(style: Style) -> Drawing:
    return Drawing([mirror(parenthesis(style), 0)])


def bracket(style: Style) -> list[Contour]:
    right = style.at(172, 236)
    hair = style.hair * 0.94
    return [
        bar(0, FENCE_BOTTOM, style.stem * 0.96, FENCE_TOP),
        bar(style.stem / 2, FENCE_BOTTOM, right, FENCE_BOTTOM + hair),
        bar(style.stem / 2, FENCE_TOP - hair, right, FENCE_TOP),
    ]


@glyph("bracketleft", "[")
def draw_left_bracket(style: Style) -> Drawing:
    return Drawing(bracket(style))


@glyph("bracketright", "]")
def draw_right_bracket(style: Style) -> Drawing:
    return Drawing([mirror(contour, 0) for contour in bracket(style)])


def brace(style: Style) -> list[Contour]:
    middle = (FENCE_TOP + FENCE_BOTTOM) / 2
    spine = style.at(84, 104)
    right = spine + style.at(156, 236)
    hair = style.hair * 0.94
    upper = stroke(
        outer(right, FENCE_TOP, WEST, hair, straight=True),
        outer(right - 24, FENCE_TOP, WEST, hair),
        outer(spine, FENCE_TOP - style.at(130, 164), SOUTH, style.stem * 0.94, straight=True),
        outer(spine, middle + style.at(100, 118), SOUTH, style.stem * 0.94),
        outer_clockwise(style.at(14, 10), middle - hair / 2, WEST, hair, straight=True),
        outer_clockwise(0, middle - hair / 2, WEST, hair),
    )
    lower = upper.map(lambda point: (point[0], 2 * middle - point[1])).filled()
    return [upper, lower]


@glyph("braceleft", "{")
def draw_left_brace(style: Style) -> Drawing:
    return Drawing(brace(style))


@glyph("braceright", "}")
def draw_right_brace(style: Style) -> Drawing:
    return Drawing([mirror(contour, 0) for contour in brace(style)])


def math_width(style: Style) -> float:
    return style.at(450, 510)


def math_bar(style: Style, middle: float) -> Contour:
    return bar(0, middle - style.hair / 2, math_width(style), middle + style.hair / 2)


def plus(style: Style, middle: float) -> list[Contour]:
    centre, half = math_width(style) / 2, style.hair / 2
    return [
        math_bar(style, middle),
        bar(centre - half, middle - centre, centre + half, middle + centre),
    ]


@glyph("plus", "+")
def draw_plus(style: Style) -> Drawing:
    return tabular(style, plus(style, MATH_AXIS))


@glyph("minus", "−")
def draw_minus(style: Style) -> Drawing:
    return tabular(style, [math_bar(style, MATH_AXIS)])


@glyph("equal", "=")
def draw_equal(style: Style) -> Drawing:
    offset = style.at(82, 108)
    return tabular(
        style, [math_bar(style, MATH_AXIS - offset), math_bar(style, MATH_AXIS + offset)]
    )


@glyph("plusminus", "±")
def draw_plus_minus(style: Style) -> Drawing:
    lift = style.at(50, 84)
    return tabular(style, [*plus(style, MATH_AXIS + lift), math_bar(style, style.hair / 2)])


@glyph("multiply", "×")
def draw_multiply(style: Style) -> Drawing:
    reach = style.at(166, 180)
    low, high = MATH_AXIS - reach, MATH_AXIS + reach
    thickness = style.hair
    return tabular(
        style,
        [
            diagonal((-reach, low), (reach, high), thickness),
            diagonal((reach, low), (-reach, high), thickness),
        ],
    )


@glyph("divide", "÷")
def draw_divide(style: Style) -> Drawing:
    size = dot_size(style)
    left = (math_width(style) - size) / 2
    gap = style.at(76, 70) + style.hair / 2
    return tabular(
        style,
        [
            math_bar(style, MATH_AXIS),
            dot(style, left, MATH_AXIS + gap),
            dot(style, left, MATH_AXIS - gap - size),
        ],
    )


def chevron(style: Style, width: float, reach: float, middle: float) -> list[Contour]:
    """An angle that points left, its tip at x = 0."""
    tip = style.hair * 0.72
    half = style.hair * math.hypot(width - tip, reach) / reach / 2
    return [
        polygon(
            (tip - half, middle),
            (width - half, middle - reach),
            (width + half, middle - reach),
            (tip + half, middle),
            (width + half, middle + reach),
            (width - half, middle + reach),
        )
    ]


def angle(style: Style) -> Contour:
    width, reach = math_width(style), style.at(200, 222)
    rise = style.hair * 1.12
    return polygon(
        (0, MATH_AXIS - rise * 0.42),
        (width, MATH_AXIS - reach - rise * 0.42),
        (width, MATH_AXIS - reach + rise * 0.58),
        (rise * 0.75, MATH_AXIS),
        (width, MATH_AXIS + reach - rise * 0.58),
        (width, MATH_AXIS + reach + rise * 0.42),
        (0, MATH_AXIS + rise * 0.42),
    )


@glyph("less", "<")
def draw_less(style: Style) -> Drawing:
    return tabular(style, [angle(style)])


@glyph("greater", ">")
def draw_greater(style: Style) -> Drawing:
    return tabular(style, [mirror(angle(style), 0)])


@glyph("logicalnot", "¬")
def draw_not(style: Style) -> Drawing:
    width = math_width(style)
    return tabular(
        style,
        [math_bar(style, MATH_AXIS), bar(width - style.hair, MATH_AXIS - 170, width, MATH_AXIS)],
    )


@glyph("asciitilde", "~")
def draw_ascii_tilde(style: Style) -> Drawing:
    width = math_width(style)
    swing = style.at(48, 44)
    half = style.hair / 2
    return tabular(
        style,
        [
            stroke(
                outer_clockwise(0, MATH_AXIS - swing + half, 70, style.hair, cut=170),
                outer_clockwise(width * 0.27, MATH_AXIS + swing + half, EAST, style.hair),
                outer_clockwise(width * 0.5 + half * 0.5, MATH_AXIS + half * 0.8, -36, style.hair),
                outer_clockwise(width * 0.73, MATH_AXIS - swing + half, EAST, style.hair),
                outer_clockwise(
                    width - style.hair, MATH_AXIS + swing + half, 70, style.hair, cut=170
                ),
            )
        ],
    )


@glyph("asciicircum", "^")
def draw_ascii_circumflex(style: Style) -> Drawing:
    middle = math_width(style) * 0.42
    half = style.hair * 0.6
    bottom = CAP_HEIGHT * 0.55
    return tabular(
        style,
        [
            diagonal((half, bottom), (middle, CAP_HEIGHT), style.hair),
            diagonal((2 * middle - half, bottom), (middle, CAP_HEIGHT), style.hair),
        ],
    )


def guillemet(style: Style, x: float) -> list[Contour]:
    contours = chevron(style, style.at(150, 180), style.at(150, 160), style.x_height * 0.5)
    return place(contours, x, 0)


def guillemet_step(style: Style) -> float:
    return style.at(150, 196)


@glyph("guilsinglleft", "‹")
def draw_left_angle_quote(style: Style) -> Drawing:
    return Drawing(guillemet(style, 0))


@glyph("guilsinglright", "›")
def draw_right_angle_quote(style: Style) -> Drawing:
    return Drawing([mirror(contour, 0) for contour in guillemet(style, 0)])


@glyph("guillemotleft", "«")
def draw_left_guillemet(style: Style) -> Drawing:
    return Drawing([*guillemet(style, 0), *guillemet(style, guillemet_step(style))])


@glyph("guillemotright", "»")
def draw_right_guillemet(style: Style) -> Drawing:
    return Drawing([mirror(contour, 0) for contour in draw_left_guillemet(style).contours])


@glyph("asterisk", "*")
def draw_asterisk(style: Style) -> Drawing:
    middle = CAP_HEIGHT * 0.8
    reach, thickness = style.at(136, 158), style.hair * 0.86
    slope = reach * 0.87
    return Drawing(
        [
            bar(-thickness / 2, middle - reach, thickness / 2, middle + reach),
            *[
                polygon(
                    (-side * slope, middle - reach / 2 - thickness * 0.55),
                    (side * slope, middle + reach / 2 - thickness * 0.55),
                    (side * slope, middle + reach / 2 + thickness * 0.55),
                    (-side * slope, middle - reach / 2 + thickness * 0.55),
                )
                for side in (-1, 1)
            ],
        ]
    )


@glyph("numbersign", "#")
def draw_number_sign(style: Style) -> Drawing:
    width = style.at(560, 640)
    thickness = style.hair * 0.94
    lean = 90
    return Drawing(
        [
            *[
                diagonal((x, 0), (x + lean, CAP_HEIGHT), thickness)
                for x in (width * 0.21, width * 0.63)
            ],
            bar(
                0, CAP_HEIGHT * 0.27 - thickness / 2, width - 26, CAP_HEIGHT * 0.27 + thickness / 2
            ),
            bar(26, CAP_HEIGHT * 0.7 - thickness / 2, width, CAP_HEIGHT * 0.7 + thickness / 2),
        ]
    )


@glyph("percent", "%")
def draw_percent(style: Style) -> Drawing:
    width, height = style.at(270, 330), style.at(350, 372)
    side, cap = style.stem * 0.84, style.hair * 0.8
    right = style.at(440, 500)
    return Drawing(
        [
            *ring(0, TOP - height, width, TOP, side, cap),
            *ring(right, -OVERSHOOT, right + width, height - OVERSHOOT, side, cap),
            diagonal((width * 0.62, 0), (right + width * 0.38, CAP_HEIGHT), style.hair * 0.86),
        ]
    )


@glyph("ampersand", "&")
def draw_ampersand(style: Style) -> Drawing:
    width = style.at(604, 716)
    thickness = style.cap_stem * 0.94
    half = thickness * 0.68
    waist = CAP_HEIGHT * 0.53
    return Drawing(
        [
            stroke(
                outer(width * 0.86, CAP_HEIGHT * 0.41, 262, thickness, cut=180),
                outer_clockwise(width * 0.42, -OVERSHOOT, WEST, style.cap_hair),
                outer_clockwise(0, CAP_HEIGHT * 0.265, NORTH, style.cap_stem),
                outer_clockwise(
                    width * 0.32, waist + style.cap_hair * 0.3, 24, style.cap_hair * 0.96
                ),
                outer(width * 0.68, CAP_HEIGHT * 0.775, NORTH, style.cap_stem * 0.88),
                outer(width * 0.4, TOP, WEST, style.cap_hair),
                outer(width * 0.1, CAP_HEIGHT * 0.775, SOUTH, style.cap_stem * 0.92),
                outer(width * 0.22, CAP_HEIGHT * 0.53, 306, thickness, straight=True),
                outer(width - 2 * half, 0, 306, thickness, cut=0),
            )
        ]
    )


@glyph("at", "@")
def draw_at(style: Style) -> Drawing:
    width = style.at(820, 900)
    bottom, top = -130, CAP_HEIGHT
    middle = (bottom + top) / 2
    hair = style.at(50, 78)
    side = style.at(54, 92)
    inner_left, inner_right = width * 0.27, width * 0.7
    reach = style.at(196, 206)
    return Drawing(
        [
            stroke(
                outer_clockwise(width * 0.74, bottom, WEST, hair, straight=True),
                outer_clockwise(width * 0.52, bottom, WEST, hair),
                outer_clockwise(0, middle, NORTH, side),
                outer_clockwise(width * 0.51, top, EAST, hair),
                outer_clockwise(width, middle + 20, SOUTH, side),
                outer_clockwise(width * 0.82, middle - reach, WEST, hair),
                outer_clockwise(
                    inner_right - side, middle - reach * 0.4, NORTH, side, straight=True
                ),
                outer_clockwise(inner_right - side, middle + reach, NORTH, side),
            ),
            *ring(inner_left, middle - reach, inner_right, middle + reach, side, hair),
        ]
    )


def struck(
    style: Style, letter: Sequence[Contour], middle: float, height: float, thickness: float
) -> Drawing:
    """A currency sign: a letter `height` tall with a short bar above and below it."""
    left, right = middle - thickness / 2, middle + thickness / 2
    overlap = height * 0.057
    return tabular(
        style,
        [
            *letter,
            bar(left, height - overlap, right, height + 96),
            bar(left, -96, right, overlap),
        ],
    )


@glyph("dollar", "$")
def draw_dollar(style: Style) -> Drawing:
    letter = draw_capital_s(style)
    middle = style.at(504, 604) / 2
    return struck(style, letter.contours, middle, CAP_HEIGHT, style.cap_hair * 0.84)


@glyph("cent", "¢")
def draw_cent(style: Style) -> Drawing:
    width = style.at(424, 488)
    letter = open_bowl(style, width)
    return struck(style, letter, width * 0.53, style.x_height, style.hair * 0.9)


@glyph("sterling", "£")
def draw_sterling(style: Style) -> Drawing:
    width = style.at(476, 570)
    left = width * 0.17
    return tabular(
        style,
        [
            stroke(
                outer(width * 0.94, CAP_HEIGHT * 0.77, 112, style.cap_hair, cut=202),
                outer(width * 0.6, TOP, WEST, style.cap_hair),
                outer(left, CAP_HEIGHT * 0.7, SOUTH, style.cap_stem, straight=True),
                outer(left, style.cap_hair / 2, SOUTH, style.cap_stem),
            ),
            bar(0, 0, width, style.cap_hair),
            bar(0, CAP_HEIGHT * 0.4, width * 0.76, CAP_HEIGHT * 0.4 + style.cap_hair * 0.88),
        ],
    )


@glyph("yen", "¥")
def draw_yen(style: Style) -> Drawing:
    width = style.at(520, 620)
    thickness = style.cap_stem * 0.92
    half, middle = thickness * 0.6, width / 2
    fork = CAP_HEIGHT * 0.4
    hair = style.cap_hair * 0.74
    return tabular(
        style,
        [
            bar(middle - thickness / 2, 0, middle + thickness / 2, fork + 30),
            diagonal((middle, fork), (half, CAP_HEIGHT), thickness),
            diagonal((middle, fork), (width - half, CAP_HEIGHT), thickness),
            bar(width * 0.1, CAP_HEIGHT * 0.33, width * 0.9, CAP_HEIGHT * 0.33 + hair),
            bar(width * 0.1, CAP_HEIGHT * 0.15, width * 0.9, CAP_HEIGHT * 0.15 + hair),
        ],
    )


@glyph("Euro", "€")
def draw_euro(style: Style) -> Drawing:
    return euro(style, draw_capital_c)


def euro(style: Style, draw_c: Callable[[Style], Drawing]) -> Drawing:
    """A narrowed C with two bars."""
    scale = style.at(0.78, 0.8)
    offset = style.at(62, 54)
    hair = style.cap_hair * 0.76
    bowl = [
        contour.map(lambda point: (offset + point[0] * scale, point[1]))
        for contour in draw_c(style.heavier(1.15, limit=850)).contours
    ]
    end = style.at(390, 440)
    return tabular(
        style,
        [
            *bowl,
            bar(0, CAP_HEIGHT * 0.56 - hair / 2, end, CAP_HEIGHT * 0.56 + hair / 2),
            bar(0, CAP_HEIGHT * 0.41 - hair / 2, end - 22, CAP_HEIGHT * 0.41 + hair / 2),
        ],
    )


@glyph("currency", "¤")
def draw_currency(style: Style) -> Drawing:
    size = style.at(320, 370)
    low, high = MATH_AXIS - size / 2, MATH_AXIS + size / 2
    arm = style.at(70, 60)
    inset = size * 0.16
    thickness = style.hair * 0.9
    corners = [
        ((inset, low + inset), (inset - arm, low + inset - arm)),
        ((size - inset, low + inset), (size - inset + arm, low + inset - arm)),
        ((inset, high - inset), (inset - arm, high - inset + arm)),
        ((size - inset, high - inset), (size - inset + arm, high - inset + arm)),
    ]
    return tabular(
        style,
        [
            *ring(0, low, size, high, style.stem * 0.9, style.hair),
            *[diagonal(start, end, thickness) for start, end in corners],
        ],
    )


@glyph("degree", "°")
def draw_degree(style: Style) -> Drawing:
    size = style.at(236, 280)
    return Drawing(ring(0, TOP - size, size, TOP, style.hair * 0.94, style.hair * 0.86))


SMALL_LETTER = 0.62


def ordinal(style: Style, contours: Sequence[Contour], width: float) -> Drawing:
    small = [
        contour.map(lambda point: (point[0] * SMALL_LETTER, point[1] * SMALL_LETTER))
        for contour in contours
    ]
    lift = CAP_HEIGHT - style.x_height * SMALL_LETTER
    underline_top = lift - 46
    return Drawing(
        [
            *place(small, 0, lift),
            bar(0, underline_top - style.hair * 0.8, width * SMALL_LETTER, underline_top),
        ]
    )


@glyph("ordfeminine", "ª")
def draw_feminine_ordinal(style: Style) -> Drawing:
    bold = style.heavier(1.35, limit=880)
    return ordinal(style, list(draw_lowercase_a(bold).contours), bold.at(410, 494))


@glyph("ordmasculine", "º")
def draw_masculine_ordinal(style: Style) -> Drawing:
    bold = style.heavier(1.35, limit=880)
    return ordinal(style, list(draw_lowercase_o(bold).contours), bold.at(476, 556))


def circled(style: Style, letter: Sequence[Contour], width: float) -> Drawing:
    size = CAP_HEIGHT + 2 * OVERSHOOT
    scale = 0.52
    side = style.at(48, 66)
    centred = [
        contour.map(
            lambda point: (
                size / 2 + (point[0] - width / 2) * scale,
                CAP_HEIGHT / 2 + (point[1] - CAP_HEIGHT / 2) * scale,
            )
        )
        for contour in letter
    ]
    return Drawing([*ring(0, -OVERSHOOT, size, TOP, side, side), *centred])


@glyph("copyright", "©")
def draw_copyright(style: Style) -> Drawing:
    return circled(style, list(draw_capital_c(style).contours), style.at(602, 680))


@glyph("registered", "®")
def draw_registered(style: Style) -> Drawing:
    return circled(style, list(draw_capital_r(style).contours), style.at(520, 620))


@glyph("section", "§")
def draw_section(style: Style) -> Drawing:
    width = style.at(400, 480)
    stem, hair = style.stem * 0.92, style.hair * 0.88
    bottom = -100
    height = (TOP - bottom + hair / 2) / 1.495
    *upper_nodes, _ = double_curve_nodes(style, width, TOP - height, TOP, stem, hair)
    upper = stroke(*upper_nodes)
    return Drawing([upper, half_turn(upper, (width / 2, (TOP + bottom) / 2))])


@glyph("paragraph", "¶")
def draw_paragraph(style: Style) -> Drawing:
    right = style.at(470, 620)
    stem = style.stem * 0.8
    bowl = style.at(250, 290)
    return Drawing(
        [
            half_disc(bowl),
            bar(bowl - 20, -80, bowl - 20 + stem, CAP_HEIGHT),
            bar(right - stem, -80, right, CAP_HEIGHT),
            bar(bowl - 20, CAP_HEIGHT - style.hair, right, CAP_HEIGHT),
        ]
    )


def half_disc(width: float) -> Contour:
    """The solid half bowl of the paragraph sign."""
    bottom = CAP_HEIGHT * 0.42
    return stroke(
        outer(width, CAP_HEIGHT, WEST, (CAP_HEIGHT - bottom) / 2),
        outer(0, (CAP_HEIGHT + bottom) / 2, SOUTH, width - 1),
        outer(width, bottom, EAST, (CAP_HEIGHT - bottom) / 2),
    )


def arrow(style: Style) -> list[Contour]:
    """An arrow that points right along y = 0, from x = 0."""
    length, reach = style.at(640, 700), style.at(190, 226)
    half = style.hair / 2
    slant = style.hair * 1.42
    return [
        bar(0, -half, length - half * 2, half),
        polygon(
            (length, 0),
            (length - reach, reach),
            (length - reach - slant / 2, reach - slant / 2),
            (length - slant, 0),
            (length - reach - slant / 2, -reach + slant / 2),
            (length - reach, -reach),
        ),
    ]


def turned(contours: list[Contour], cosine: int, sine: int) -> list[Contour]:
    return [
        contour.map(
            lambda point: (
                point[0] * cosine - point[1] * sine,
                point[0] * sine + point[1] * cosine,
            )
        )
        for contour in contours
    ]


@glyph("arrowright", "→")
def draw_right_arrow(style: Style) -> Drawing:
    return Drawing(place(arrow(style), 0, MATH_AXIS))


@glyph("arrowleft", "←")
def draw_left_arrow(style: Style) -> Drawing:
    return Drawing(place(turned(arrow(style), -1, 0), 0, MATH_AXIS))


@glyph("arrowup", "↑")
def draw_up_arrow(style: Style) -> Drawing:
    return Drawing(place(turned(arrow(style), 0, 1), 0, MATH_AXIS - style.at(320, 350)))


@glyph("arrowdown", "↓")
def draw_down_arrow(style: Style) -> Drawing:
    return Drawing(place(turned(arrow(style), 0, -1), 0, MATH_AXIS + style.at(320, 350)))


@glyph("trademark", "™")
def draw_trademark(style: Style) -> Drawing:
    stem, bottom = style.at(38, 62), CAP_HEIGHT * 0.58
    t_width, m_left, m_right = 240, 290, style.at(590, 630)
    middle = (m_left + m_right) / 2
    return Drawing(
        [
            bar(0, CAP_HEIGHT - stem, t_width, CAP_HEIGHT),
            bar((t_width - stem) / 2, bottom, (t_width + stem) / 2, CAP_HEIGHT),
            bar(m_left, bottom, m_left + stem, CAP_HEIGHT),
            bar(m_right - stem, bottom, m_right, CAP_HEIGHT),
            diagonal((middle, bottom + 60), (m_left + stem / 2, CAP_HEIGHT), stem),
            diagonal((middle, bottom + 60), (m_right - stem / 2, CAP_HEIGHT), stem),
        ]
    )


@glyph(".notdef")
def draw_missing(style: Style) -> Drawing:
    width = style.at(460, 500)
    inside = bar(style.hair, style.hair, width - style.hair, CAP_HEIGHT - style.hair)
    return Drawing([bar(0, 0, width, CAP_HEIGHT), inside.cut_out()])
