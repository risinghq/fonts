"""Turn a typeface into UFO masters and a variable font."""

from pathlib import Path

import ufo2ft
from fontTools.designspaceLib import (
    AxisDescriptor,
    DesignSpaceDocument,
    InstanceDescriptor,
    SourceDescriptor,
)
from fontTools.otlLib.builder import buildStatTable
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables._g_l_y_f import flagOverlapSimple
from fontTools.ttLib.tables.ttProgram import Program
from ufoLib2.objects import Font, Glyph

from fonts.spacing import SpacedGlyph, kern_pairs, place_components, shift_contour, space_glyphs
from fonts.typeface import Location, Master, Typeface

LINE_ROOM_ABOVE, LINE_ROOM_BELOW = 0.95, 0.25

ELIDABLE = 2
"""The STAT flag of a name that apps leave out, as in "Bold" for "Text Bold"."""

KEEP_THIN_STROKES = ["PUSHW[ ]", "511", "SCANCTRL[ ]", "PUSHB[ ]", "4", "SCANTYPE[ ]"]
"""Turns on smart dropout at every size, so a stroke thinner than a pixel stays whole."""

SMOOTH_AT_EVERY_SIZE = {0xFFFF: 0b1111}


def _write_glyph(glyph: Glyph, spaced: SpacedGlyph, others: dict[str, SpacedGlyph]) -> None:
    glyph.width = spaced.width
    pen = glyph.getPen()

    for contour in spaced.drawing.contours:
        moved = shift_contour(contour, spaced.shift, 0)
        pen.moveTo(_rounded(moved.start))
        for segment in moved.segments:
            if segment.handles:
                pen.curveTo(*map(_rounded, segment.handles), _rounded(segment.end))
            else:
                pen.lineTo(_rounded(segment.end))
        pen.closePath()

    for base, x, y in place_components(spaced.drawing, others):
        pen.addComponent(base, (1, 0, 0, 1, round(x + spaced.shift), round(y)))

    for name in spaced.drawing.anchors:
        x, y = spaced.anchor(name)
        glyph.appendAnchor({"name": name, "x": round(x), "y": round(y)})


def _rounded(point: tuple[float, float]) -> tuple[int, int]:
    return round(point[0]), round(point[1])


def _set_info(font: Font, typeface: Typeface, master: Master) -> None:
    metrics, units = master.metrics, typeface.units_per_em
    major, minor = typeface.version.split(".")
    ascent, descent = round(units * LINE_ROOM_ABOVE), -round(units * LINE_ROOM_BELOW)

    info = font.info
    info.familyName = typeface.family
    info.styleName = master.name
    info.versionMajor, info.versionMinor = int(major), int(minor)
    info.unitsPerEm = units
    info.xHeight, info.capHeight = metrics.x_height, metrics.cap_height
    info.ascender, info.descender = metrics.ascender, metrics.descender

    info.copyright = "Copyright RisingHQ"
    info.openTypeOS2VendorID = "RISE"
    info.openTypeOS2WeightClass = round(master.location["wght"])
    info.openTypeOS2Selection = [7]
    info.openTypeOS2Type = []

    info.openTypeHheaAscender = info.openTypeOS2TypoAscender = ascent
    info.openTypeHheaDescender = info.openTypeOS2TypoDescender = descent
    info.openTypeHheaLineGap = info.openTypeOS2TypoLineGap = 0
    info.openTypeOS2WinAscent, info.openTypeOS2WinDescent = ascent, -descent


