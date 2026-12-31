"""The rest of the lowercase, drawn from the key letters and the hard ones."""

from fonts.geometry import (
    EAST,
    NORTH,
    SOUTH,
    WEST,
    Contour,
    bar,
    diagonal,
    half_turn,
    mirror,
    polygon,
    stroke,
)
from fonts.rising_display.hard_letters import outer, outer_clockwise
from fonts.rising_display.key_letters import arch, wedge
from fonts.rising_display.style import ASCENDER, DESCENDER, Style, glyph, rising_stem
from fonts.typeface import Drawing


def left_bowl(style: Style) -> Contour:
    """The bowl of d and q, open to the stem at its right."""
    right, height = style.width, style.x_height
    overshoot, stem, hair = style.recipe.overshoot, style.stem, style.hair
    return stroke(
        outer(right - stem / 2, height * 0.84, 125, hair * 0.6),
        outer(right * 0.42, height + overshoot, WEST, hair),
        outer(0, height * 0.64, SOUTH, stem, straight=True),
        outer(0, height * 0.36, SOUTH, stem),
        outer(right * 0.42, -overshoot, EAST, hair),
        outer(right - stem / 2, height * 0.16, 55, hair * 0.6),
    )


def right_bowl(style: Style) -> Contour:
    return mirror(left_bowl(style), style.width / 2)


@glyph("b", "b")
def draw_b(style: Style) -> Drawing:
    return Drawing([rising_stem(style, 0, style.stem, ASCENDER), right_bowl(style)])


@glyph("d", "d")
def draw_d(style: Style) -> Drawing:
    left = style.width - style.stem
    return Drawing([left_bowl(style), rising_stem(style, left, style.stem, ASCENDER)])


@glyph("p", "p")
def draw_p(style: Style) -> Drawing:
    stem = rising_stem(style, 0, style.stem, style.x_height)
    return Drawing([stem, bar(0, DESCENDER, style.stem, style.x_height / 2), right_bowl(style)])


@glyph("q", "q")
def draw_q(style: Style) -> Drawing:
    left = style.width - style.stem
    stem = rising_stem(style, left, style.stem, style.x_height)
    return Drawing([left_bowl(style), stem, bar(left, DESCENDER, style.width, style.x_height / 2)])


@glyph("c", "c")
def draw_c(style: Style) -> Drawing:
    width, height = style.width * 0.97, style.x_height
    overshoot, stem, hair = style.recipe.overshoot, style.stem, style.hair
    return Drawing(
        [
            stroke(
                outer(width, height * 0.66, NORTH, stem * 0.96),
                outer(width * 0.51, height + overshoot, WEST, hair),
                outer(0, height * 0.62, SOUTH, stem, straight=True),
                outer(0, height * 0.38, SOUTH, stem),
                outer(width * 0.51, -overshoot, EAST, hair),
                outer(width, height * 0.34, NORTH, stem * 0.96),
            )
        ]
    )


@glyph("f", "f")
def draw_f(style: Style) -> Drawing:
    left, stem, hair = style.stem * 0.36, style.stem, style.hair
    right = left + stem * 1.62
    hook = stroke(
        outer(right, ASCENDER, WEST, hair, straight=True),
        outer(left + stem * 1.25, ASCENDER, WEST, hair),
        outer(left, ASCENDER - stem * 1.1, SOUTH, stem, straight=True),
        outer(left, 0, SOUTH, stem),
    )
    return Drawing([hook, bar(0, style.x_height - hair * 0.88, right, style.x_height)])


@glyph("h", "h")
def draw_h(style: Style) -> Drawing:
    return Drawing([rising_stem(style, 0, style.stem, ASCENDER), arch(style, 0, style.width)])


@glyph("dotlessi", "ı")
def draw_dotless_i(style: Style) -> Drawing:
    return Drawing([rising_stem(style, 0, style.stem, style.x_height)])


def dot(style: Style) -> Contour:
    """The dot of i and j, as wide as the stem and cut like it."""
    bottom, top = style.x_height + 48, ASCENDER + 40
    climb = style.stem * style.recipe.rise * 0.5
    return polygon((0, bottom), (style.stem, bottom), (style.stem, top), (0, top - climb))


@glyph("i", "i")
def draw_i(style: Style) -> Drawing:
    return Drawing([rising_stem(style, 0, style.stem, style.x_height), dot(style)])


def hooked_stem(style: Style) -> list[Contour]:
    stem, hair = style.stem, style.hair * 0.9
    hook = stroke(
        outer_clockwise(stem, style.x_height * 0.3, SOUTH, stem, straight=True),
        outer_clockwise(stem, 0, SOUTH, stem),
        outer_clockwise(-stem * 0.1, DESCENDER, WEST, hair, straight=True),
        outer_clockwise(-stem * 0.42, DESCENDER, WEST, hair),
    )
    return [rising_stem(style, 0, stem, style.x_height), hook]


