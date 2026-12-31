"""Draw text with a built font through HarfBuzz, as a browser would shape it."""

# uharfbuzz is a compiled module without type stubs.
# pyright: reportAttributeAccessIssue=false

from dataclasses import dataclass
from pathlib import Path

import uharfbuzz as hb
from PIL import Image, ImageDraw, ImageFont


@dataclass(frozen=True)
class ShapedGlyph:
    name: str
    advance: int
    x_offset: int
    y_offset: int


class Shaper:
    def __init__(self, path: Path) -> None:
        self._face = hb.Face(hb.Blob.from_file_path(str(path)))

    def shape(self, text: str, weight: int) -> list[ShapedGlyph]:
        font = hb.Font(self._face)
        font.set_variations({"wght": weight})
        buffer = hb.Buffer()
        buffer.add_str(text)
        buffer.guess_segment_properties()
        hb.shape(font, buffer)
        return [
            ShapedGlyph(
                font.glyph_to_string(info.codepoint),
                position.x_advance,
                position.x_offset,
                position.y_offset,
            )
            for info, position in zip(buffer.glyph_infos, buffer.glyph_positions, strict=True)
        ]


def render_lines(path: Path, lines: list[tuple[str, int, int]], width: int = 1600) -> Image.Image:
    """A sheet of lines, each a text with its size in pixels and its weight."""
    margin = 40
    height = 2 * margin + sum(round(size * 1.3) for _, size, _ in lines)
    sheet = Image.new("L", (width, height), 255)
    draw = ImageDraw.Draw(sheet)

    y = margin
    for text, size, weight in lines:
        font = ImageFont.truetype(str(path), size)
        font.set_variation_by_axes([weight])
        draw.text((margin, y), text, font=font, fill=0)
        y += round(size * 1.3)
    return sheet
