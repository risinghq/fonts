"""The white beside the letters of Rising Display.

Spacing measured from the shape gave n and h different sides, though both end in
the same arch. Here a side follows from its kind, so equal shapes stand equally
far from the next letter.
"""

from collections.abc import Callable, Mapping
from dataclasses import replace

from fonts.rising_sans.style import Style
from fonts.typeface import Drawing, Spacing

type Draw = Callable[[Style], Drawing]

STEM, ARCH, ROUND, SLANT = 1.0, 0.95, 0.64, 0.32
CAP_STEM, CAP_ROUND, CAP_SLANT = 1.12, 0.75, 0.3

SIDES: Mapping[str, tuple[float, float]] = {
    "a": (0.58, STEM),
    "b": (STEM, ROUND),
    "c": (ROUND, 0.58),
    "d": (ROUND, STEM),
    "e": (ROUND, 0.6),
    "f": (0.16, 0.18),
    "g": (ROUND, STEM),
    "h": (STEM, ARCH),
    "dotlessi": (STEM, STEM),
    "i": (STEM, STEM),
    "k": (STEM, 0.18),
    "l": (STEM, STEM),
    "m": (STEM, ARCH),
    "n": (STEM, ARCH),
    "o": (ROUND, ROUND),
    "p": (STEM, ROUND),
    "q": (ROUND, STEM),
    "r": (STEM, 0.28),
    "s": (0.64, 0.62),
    "t": (0.16, 0.28),
    "u": (ARCH, STEM),
    "v": (SLANT, SLANT),
    "w": (SLANT, SLANT),
    "x": (0.36, 0.36),
    "y": (SLANT, SLANT),
    "z": (0.74, 0.74),
    "A": (CAP_SLANT, CAP_SLANT),
    "B": (CAP_STEM, 0.72),
    "C": (CAP_ROUND, 0.7),
    "D": (CAP_STEM, CAP_ROUND),
    "E": (CAP_STEM, 0.8),
    "F": (CAP_STEM, 0.66),
    "G": (CAP_ROUND, 0.95),
    "H": (CAP_STEM, CAP_STEM),
    "I": (CAP_STEM, CAP_STEM),
    "J": (0.6, CAP_STEM),
    "K": (CAP_STEM, 0.32),
    "L": (CAP_STEM, 0.55),
    "M": (CAP_STEM, CAP_STEM),
    "N": (CAP_STEM, CAP_STEM),
    "O": (CAP_ROUND, CAP_ROUND),
    "P": (CAP_STEM, 0.65),
    "Q": (CAP_ROUND, CAP_ROUND),
    "R": (CAP_STEM, 0.4),
    "S": (0.7, 0.7),
    "T": (0.55, 0.55),
    "U": (CAP_STEM, CAP_STEM),
    "V": (CAP_SLANT, CAP_SLANT),
    "W": (CAP_SLANT, CAP_SLANT),
    "X": (0.34, 0.34),
    "Y": (CAP_SLANT, CAP_SLANT),
    "Z": (0.72, 0.72),
}
"""The white left and right of a letter, as a share of the white beside a stem."""

HANGING = ("j", "dotlessj")


def _beside_stem(style: Style) -> float:
    return style.at(78, 50) + style.recipe.spacing


def _with_sides(draw: Draw, left: float, right: float) -> Draw:
    def drawn(style: Style) -> Drawing:
        white = _beside_stem(style)
        return replace(draw(style), spacing=Spacing(left=left * white, right=right * white))

    return drawn


def _with_hanging_tail(draw: Draw) -> Draw:
    """Space j by its stem, so its tail reaches under the letter before it."""

    def drawn(style: Style) -> Drawing:
        drawing, white = draw(style), _beside_stem(style)
        tail = min(x for contour in drawing.contours for x, _ in contour.flatten())
        left = white * 0.9 + tail * style.recipe.width / 100
        return replace(drawing, spacing=Spacing(left=left, right=white))

    return drawn


def with_even_sides(glyphs: Mapping[str, Draw]) -> dict[str, Draw]:
    """These drawings with the basic letters spaced by kind."""
    return {
        **glyphs,
        **{name: _with_sides(glyphs[name], *sides) for name, sides in SIDES.items()},
        **{name: _with_hanging_tail(glyphs[name]) for name in HANGING},
    }
