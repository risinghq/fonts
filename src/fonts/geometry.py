"""Closed outlines, and the strokes that build them.

A stroke is built edge by edge, so its number of points depends on its nodes and
never on its weight. Masters drawn by the same function therefore interpolate.
"""

import math
from collections.abc import Callable
from dataclasses import dataclass
from enum import Enum

type Point = tuple[float, float]

EAST, NORTH, WEST, SOUTH = 0, 90, 180, 270

type Tension = float | tuple[float, float]
"""How far a curve's handles reach towards its corner. A pair sets the handle at
the start of the curve and the one at its end apart."""

TENSION = 0.59
CURVE_STEPS = 16


@dataclass(frozen=True)
class Segment:
    """A line when `handles` is empty, else a cubic curve."""

    end: Point
    handles: tuple[Point, ...] = ()


@dataclass(frozen=True)
class Contour:
    start: Point
    segments: tuple[Segment, ...]

    def map(self, transform: Callable[[Point], Point]) -> "Contour":
        return Contour(
            transform(self.start),
            tuple(
                Segment(transform(segment.end), tuple(map(transform, segment.handles)))
                for segment in self.segments
            ),
        )

    def tightened(self, factor: float) -> "Contour":
        """Lengthen every handle by a factor, which pushes curves into their corners."""

        def pull(end: Point, handle: Point) -> Point:
            return (
                end[0] + (handle[0] - end[0]) * factor,
                end[1] + (handle[1] - end[1]) * factor,
            )

        segments: list[Segment] = []
        start = self.start
        for segment in self.segments:
            if segment.handles:
                first, second = segment.handles
                segment = Segment(segment.end, (pull(start, first), pull(segment.end, second)))
            segments.append(segment)
            start = segment.end
        return Contour(self.start, tuple(segments))

    def reversed(self) -> "Contour":
        starts = [self.start, *(segment.end for segment in self.segments)]
        backwards = [
            Segment(start, segment.handles[::-1])
            for start, segment in zip(starts, self.segments, strict=False)
        ]
        return Contour(starts[-1], tuple(backwards[::-1]))

    def flatten(self) -> list[Point]:
        points = [self.start]
        for segment in self.segments:
            if segment.handles:
                points += _flatten_curve(points[-1], segment)
            else:
                points.append(segment.end)
        return points

    def area(self) -> float:
        """The signed area, positive when the contour runs counter-clockwise."""
        points = self.flatten()
        return (
            sum(
                x0 * y1 - x1 * y0
                for (x0, y0), (x1, y1) in zip(points, points[1:] + points[:1], strict=True)
            )
            / 2
        )

    def filled(self) -> "Contour":
        return self if self.area() > 0 else self.reversed()

    def cut_out(self) -> "Contour":
        return self.filled().reversed()


