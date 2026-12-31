"""Lowercase letters."""

from fonts.geometry import (
    EAST,
    NORTH,
    SOUTH,
    WEST,
    Contour,
    Node,
    bar,
    diagonal,
    ellipse,
    half_turn,
    limb,
    mirror,
    point_along,
    polygon,
    ring,
    stroke,
)
from fonts.rising_sans.style import (
    ASCENDER,
    DESCENDER,
    OVERSHOOT,
    Style,
    glyph,
    outer,
    outer_clockwise,
    rising_stem,
)
from fonts.typeface import Component, Drawing

BOTTOM = -OVERSHOOT


def left_bowl(style: Style, width: float) -> Contour:
    """The open bowl of d, g and q, which ends inside a stem at `width`."""
    inside_stem = width - style.stem * 0.5
    crown = width * 0.47
    return stroke(
        outer(inside_stem, style.x_height * 0.79, 128, style.joint),
        outer(crown, style.x_top, WEST, style.hair),
        outer(0, style.x_height / 2, SOUTH, style.stem),
        outer(crown, BOTTOM, EAST, style.hair),
        outer(inside_stem, style.x_height * 0.21, 52, style.joint),
    )


def right_bowl(style: Style, width: float) -> Contour:
    return mirror(left_bowl(style, width), width / 2)


def bowl_width(style: Style) -> float:
    return style.at(462, 540)


def arch(style: Style, left: float, width: float) -> Contour:
    """The shoulder of n, h and m, from inside the stem at `left` down to the baseline."""
    right = left + width
    return stroke(
        outer_clockwise(left + style.stem * 0.5, style.x_height * 0.76, 54, style.joint),
        outer_clockwise(left + width * 0.57, style.x_top, EAST, style.hair),
        outer_clockwise(right, style.x_height * 0.6, SOUTH, style.stem, straight=True),
        outer_clockwise(right, 0, SOUTH, style.stem),
    )


def arch_width(style: Style) -> float:
    return style.at(424, 502)


@glyph("a", "a")
def draw_a(style: Style) -> Drawing:
    right = style.at(410, 494)
    shelf = style.x_height * 0.575
    return Drawing(
        [
            stroke(
                outer_clockwise(
                    style.at(34, 22), style.x_height * style.opened(0.8), 62, style.hair, cut=128
                ),
                outer_clockwise(right * 0.5, style.x_top, EAST, style.hair),
                outer_clockwise(right, style.x_height * 0.63, SOUTH, style.stem, straight=True),
                outer_clockwise(right, 0, SOUTH, style.stem),
            ),
            stroke(
                outer(right - style.stem / 2, shelf, WEST, style.hair * 0.92, straight=True),
                outer(right * 0.5, shelf, WEST, style.hair * 0.92),
                outer(0, style.x_height * 0.275, SOUTH, style.stem * 0.98),
                outer(right * 0.43, BOTTOM, EAST, style.hair),
                outer(right - style.stem / 2, style.x_height * 0.2, 50, style.joint),
            ),
        ],
        anchors={"top": (right * 0.5, style.x_height)},
    )


@glyph("b", "b")
def draw_b(style: Style) -> Drawing:
    width = bowl_width(style)
    return Drawing([rising_stem(style, 0, 0, style.stem, ASCENDER), right_bowl(style, width)])


@glyph("c", "c")
def draw_c(style: Style) -> Drawing:
    width = style.at(424, 488)
    return Drawing(
        open_bowl(style, width),
        anchors={"top": (width * 0.54, style.x_height), "bottom": (width * 0.54, 0)},
    )


def open_bowl(style: Style, width: float) -> list[Contour]:
    crown = width * 0.53
    return [
        stroke(
            outer(width, style.x_height * style.opened(0.735), 112, style.hair, cut=200),
            outer(crown, style.x_top, WEST, style.hair),
            outer(0, style.x_height / 2, SOUTH, style.stem),
            outer(crown, BOTTOM, EAST, style.hair),
            outer(width, style.x_height * style.opened(0.265), 68, style.hair, cut=160),
        )
    ]


