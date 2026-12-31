"""What a typeface is: its masters, its drawings and the facts a font file needs."""

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field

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
class Spacing:
    """How a glyph gets its side bearings.

    The shape sets them by default. `width` centres the shape in a fixed advance.
    `like` takes the advance and the position of a component's glyph.
    """

    width: float | None = None
    like: str | None = None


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
    """The white beside a straight stem, and how deep a side is measured."""

    stem_bearing: float
    depth: float
    least_bearing: float


@dataclass(frozen=True)
class Master:
    name: str
    weight: int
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
    metrics: VerticalMetrics
    masters: Sequence[Master]
    default_weight: int
    instances: Mapping[str, int]
    characters: Mapping[int, str]
    kerning: KerningGroups
    features: str
    sample: str

    @property
    def default_master(self) -> Master:
        return next(master for master in self.masters if master.weight == self.default_weight)
