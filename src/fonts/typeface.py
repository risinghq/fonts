"""What a typeface is: its masters, its drawings and the facts a font file needs."""

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from typing import Literal

from fonts.geometry import Contour, Point


@dataclass(frozen=True)
class Component:
    """Another glyph placed in this one.

    `attach` names an anchor of the first component. The placed glyph's anchor of
    the same name, with a leading underscore, lands on it.
    """

    base: str
    x: float = 0
    y: float = 0
    attach: str | None = None


@dataclass(frozen=True)
class SideOf:
    """The side bearing of another glyph, so a family of letters follows its key letter."""

    glyph: str
    side: Literal["left", "right"]
    plus: float = 0


@dataclass(frozen=True)
class Spacing:
    """How a glyph gets its side bearings.

    The shape sets them by default. `width` centres the shape in a fixed advance.
    `like` takes the advance and the position of a component's glyph. `left` and
    `right` set a side by hand where the measured one is wrong; a negative side
    lets a glyph reach over its neighbour, as a code ligature does. A side can
    also copy one of another glyph with `SideOf`.
    """

    width: float | None = None
    like: str | None = None
    left: float | SideOf | None = None
    right: float | SideOf | None = None


@dataclass(frozen=True)
class Drawing:
    contours: Sequence[Contour] = ()
    components: Sequence[Component] = ()
    anchors: Mapping[str, Point] = field(default_factory=dict[str, Point])
    spacing: Spacing = field(default_factory=Spacing)


@dataclass(frozen=True)
class VerticalMetrics:
    x_height: float
    cap_height: float
    ascender: float
    descender: float


@dataclass(frozen=True)
class SpacingRule:
    """The white beside a straight stem, and how a side's own white shortens it.

    White counts up to `depth` from the letter's edge, and `share` of it comes off
    the stem's bearing. It is measured from the baseline up to `band`, or over the
    letter's whole height without one.
    """

    stem_bearing: float
    depth: float
    least_bearing: float
    share: float = 1
    band: float | None = None


@dataclass(frozen=True)
class Axis:
    """A way the typeface varies, under the tag CSS uses for it.

    `named` holds the values that apps list by name, such as Bold at 700.
    `bends` pairs a value a person asks for with the drawn value they get, for an
    axis whose steps should not be even. Masters are placed at drawn values.
    """

    tag: str
    name: str
    lowest: float
    default: float
    highest: float
    named: Mapping[str, float] = field(default_factory=dict[str, float])
    bends: Mapping[float, float] = field(default_factory=dict[float, float])


type Location = Mapping[str, float]
"""A value for each axis, by tag. An axis left out is at its default."""


@dataclass(frozen=True)
class Master:
    name: str
    location: Location
    metrics: VerticalMetrics
    spacing: SpacingRule
    glyphs: Mapping[str, Drawing]


@dataclass(frozen=True)
class KerningGroups:
    """Glyphs that share a side, keyed by the glyph whose shape is measured."""

    first: Mapping[str, Sequence[str]]
    second: Mapping[str, Sequence[str]]
    open_first: frozenset[str]
    open_second: frozenset[str]


@dataclass(frozen=True)
class Typeface:
    family: str
    version: str
    units_per_em: int
    axes: Sequence[Axis]
    masters: Sequence[Master]
    instances: Mapping[str, Location]
    characters: Mapping[int, str]
    kerning: KerningGroups
    features: str
    sample: str
    smallest_text: int = 13
    """The smallest size, in pixels, the typeface is meant to be read at."""

    @property
    def default_location(self) -> Location:
        return {axis.tag: axis.default for axis in self.axes}

    def full_location(self, location: Location) -> dict[str, float]:
        """The location with a value for every axis."""
        return {**self.default_location, **location}