@glyph("d", "d")
def draw_d(style: Style) -> Drawing:
    width = bowl_width(style)
    return Drawing(
        [left_bowl(style, width), rising_stem(style, width - style.stem, 0, style.stem, ASCENDER)]
    )


@glyph("e", "e")
def draw_e(style: Style) -> Drawing:
    width = style.at(456, 532)
    crown = width * 0.5
    shelf = style.x_height * 0.45
    return Drawing(
        [
            stroke(
                outer(width, shelf, NORTH, style.stem * 0.96),
                outer(crown, style.x_top, WEST, style.hair),
                outer(0, style.x_height / 2, SOUTH, style.stem),
                outer(crown * 1.06, BOTTOM, EAST, style.hair),
                outer(width * 0.95, style.x_height * style.opened(0.21), 56, style.hair, cut=144),
            ),
            bar(style.stem / 2, shelf, width - style.stem / 2, shelf + style.hair * 0.88),
        ],
        anchors={"top": (crown, style.x_height)},
    )


@glyph("f", "f")
def draw_f(style: Style) -> Drawing:
    left = style.at(92, 70)
    right = left + style.at(238, 300)
    return Drawing(
        [
            stroke(
                outer(right, ASCENDER, WEST, style.hair, straight=True),
                outer(left + style.stem + style.at(80, 74), ASCENDER, WEST, style.hair),
                outer(left, ASCENDER - style.at(170, 200), SOUTH, style.stem, straight=True),
                outer(left, 0, SOUTH, style.stem),
            ),
            bar(0, style.x_height - style.hair, right - 14, style.x_height),
        ]
    )


@glyph("g", "g")
def draw_g(style: Style) -> Drawing:
    width = bowl_width(style)
    return Drawing(
        [
            left_bowl(style, width),
            rising_stem(
                style, width - style.stem, style.x_height * 0.3, style.stem, style.x_height
            ),
            stroke(
                outer_clockwise(width, style.x_height * 0.4, SOUTH, style.stem, straight=True),
                outer_clockwise(width, -style.at(30, 10), SOUTH, style.stem),
                outer_clockwise(width * 0.48, DESCENDER - OVERSHOOT, WEST, style.hair),
                outer_clockwise(style.at(42, 30), DESCENDER * 0.58, 130, style.hair, cut=50),
            ),
        ],
        anchors={"top": (width * 0.5, style.x_height)},
    )


@glyph("h", "h")
def draw_h(style: Style) -> Drawing:
    return Drawing(
        [rising_stem(style, 0, 0, style.stem, ASCENDER), arch(style, 0, arch_width(style))]
    )


@glyph("dotlessi", "ı")
def draw_dotless_i(style: Style) -> Drawing:
    return Drawing(
        [rising_stem(style, 0, 0, style.stem, style.x_height)],
        anchors={"top": (style.stem / 2, style.x_height)},
    )


@glyph("dotlessj", "ȷ")
def draw_dotless_j(style: Style) -> Drawing:
    hook = style.at(150, 200)
    return Drawing(
        [
            rising_stem(style, 0, 0, style.stem, style.x_height),
            stroke(
                outer_clockwise(style.stem, 80, SOUTH, style.stem, straight=True),
                outer_clockwise(style.stem, DESCENDER + style.at(140, 176), SOUTH, style.stem),
                outer_clockwise(style.stem - hook, DESCENDER, WEST, style.hair, straight=True),
                outer_clockwise(style.stem - hook - 24, DESCENDER, WEST, style.hair),
            ),
        ],
        anchors={"top": (style.stem / 2, style.x_height)},
    )


def tittle(style: Style) -> Contour:
    radius = style.stem * style.at(0.62, 0.57)
    middle = style.x_height + style.at(156, 172)
    return ellipse(
        style.stem / 2 - radius, middle - radius, style.stem / 2 + radius, middle + radius, 0.5523
    )


