"""Combining marks, and the letters composed with them."""

import unicodedata

from fonts.geometry import (
    EAST,
    SOUTH,
    WEST,
    Contour,
    Edge,
    Node,
    diagonal,
    ellipse,
    mirror,
    polygon,
    ring,
    stroke,
)
from fonts.rising_sans.style import Style, glyph, outer_clockwise
from fonts.typeface import Component, Drawing, Spacing

LETTER_TOP = 520
"""Where a mark takes the top of its letter to be. Its anchor moves it from there."""

FLOOR = LETTER_TOP + 74
"""The lowest point of a mark drawn above a lowercase letter."""

CAPITAL_CLOSENESS = 16
"""How much nearer a mark sits to a capital, to keep lines apart."""


def above(contours: list[Contour]) -> Drawing:
    return Drawing(contours, anchors={"_top": (0, LETTER_TOP)}, spacing=Spacing(width=0))


def acute(style: Style) -> Contour:
    top = FLOOR + style.at(136, 150)
    thickness = style.hair * 1.05
    return diagonal((-style.at(44, 40), FLOOR), (style.at(60, 58), top), thickness)


@glyph("acutecomb", "\u0301")
def draw_acute(style: Style) -> Drawing:
    return above([acute(style)])


@glyph("gravecomb", "\u0300")
def draw_grave(style: Style) -> Drawing:
    return above([mirror(acute(style), 0)])


def circumflex(style: Style) -> Contour:
    top = FLOOR + style.at(128, 144)
    reach = style.at(122, 158)
    half = style.hair * 0.62
    notch = top - style.hair * 1.18
    return polygon(
        (-reach, FLOOR),
        (-reach + 2 * half, FLOOR),
        (0, notch),
        (reach - 2 * half, FLOOR),
        (reach, FLOOR),
        (half, top),
        (-half, top),
    )


@glyph("circumflexcomb", "\u0302")
def draw_circumflex(style: Style) -> Drawing:
    return above([circumflex(style)])


def upside_down(contour: Contour) -> Contour:
    return contour.map(lambda point: (point[0], -point[1])).filled()


@glyph("caroncomb", "\u030c")
def draw_caron(style: Style) -> Drawing:
    height = 2 * FLOOR + style.at(128, 144)
    turned = upside_down(circumflex(style))
    return above([turned.map(lambda point: (point[0], point[1] + height))])


@glyph("tildecomb", "\u0303")
def draw_tilde(style: Style) -> Drawing:
    reach = style.at(136, 190)
    middle = FLOOR + style.at(58, 66)
    swing = style.at(26, 30)
    thickness = style.hair * style.at(0.94, 0.72)

    def through(x: float, y: float, heading: float, cut: float | None = None) -> Node:
        return Node(x, y, heading, thickness, Edge.CENTRE, cut=cut)

    return above(
        [
            stroke(
                through(-reach, middle - swing, 62, cut=165),
                through(-reach * 0.48, middle + swing, EAST),
                through(0, middle, -34),
                through(reach * 0.48, middle - swing, EAST),
                through(reach, middle + swing, 62, cut=165),
            )
        ]
    )


@glyph("dieresiscomb", "\u0308")
def draw_dieresis(style: Style) -> Drawing:
    radius = style.stem * style.at(0.58, 0.48)
    offset = style.at(98, 116)
    middle = FLOOR + style.at(62, 70)
    return above(
        [
            ellipse(x - radius, middle - radius, x + radius, middle + radius, 0.5523)
            for x in (-offset, offset)
        ]
    )


@glyph("ringcomb", "\u030a")
def draw_ring(style: Style) -> Drawing:
    size = style.at(180, 226)
    bottom = FLOOR - 24
    thickness = style.hair * 0.76
    return above(ring(-size / 2, bottom, size / 2, bottom + size, thickness, thickness))


@glyph("cedillacomb", "\u0327")
def draw_cedilla(style: Style) -> Drawing:
    thickness = style.hair * style.at(0.86, 0.58)
    right = style.at(88, 116)
    return Drawing(
        [
            stroke(
                outer_clockwise(-style.at(12, 10), -44, EAST, thickness),
                outer_clockwise(right, -style.at(122, 128), SOUTH, thickness * 1.15),
                outer_clockwise(-10, -style.at(204, 220), WEST, thickness, straight=True),
                outer_clockwise(-style.at(84, 100), -style.at(204, 220), WEST, thickness),
            ),
            polygon(
                (-thickness * 0.55, -44 - thickness),
                (thickness * 0.5, -44 - thickness),
                (thickness * 0.75, 8),
                (-thickness * 0.3, 8),
            ),
        ],
        anchors={"_bottom": (0, 0)},
        spacing=Spacing(width=0),
    )


ACCENTED = "ÀÁÂÃÄÅÈÉÊËÌÍÎÏÑÒÓÔÕÖÙÚÛÜÝŸŠŽàáâãäåèéêëìíîïñòóôõöùúûüýÿšžǴǵĆćŃńŔŕŚśŹźŴŵŶŷ"

MARKS = {
    "\u0300": "grave",
    "\u0301": "acute",
    "\u0302": "circumflex",
    "\u0303": "tilde",
    "\u0308": "dieresis",
    "\u030a": "ring",
    "\u030c": "caron",
}


def register_accented_letters() -> None:
    for character in ACCENTED:
        letter, mark = unicodedata.normalize("NFD", character)
        if mark not in MARKS:
            continue

        base = "dotlessi" if letter == "i" else letter

        def draw(
            _: Style, base: str = base, mark: str = MARKS[mark], capital: bool = letter.isupper()
        ) -> Drawing:
            lift = -CAPITAL_CLOSENESS if capital else 0
            return Drawing(
                components=[Component(base), Component(f"{mark}comb", y=lift, attach="top")],
                spacing=Spacing(like=base),
            )

        glyph(f"{letter}{MARKS[mark]}", character)(draw)


SPACING_MARKS = {"grave": "`", "acute": "´", "dieresis": "¨", "cedilla": "¸"}


def register_spacing_marks() -> None:
    for mark, character in SPACING_MARKS.items():

        def draw(_: Style, mark: str = mark) -> Drawing:
            return Drawing(components=[Component(f"{mark}comb")])

        glyph(mark, character)(draw)


@glyph("macron", "¯")
def draw_macron(style: Style) -> Drawing:
    reach = style.at(116, 140)
    bottom = FLOOR + 30
    return Drawing(
        [
            polygon(
                (-reach, bottom),
                (reach, bottom),
                (reach, bottom + style.hair * 0.9),
                (-reach, bottom + style.hair * 0.9),
            )
        ]
    )


register_accented_letters()
register_spacing_marks()