def build_masters(typeface: Typeface) -> dict[str, Font]:
    """One UFO per master, all with the same kerning pairs so they interpolate."""
    spaced = {master.name: space_glyphs(master) for master in typeface.masters}
    kerning = {
        master.name: kern_pairs(master, spaced[master.name], typeface.kerning)
        for master in typeface.masters
    }
    pairs = sorted({pair for values in kerning.values() for pair in values})
    unicodes: dict[str, list[int]] = {}
    for codepoint, name in typeface.characters.items():
        unicodes.setdefault(name, []).append(codepoint)

    fonts: dict[str, Font] = {}
    for master in typeface.masters:
        font = Font()
        _set_info(font, typeface, master)
        font.features.text = typeface.features
        order = [".notdef", *(name for name in master.glyphs if name != ".notdef")]
        font.glyphOrder = order

        for name in order:
            glyph = font.newGlyph(name)
            glyph.unicodes = unicodes.get(name, [])
            _write_glyph(glyph, spaced[master.name][name], spaced[master.name])
        font.info.postscriptIsFixedPitch = len({font[name].width for name in unicodes}) == 1

        for side, groups in (("kern1", typeface.kerning.first), ("kern2", typeface.kerning.second)):
            for name, members in groups.items():
                font.groups[f"public.{side}.{name}"] = list(members)
        for first, second in pairs:
            value = kerning[master.name].get((first, second), 0)
            font.kerning[f"public.kern1.{first}", f"public.kern2.{second}"] = value
        fonts[master.name] = font
    return fonts


def _designspace(typeface: Typeface, masters: dict[str, Font]) -> DesignSpaceDocument:
    def by_name(location: Location) -> dict[str, float]:
        full = typeface.full_location(location)
        return {axis.name: full[axis.tag] for axis in typeface.axes}

    space = DesignSpaceDocument()
    for axis in typeface.axes:
        space.addAxis(
            AxisDescriptor(
                name=axis.name,
                tag=axis.tag,
                minimum=axis.lowest,
                default=axis.default,
                maximum=axis.highest,
                map=sorted(axis.bends.items()),
            )
        )
    for master in typeface.masters:
        space.addSource(
            SourceDescriptor(
                name=master.name,
                font=masters[master.name],
                familyName=typeface.family,
                styleName=master.name,
                location=by_name(master.location),
            )
        )
    for name, location in typeface.instances.items():
        space.addInstance(
            InstanceDescriptor(
                familyName=typeface.family,
                styleName=name,
                location=space.map_forward(by_name(location)),
            )
        )
    return space


def compile_font(typeface: Typeface, masters: dict[str, Font]) -> TTFont:
    font = ufo2ft.compileVariableTTF(_designspace(typeface, masters))
    _flag_overlaps(font)
    _name_axis_values(font, typeface)
    _set_screen_rendering(font)
    return font


def _name_axis_values(font: TTFont, typeface: Typeface) -> None:
    """Name the stops of each axis, which design apps read to build their style menus."""
    axes = [
        {
            "tag": axis.tag,
            "name": axis.name,
            "values": [
                {
                    "name": name,
                    "value": value,
                    "flags": ELIDABLE if value == axis.default else 0,
                }
                for name, value in axis.named.items()
            ],
        }
        for axis in typeface.axes
    ]
    buildStatTable(font, axes, elidedFallbackName="Regular", macNames=False)


def _set_screen_rendering(font: TTFont) -> None:
    """Tell Windows to smooth the outlines, which carry no hints, and to keep thin strokes."""
    program = Program()
    program.fromAssembly(KEEP_THIN_STROKES)
    prep = newTable("prep")
    prep.decompile(program.getBytecode(), font)
    font["prep"] = prep

    font["gasp"] = newTable("gasp")
    font["gasp"].version = 1
    font["gasp"].gaspRange = SMOOTH_AT_EVERY_SIZE


def _flag_overlaps(font: TTFont) -> None:
    """Strokes overlap in a variable font, and rasterizers need to be told."""
    glyphs = font["glyf"]
    for name in font.getGlyphOrder():
        glyph = glyphs[name]
        if glyph.numberOfContours > 0:
            glyph.flags[0] |= flagOverlapSimple


def write_font(typeface: Typeface, directory: Path) -> Path:
    """Write the UFO masters, the TTF and the WOFF2, and return the TTF's path."""
    directory.mkdir(parents=True, exist_ok=True)
    stem = typeface.family.replace(" ", "")
    masters = build_masters(typeface)
    for name, master in masters.items():
        master.save(directory / f"{stem}-{name}.ufo", overwrite=True)

    font = compile_font(typeface, masters)
    path = directory / f"{stem}.ttf"
    font.save(path)
    font.flavor = "woff2"
    font.save(path.with_suffix(".woff2"))
    return path
