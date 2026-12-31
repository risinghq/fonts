"""Edges where two contours of a glyph touch but do not overlap.

A browser smooths each side of such an edge on its own, so the background shows
through as a hairline.
"""

from collections.abc import Iterator
from itertools import combinations
from math import dist

from fontTools.pens.pointInsidePen import PointInsidePen
from fontTools.pens.recordingPen import RecordingPen

from fonts.geometry import Point

SHORTEST_SEAM = 5
WIDEST_GAP = 1.5

type Edge = tuple[Point, Point]


def straight_edges(contour: RecordingPen) -> Iterator[Edge]:
    start = here = (0.0, 0.0)
    for operator, points in contour.value:
        if operator == "moveTo":
            start = here = points[0]
        elif operator == "closePath":
            yield here, start
        else:
            if operator == "lineTo":
                yield here, points[0]
            here = points[-1]


def shared_middle(edge: Edge, other: Edge) -> Point | None:
    """The middle of the stretch two edges share, when their fills lie on opposite sides."""
    (left, bottom), end = edge
    length = dist(*edge)
    if length < SHORTEST_SEAM:
        return None

    along_x, along_y = (end[0] - left) / length, (end[1] - bottom) / length
    start, finish = ((x - left) * along_x + (y - bottom) * along_y for x, y in other)
    gap = max(abs((x - left) * along_y - (y - bottom) * along_x) for x, y in other)
    low, high = max(0, finish), min(length, start)
    if gap > WIDEST_GAP or high - low < SHORTEST_SEAM:
        return None

    middle = (low + high) / 2
    return left + along_x * middle, bottom + along_y * middle


def covers(contours: list[RecordingPen], place: Point) -> bool:
    pen = PointInsidePen(None, place)
    for contour in contours:
        contour.replay(pen)
    return pen.getWinding() != 0


def seams(contours: list[RecordingPen]) -> Iterator[Point]:
    """The middle of every seam that no third contour covers."""
    for pair in combinations(contours, 2):
        others = [contour for contour in contours if contour not in pair]
        for edge in straight_edges(pair[0]):
            for other in straight_edges(pair[1]):
                place = shared_middle(edge, other)
                if place and not covers(others, place):
                    yield place
