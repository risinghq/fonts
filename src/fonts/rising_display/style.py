"""The proportions every Rising Display drawing starts from."""

from collections.abc import Callable
from dataclasses import dataclass

from fonts.geometry import Contour, polygon, rounded_box
from fonts.typeface import Drawing

BOLD, BLACK = 700, 900

CAP_HEIGHT = 720
ASCENDER = 760
DESCENDER = -170


@dataclass(frozen=True)
class Recipe:
    """The design decisions. A pair holds the Bold and the Black value."""

    x_height: float
    overshoot: float
    stem: tuple[float, float]
    hair: tuple[float, float]
    lowercase_width: tuple[float, float]
    capital_width: tuple[float, float]
    turn: float
    """How much of a bowl's half width and half height its corners take; 1 is round."""
    rise: float
    """How far a stem's top climbs, as a part of the stem's thickness."""


@dataclass(frozen=True)
class Style:
    weight: float
    recipe: Recipe

    def at(self, lengths: tuple[float, float]) -> float:
        bold, black = lengths
        return bold + (black - bold) * (self.weight - BOLD) / (BLACK - BOLD)

    @property
    def x_height(self) -> float:
        return self.recipe.x_height

    @property
    def stem(self) -> float:
        return self.at(self.recipe.stem)

    @property
    def cap_stem(self) -> float:
        return self.stem * 1.08

    @property
    def hair(self) -> float:
        return self.at(self.recipe.hair)

    @property
    def cap_hair(self) -> float:
        return self.hair * 1.08

    @property
    def width(self) -> float:
        """The width of `n`, from stem to stem."""
        return self.at(self.recipe.lowercase_width)

    @property
    def cap_width(self) -> float:
        """The width of `H`, from stem to stem."""
        return self.at(self.recipe.capital_width)


def rising_stem(style: Style, left: float, thickness: float, top: float) -> Contour:
    right = left + thickness
    climb = thickness * style.recipe.rise
    return polygon((left, 0), (right, 0), (right, top), (left, top - climb))


def bowl(style: Style, width: float, height: float, side: float, hair: float) -> list[Contour]:
    """A closed bowl on the baseline whose counter turns like its outside."""
    turn, overshoot = style.recipe.turn, style.recipe.overshoot
    bottom, top = -overshoot, height + overshoot

    def box(inset_x: float, inset_y: float) -> Contour:
        left, right = inset_x, width - inset_x
        low, high = bottom + inset_y, top - inset_y
        turn_x, turn_y = (right - left) / 2 * turn, (high - low) / 2 * turn
        return rounded_box(left, low, right, high, turn_x, turn_y)

    return [box(0, 0), box(side, hair).cut_out()]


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
