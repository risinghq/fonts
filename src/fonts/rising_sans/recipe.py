"""The design decisions of Rising Sans, as numbers that can be turned."""

from collections.abc import Mapping
from dataclasses import dataclass, field, fields, replace


@dataclass(frozen=True)
class Recipe:
    x_height: float
    """Height of the lowercase, in units."""
    stem: float
    """Thickness of upright strokes, in percent of the display drawing."""
    hair: float
    """Thickness of flat strokes, in percent of the display drawing."""
    width: float
    """Width of every letter, in percent. Stems keep their thickness."""
    spacing: float
    """White added on each side of a letter, in units."""
    word_space: float
    """White added to the space, in units."""
    aperture: float
    """How far the ends of c, e and s open, in percent of the letter's height."""
    squareness: float
    """How far curves push into their corners, in percent. A circle is 55."""
    rise: float
    """How far a stem's top climbs, in percent of its width."""
    square_dots: bool = False
    """Whether dots are square, as in a neo-grotesque, or round."""
    figure_space: float = 0
    """Added to the width that all figures share."""
    letter_widths: Mapping[str, float] = field(default_factory=dict[str, float])
    """Width of single letters, in percent of what `width` gives them."""

    def changed(self, changes: Mapping[str, float]) -> "Recipe":
        """This recipe with an amount added to each named value."""
        unknown = changes.keys() - {item.name for item in fields(self)}
        if unknown:
            raise ValueError(f"not in the recipe: {', '.join(sorted(unknown))}")
        return replace(self, **{name: getattr(self, name) + by for name, by in changes.items()})


DISPLAY = Recipe(
    x_height=520,
    stem=100,
    hair=100,
    width=100,
    spacing=0,
    word_space=0,
    aperture=0,
    squareness=59,
    rise=16,
)

TEXT = Recipe(
    x_height=542,
    stem=107,
    hair=106,
    width=103,
    spacing=12,
    word_space=28,
    aperture=3,
    squareness=59,
    rise=16,
)


@dataclass(frozen=True)
class Control:
    """A recipe value the lab can turn, by an amount added to both drawings."""

    field: str
    tag: str
    label: str
    help: str
    lowest: int
    highest: int
    unit: str


CONTROLS = (
    Control("x_height", "XHGT", "x-height", "How tall the lowercase is.", -40, 40, "units"),
    Control("width", "WIDE", "Width", "How wide each letter is.", -10, 12, "%"),
    Control("spacing", "SPAC", "Letter spacing", "The white around each letter.", -20, 30, "units"),
    Control("word_space", "WORD", "Word space", "The white between words.", -60, 80, "units"),
    Control("hair", "HAIR", "Flat strokes", "Thinner gives more contrast.", -35, 20, "%"),
    Control("aperture", "APER", "Openness", "How open the ends of c, e and s are.", -5, 5, "%"),
    Control("squareness", "SQAR", "Squareness", "From round bowls to square ones.", -5, 16, "%"),
    Control("rise", "RISE", "Rising cut", "How steeply a stem's top climbs.", -16, 44, "%"),
)
