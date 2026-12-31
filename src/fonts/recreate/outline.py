"""The edge of the ink, as short pieces that can be measured against another edge."""

import math
from collections.abc import Iterable
from dataclasses import dataclass
from itertools import pairwise
from pathlib import Path

import numpy as np
from fontTools.pens.basePen import BasePen
from fontTools.ttLib import TTFont

from fonts.geometry import Contour, Point, Segment
from fonts.typeface import Location

type Points = np.ndarray
"""Rows of x and y."""

PIECES_PER_SEGMENT = 14
LONGEST_PIECE = 6
"""A piece counts as edge or not by its middle alone, so one that runs into other
ink ends its edge in the wrong place, by up to half its length."""

SIDE_STEP = 0.4
"""How far to each side of an edge the ink is looked for, in units."""


@dataclass(frozen=True)
class Outline:
    """Straight pieces around contours. A piece inside other ink is not `visible`."""

    starts: Points
    ends: Points
    visible: np.ndarray

    @property
    def middles(self) -> Points:
        return (self.starts + self.ends) / 2

    @property
    def lengths(self) -> np.ndarray:
        return np.linalg.norm(self.ends - self.starts, axis=1) * self.visible

    def winding(self, points: Points) -> np.ndarray:
        """How many times the contours run around each point. Zero is outside the ink."""
        x, y = points[:, None, 0], points[:, None, 1]
        x0, y0 = self.starts[None, :, 0], self.starts[None, :, 1]
        x1, y1 = self.ends[None, :, 0], self.ends[None, :, 1]

        side = (x1 - x0) * (y - y0) - (x - x0) * (y1 - y0)
        upwards = (y0 <= y) & (y1 > y) & (side > 0)
        downwards = (y0 > y) & (y1 <= y) & (side < 0)
        return upwards.sum(axis=1) - downwards.sum(axis=1)

    def distances(self, points: Points) -> np.ndarray:
        """From each point to the nearest visible edge, negative inside the ink."""
        starts, ends = self.starts[self.visible], self.ends[self.visible]
        along = ends - starts
        length_squared = np.maximum((along**2).sum(axis=1), 1e-9)

        offsets = points[:, None, :] - starts[None, :, :]
        fractions = np.clip((offsets * along).sum(axis=2) / length_squared, 0, 1)
        nearest = offsets - fractions[:, :, None] * along
        distances = np.sqrt((nearest**2).sum(axis=2).min(axis=1))
        return np.where(self.winding(points) != 0, -distances, distances)


def outline(contours: Iterable[Contour], pieces: int | None = None) -> Outline:
    """Cut every segment into short pieces, or into the same number of `pieces`."""
    starts, ends = [], []
    for contour in contours:
        start = np.array(contour.start)
        for segment in contour.segments:
            corners = [start, *map(np.array, segment.handles), np.array(segment.end)]
            steps = np.linspace(0, 1, (pieces or _pieces_needed(corners)) + 1)[:, None]
            points = _along_line(corners, steps) if len(corners) == 2 else _along(corners, steps)
            starts.append(points[:-1])
            ends.append(points[1:])
            start = corners[-1]
    return _with_visibility(np.concatenate(starts), np.concatenate(ends))


def _pieces_needed(corners: list[Points]) -> int:
    length = sum(math.dist(start, end) for start, end in pairwise(corners))
    return max(1, math.ceil(length / LONGEST_PIECE))


def _along_line(corners: list[Points], steps: Points) -> Points:
    return corners[0] + (corners[1] - corners[0]) * steps


def _along(corners: list[Points], steps: Points) -> Points:
    first, second, third, last = corners
    rest = 1 - steps
    return (
        rest**3 * first
        + 3 * steps * rest**2 * second
        + 3 * steps**2 * rest * third
        + steps**3 * last
    )


def _with_visibility(starts: Points, ends: Points) -> Outline:
    """A piece is an edge of the ink when only one of its sides is filled."""
    whole = Outline(starts, ends, np.ones(len(starts), dtype=bool))
    along = ends - starts
    lengths = np.maximum(np.linalg.norm(along, axis=1), 1e-9)
    normals = np.stack([-along[:, 1], along[:, 0]], axis=1) / lengths[:, None]

    left = whole.winding(whole.middles + normals * SIDE_STEP) != 0
    right = whole.winding(whole.middles - normals * SIDE_STEP) != 0
    return Outline(starts, ends, left != right)


class _ContourPen(BasePen):
    """Collects a font's glyph as contours, scaled to 1000 units to the em."""

    def __init__(self, glyphs, scale: float) -> None:
        super().__init__(glyphs)
        self.contours: list[Contour] = []
        self._scale = scale
        self._start: Point = (0, 0)
        self._segments: list[Segment] = []

    def _scaled(self, point: Point) -> Point:
        return point[0] * self._scale, point[1] * self._scale

    def _moveTo(self, pt: Point) -> None:
        self._start, self._segments = self._scaled(pt), []

    def _lineTo(self, pt: Point) -> None:
        self._segments.append(Segment(self._scaled(pt)))

    def _curveToOne(self, pt1: Point, pt2: Point, pt3: Point) -> None:
        handles = (self._scaled(pt1), self._scaled(pt2))
        self._segments.append(Segment(self._scaled(pt3), handles))

    def _closePath(self) -> None:
        self._segments.append(Segment(self._start))
        self.contours.append(Contour(self._start, tuple(self._segments)))


@dataclass(frozen=True)
class Target:
    """A glyph of a built font, in units of 1000 to the em."""

    contours: list[Contour]
    advance: float

    @property
    def outline(self) -> Outline:
        return outline(self.contours)


def units_per_em(font: TTFont) -> int:
    return font["head"].unitsPerEm  # pyright: ignore[reportAttributeAccessIssue]


def read_contours(glyphs, name: str, scale: float) -> list[Contour]:
    pen = _ContourPen(glyphs, scale)
    glyphs[name].draw(pen)
    return pen.contours


def read_glyph(path: Path, name: str, location: Location) -> Target:
    font = TTFont(path)
    glyphs = font.getGlyphSet(location=dict(location))
    scale = 1000 / units_per_em(font)
    return Target(read_contours(glyphs, name, scale), glyphs[name].width * scale)
