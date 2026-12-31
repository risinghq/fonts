"""What changed between two builds of a typeface."""

from dataclasses import dataclass
from pathlib import Path

from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont


@dataclass(frozen=True)
class GlyphShape:
    path: str
    width: float


@dataclass(frozen=True)
class GlyphChange:
    name: str
    before: GlyphShape | None
    after: GlyphShape | None

    @property
    def summary(self) -> str:
        if self.before is None:
            return "added"
        if self.after is None:
            return "removed"
        parts = []
        if self.before.path != self.after.path:
            parts.append("redrawn")
        if self.before.width != self.after.width:
            parts.append(f"width {self.before.width:g} to {self.after.width:g}")
        return ", ".join(parts)


def read_shapes(path: Path, weight: int) -> dict[str, GlyphShape]:
    font = TTFont(path)
    glyphs = font.getGlyphSet(location={"wght": weight})
    shapes: dict[str, GlyphShape] = {}
    for name in font.getGlyphOrder():
        recording = DecomposingRecordingPen(glyphs)
        glyphs[name].draw(recording)
        pen = SVGPathPen(glyphs, ntos=lambda value: f"{value:.0f}")
        recording.replay(pen)
        shapes[name] = GlyphShape(pen.getCommands(), round(glyphs[name].width))
    return shapes


def compare(before: Path, after: Path, weight: int) -> list[GlyphChange]:
    old, new = read_shapes(before, weight), read_shapes(after, weight)
    return [
        GlyphChange(name, old.get(name), new.get(name))
        for name in dict.fromkeys([*new, *old])
        if old.get(name) != new.get(name)
    ]
