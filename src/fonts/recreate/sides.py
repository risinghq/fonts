"""Space an existing font's letters with our rule, and compare with its own sides."""

import string
from collections.abc import Mapping
from dataclasses import dataclass
from itertools import product
from pathlib import Path

import numpy as np
from fontTools.ttLib import TTFont
from scipy.optimize import minimize

from fonts.recreate.outline import read_contours, units_per_em
from fonts.spacing import measure, side_bearings
from fonts.typeface import Location, SpacingRule

CASES = {"lowercase": string.ascii_lowercase, "capitals": string.ascii_uppercase}

type Sides = Mapping[str, tuple[float, float]]
"""How far each letter's left and right side are from the original."""


@dataclass(frozen=True)
class SpacingScore:
    rule: SpacingRule
    misses: Sides

    @property
    def distances(self) -> list[float]:
        return [abs(miss) for sides in self.misses.values() for miss in sides]

    def worst(self, count: int) -> list[str]:
        """The letters that most need their sides set by hand."""
        return sorted(self.misses, key=lambda name: -max(map(abs, self.misses[name])))[:count]


def _height(font: TTFont, case: str) -> float:
    sizes = font["OS/2"]
    return sizes.sxHeight if case == "lowercase" else sizes.sCapHeight  # pyright: ignore[reportAttributeAccessIssue]


def score_spacing(reference: Path, case: str, location: Location) -> SpacingScore:
    """Find the rule that fits the letters best, measured up to their own height."""
    font = TTFont(reference)
    glyphs = font.getGlyphSet(location=dict(location))
    scale = 1000 / units_per_em(font)
    band = _height(font, case) * scale
    profiles, originals = {}, {}
    for name in CASES[case]:
        contours = read_contours(glyphs, name, scale)
        points = [x for contour in contours for x, _ in contour.flatten()]
        profiles[name] = measure(contours)
        originals[name] = min(points), glyphs[name].width * scale - max(points)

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
        return float(np.mean(SpacingScore(rule_from(values), misses(rule_from(values))).distances))

    starts = product((60, 80), (60, 120), (-20, 15), (0.6, 1.0))
    found = min(
        (minimize(cost, start, method="Nelder-Mead") for start in starts), key=lambda r: r.fun
    )
    rule = rule_from(found.x)
    return SpacingScore(rule, misses(rule))
