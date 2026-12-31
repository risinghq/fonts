"""The question marks, and the symbols made from this typeface's own letters."""

from fonts.geometry import EAST, SOUTH, Contour, stroke
from fonts.rising_display.capitals import draw_c, draw_r, draw_s
from fonts.rising_display.lowercase import a_width, draw_a
from fonts.rising_display.lowercase import draw_c as draw_lowercase_c
from fonts.rising_display.style import LEVEL, glyph
from fonts.rising_sans.capitals import TOP
from fonts.rising_sans.style import CAP_HEIGHT, Style, outer, outer_clockwise
from fonts.rising_sans.symbols import circled, dot, dot_size, euro, inverted, ordinal, struck
from fonts.typeface import Drawing


def question(style: Style) -> list[Contour]:
    width = style.at(410, 500)
    middle = width * 0.5
    neck = style.cap_stem * 0.94
    neck_foot = dot_size(style) + style.at(80, 46)
    return [
        stroke(
            outer_clockwise(0, CAP_HEIGHT * 0.69, 82, style.cap_stem * 0.93, cut=LEVEL),
            outer_clockwise(middle, TOP, EAST, style.cap_hair),
            outer_clockwise(width, CAP_HEIGHT * 0.735, SOUTH, style.cap_stem),
            outer_clockwise(width * 0.8, CAP_HEIGHT * 0.52, 225, neck),
            outer(middle - neck / 2, neck_foot + 34, SOUTH, neck, straight=True),
            outer(middle - neck / 2, neck_foot, SOUTH, neck),
        ),
        dot(style, middle - dot_size(style) / 2, 0),
    ]


@glyph("question")
def draw_question(style: Style) -> Drawing:
    return Drawing(question(style))


@glyph("questiondown")
def draw_inverted_question(style: Style) -> Drawing:
    return Drawing(inverted(style, question(style)))


@glyph("dollar")
def draw_dollar(style: Style) -> Drawing:
    letter = draw_s(style)
    middle = letter.anchors["top"][0]
    return struck(style, letter.contours, middle, CAP_HEIGHT, style.cap_hair * 0.84)


@glyph("cent")
def draw_cent(style: Style) -> Drawing:
    letter = draw_lowercase_c(style)
    middle = letter.anchors["top"][0]
    return struck(style, letter.contours, middle, style.x_height, style.hair * 0.9)


@glyph("Euro")
def draw_euro(style: Style) -> Drawing:
    return euro(style, draw_c)


@glyph("ordfeminine")
def draw_feminine_ordinal(style: Style) -> Drawing:
    bold = style.heavier(1.35, limit=880)
    return ordinal(style, draw_a(bold).contours, a_width(bold))


@glyph("copyright")
def draw_copyright(style: Style) -> Drawing:
    return circled(style, draw_c(style).contours, style.at(628, 712))


@glyph("registered")
def draw_registered(style: Style) -> Drawing:
    return circled(style, draw_r(style).contours, style.at(546, 646))
