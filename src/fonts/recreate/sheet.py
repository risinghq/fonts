"""Draw a recreation over its target, so the eye can check what the score says."""

from collections.abc import Sequence

import numpy as np
from PIL import Image, ImageDraw

from fonts.recreate.outline import Outline

CELL = 460
UNITS_PER_CELL = 1150
LOWEST = -260
"""The height of a cell's bottom edge, in font units."""

INK = (205, 205, 205)
MISSING = (214, 60, 40)
EXTRA = (40, 90, 220)


def _filled(shape: Outline, left: float) -> np.ndarray:
    """Which pixels of a cell the shape covers, by counting windings along each row."""
    scale = UNITS_PER_CELL / CELL
    columns = np.arange(CELL) * scale + left
    covered = np.zeros((CELL, CELL), dtype=bool)

    for row in range(CELL):
        height = LOWEST + (CELL - row - 0.5) * scale
        points = np.stack([columns, np.full(CELL, height)], axis=1)
        covered[row] = shape.winding(points) != 0
    return covered


def overlay(drawn: Outline, target: Outline, label: str) -> Image.Image:
    """Grey where both have ink, red where the recreation lacks it, blue where it adds it."""
    left = float(target.middles[:, 0].min()) - 60
    ours, theirs = _filled(drawn, left), _filled(target, left)

    pixels = np.full((CELL, CELL, 3), 255, dtype=np.uint8)
    pixels[ours & theirs] = INK
    pixels[theirs & ~ours] = MISSING
    pixels[ours & ~theirs] = EXTRA

    cell = Image.fromarray(pixels)
    ImageDraw.Draw(cell).text((8, 6), label, fill=(0, 0, 0))
    return cell


def contact_sheet(cells: Sequence[Image.Image], columns: int) -> Image.Image:
    rows = -(-len(cells) // columns)
    sheet = Image.new("RGB", (columns * CELL, rows * CELL), "white")
    for index, cell in enumerate(cells):
        sheet.paste(cell, (index % columns * CELL, index // columns * CELL))
    return sheet