def _flatten_curve(start: Point, segment: Segment) -> list[Point]:
    first, second = segment.handles
    points = []
    for step in range(1, CURVE_STEPS + 1):
        t = step / CURVE_STEPS
        weights = ((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t**3)
        corners = (start, first, second, segment.end)
        points.append(
            (
                sum(weight * x for weight, (x, _) in zip(weights, corners, strict=True)),
                sum(weight * y for weight, (_, y) in zip(weights, corners, strict=True)),
            )
        )
    return points


class Edge(Enum):
    """Which part of a stroke a node's position names, looking along the stroke."""

    LEFT = 1
    CENTRE = 0
    RIGHT = -1


@dataclass(frozen=True)
class Node:
    """A place a stroke passes through.

    `heading` is the direction of travel in degrees. `cut` is the direction of
    the cross-section, square to the heading unless given. `straight` draws a
    line to the next node; otherwise the edges curve to it with `tension`.

    A heavy stroke's two edges are different curves. `splay` is the angle
    between their headings, positive when they part, and the named edge keeps
    `heading`. `other_tension` is the tension of the edge that is not named;
    for a centred node, that is the right one.
    """

    x: float
    y: float
    heading: float
    thickness: float
    edge: Edge = Edge.CENTRE
    cut: float | None = None
    straight: bool = False
    tension: Tension = TENSION
    splay: float = 0
    other_tension: Tension | None = None

    @property
    def headings(self) -> tuple[float, float]:
        """The heading of the left and of the right edge."""
        return (
            self.heading + self.splay * (1 - self.edge.value) / 2,
            self.heading - self.splay * (1 + self.edge.value) / 2,
        )

    @property
    def tensions(self) -> tuple[Tension, Tension]:
        """The tension of the left and of the right edge."""
        other = self.tension if self.other_tension is None else self.other_tension
        return (other, self.tension) if self.edge is Edge.RIGHT else (self.tension, other)

    @property
    def edges(self) -> tuple[Point, Point]:
        """Where the left and the right edge pass."""
        normal_x, normal_y = _direction(self.heading + 90)
        cut_x, cut_y = _direction(self.heading + 90 if self.cut is None else self.cut)

        reach = self.thickness / (cut_x * normal_x + cut_y * normal_y)
        to_left = (1 - self.edge.value) / 2 * reach
        to_right = (1 + self.edge.value) / 2 * reach
        return (
            (self.x + cut_x * to_left, self.y + cut_y * to_left),
            (self.x - cut_x * to_right, self.y - cut_y * to_right),
        )


@dataclass(frozen=True)
class Joint:
    """Where a stroke leaves or meets another one, given by its two edges.

    The edges of a join touch the other stroke at different heights and headings,
    so a centre and a thickness cannot place both. `left` and `right` are seen
    looking along the stroke.
    """

    left: Point
    right: Point
    left_heading: float
    right_heading: float
    straight: bool = False
    left_tension: Tension = TENSION
    right_tension: Tension = TENSION

    @property
    def edges(self) -> tuple[Point, Point]:
        return self.left, self.right

    @property
    def headings(self) -> tuple[float, float]:
        return self.left_heading, self.right_heading

    @property
    def tensions(self) -> tuple[Tension, Tension]:
        return self.left_tension, self.right_tension


def _direction(degrees: float) -> Point:
    return math.cos(math.radians(degrees)), math.sin(math.radians(degrees))


def _curve(start: Point, end: Point, leaving: float, arriving: float, tension: Tension) -> Segment:
    """Curve towards the corner where the two headings cross.

    A heavy stroke can push the corner behind an inner edge. That handle then
    has no length, which keeps the point count.
    """
    out_x, out_y = _direction(leaving)
    in_x, in_y = _direction(arriving)
    chord_x, chord_y = end[0] - start[0], end[1] - start[1]

    turn = out_x * in_y - out_y * in_x
    if abs(turn) < 1e-6:
        raise ValueError(f"nodes at {start} and {end} share a heading; use straight=True")

    out_tension, in_tension = tension if isinstance(tension, tuple) else (tension, tension)
    out_length = max(0.0, (chord_x * in_y - chord_y * in_x) / turn) * out_tension
    in_length = max(0.0, (out_x * chord_y - out_y * chord_x) / turn) * in_tension
    return Segment(
        end,
        (
            (start[0] + out_x * out_length, start[1] + out_y * out_length),
            (end[0] - in_x * in_length, end[1] - in_y * in_length),
        ),
    )


def stroke(*nodes: Node | Joint) -> Contour:
    edges = [node.edges for node in nodes]

    def along(side: int) -> Contour:
        segments = [
            Segment(edges[index + 1][side])
            if node.straight
            else _curve(
                edges[index][side],
                edges[index + 1][side],
                node.headings[side],
                nodes[index + 1].headings[side],
                node.tensions[side],
            )
            for index, node in enumerate(nodes[:-1])
        ]
        return Contour(edges[0][side], tuple(segments))

    left, right = along(0), along(1).reversed()
    return Contour(
        left.start,
        (*left.segments, Segment(right.start), *right.segments, Segment(left.start)),
    ).filled()


def polygon(*points: Point) -> Contour:
    return Contour(points[0], tuple(Segment(point) for point in (*points[1:], points[0]))).filled()


def bar(left: float, bottom: float, right: float, top: float) -> Contour:
    return polygon((left, bottom), (right, bottom), (right, top), (left, top))


def diagonal(start: Point, end: Point, thickness: float) -> Contour:
    """A straight stroke between two heights, with both ends cut level."""
    rise = end[1] - start[1]
    half = thickness * math.dist(start, end) / abs(rise) / 2
    return polygon(
        (start[0] - half, start[1]),
        (start[0] + half, start[1]),
        (end[0] + half, end[1]),
        (end[0] - half, end[1]),
    )


def limb(start: Point, end: Point, thickness: float) -> Contour:
    """A straight stroke cut upright at its start, to hide in a stem, and level at its end."""
    run, rise = end[0] - start[0], end[1] - start[1]
    length = math.hypot(run, rise)
    upright = thickness * length / abs(run) / 2
    level = thickness * length / abs(rise) / 2
    side = 1 if run * rise > 0 else -1
    return polygon(
        (start[0], start[1] - upright),
        (end[0] + side * level, end[1]),
        (end[0] - side * level, end[1]),
        (start[0], start[1] + upright),
    )


def point_along(start: Point, end: Point, fraction: float) -> Point:
    return (
        start[0] + (end[0] - start[0]) * fraction,
        start[1] + (end[1] - start[1]) * fraction,
    )


def ellipse(
    left: float, bottom: float, right: float, top: float, tension: float = TENSION
) -> Contour:
    centre_x, centre_y = (left + right) / 2, (bottom + top) / 2
    reach_x, reach_y = (right - left) / 2 * tension, (top - bottom) / 2 * tension
    return Contour(
        (right, centre_y),
        (
            Segment((centre_x, top), ((right, centre_y + reach_y), (centre_x + reach_x, top))),
            Segment((left, centre_y), ((centre_x - reach_x, top), (left, centre_y + reach_y))),
            Segment((centre_x, bottom), ((left, centre_y - reach_y), (centre_x - reach_x, bottom))),
            Segment((right, centre_y), ((centre_x + reach_x, bottom), (right, centre_y - reach_y))),
        ),
    )


def rounded_box(
    left: float,
    bottom: float,
    right: float,
    top: float,
    turn_x: float,
    turn_y: float,
    tension: float = TENSION,
) -> Contour:
    """A box whose corners turn over `turn_x` and `turn_y`, with straight sides between."""
    pull_x, pull_y = turn_x * (1 - tension), turn_y * (1 - tension)
    return Contour(
        (right, bottom + turn_y),
        (
            Segment((right, top - turn_y)),
            Segment((right - turn_x, top), ((right, top - pull_y), (right - pull_x, top))),
            Segment((left + turn_x, top)),
            Segment((left, top - turn_y), ((left + pull_x, top), (left, top - pull_y))),
            Segment((left, bottom + turn_y)),
            Segment((left + turn_x, bottom), ((left, bottom + pull_y), (left + pull_x, bottom))),
            Segment((right - turn_x, bottom)),
            Segment((right, bottom + turn_y), ((right - pull_x, bottom), (right, bottom + pull_y))),
        ),
    )


def ring(
    left: float, bottom: float, right: float, top: float, side: float, cap: float
) -> list[Contour]:
    """A closed bowl, `side` thick at left and right and `cap` thick at top and bottom."""
    inside = ellipse(left + side, bottom + cap, right - side, top - cap)
    return [ellipse(left, bottom, right, top), inside.cut_out()]


def mirror(contour: Contour, axis: float) -> Contour:
    """Flip a filled contour left to right around the line x = axis."""
    return contour.map(lambda point: (2 * axis - point[0], point[1])).filled()


def half_turn(contour: Contour, centre: Point) -> Contour:
    return contour.map(lambda point: (2 * centre[0] - point[0], 2 * centre[1] - point[1]))
