"""Capital letters."""

from fonts.geometry import (
    EAST,
    NORTH,
    SOUTH,
    WEST,
    Contour,
    bar,
    diagonal,
    limb,
    point_along,
    polygon,
    ring,
    stroke,
)
from fonts.rising_sans.lowercase import double_curve_nodes
from fonts.rising_sans.style import (
    CAP_HEIGHT,
    OVERSHOOT,
    Style,
    glyph,
    outer,
    outer_clockwise,
)
from fonts.typeface import Component, Drawing

TOP = CAP_HEIGHT + OVERSHOOT
BOTTOM = -OVERSHOOT
MIDDLE = CAP_HEIGHT / 2


def stem(style: Style, left: float = 0) -> Contour:
    return bar(left, 0, left + style.cap_stem, CAP_HEIGHT)


def lobe(
    style: Style, right: float, bottom: float, top: float, turn: float, hair: float
) -> Contour:
    """A half bowl from the stem: straight arms joined by a curve `turn` wide."""
    inside_stem = style.cap_stem / 2
    return stroke(
        outer_clockwise(inside_stem, top, EAST, hair, straight=True),
        outer_clockwise(right - turn, top, EAST, hair),
        outer_clockwise(right, (bottom + top) / 2, SOUTH, style.cap_stem),
        outer_clockwise(right - turn, bottom, WEST, hair, straight=True),
        outer_clockwise(inside_stem, bottom, WEST, hair),
    )


@glyph("A", "A")
def draw_a(style: Style) -> Drawing:
    width = style.at(610, 730)
    thickness = style.cap_stem * 0.95
    half = thickness * 0.54
    middle = width / 2
    spread = thickness * 0.12
    crossbar = CAP_HEIGHT * 0.235
    inset = middle * crossbar / CAP_HEIGHT + half
    return Drawing(
        [
            diagonal((half, 0), (middle - spread, CAP_HEIGHT), thickness * 0.95),
            diagonal((width - half, 0), (middle + spread, CAP_HEIGHT), thickness),
            bar(inset, crossbar, width - inset, crossbar + style.cap_hair * 0.88),
        ],
        anchors={"top": (middle, CAP_HEIGHT)},
    )


@glyph("B", "B")
def draw_b(style: Style) -> Drawing:
    waist = CAP_HEIGHT * 0.525
    hair = style.cap_hair * 0.92
    return Drawing(
        [
            stem(style),
            lobe(style, style.at(488, 580), waist - hair / 2, CAP_HEIGHT, style.at(178, 206), hair),
            lobe(style, style.at(520, 618), 0, waist + hair / 2, style.at(200, 226), hair),
        ]
    )


@glyph("C", "C")
def draw_c(style: Style) -> Drawing:
    width = style.at(602, 680)
    crown = width * 0.53
    return Drawing(
        [
            stroke(
                outer(width, CAP_HEIGHT * style.opened(0.725), 108, style.cap_hair, cut=196),
                outer(crown, TOP, WEST, style.cap_hair),
                outer(0, MIDDLE, SOUTH, style.cap_stem),
                outer(crown, BOTTOM, EAST, style.cap_hair),
                outer(width, CAP_HEIGHT * style.opened(0.275), 72, style.cap_hair, cut=164),
            )
        ],
        anchors={"top": (crown, CAP_HEIGHT), "bottom": (crown, 0)},
    )


@glyph("D", "D")
def draw_d(style: Style) -> Drawing:
    right = style.at(584, 670)
    return Drawing(
        [stem(style), lobe(style, right, 0, CAP_HEIGHT, style.at(330, 370), style.cap_hair)]
    )


def arms(style: Style, *arms_: tuple[float, float]) -> list[Contour]:
    """Horizontal arms, each given by its bottom and its right end."""
    return [
        bar(style.cap_stem / 2, bottom, right, bottom + style.cap_hair) for bottom, right in arms_
    ]


@glyph("E", "E")
def draw_e(style: Style) -> Drawing:
    right = style.at(456, 530)
    middle = CAP_HEIGHT * 0.515 - style.cap_hair / 2
    return Drawing(
        [
            stem(style),
            *arms(
                style, (0, right), (middle, right - 34), (CAP_HEIGHT - style.cap_hair, right - 6)
            ),
        ],
        anchors={"top": (right * 0.53, CAP_HEIGHT)},
    )