@glyph("i", "i")
def draw_i(style: Style) -> Drawing:
    return Drawing([rising_stem(style, 0, 0, style.stem, style.x_height), tittle(style)])


@glyph("j", "j")
def draw_j(style: Style) -> Drawing:
    return Drawing([*draw_dotless_j(style).contours, tittle(style)])


@glyph("k", "k")
def draw_k(style: Style) -> Drawing:
    right = style.at(420, 520)
    thickness = style.stem * 0.94
    half = thickness * 0.68
    arm_start, arm_end = (
        (style.stem * 0.6, style.x_height * 0.31),
        (right - half - 12, style.x_height),
    )
    return Drawing(
        [
            rising_stem(style, 0, 0, style.stem, ASCENDER),
            limb(arm_start, arm_end, thickness * 0.9),
            diagonal((right - half, 0), point_along(arm_start, arm_end, 0.28), thickness * 0.96),
        ]
    )


@glyph("l", "l")
def draw_l(style: Style) -> Drawing:
    foot = style.stem + style.at(92, 104)
    return Drawing(
        [
            rising_stem(style, 0, style.x_height * 0.3, style.stem, ASCENDER),
            stroke(
                outer(0, style.x_height * 0.4, SOUTH, style.stem, straight=True),
                outer(0, style.at(128, 164), SOUTH, style.stem),
                outer(foot - 20, 0, EAST, style.hair, straight=True),
                outer(foot, 0, EAST, style.hair),
            ),
        ]
    )


@glyph("m", "m")
def draw_m(style: Style) -> Drawing:
    span = style.at(388, 452)
    second = span - style.stem
    return Drawing(
        [
            rising_stem(style, 0, 0, style.stem, style.x_height),
            arch(style, 0, span),
            arch(style, second, span),
        ]
    )


@glyph("n", "n")
def draw_n(style: Style) -> Drawing:
    width = arch_width(style)
    return Drawing(
        [rising_stem(style, 0, 0, style.stem, style.x_height), arch(style, 0, width)],
        anchors={"top": (width * 0.52, style.x_height)},
    )


@glyph("o", "o")
def draw_o(style: Style) -> Drawing:
    width = style.at(476, 556)
    return Drawing(
        ring(0, BOTTOM, width, style.x_top, style.stem, style.hair),
        anchors={"top": (width / 2, style.x_height)},
    )


@glyph("p", "p")
def draw_p(style: Style) -> Drawing:
    return Drawing(
        [
            rising_stem(style, 0, DESCENDER, style.stem, style.x_height),
            right_bowl(style, bowl_width(style)),
        ]
    )


@glyph("q", "q")
def draw_q(style: Style) -> Drawing:
    width = bowl_width(style)
    return Drawing(
        [
            left_bowl(style, width),
            rising_stem(style, width - style.stem, DESCENDER, style.stem, style.x_height),
        ]
    )


@glyph("r", "r")
def draw_r(style: Style) -> Drawing:
    right = style.at(240, 318)
    return Drawing(
        [
            rising_stem(style, 0, 0, style.stem, style.x_height),
            stroke(
                outer_clockwise(style.stem * 0.5, style.x_height * 0.72, 58, style.joint),
                outer_clockwise(
                    right - 26, style.x_top - 4, EAST, style.hair * 1.06, straight=True
                ),
                outer_clockwise(right, style.x_top - 4, EAST, style.hair * 1.06),
            ),
        ],
        anchors={"top": (right * 0.55, style.x_height)},
    )


