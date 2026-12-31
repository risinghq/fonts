"""Space an existing font's letters with our rule, and compare with its own sides.

The rule is tried alone, and then the way Inter's designer works: a few key
letters are set by hand and the letters of the same family copy their sides.
"""

import string
from collections.abc import Mapping
from dataclasses import dataclass
from itertools import product
from pathlib import Path
from typing import Literal

import numpy as np
from fontTools.ttLib import TTFont
from scipy.optimize import minimize

from fonts.geometry import Contour
from fonts.recreate.outline import read_contours, units_per_em
from fonts.spacing import measure, side_bearings, space_glyphs
from fonts.typeface import (
    Drawing,
    Location,
    Master,
    SideOf,
    Spacing,
    SpacingRule,
    VerticalMetrics,
)

CASES = {"lowercase": string.ascii_lowercase, "capitals": string.ascii_uppercase}

FAMILIES: Mapping[Literal["left", "right"], Mapping[str, str]] = {
    "left": {
        "n": "bhklmpru",
        "o": "cdegq",
        "v": "wxy",
        "H": "BDEFIKLMNPRU",
        "O": "CGQ",
        "A": "VWXY",
    },
    "right": {"n": "adghlmqu", "o": "bcep", "v": "wxy", "H": "IJMNU", "O": "CDQ", "A": "KVWXY"},
}
"""The letters that copy a side of each key letter, as Inter's own sources link them."""

KEY_LETTERS = frozenset(FAMILIES["left"])

type Sides = Mapping[str, tuple[float, float]]
"""How far each letter's left and right side are from the original."""


@dataclass(frozen=True)
class SpacingScore:
    by_rule: Sides
    by_family: Sides
    """Without the key letters, which are set by hand and so never miss."""


def distances(misses: Sides) -> list[float]:
    return [abs(miss) for sides in misses.values() for miss in sides]


def beyond(misses: Sides, limit: float) -> list[str]:
    """The letters with a side further off than the limit, worst first."""
    furthest = {name: max(map(abs, sides)) for name, sides in misses.items()}
    return sorted((name for name in misses if furthest[name] > limit), key=lambda n: -furthest[n])


def _height(font: TTFont, case: str) -> float:
    sizes = font["OS/2"]
    return sizes.sxHeight if case == "lowercase" else sizes.sCapHeight  # pyright: ignore[reportAttributeAccessIssue]


def _edges(contours: list[Contour]) -> tuple[float, float]:
    points = [x for contour in contours for x, _ in contour.flatten()]
    return min(points), max(points)


def _family_spacing(name: str, original: tuple[float, float]) -> Spacing:
    if name in KEY_LETTERS:
        return Spacing(left=original[0], right=original[1])

    def key(side: Literal["left", "right"]) -> SideOf | None:
        keys = (letter for letter, family in FAMILIES[side].items() if name in family)
        return next((SideOf(letter, side) for letter in keys), None)

    return Spacing(left=key("left"), right=key("right"))


def _space_by_family(
    letters: Mapping[str, list[Contour]], originals: Sides, rule: SpacingRule
) -> Sides:
    """Space the letters through the pipeline, with key letters and their families."""
    drawings = {
        name: Drawing(contours, spacing=_family_spacing(name, originals[name]))
        for name, contours in letters.items()
    }
    spaced = space_glyphs(Master("Reference", {}, VerticalMetrics(0, 0, 0, 0), rule, drawings))
    found = {}
    for name in letters.keys() - KEY_LETTERS:
        start, end = _edges(letters[name])
        left = start + spaced[name].shift
        right = spaced[name].width - end - spaced[name].shift
        found[name] = left - originals[name][0], right - originals[name][1]
    return found


def score_spacing(reference: Path, case: str, location: Location) -> SpacingScore:
    """Find the rule that fits the letters best, measured up to their own height."""
    font = TTFont(reference)
    glyphs = font.getGlyphSet(location=dict(location))
    scale = 1000 / units_per_em(font)
    band = _height(font, case) * scale
    letters = {name: read_contours(glyphs, name, scale) for name in CASES[case]}
    profiles, originals = {}, {}
    for name, contours in letters.items():
        start, end = _edges(contours)
        profiles[name] = measure(contours)
        originals[name] = start, glyphs[name].width * scale - end

    def misses(rule: SpacingRule) -> Sides:
        found = {}
        for name, (left, right) in originals.items():
            our_left, our_right = side_bearings(profiles[name], rule)
            found[name] = our_left - left, our_right - right
        return found

    def rule_from(values: np.ndarray) -> SpacingRule:
        stem, depth, least, share = map(float, values)
        return SpacingRule(stem, max(depth, 1), least, share=share, band=band)

    def cost(values: np.ndarray) -> float:
        return float(np.mean(distances(misses(rule_from(values)))))

    starts = product((60, 80), (60, 120), (-20, 15), (0.6, 1.0))
    found = min(
        (minimize(cost, start, method="Nelder-Mead") for start in starts), key=lambda r: r.fun
    )
    rule = rule_from(found.x)
    return SpacingScore(misses(rule), _space_by_family(letters, originals, rule))