@glyph("F", "F")
def draw_f(style: Style) -> Drawing:
    right = style.at(444, 520)
    middle = CAP_HEIGHT * 0.47 - style.cap_hair / 2
    return Drawing(
        [stem(style), *arms(style, (middle, right - 34), (CAP_HEIGHT - style.cap_hair, right))]
    )


@glyph("G", "G")
def draw_g(style: Style) -> Drawing:
    width = style.at(630, 716)
    crown = width * 0.52
    shelf = CAP_HEIGHT * 0.5
    return Drawing(
        [
            stroke(
                outer(
                    width * 0.965, CAP_HEIGHT * style.opened(0.735), 112, style.cap_hair, cut=200
                ),
                outer(crown, TOP, WEST, style.cap_hair),
                outer(0, MIDDLE, SOUTH, style.cap_stem),
                outer(crown, BOTTOM, EAST, style.cap_hair),
                outer(width, CAP_HEIGHT * 0.36, NORTH, style.cap_stem * 0.94, straight=True),
                outer(width, shelf, NORTH, style.cap_stem * 0.94),
            ),
            bar(width * 0.54, shelf - style.cap_hair, width - style.cap_stem / 2, shelf),
        ],
        anchors={"top": (crown, CAP_HEIGHT)},
    )


@glyph("H", "H")
def draw_h(style: Style) -> Drawing:
    right = style.at(572, 660)
    middle = CAP_HEIGHT * 0.515 - style.cap_hair / 2
    return Drawing(
        [
            stem(style),
            stem(style, right - style.cap_stem),
            *arms(style, (middle, right - style.cap_stem / 2)),
        ]
    )


@glyph("I", "I")
def draw_i(style: Style) -> Drawing:
    return Drawing([stem(style)], anchors={"top": (style.cap_stem / 2, CAP_HEIGHT)})


@glyph("J", "J")
def draw_j(style: Style) -> Drawing:
    right = style.at(424, 512)
    return Drawing(
        [
            stroke(
                outer_clockwise(right, CAP_HEIGHT, SOUTH, style.cap_stem, straight=True),
                outer_clockwise(right, CAP_HEIGHT * 0.29, SOUTH, style.cap_stem),
                outer_clockwise(right * 0.49, BOTTOM, WEST, style.cap_hair),
                outer_clockwise(0, CAP_HEIGHT * 0.25, 100, style.cap_hair, cut=10),
            )
        ]
    )


@glyph("K", "K")
def draw_k(style: Style) -> Drawing:
    right = style.at(562, 676)
    thickness = style.cap_stem * 0.95
    half = thickness * 0.66
    arm_start = (style.cap_stem * 0.6, CAP_HEIGHT * 0.3)
    arm_end = (right - half - 16, CAP_HEIGHT)
    return Drawing(
        [
            stem(style),
            limb(arm_start, arm_end, thickness * 0.9),
            diagonal((right - half, 0), point_along(arm_start, arm_end, 0.28), thickness * 0.96),
        ]
    )


@glyph("L", "L")
def draw_l(style: Style) -> Drawing:
    return Drawing([stem(style), *arms(style, (0, style.at(432, 508)))])


@glyph("M", "M")
def draw_m(style: Style) -> Drawing:
    right = style.at(706, 836)
    thickness = style.cap_stem * 0.9
    half = thickness * 0.54
    middle = right / 2
    spread = thickness * 0.1
    return Drawing(
        [
            stem(style),
            stem(style, right - style.cap_stem),
            diagonal((middle - spread, CAP_HEIGHT * 0.12), (half, CAP_HEIGHT), thickness),
            diagonal((middle + spread, CAP_HEIGHT * 0.12), (right - half, CAP_HEIGHT), thickness),
        ]
    )


@glyph("N", "N")
def draw_n(style: Style) -> Drawing:
    right = style.at(588, 690)
    half = style.cap_stem * 0.6
    return Drawing(
        [
            stem(style),
            stem(style, right - style.cap_stem),
            diagonal((right - half, 0), (half, CAP_HEIGHT), style.cap_stem),
        ],
        anchors={"top": (right / 2, CAP_HEIGHT)},
    )


