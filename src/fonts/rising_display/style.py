"""The recipe of Rising Display and the strokes its letters share."""

from collections.abc import Callable
from dataclasses import replace

from fonts.geometry import EAST, SOUTH, WEST, Contour, Joint, bar, mirror, stroke
from fonts.rising_sans.recipe import Recipe
from fonts.rising_sans.style import OVERSHOOT, Style, outer_clockwise
from fonts.typeface import Drawing

BOTTOM = -OVERSHOOT

LEVEL = 180
"""The cut of a curve's end. Every open curve of this face ends level."""

TITLE_WIDTHS = {
    **dict.fromkeys("tkvy", 95),
    "a": 99,
    "c": 103,
    "f": 88,
    "r": 96,
    "s": 102,
}

TEXT_WIDTHS = {
    **dict.fromkeys("bdgpq", 98),
    **dict.fromkeys("vy", 106),
    **dict.fromkeys("OQ", 93),
    **dict.fromkeys("EF", 108),
    **dict.fromkeys("JL", 110),
    "a": 105,
    "c": 109,
    "e": 103,
    "f": 102,
    "k": 102,
    "m": 93,
    "o": 99,
    "r": 110,
    "s": 115,
    "t": 112,
    "w": 95,
    "x": 109,
    "z": 112,
    "B": 103,
    "C": 96,
    "G": 95,
    "M": 95,
    "N": 97,
    "P": 105,
    "S": 106,
    "T": 103,
    "W": 94,
    "Z": 105,
}
"""Narrow letters grow and wide ones shrink, so small text keeps an even beat."""

DISPLAY = Recipe(
    x_height=512,
    stem=107,
    hair=106,
    width=96,
    spacing=-8,
    word_space=0,
    aperture=0,
    squareness=59,
    rise=0,
    square_dots=True,
    figure_space=-40,
    letter_widths=TITLE_WIDTHS,
)

TEXT = replace(
    DISPLAY,
    x_height=540,
    stem=112,
    hair=110,
    width=98,
    spacing=7,
    word_space=18,
    aperture=1,
    figure_space=-26,
    letter_widths=TEXT_WIDTHS,
)

GLYPHS: dict[str, Callable[[Style], Drawing]] = {}


def glyph(name: str) -> Callable[[Callable[[Style], Drawing]], Callable[[Style], Drawing]]:
    """Register a drawing that replaces the one Rising Sans has under this name."""

    def register(draw: Callable[[Style], Drawing]) -> Callable[[Style], Drawing]:
        if name in GLYPHS:
            raise ValueError(f"{name} is drawn twice")
        GLYPHS[name] = draw
        return draw

    return register


def stem(style: Style, left: float, bottom: float, top: float) -> Contour:
    return bar(left, bottom, left + style.stem, top)


def _spring(style: Style) -> Joint:
    """Where a round stroke leaves a stem at the left, lower on its inside."""
    inside = style.stem * 0.88
    return Joint(
        (inside, style.x_height * style.at(0.87, 0.9)),
        (inside, style.x_height * style.at(0.67, 0.665)),
        48,
        72,
    )


def arch(style: Style, width: float) -> Contour:
    """The shoulder of n, h and m, from inside a stem at zero down to the baseline."""
    return stroke(
        _spring(style),
        outer_clockwise(width * 0.57, style.x_top, EAST, style.hair),
        outer_clockwise(width, style.x_height * 0.62, SOUTH, style.stem, straight=True),
        outer_clockwise(width, 0, SOUTH, style.stem),
    )


def right_bowl(style: Style, width: float) -> Contour:
    """The bowl of b and p, whose stem stands at the left."""
    upper = _spring(style)
    inside = upper.left[0]
    return stroke(
        upper,
        outer_clockwise(width * 0.55, style.x_top, EAST, style.hair),
        outer_clockwise(width, style.x_height / 2, SOUTH, style.stem),
        outer_clockwise(width * 0.55, BOTTOM, WEST, style.hair),
        Joint(
            (inside, style.x_height - upper.left[1]),
            (inside, style.x_height - upper.right[1]),
            132,
            104,
        ),
    )


def left_bowl(style: Style, width: float) -> Contour:
    """The bowl of d, g and q, whose stem stands at the right."""
    return mirror(right_bowl(style, width), width / 2)
