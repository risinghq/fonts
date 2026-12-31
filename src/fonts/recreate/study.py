"""Rebuild letters of an existing font through the whole pipeline, and score the result.

The sketches are fitted at the lightest and the heaviest weight only. The score
comes from the built file, so it also covers rounding, the conversion to
TrueType curves and the weights between the two.
"""

# fontTools builds its tables from data, so their fields have no types.
# pyright: reportAttributeAccessIssue=false

from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
from fontTools.ttLib import TTFont

from fonts.compiler import write_font
from fonts.recreate import grotesque, slab_mono
from fonts.recreate.fit import Score, Sketch, first_guess, fit, score
from fonts.recreate.outline import read_glyph, units_per_em
from fonts.recreate.sheet import contact_sheet, overlay
from fonts.typeface import (
    Axis,
    Drawing,
    KerningGroups,
    Master,
    Spacing,
    SpacingRule,
    Typeface,
    VerticalMetrics,
)

WEIGHT_STEP = 100

NO_KERNING = KerningGroups({}, {}, frozenset(), frozenset())
UNUSED_RULE = SpacingRule(0, 0, 0)
"""Every fitted glyph takes its sides from the target."""

type Extras = Callable[[float], Mapping[str, Drawing]]
"""Glyphs to add at a weight, given as 0 for the lightest and 1 for the heaviest."""


@dataclass(frozen=True)
class Study:
    family: str
    sketches: Mapping[str, Sketch]
    lightest: float
    between: float
    heaviest: float
    characters: Mapping[str, str]
    """Glyph names by character."""
    extras: Extras = field(default=lambda _: {})
    features: str = ""
    spaced_by_shape: bool = True
    """False for a monospaced font, whose sides follow from the fixed advance."""


@dataclass(frozen=True)
class Result:
    glyph: str
    weight: float
    score: Score
    advance_error: float


def _space(font: TTFont, weight: float) -> Drawing:
    glyphs = font.getGlyphSet(location={"wght": weight})
    width = glyphs["space"].width * 1000 / units_per_em(font)
    return Drawing(spacing=Spacing(width=width))


def _fitted(sketch: Sketch, name: str, reference: Path, lightest: float, weight: float) -> Drawing:
    """The sketch at a weight, reached in steps so each fit starts near its answer."""
    numbers = first_guess(sketch)
    for step in np.arange(lightest, weight, WEIGHT_STEP):
        lighter = read_glyph(reference, name, {"wght": step})
        numbers = fit(sketch, lighter.outline, numbers).numbers

    target = read_glyph(reference, name, {"wght": weight})
    contours = sketch(**fit(sketch, target.outline, numbers).numbers)
    points = [x for contour in contours for x, _ in contour.flatten()]
    return Drawing(contours, spacing=Spacing(left=min(points), right=target.advance - max(points)))


def _bends(font: TTFont, lightest: float, heaviest: float) -> dict[float, float]:
    """How the target spreads its weights, from its default up to its heaviest."""
    if "avar" not in font:
        return {}
    span = heaviest - lightest
    return {
        lightest + asked * span: lightest + drawn * span
        for asked, drawn in font["avar"].segments["wght"].items()
        if asked >= 0
    }


def recreate(study: Study, reference: Path) -> Typeface:
    font = TTFont(reference)
    scale = 1000 / units_per_em(font)
    os2, line = font["OS/2"], font["hhea"]
    metrics = VerticalMetrics(
        os2.sxHeight * scale, os2.sCapHeight * scale, line.ascent * scale, line.descent * scale
    )

    def master(name: str, weight: float, heaviness: float) -> Master:
        drawings = {
            glyph: _fitted(sketch, glyph, reference, study.lightest, weight)
            for glyph, sketch in study.sketches.items()
        }
        blanks = {".notdef": _space(font, weight), "space": _space(font, weight)}
        glyphs = {**blanks, **drawings, **study.extras(heaviness)}
        return Master(name, {"wght": weight}, metrics, UNUSED_RULE, glyphs)

    return Typeface(
        family=study.family,
        version="0.1",
        units_per_em=1000,
        axes=[
            Axis(
                "wght",
                "Weight",
                study.lightest,
                study.lightest,
                study.heaviest,
                bends=_bends(font, study.lightest, study.heaviest),
            )
        ],
        masters=[master("Light", study.lightest, 0), master("Heavy", study.heaviest, 1)],
        instances={},
        characters={ord(text): name for text, name in {" ": "space", **study.characters}.items()},
        kerning=NO_KERNING,
        features=study.features,
        sample="",
    )


def run(study: Study, reference: Path, directory: Path) -> list[Result]:
    """Write the recreated font and a sheet of overlays, and score every glyph."""
    built = write_font(recreate(study, reference), directory)
    results, cells = [], []
    for name in study.sketches:
        for weight in (study.lightest, study.between, study.heaviest):
            drawn = read_glyph(built, name, {"wght": weight})
            target = read_glyph(reference, name, {"wght": weight})
            found = score(drawn.outline, target.outline)
            results.append(Result(name, weight, found, drawn.advance - target.advance))
            cells.append(
                overlay(drawn.outline, target.outline, f"{name} {weight}: {found.mean:.1f}")
            )

    contact_sheet(cells, 6).save(directory / f"{built.stem}-overlay.png")
    return results


INTER = Study(
    family="Study Grotesque",
    sketches=grotesque.SKETCHES,
    lightest=400,
    between=650,
    heaviest=900,
    characters={**{letter: letter for letter in "noaesgRS"}, "2": "two"},
)

LILEX = Study(
    family="Study Slab Mono",
    sketches=slab_mono.SKETCHES,
    lightest=400,
    between=550,
    heaviest=700,
    characters={
        **{letter: letter for letter in "ilrag"},
        "0": "zero",
        "-": "hyphen",
        ">": "greater",
    },
    extras=slab_mono.code_glyphs,
    features=slab_mono.CODE_FEATURES,
    spaced_by_shape=False,
)

STUDIES = {"inter": INTER, "lilex": LILEX}
