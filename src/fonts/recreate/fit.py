"""Turn a sketch's numbers until its ink matches a target, and say how close it got.

What is left after a fit is what the strokes cannot draw, not a badly chosen
number. That is how a recreation tests the drawing tools.
"""

import inspect
from collections.abc import Callable, Mapping
from dataclasses import dataclass

import numpy as np
from scipy.optimize import least_squares

from fonts.geometry import Contour
from fonts.recreate.outline import PIECES_PER_SEGMENT, Outline, outline

type Sketch = Callable[..., list[Contour]]
"""Draws a glyph from named numbers. The defaults are the first guess."""

type Numbers = Mapping[str, float]

CLOSE_ENOUGH = 2.0
"""Mean distance between edges, in units, at which a recreation passes. At a
100 px size that is a fifth of a pixel."""

WORST_ALLOWED = 10.0


@dataclass(frozen=True)
class Score:
    """Distances between the edges of two shapes, both ways, in units of 1000 to the em."""

    mean: float
    worst: float

    @property
    def passes(self) -> bool:
        return self.mean <= CLOSE_ENOUGH and self.worst <= WORST_ALLOWED


@dataclass(frozen=True)
class Fit:
    numbers: Numbers
    score: Score


def first_guess(sketch: Sketch) -> dict[str, float]:
    parameters = inspect.signature(sketch).parameters.values()
    return {parameter.name: parameter.default for parameter in parameters}


def score(drawn: Outline, target: Outline) -> Score:
    distances = np.abs(
        np.concatenate([target.distances(drawn.middles), drawn.distances(target.middles)])
    )
    lengths = np.concatenate([drawn.lengths, target.lengths])
    seen = lengths > 0
    return Score(float(np.average(distances, weights=lengths)), float(distances[seen].max()))


def fit(sketch: Sketch, wanted: list[Contour], start: Numbers | None = None) -> Fit:
    target = outline(wanted, PIECES_PER_SEGMENT)
    guess = {**first_guess(sketch), **(start or {})}
    names = list(guess)
    first = np.array([guess[name] for name in names], dtype=float)
    scale = np.maximum(np.abs(first), 0.2)

    def draw(values: np.ndarray) -> list[Contour]:
        return sketch(**dict(zip(names, map(float, values * scale), strict=True)))

    def misses(values: np.ndarray) -> np.ndarray:
        # The solver compares runs miss by miss, so the number of pieces must not change.
        drawn = outline(draw(values), PIECES_PER_SEGMENT)
        return np.concatenate(
            [
                drawn.distances(target.middles) * np.sqrt(target.lengths),
                target.distances(drawn.middles) * np.sqrt(drawn.lengths),
            ]
        )

    found = least_squares(
        misses, first / scale, diff_step=1e-3, loss="soft_l1", f_scale=30, max_nfev=80
    )
    numbers = dict(zip(names, map(float, found.x * scale), strict=True))
    return Fit(numbers, score(outline(draw(found.x)), outline(wanted)))