def round_width(style: Style) -> float:
    return style.at(664, 754)


@glyph("O", "O")
def draw_o(style: Style) -> Drawing:
    width = round_width(style)
    return Drawing(
        ring(0, BOTTOM, width, TOP, style.cap_stem, style.cap_hair),
        anchors={"top": (width / 2, CAP_HEIGHT)},
    )


@glyph("P", "P")
def draw_p(style: Style) -> Drawing:
    bottom = CAP_HEIGHT * 0.4
    return Drawing(
        [
            stem(style),
            lobe(style, style.at(502, 600), bottom, CAP_HEIGHT, style.at(196, 230), style.cap_hair),
        ]
    )


@glyph("Q", "Q")
def draw_q(style: Style) -> Drawing:
    width = round_width(style)
    half = style.cap_stem * 0.6
    tail = diagonal(
        (width - half + 14, -34), (width * 0.62, CAP_HEIGHT * 0.27), style.cap_stem * 0.88
    )
    return Drawing([*draw_o(style).contours, tail])


@glyph("R", "R")
def draw_r(style: Style) -> Drawing:
    right = style.at(504, 602)
    bottom = CAP_HEIGHT * 0.41
    half = style.cap_stem * 0.6
    return Drawing(
        [
            stem(style),
            lobe(style, right, bottom, CAP_HEIGHT, style.at(196, 230), style.cap_hair),
            diagonal(
                (right + style.at(24, 34) - half, 0),
                (right * 0.52, bottom + style.cap_hair / 2),
                style.cap_stem * 0.97,
            ),
        ],
        anchors={"top": (right * 0.5, CAP_HEIGHT)},
    )


@glyph("S", "S")
def draw_s(style: Style) -> Drawing:
    width = style.at(504, 604)
    return Drawing(
        [stroke(*double_curve_nodes(style, width, BOTTOM, TOP, style.cap_stem, style.cap_hair))],
        anchors={"top": (width / 2, CAP_HEIGHT), "bottom": (width / 2, 0)},
    )


@glyph("T", "T")
def draw_t(style: Style) -> Drawing:
    width = style.at(536, 622)
    return Drawing(
        [
            stem(style, (width - style.cap_stem) / 2),
            bar(0, CAP_HEIGHT - style.cap_hair, width, CAP_HEIGHT),
        ]
    )


@glyph("U", "U")
def draw_u(style: Style) -> Drawing:
    right = style.at(566, 654)
    turn = CAP_HEIGHT * 0.36
    return Drawing(
        [
            stroke(
                outer(0, CAP_HEIGHT, SOUTH, style.cap_stem, straight=True),
                outer(0, turn, SOUTH, style.cap_stem),
                outer(right / 2, BOTTOM, EAST, style.cap_hair),
                outer(right, turn, NORTH, style.cap_stem, straight=True),
                outer(right, CAP_HEIGHT, NORTH, style.cap_stem),
            )
        ],
        anchors={"top": (right / 2, CAP_HEIGHT)},
    )


def valley(left: float, right: float, thickness: float) -> list[Contour]:
    middle = (left + right) / 2
    half = thickness * 0.54
    spread = thickness * 0.12
    return [
        diagonal((middle - spread, 0), (left + half, CAP_HEIGHT), thickness),
        diagonal((middle + spread, 0), (right - half, CAP_HEIGHT), thickness * 0.95),
    ]


@glyph("V", "V")
def draw_v(style: Style) -> Drawing:
    return Drawing(valley(0, style.at(600, 720), style.cap_stem * 0.95))


@glyph("W", "W")
def draw_w(style: Style) -> Drawing:
    half = style.at(470, 556)
    overlap = style.cap_stem
    thickness = style.cap_stem * 0.88
    return Drawing(
        [
            *valley(0, half, thickness),
            *valley(half - overlap, 2 * half - overlap, thickness),
        ],
        anchors={"top": (half - overlap / 2, CAP_HEIGHT)},
    )


@glyph("X", "X")
def draw_x(style: Style) -> Drawing:
    width = style.at(566, 690)
    thickness = style.cap_stem * 0.95
    half = thickness * 0.63
    return Drawing(
        [
            diagonal((half, 0), (width - half - 12, CAP_HEIGHT), thickness * 0.94),
            diagonal((width - half, 0), (half + 12, CAP_HEIGHT), thickness),
        ]
    )


