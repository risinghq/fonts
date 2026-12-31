"""The proportions every Rising Sans drawing starts from."""

from collections.abc import Callable
from dataclasses import dataclass
from functools import partial

from fonts.geometry import Contour, Edge, Node, polygon
from fonts.typeface import Drawing

LIGHT, REGULAR, BLACK = 300, 400, 800

X_HEIGHT = 520
CAP_HEIGHT = 700
ASCENDER = 750
DESCENDER = -190
OVERSHOOT = 10

RISE = 0.16
"""How far the top of a lowercase stem climbs for each unit of its width."""


@dataclass(frozen=True)
class Style:
    weight: float

    def at(self, light: float, black: float) -> float:
        """A length that grows evenly from the light master to the black one."""
        return light + (black - light) * (self.weight - LIGHT) / (BLACK - LIGHT)

    @property
    def stem(self) -> float:
        return self.at(62, 156)

    @property
    def hair(self) -> float:
        return self.at(54, 118)

    @property
    def joint(self) -> float:
        """The thickness of a curve where it leaves a stem."""
        return self.at(42, 62)

    @property
    def cap_stem(self) -> float:
        return self.at(67, 168)

    @property
    def cap_hair(self) -> float:
        return self.at(58, 126)


GLYPHS: dict[str, Callable[[Style], Drawing]] = {}
CHARACTERS: dict[int, str] = {}


def glyph(name: str, character: str | None = None):
    """Register a drawing under a glyph name and the character it stands for."""

    def register(draw: Callable[[Style], Drawing]) -> Callable[[Style], Drawing]:
        if name in GLYPHS:
            raise ValueError(f"{name} is drawn twice")
        GLYPHS[name] = draw
        if character is not None:
            CHARACTERS[ord(character)] = name
        return draw

    return register


def rising_stem(left: float, bottom: float, width: float, top: float) -> Contour:
    """A stem whose top climbs to the right and reaches `top` there."""
    right = left + width
    return polygon((left, bottom), (right, bottom), (right, top), (left, top - width * RISE))


outer = partial(Node, edge=Edge.RIGHT)
"""A node on the outside of a stroke that turns counter-clockwise."""

outer_clockwise = partial(Node, edge=Edge.LEFT)
"""A node on the outside of a stroke that turns clockwise."""
