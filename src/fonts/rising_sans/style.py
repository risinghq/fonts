"""The proportions every Rising Sans drawing starts from."""

from collections.abc import Callable
from dataclasses import dataclass, replace
from functools import partial

from fonts.geometry import Contour, Edge, Node, bar, ellipse, polygon
from fonts.rising_sans.recipe import Recipe
from fonts.typeface import Drawing

LIGHT, REGULAR, BLACK = 300, 400, 800

CAP_HEIGHT = 700
ASCENDER = 750
DESCENDER = -190
OVERSHOOT = 10


@dataclass(frozen=True)
class Style:
    weight: float
    recipe: Recipe

    def at(self, light: float, black: float) -> float:
        """A length that grows evenly from the light master to the black one."""
        return light + (black - light) * (self.weight - LIGHT) / (BLACK - LIGHT)

    def heavier(self, factor: float, limit: float) -> "Style":
        """This style at a greater weight, for a drawing that will be scaled down."""
        return replace(self, weight=min(self.weight * factor, limit))

    def _upright(self, light: float, black: float) -> float:
        """A stem's thickness before the drawing is widened, which would thicken it."""
        return self.at(light, black) * self.recipe.stem / self.recipe.width

    def opened(self, fraction: float) -> float:
        """The height of a curve's end, moved away from the letter's middle."""
        away = 1 if fraction > 0.5 else -1
        return fraction + away * self.recipe.aperture / 100

    @property
    def dot_scale(self) -> float:
        """A square dot is narrower than a round one, so that i's is as wide as its stem."""
        return self.at(0.5 / 0.62, 0.5 / 0.57) if self.recipe.square_dots else 1

    def dot(self, left: float, bottom: float, right: float, top: float) -> Contour:
        if self.recipe.square_dots:
            return bar(left, bottom, right, top)
        return ellipse(left, bottom, right, top, 0.5523)

    @property
    def x_height(self) -> float:
        return self.recipe.x_height

    @property
    def x_top(self) -> float:
        return self.x_height + OVERSHOOT

    @property
    def stem(self) -> float:
        return self._upright(62, 156)

    @property
    def hair(self) -> float:
        return self.at(54, 118) * self.recipe.hair / 100

    @property
    def joint(self) -> float:
        """The thickness of a curve where it leaves a stem."""
        return self.at(42, 62)

    @property
    def cap_stem(self) -> float:
        return self._upright(67, 168)

    @property
    def cap_hair(self) -> float:
        return self.at(58, 126) * self.recipe.hair / 100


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


def rising_stem(style: Style, left: float, bottom: float, width: float, top: float) -> Contour:
    """A stem whose top climbs to the right and reaches `top` there."""
    right = left + width
    climb = width * style.recipe.rise / 100
    return polygon((left, bottom), (right, bottom), (right, top), (left, top - climb))


outer = partial(Node, edge=Edge.RIGHT)
"""A node on the outside of a stroke that turns counter-clockwise."""

outer_clockwise = partial(Node, edge=Edge.LEFT)
"""A node on the outside of a stroke that turns clockwise."""