@glyph("Y", "Y")
def draw_y(style: Style) -> Drawing:
    width = style.at(572, 694)
    thickness = style.cap_stem * 0.95
    half = thickness * 0.6
    middle = width / 2
    fork = CAP_HEIGHT * 0.36
    return Drawing(
        [
            bar(middle - style.cap_stem / 2, 0, middle + style.cap_stem / 2, fork + 30),
            diagonal((middle - thickness * 0.06, fork), (half, CAP_HEIGHT), thickness),
            diagonal(
                (middle + thickness * 0.06, fork), (width - half, CAP_HEIGHT), thickness * 0.95
            ),
        ],
        anchors={"top": (middle, CAP_HEIGHT)},
    )


@glyph("Z", "Z")
def draw_z(style: Style) -> Drawing:
    width = style.at(520, 612)
    half = style.cap_stem * 0.64
    return Drawing(
        [
            bar(0, CAP_HEIGHT - style.cap_hair, width - 8, CAP_HEIGHT),
            bar(0, 0, width, style.cap_hair),
            diagonal(
                (half, style.cap_hair / 2),
                (width - 8 - half, CAP_HEIGHT - style.cap_hair / 2),
                style.cap_stem * 0.94,
            ),
        ],
        anchors={"top": (width / 2, CAP_HEIGHT)},
    )


@glyph("AE", "Æ")
def draw_ae(style: Style) -> Drawing:
    seam = style.at(424, 486)
    right = seam + style.at(424, 494)
    thickness = style.cap_stem * 0.95
    half = thickness * 0.6
    middle = CAP_HEIGHT * 0.515 - style.cap_hair / 2
    crossbar = CAP_HEIGHT * 0.2
    left_top = seam + thickness * 0.1
    return Drawing(
        [
            stem(style, seam),
            diagonal((half, 0), (left_top, CAP_HEIGHT), thickness),
            bar(left_top * 0.3, crossbar, seam + 10, crossbar + style.cap_hair * 0.88),
            bar(seam + 10, 0, right, style.cap_hair),
            bar(seam + 10, middle, right - 34, middle + style.cap_hair),
            bar(left_top - half, CAP_HEIGHT - style.cap_hair, right - 6, CAP_HEIGHT),
        ]
    )


@glyph("OE", "Œ")
def draw_oe(style: Style) -> Drawing:
    seam = round_width(style) * 0.78
    right = seam + style.at(424, 494)
    middle = CAP_HEIGHT * 0.515 - style.cap_hair / 2
    return Drawing(
        [
            *draw_o(style).contours,
            stem(style, seam),
            *[
                polygon(
                    (seam + 10, y),
                    (end, y),
                    (end, y + style.cap_hair),
                    (seam + 10, y + style.cap_hair),
                )
                for y, end in (
                    (0, right),
                    (middle, right - 34),
                    (CAP_HEIGHT - style.cap_hair, right - 6),
                )
            ],
        ]
    )


@glyph("Oslash", "Ø")
def draw_o_slash(style: Style) -> Drawing:
    width = round_width(style)
    slash = diagonal((width * 0.12, -44), (width * 0.88, CAP_HEIGHT + 44), style.cap_hair * 0.8)
    return Drawing([*draw_o(style).contours, slash])


@glyph("Eth", "Ð")
def draw_eth(style: Style) -> Drawing:
    middle = CAP_HEIGHT * 0.515 - style.cap_hair / 2
    crossbar = bar(-style.at(76, 64), middle, style.at(300, 350), middle + style.cap_hair * 0.9)
    return Drawing([*draw_d(style).contours, crossbar])


@glyph("Thorn", "Þ")
def draw_thorn(style: Style) -> Drawing:
    turn = style.at(190, 222)
    bowl = lobe(style, style.at(500, 596), CAP_HEIGHT * 0.2, CAP_HEIGHT * 0.8, turn, style.cap_hair)
    return Drawing([stem(style), bowl])


@glyph("Ccedilla", "Ç")
def draw_c_cedilla(_: Style) -> Drawing:
    return Drawing(components=[Component("C"), Component("cedillacomb", attach="bottom")])
