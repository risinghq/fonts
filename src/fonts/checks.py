"""Findings about a built font, read from the file and not from the drawings."""

from collections.abc import Callable, Iterator
from pathlib import Path

import ots
from fontTools.pens.areaPen import AreaPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import DecomposingRecordingPen, RecordingPen
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables.ttProgram import Program
from fontTools.varLib.instancer import instantiateVariableFont

from fonts.render import Shaper
from fonts.seams import seams
from fonts.typeface import Typeface

LATIN_1 = [*range(0x20, 0x7F), *range(0xA0, 0x100)]
TYPOGRAPHIC = [ord(character) for character in "ŒœŠšŸŽž‘’‚“”„–—…•€™‹›−←↑→↓"]
REQUIRED = [*LATIN_1, *TYPOGRAPHIC]

HEIGHT_TOLERANCE = 14
TINIEST_CONTOUR = 200

LEAST_PIXELS = {"x-height": 7, "stem": 1, "gap between two stems": 2}
"""What a screen needs to show at the smallest text size. A stroke or a gap that
covers less than its pixels blurs into its neighbours."""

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


def _places(typeface: Typeface) -> dict[str, dict[str, float]]:
    """Every named instance and every master, so that no drawing goes unchecked."""
    places = {**typeface.instances, **{master.name: master.location for master in typeface.masters}}
    return {name: typeface.full_location(place) for name, place in places.items()}


def check_outlines(typeface: Typeface, path: Path) -> Iterator[str]:
    for place, location in _places(typeface).items():
        font = instantiateVariableFont(TTFont(path), location)
        glyphs = font.getGlyphSet()
        for name in font.getGlyphOrder():
            recording = DecomposingRecordingPen(glyphs)
            glyphs[name].draw(recording)
            for contour in _split_contours(recording.value):
                area = AreaPen(glyphs)
                for operator, points in contour:
                    getattr(area, operator)(*points)
                if abs(area.value) < TINIEST_CONTOUR:
                    yield f"{name} at {place}: a contour encloses almost nothing"


def check_seams(typeface: Typeface, path: Path) -> Iterator[str]:
    for place, location in _places(typeface).items():
        glyphs = TTFont(path).getGlyphSet(location=location)
        for name in glyphs:
            recording = DecomposingRecordingPen(glyphs)
            glyphs[name].draw(recording)
            contours = []
            for commands in _split_contours(recording.value):
                contour = RecordingPen()
                contour.value = commands
                contours.append(contour)
            for x, y in seams(contours):
                yield f"{name} at {place}: two shapes only touch near {x:.0f}, {y:.0f}"


def _split_contours(value: list) -> Iterator[list]:
    contour: list = []
    for command in value:
        contour.append(command)
        if command[0] in ("closePath", "endPath"):
            yield contour
            contour = []


def check_heights(typeface: Typeface, path: Path) -> Iterator[str]:
    for master in typeface.masters:
        metrics = master.metrics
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
        glyphs = TTFont(path).getGlyphSet(location=typeface.full_location(master.location))
        for name, heights in expected.items():
            pen = BoundsPen(glyphs)
            glyphs[name].draw(pen)
            if pen.bounds is None:
                yield f"{name} at {master.name}: empty"
                continue
            for actual, wanted in zip((pen.bounds[1], pen.bounds[3]), heights, strict=True):
                if abs(actual - wanted) > HEIGHT_TOLERANCE:
                    yield f"{name} at {master.name}: reaches {actual:.0f}, not {wanted:.0f}"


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
    for place, location in _places(typeface).items():
        advances = {digit: shaper.shape(digit, location)[0].advance for digit in "0123456789"}
        if len(set(advances.values())) > 1:
            yield f"figures at {place}: advances differ, {advances}"