def double_curve_nodes(
    style: Style, width: float, bottom: float, top: float, stem: float, hair: float
) -> list[Node]:
    """The path of s, from its upper end to its lower one."""
    height = top - bottom
    crown = width * 0.5
    return [
        outer(width * 0.94, bottom + height * style.opened(0.79), 122, hair, cut=212),
        outer(crown, top, WEST, hair),
        outer(width * 0.035, bottom + height * 0.725, SOUTH, stem * 0.95),
        Node(crown, bottom + height * 0.505, -17, stem * 0.94),
        outer_clockwise(width, bottom + height * 0.275, SOUTH, stem * 0.97),
        outer_clockwise(crown, bottom, WEST, hair),
        outer_clockwise(0, bottom + height * style.opened(0.215), 122, hair, cut=32),
    ]


@glyph("s", "s")
def draw_s(style: Style) -> Drawing:
    width = style.at(382, 470)
    return Drawing(
        [stroke(*double_curve_nodes(style, width, BOTTOM, style.x_top, style.stem, style.hair))],
        anchors={"top": (width / 2, style.x_height), "bottom": (width / 2, 0)},
    )


@glyph("t", "t")
def draw_t(style: Style) -> Drawing:
    left = style.at(78, 66)
    right = left + style.at(200, 266)
    return Drawing(
        [
            rising_stem(
                style, left, style.x_height * 0.4, style.stem, style.x_height + style.at(136, 146)
            ),
            stroke(
                outer(left, style.x_height * 0.5, SOUTH, style.stem, straight=True),
                outer(left, style.at(140, 176), SOUTH, style.stem),
                outer(right - 26, 0, EAST, style.hair, straight=True),
                outer(right, 0, EAST, style.hair),
            ),
            bar(0, style.x_height - style.hair, right - 6, style.x_height),
        ]
    )


@glyph("u", "u")
def draw_u(style: Style) -> Drawing:
    width = arch_width(style)
    centre = (width / 2, style.x_height / 2)
    return Drawing(
        [
            half_turn(arch(style, 0, width), centre),
            rising_stem(style, 0, style.x_height * 0.5, style.stem, style.x_height),
            rising_stem(style, width - style.stem, 0, style.stem, style.x_height),
        ],
        anchors={"top": (width / 2, style.x_height)},
    )


def wedge(style: Style, left: float, right: float, top: float, thickness: float) -> list[Contour]:
    """Two diagonals that meet at the baseline."""
    middle = (left + right) / 2
    half = thickness * 0.53
    spread = thickness * 0.1
    return [
        diagonal((middle - spread, 0), (left + half, top), thickness),
        diagonal((middle + spread, 0), (right - half, top), thickness * 0.95),
    ]


@glyph("v", "v")
def draw_v(style: Style) -> Drawing:
    width = style.at(440, 540)
    return Drawing(wedge(style, 0, width, style.x_height, style.stem * 0.95))


@glyph("w", "w")
def draw_w(style: Style) -> Drawing:
    half = style.at(352, 424)
    overlap = style.stem * 0.98
    thickness = style.stem * 0.88
    return Drawing(
        [
            *wedge(style, 0, half, style.x_height, thickness),
            *wedge(style, half - overlap, 2 * half - overlap, style.x_height, thickness),
        ],
        anchors={"top": (half - overlap / 2, style.x_height)},
    )


@glyph("x", "x")
def draw_x(style: Style) -> Drawing:
    width = style.at(430, 540)
    thickness = style.stem * 0.94
    half = thickness * 0.62
    return Drawing(
        [
            diagonal((half, 0), (width - half - 8, style.x_height), thickness * 0.94),
            diagonal((width - half, 0), (half + 8, style.x_height), thickness),
        ]
    )


@glyph("y", "y")
def draw_y(style: Style) -> Drawing:
    width = style.at(440, 540)
    thickness = style.stem * 0.95
    half = thickness * 0.53
    middle = width / 2
    slope = (width - half - middle) / style.x_height
    return Drawing(
        [
            diagonal((middle - thickness * 0.03, 0), (half, style.x_height), thickness),
            diagonal(
                (middle + slope * DESCENDER, DESCENDER),
                (width - half, style.x_height),
                thickness * 0.95,
            ),
        ],
        anchors={"top": (width / 2, style.x_height)},
    )