@glyph("dotlessj", "ȷ")
def draw_dotless_j(style: Style) -> Drawing:
    return Drawing(hooked_stem(style))


@glyph("j", "j")
def draw_j(style: Style) -> Drawing:
    return Drawing([*hooked_stem(style), dot(style)])


@glyph("k", "k")
def draw_k(style: Style) -> Drawing:
    stem, height, right = style.stem, style.x_height, style.width * 1.04
    arm = diagonal((stem * 0.5, height * 0.1), (right - stem * 0.6, height), stem * 0.86)
    leg = diagonal((right - stem * 0.52, 0), (stem * 1.3, height * 0.62), stem * 0.96)
    return Drawing([rising_stem(style, 0, stem, ASCENDER), arm, leg])


@glyph("l", "l")
def draw_l(style: Style) -> Drawing:
    return Drawing([rising_stem(style, 0, style.stem, ASCENDER)])


@glyph("m", "m")
def draw_m(style: Style) -> Drawing:
    span = style.width * 0.95
    step = span - style.stem
    return Drawing(
        [
            rising_stem(style, 0, style.stem, style.x_height),
            arch(style, 0, span),
            arch(style, step, span),
        ]
    )


@glyph("r", "r")
def draw_r(style: Style) -> Drawing:
    stem, height, hair = style.stem, style.x_height, style.hair * 1.12
    right = stem * 2.02
    ear = stroke(
        outer_clockwise(stem / 2, height * 0.7, 68, style.hair * 0.7),
        outer_clockwise(stem * 1.75, height + style.recipe.overshoot, EAST, hair),
        outer_clockwise(right, height + style.recipe.overshoot * 0.4, -8, hair, cut=NORTH),
    )
    return Drawing([rising_stem(style, 0, stem, height), ear])


@glyph("t", "t")
def draw_t(style: Style) -> Drawing:
    left, stem, hair = style.stem * 0.36, style.stem, style.hair
    right = left + stem * 1.66
    height = style.x_height
    foot = stroke(
        outer(left, height * 0.6, SOUTH, stem, straight=True),
        outer(left, stem * 0.95, SOUTH, stem),
        outer(left + stem * 1.2, 0, EAST, hair, straight=True),
        outer(right, 0, EAST, hair),
    )
    top = height + stem
    climb = stem * style.recipe.rise
    post = polygon(
        (left, height / 2), (left + stem, height / 2), (left + stem, top), (left, top - climb)
    )
    return Drawing([post, foot, bar(0, height - hair * 0.88, right, height)])


@glyph("u", "u")
def draw_u(style: Style) -> Drawing:
    centre = style.width / 2, style.x_height / 2
    turned = half_turn(arch(style, 0, style.width, style.stem * style.recipe.rise), centre)
    right_stem = rising_stem(style, style.width - style.stem, style.stem, style.x_height)
    return Drawing([turned, right_stem])


@glyph("w", "w")
def draw_w(style: Style) -> Drawing:
    span, thickness, point = style.width * 0.98, style.stem * 0.94, style.stem * 0.98
    first = polygon(*wedge(span, style.x_height, thickness, point))
    step = span - thickness
    return Drawing([first, first.map(lambda place: (place[0] + step, place[1]))])


@glyph("x", "x")
def draw_x(style: Style) -> Drawing:
    width, height = style.width * 1.08, style.x_height
    inset = style.stem * 0.6
    return Drawing(
        [
            diagonal((inset, 0), (width - inset, height), style.stem * 0.92),
            diagonal((width - inset, 0), (inset, height), style.stem),
        ]
    )


@glyph("y", "y")
def draw_y(style: Style) -> Drawing:
    width, thickness, point = style.width * 1.08, style.stem * 1.08, style.stem * 1.05
    height = style.x_height
    left = (width - point) / 2
    slope = left / height
    top = height * 0.1
    low, high = left + DESCENDER * slope, left + top * slope
    tail = polygon((low, DESCENDER), (low + point, DESCENDER), (high + point, top), (high, top))
    return Drawing([polygon(*wedge(width, height, thickness, point)), tail])


@glyph("z", "z")
def draw_z(style: Style) -> Drawing:
    width, height, hair = style.width * 0.92, style.x_height, style.hair
    inset = style.stem * 0.62
    slash = diagonal((inset, hair / 2), (width - inset, height - hair / 2), style.stem * 0.9)
    return Drawing([bar(0, 0, width, hair), slash, bar(0, height - hair, width, height)])