def check_marks(typeface: Typeface, path: Path) -> Iterator[str]:
    """A mark typed after a letter moves onto the letter."""
    shaper = Shaper(path)
    for place, location in _places(typeface).items():
        for text in ("w\u0303", "S\u0308"):
            if shaper.shape(text, location)[-1].x_offset == 0:
                yield f"{text!r} at {place}: the mark is not placed on the letter"


def check_legibility(typeface: Typeface, path: Path) -> Iterator[str]:
    """The default drawing keeps its strokes and its white apart at the smallest text size."""
    glyphs = TTFont(path).getGlyphSet()
    pixel = typeface.units_per_em / typeface.smallest_text

    def bounds(name: str) -> tuple[float, float, float, float]:
        pen = BoundsPen(glyphs)
        glyphs[name].draw(pen)
        return pen.bounds or (0, 0, 0, 0)

    stem, n = bounds("dotlessi"), bounds("n")
    measured = {
        "x-height": bounds("x")[3],
        "stem": stem[2] - stem[0],
        "gap between two stems": glyphs["n"].width - n[2] + n[0],
    }
    for name, least in LEAST_PIXELS.items():
        pixels = measured[name] / pixel
        if pixels < least:
            yield f"{name}: {pixels:.2f} px at {typeface.smallest_text} px, under {least}"


def check_style_names(_: Typeface, path: Path) -> Iterator[str]:
    """Apps such as InDesign look up each instance's axis values by name in STAT."""
    font = TTFont(path)
    stat = font["STAT"].table
    tags = [axis.AxisTag for axis in stat.DesignAxisRecord.Axis]
    values = stat.AxisValueArray.AxisValue if stat.AxisValueArray else []
    named = {(tags[value.AxisIndex], value.Value) for value in values}
    named_tags = {"wght", "opsz"}

    for instance in font["fvar"].instances:
        style = font["name"].getDebugName(instance.subfamilyNameID)
        for tag, value in instance.coordinates.items():
            if tag in named_tags and (tag, value) not in named:
                yield f"{style}: STAT has no name for {tag} {value:g}"


LONGEST_NAME = 31
"""Word on Windows cuts longer names, and then swaps the font for accented letters."""


def check_name_length(_: Typeface, path: Path) -> Iterator[str]:
    font = TTFont(path)
    names = font["name"]
    stat = font["STAT"].table
    longest = dict.fromkeys(range(len(stat.DesignAxisRecord.Axis)), "")

    for value in stat.AxisValueArray.AxisValue if stat.AxisValueArray else []:
        name = names.getDebugName(value.ValueNameID) or ""
        longest[value.AxisIndex] = max(longest[value.AxisIndex], name, key=len)

    full = " ".join(filter(None, [names.getDebugName(1), *longest.values()]))
    if len(full) > LONGEST_NAME:
        yield f"{full}: {len(full)} characters, over {LONGEST_NAME}"


def check_thin_strokes(_: Typeface, path: Path) -> Iterator[str]:
    """Without smart dropout, Windows can break a stroke thinner than a pixel."""
    font = TTFont(path)
    program = Program()
    if "prep" in font:
        program.fromBytecode(font.getTableData("prep"))
    if not any(line.startswith("SCANTYPE") for line in program.getAssembly()):
        yield "prep does not turn on smart dropout"
    if "gasp" not in font:
        yield "gasp is missing, so Windows chooses the smoothing"


CHECKS: dict[str, Check] = {
    "legibility": check_legibility,
    "sanitizer": check_sanitizer,
    "coverage": check_coverage,
    "outlines": check_outlines,
    "seams": check_seams,
    "heights": check_heights,
    "line room": check_line_room,
    "figures": check_figures,
    "marks": check_marks,
    "style names": check_style_names,
    "name length": check_name_length,
    "thin strokes": check_thin_strokes,
}


def run_checks(typeface: Typeface, path: Path) -> dict[str, list[str]]:
    return {name: list(check(typeface, path)) for name, check in CHECKS.items()}