@glyph("z", "z")
def draw_z(style: Style) -> Drawing:
    width = style.at(398, 478)
    half = style.stem * 0.62
    return Drawing(
        [
            bar(0, style.x_height - style.hair, width - 6, style.x_height),
            bar(0, 0, width, style.hair),
            diagonal(
                (half, style.hair / 2),
                (width - 6 - half, style.x_height - style.hair / 2),
                style.stem * 0.94,
            ),
        ],
        anchors={"top": (width / 2, style.x_height)},
    )


@glyph("germandbls", "ß")
def draw_sharp_s(style: Style) -> Drawing:
    right = style.at(436, 520)
    waist = ASCENDER * 0.56
    return Drawing(
        [
            stroke(
                outer_clockwise(0, 0, NORTH, style.stem, straight=True),
                outer_clockwise(0, ASCENDER * 0.72, NORTH, style.stem),
                outer_clockwise(right * 0.5, ASCENDER + OVERSHOOT, EAST, style.hair),
                outer_clockwise(right * 0.92, ASCENDER * 0.775, SOUTH, style.stem * 0.92),
                outer_clockwise(right * 0.48, waist - style.hair * 0.45, WEST, style.hair * 0.9),
            ),
            stroke(
                outer_clockwise(right * 0.48, waist + style.hair * 0.45, EAST, style.hair * 0.9),
                outer_clockwise(right, waist * 0.48, SOUTH, style.stem),
                outer_clockwise(right * 0.58, BOTTOM, WEST, style.hair, straight=True),
                outer_clockwise(right * 0.42, BOTTOM, WEST, style.hair),
            ),
        ]
    )


@glyph("ae", "æ")
def draw_ae(style: Style) -> Drawing:
    seam = style.at(410, 494) - style.stem
    letter_e = [
        contour.map(lambda point: (point[0] + seam, point[1])) for contour in draw_e(style).contours
    ]
    return Drawing([*draw_a(style).contours, *letter_e])


@glyph("oe", "œ")
def draw_oe(style: Style) -> Drawing:
    seam = style.at(476, 556) - style.stem
    letter_e = [
        contour.map(lambda point: (point[0] + seam, point[1])) for contour in draw_e(style).contours
    ]
    return Drawing([*draw_o(style).contours, *letter_e])


@glyph("oslash", "ø")
def draw_o_slash(style: Style) -> Drawing:
    width = style.at(476, 556)
    slash = diagonal((width * 0.1, -46), (width * 0.9, style.x_height + 46), style.hair * 0.8)
    return Drawing([*draw_o(style).contours, slash])


@glyph("thorn", "þ")
def draw_thorn(style: Style) -> Drawing:
    return Drawing(
        [
            rising_stem(style, 0, DESCENDER, style.stem, ASCENDER),
            right_bowl(style, bowl_width(style)),
        ]
    )


@glyph("eth", "ð")
def draw_eth(style: Style) -> Drawing:
    width = style.at(476, 556)
    return Drawing(
        [
            *ring(0, BOTTOM, width, style.x_height * 0.92, style.stem, style.hair),
            stroke(
                outer(width, style.x_height * 0.45, NORTH, style.stem),
                outer(width * 0.26, ASCENDER, 155, style.hair),
            ),
            polygon(
                (width * 0.24, ASCENDER * 0.75),
                (width * 0.88, ASCENDER * 0.87),
                (width * 0.88, ASCENDER * 0.87 + style.hair * 0.8),
                (width * 0.24, ASCENDER * 0.75 + style.hair * 0.8),
            ),
        ]
    )


@glyph("mu", "µ")
def draw_mu(style: Style) -> Drawing:
    return Drawing([*draw_u(style).contours, bar(0, DESCENDER, style.stem, style.x_height * 0.6)])


@glyph("ccedilla", "ç")
def draw_c_cedilla(_: Style) -> Drawing:
    return Drawing(components=[Component("c"), Component("cedillacomb", attach="bottom")])
