"""The capitals that make Rising Display a neo-grotesque."""

from fonts.geometry import EAST, SOUTH, WEST, Joint, bar, diagonal, stroke
from fonts.rising_display.lowercase import double_curve
from fonts.rising_display.style import BOTTOM, LEVEL, glyph
from fonts.rising_sans.capitals import MIDDLE, TOP, lobe, stem
from fonts.rising_sans.style import CAP_HEIGHT, Style, outer, outer_clockwise
from fonts.typeface import Drawing


@glyph("C")
def draw_c(style: Style) -> Drawing:
    width = style.at(628, 712)
    crown = width * 0.515
    end = style.cap_stem * 0.94
    return Drawing(
        [
            stroke(
                outer(width, CAP_HEIGHT * style.opened(0.665), 100, end, cut=LEVEL),
                outer(crown, TOP, WEST, style.cap_hair),
                outer(0, MIDDLE, SOUTH, style.cap_stem),
                outer(crown, BOTTOM, EAST, style.cap_hair),
                outer(width, CAP_HEIGHT * style.opened(0.335), 80, end, cut=LEVEL),
            )
        ],
        anchors={"top": (crown, CAP_HEIGHT), "bottom": (crown, 0)},
    )


@glyph("G")
def draw_g(style: Style) -> Drawing:
    width = style.at(640, 724)
    crown = width * 0.505
    shelf = CAP_HEIGHT * 0.515
    spur = style.cap_stem * 0.86
    inside = width - spur * 0.5
    end = style.cap_stem * 0.94
    return Drawing(
        [
            stroke(
                outer(width * 0.985, CAP_HEIGHT * style.opened(0.68), 100, end, cut=LEVEL),
                outer(crown, TOP, WEST, style.cap_hair),
                outer(0, MIDDLE, SOUTH, style.cap_stem),
                outer(crown * 0.98, BOTTOM, EAST, style.cap_hair),
                Joint((inside, CAP_HEIGHT * 0.36), (inside, CAP_HEIGHT * 0.17), 84, 58),
            ),
            bar(width - spur, 0, width, shelf),
            bar(width * 0.54, shelf - style.cap_hair, width - spur / 2, shelf),
        ],
        anchors={"top": (crown, CAP_HEIGHT)},
    )


@glyph("J")
def draw_j(style: Style) -> Drawing:
    right = style.at(428, 516)
    return Drawing(
        [
            stroke(
                outer_clockwise(right, CAP_HEIGHT, SOUTH, style.cap_stem, straight=True),
                outer_clockwise(right, CAP_HEIGHT * 0.29, SOUTH, style.cap_stem),
                outer_clockwise(right * 0.49, BOTTOM, WEST, style.cap_hair),
                outer_clockwise(0, CAP_HEIGHT * 0.31, 92, style.cap_stem, cut=LEVEL),
            )
        ]
    )


@glyph("M")
def draw_m(style: Style) -> Drawing:
    right = style.at(690, 824)
    thickness = style.cap_stem * 0.88
    half = thickness * 0.54
    middle = right / 2
    spread = thickness * 0.06
    return Drawing(
        [
            stem(style),
            stem(style, right - style.cap_stem),
            diagonal((middle - spread, 0), (half, CAP_HEIGHT), thickness),
            diagonal((middle + spread, 0), (right - half, CAP_HEIGHT), thickness),
        ]
    )


@glyph("R")
def draw_r(style: Style) -> Drawing:
    right = style.at(536, 632)
    waist = CAP_HEIGHT * 0.455
    thickness = style.cap_stem * 0.98
    foot = right + style.at(22, 26) - thickness * 0.55
    leg_top = (foot - style.at(188, 206), waist + style.cap_hair * 0.5)
    return Drawing(
        [
            stem(style),
            lobe(style, right, waist, CAP_HEIGHT, style.at(188, 214), style.cap_hair),
            diagonal((foot, 0), leg_top, thickness),
        ],
        anchors={"top": (right * 0.48, CAP_HEIGHT)},
    )


@glyph("S")
def draw_s(style: Style) -> Drawing:
    width = style.at(536, 634)
    return Drawing(
        [double_curve(style, width, BOTTOM, TOP, style.cap_stem, style.cap_hair)],
        anchors={"top": (width / 2, CAP_HEIGHT), "bottom": (width / 2, 0)},
    )
