"""Side bearings and kerning measured from the shapes.

A glyph is read as horizontal scanlines. A side's white is its mean distance
from the outermost point, so a round or open side sits closer than a stem.
Kerning compares the gap of a pair with the gap of two stems, and the nearest
scanlines count most.
"""

from collections.abc import Iterable, Mapping
from dataclasses import dataclass

from fonts.geometry import Contour, Point
from fonts.typeface import Drawing, KerningGroups, Master, SideOf, SpacingRule

SCANLINE_STEP = 10
WIDEST_GAP = 260
GAP_SOFTENING = 25
KERNING_STRENGTH = 0.75
SMALLEST_KERN = 8
CLOSEST_APPROACH = 0.45


@dataclass(frozen=True)
class Profile:
    """The outermost ink on each scanline that has any."""

    left: Mapping[int, float]
    right: Mapping[int, float]


@dataclass(frozen=True)
class SpacedGlyph:
    name: str
    drawing: Drawing
    shift: float
    width: float

    def anchor(self, name: str) -> Point:
        if name not in self.drawing.anchors:
            raise ValueError(f"{self.name} has no {name} anchor")
        x, y = self.drawing.anchors[name]
        return x + self.shift, y


def _crossings(contour: Contour) -> Iterable[tuple[int, float]]:
    points = contour.flatten()
    for (x0, y0), (x1, y1) in zip(points, points[1:] + points[:1], strict=True):
        low, high = sorted((y0, y1))
        if low == high:
            continue

        first = int(-(-low // SCANLINE_STEP))
        last = int(high // SCANLINE_STEP)
        for row in range(first, last + 1):
            fraction = (row * SCANLINE_STEP - y0) / (y1 - y0)
            yield row, x0 + (x1 - x0) * fraction


def measure(contours: Iterable[Contour]) -> Profile:
    left: dict[int, float] = {}
    right: dict[int, float] = {}
    for contour in contours:
        for row, x in _crossings(contour):
            left[row] = min(x, left.get(row, x))
            right[row] = max(x, right.get(row, x))
    return Profile(left, right)


def _rows(profile: Profile, rule: SpacingRule) -> range:
    """The rows a side is measured on."""
    if rule.band is not None:
        return range(int(rule.band // SCANLINE_STEP) + 1)
    return range(min(profile.left), max(profile.left) + 1)


def _bearing(distances: list[float], rule: SpacingRule) -> float:
    white = sum(min(distance, rule.depth) for distance in distances) / len(distances)
    return max(rule.least_bearing, rule.stem_bearing - rule.share * white)


def side_bearings(profile: Profile, rule: SpacingRule) -> tuple[float, float]:
    """The white the rule gives a shape on its left and on its right."""
    leftmost, rightmost = min(profile.left.values()), max(profile.right.values())
    rows = _rows(profile, rule)
    left = [profile.left.get(row, float("inf")) - leftmost for row in rows]
    right = [rightmost - profile.right.get(row, float("-inf")) for row in rows]
    return _bearing(left, rule), _bearing(right, rule)


def _side_by_hand(side: float | SideOf | None, spaced: Mapping[str, SpacedGlyph]) -> float | None:
    if not isinstance(side, SideOf):
        return side

    glyph = spaced[side.glyph]
    contours = resolve_contours(glyph.drawing, spaced)
    edges = [x + glyph.shift for contour in contours for x, _ in contour.flatten()]
    white = min(edges) if side.side == "left" else glyph.width - max(edges)
    return white + side.plus


def _space_by_shape(
    contours: list[Contour],
    rule: SpacingRule,
    left_by_hand: float | None,
    right_by_hand: float | None,
) -> tuple[float, float]:
    """The shift and the advance that give a shape its own white on both sides."""
    profile = measure(contours)
    left, right = side_bearings(profile, rule)
    start, end = min(profile.left.values()), max(profile.right.values())

    # A scanline can miss a sharp tip, so a side set by hand starts at the true edge.
    edges = [x for contour in contours for x, _ in contour.flatten()]
    if left_by_hand is not None:
        left, start = left_by_hand, min(edges)
    if right_by_hand is not None:
        right, end = right_by_hand, max(edges)
    return left - start, left - start + end + right


def _space(name: str, master: Master, spaced: dict[str, SpacedGlyph]) -> SpacedGlyph:
    drawing = master.glyphs[name]
    contours = resolve_contours(drawing, spaced)

    if drawing.spacing.like is not None:
        width = spaced[drawing.spacing.like].width
        return SpacedGlyph(name, drawing, 0, round(width))

    if drawing.spacing.width is not None:
        width = drawing.spacing.width
        if not contours:
            return SpacedGlyph(name, drawing, 0, round(width))
        profile = measure(contours)
        middle = (min(profile.left.values()) + max(profile.right.values())) / 2
        return SpacedGlyph(name, drawing, round(width / 2 - middle), round(width))

    shift, width = _space_by_shape(
        contours,
        master.spacing,
        _side_by_hand(drawing.spacing.left, spaced),
        _side_by_hand(drawing.spacing.right, spaced),
    )
    return SpacedGlyph(name, drawing, round(shift), round(width))


def shift_contour(contour: Contour, x: float, y: float) -> Contour:
    return contour.map(lambda point: (point[0] + x, point[1] + y))


def place_components(
    drawing: Drawing, spaced: Mapping[str, SpacedGlyph]
) -> list[tuple[str, float, float]]:
    """Each component's glyph with its offset, before the drawing's own shift."""
    placed: list[tuple[str, float, float]] = []
    for component in drawing.components:
        x, y = component.x, component.y
        if component.attach is not None:
            target = spaced[drawing.components[0].base].anchor(component.attach)
            handle = spaced[component.base].anchor(f"_{component.attach}")
            x, y = x + target[0] - handle[0], y + target[1] - handle[1]
        placed.append((component.base, x, y))
    return placed


def resolve_contours(drawing: Drawing, spaced: Mapping[str, SpacedGlyph]) -> list[Contour]:
    """A drawing's own contours and those its components bring in, before its shift."""
    contours = list(drawing.contours)
    for name, x, y in place_components(drawing, spaced):
        base = spaced[name]
        contours += [
            shift_contour(contour, base.shift + x, y)
            for contour in resolve_contours(base.drawing, spaced)
        ]
    return contours


def _needs(drawing: Drawing) -> list[str]:
    """The glyphs a drawing is made of or takes a side from."""
    sides = (drawing.spacing.left, drawing.spacing.right)
    return [
        *(component.base for component in drawing.components),
        *(side.glyph for side in sides if isinstance(side, SideOf)),
    ]


def space_glyphs(master: Master) -> dict[str, SpacedGlyph]:
    """Space every glyph of a master, each after the glyphs it needs."""
    spaced: dict[str, SpacedGlyph] = {}

    def visit(name: str, waiting: tuple[str, ...]) -> None:
        if name in spaced:
            return
        if name in waiting:
            raise ValueError(f"spacing goes in a circle: {' -> '.join([*waiting, name])}")
        for needed in _needs(master.glyphs[name]):
            visit(needed, (*waiting, name))
        spaced[name] = _space(name, master, spaced)

    for name in master.glyphs:
        visit(name, ())
    return spaced


def _gaps(first: Profile, first_width: float, second: Profile) -> list[float]:
    rows = range(
        min(min(first.right), min(second.left)), max(max(first.right), max(second.left)) + 1
    )
    return [
        min(
            WIDEST_GAP,
            first_width - first.right.get(row, float("-inf")) + second.left.get(row, float("inf")),
        )
        for row in rows
    ]


def _optical_gap(gaps: list[float]) -> float:
    weights = [1 / (max(gap, 0) + GAP_SOFTENING) ** 2 for gap in gaps]
    return sum(gap * weight for gap, weight in zip(gaps, weights, strict=True)) / sum(weights)


def kern_pairs(
    master: Master, spaced: Mapping[str, SpacedGlyph], groups: KerningGroups
) -> dict[tuple[str, str], int]:
    """Kerning between groups, named by the glyph measured for each."""
    profiles = {
        name: measure(
            shift_contour(contour, spaced[name].shift, 0)
            for contour in resolve_contours(spaced[name].drawing, spaced)
        )
        for name in {*groups.first, *groups.second}
    }
    stem_gap = 2 * master.spacing.stem_bearing
    closest = stem_gap * CLOSEST_APPROACH

    kerning: dict[tuple[str, str], int] = {}
    for first in groups.first:
        for second in groups.second:
            if first not in groups.open_first and second not in groups.open_second:
                continue

            gaps = _gaps(profiles[first], spaced[first].width, profiles[second])
            wanted = min(0.0, (stem_gap - _optical_gap(gaps)) * KERNING_STRENGTH)
            kern = max(wanted, closest - min(gaps))
            if abs(kern) >= SMALLEST_KERN:
                kerning[first, second] = round(kern)
    return kerning
