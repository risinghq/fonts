"""Findings about a built font, read from the file and not from the drawings."""

from collections.abc import Callable, Iterator
from pathlib import Path

import ots
from fontTools.pens.areaPen import AreaPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

from fonts.render import Shaper
from fonts.typeface import Typeface

LATIN_1 = [*range(0x20, 0x7F), *range(0xA0, 0x100)]
TYPOGRAPHIC = [ord(character) for character in "ŒœŠšŸŽž‘’‚“”„–—…•€™‹›−←↑→↓"]
REQUIRED = [*LATIN_1, *TYPOGRAPHIC]

HEIGHT_TOLERANCE = 14
TINIEST_CONTOUR = 200

type Check = Callable[[Typeface, Path], Iterator[str]]


def check_sanitizer(_: Typeface, path: Path) -> Iterator[str]:
    """OTS is the validator browsers run before they load a web font."""
    for file in (path, path.with_suffix(".woff2")):
        result = ots.sanitize(str(file), capture_output=True)
        if result.returncode != 0:
            yield f"{file.name}: the browser sanitizer rejects it: {result.stderr!r}"


def check_coverage(_: Typeface, path: Path) -> Iterator[str]:
    characters = TTFont(path).getBestCmap() or {}
    for codepoint in REQUIRED:
        if codepoint not in characters:
            yield f"U+{codepoint:04X} {chr(codepoint)}: no glyph"


def _instances(typeface: Typeface, path: Path) -> Iterator[tuple[int, TTFont]]:
    for weight in typeface.instances.values():
        yield weight, instantiateVariableFont(TTFont(path), {"wght": weight})


def check_outlines(typeface: Typeface, path: Path) -> Iterator[str]:
    for weight, font in _instances(typeface, path):
        glyphs = font.getGlyphSet()
        for name in font.getGlyphOrder():
            recording = DecomposingRecordingPen(glyphs)
            glyphs[name].draw(recording)
            for contour in _split_contours(recording.value):
                area = AreaPen(glyphs)
                for operator, points in contour:
                    getattr(area, operator)(*points)
                if abs(area.value) < TINIEST_CONTOUR:
                    yield f"{name} at {weight}: a contour encloses almost nothing"


def _split_contours(value: list) -> Iterator[list]:
    contour: list = []
    for command in value:
        contour.append(command)
        if command[0] in ("closePath", "endPath"):
            yield contour
            contour = []


def check_heights(typeface: Typeface, path: Path) -> Iterator[str]:
    metrics = typeface.metrics
    expected = {
        "x": (0, metrics.x_height),
        "o": (0, metrics.x_height),
        "n": (0, metrics.x_height),
        "H": (0, metrics.cap_height),
        "O": (0, metrics.cap_height),
        "l": (0, metrics.ascender),
        "p": (metrics.descender, metrics.x_height),
        "zero": (0, metrics.cap_height),
    }
    for weight, font in _instances(typeface, path):
        glyphs = font.getGlyphSet()
        for name, heights in expected.items():
            pen = BoundsPen(glyphs)
            glyphs[name].draw(pen)
            if pen.bounds is None:
                yield f"{name} at {weight}: empty"
                continue
            for actual, wanted in zip((pen.bounds[1], pen.bounds[3]), heights, strict=True):
                if abs(actual - wanted) > HEIGHT_TOLERANCE:
                    yield f"{name} at {weight}: reaches {actual:.0f}, not {wanted:.0f}"


def check_line_room(_: Typeface, path: Path) -> Iterator[str]:
    font = TTFont(path)
    top, bottom = font["hhea"].ascent, font["hhea"].descent
    for name in font.getGlyphOrder():
        glyph = font["glyf"][name]
        if glyph.numberOfContours and (glyph.yMax > top or glyph.yMin < bottom):
            span = f"{glyph.yMin} to {glyph.yMax}"
            yield f"{name}: spans {span}, outside the line's {bottom} to {top}"


def check_figures(typeface: Typeface, path: Path) -> Iterator[str]:
    shaper = Shaper(path)
    for weight in typeface.instances.values():
        advances = {digit: shaper.shape(digit, weight)[0].advance for digit in "0123456789"}
        if len(set(advances.values())) > 1:
            yield f"figures at {weight}: advances differ, {advances}"


def check_marks(typeface: Typeface, path: Path) -> Iterator[str]:
    """A mark typed after a letter moves onto the letter."""
    shaper = Shaper(path)
    for weight in typeface.instances.values():
        for text in ("w\u0303", "S\u0308"):
            if shaper.shape(text, weight)[-1].x_offset == 0:
                yield f"{text!r} at {weight}: the mark is not placed on the letter"


CHECKS: dict[str, Check] = {
    "sanitizer": check_sanitizer,
    "coverage": check_coverage,
    "outlines": check_outlines,
    "heights": check_heights,
    "line room": check_line_room,
    "figures": check_figures,
    "marks": check_marks,
}


def run_checks(typeface: Typeface, path: Path) -> dict[str, list[str]]:
    return {name: list(check(typeface, path)) for name, check in CHECKS.items()}
