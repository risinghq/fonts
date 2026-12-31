"""Rising Display, the RisingHQ typeface for large sizes.

It draws its own letters and figures. Marks, punctuation and rare letters come
from Rising Sans, narrowed and set to the same stems, until they are redrawn.
"""

from dataclasses import replace

from fonts import rising_sans
from fonts.geometry import Point
from fonts.rising_display import capitals, figures, hard_letters, key_letters, lowercase
from fonts.rising_display.sides import letter_spacing
from fonts.rising_display.style import (
    ASCENDER,
    BLACK,
    BOLD,
    CAP_HEIGHT,
    CHARACTERS,
    DESCENDER,
    GLYPHS,
    Recipe,
    Style,
)
from fonts.typeface import (
    Axis,
    Drawing,
    Master,
    SpacingRule,
    Typeface,
    VerticalMetrics,
)

VERSION = "0.1"

SMALLEST_TEXT = 28
"""Below this size in pixels, use Rising Sans."""

DRAWN_IN = (key_letters, hard_letters, lowercase, capitals, figures)

RECIPE = Recipe(
    x_height=570,
    overshoot=9,
    stem=(134, 172),
    hair=(100, 124),
    lowercase_width=(392, 446),
    capital_width=(436, 494),
    turn=0.86,
    rise=0.36,
)

NAMED_WEIGHTS = {"Bold": BOLD, "ExtraBold": 800, "Black": BLACK}

BORROWED_WEIGHT = 800
BORROWED_WIDTH = 80

DENSE = (
    "percent",
    "plusminus",
    "ampersand",
    "ae",
    "oe",
    "AE",
    "OE",
    "eth",
    "section",
    "germandbls",
)
"""Borrowed glyphs whose counters close at full thickness."""

DENSE_THICKNESS = (1, 0.76)

RING_BOTTOM = 570
RING_FLATTENING = 0.84
"""Narrowing makes the ring tall. This brings it back to round, inside the line."""


def _borrowed(style: Style, thickness: float) -> dict[str, Drawing]:
    """Rising Sans at its heaviest, narrowed, with this part of the style's thickness."""
    source = rising_sans.DISPLAY
    full = rising_sans.Style(BORROWED_WEIGHT, source)
    recipe = replace(
        source,
        x_height=style.x_height,
        stem=100 * thickness * style.stem / full.stem,
        hair=100 * thickness * style.hair / full.hair,
        width=BORROWED_WIDTH,
        rise=100 * style.recipe.rise,
    )
    return rising_sans.drawings(BORROWED_WEIGHT, recipe)


def _flattened(ring: Drawing) -> Drawing:
    def lower(place: Point) -> Point:
        return place[0], RING_BOTTOM + (place[1] - RING_BOTTOM) * RING_FLATTENING

    return replace(ring, contours=[contour.map(lower) for contour in ring.contours])


def _all_borrowed(style: Style) -> dict[str, Drawing]:
    glyphs, light = _borrowed(style, 1), _borrowed(style, style.at(DENSE_THICKNESS))
    return {
        **glyphs,
        **{name: light[name] for name in DENSE},
        "ringcomb": _flattened(glyphs["ringcomb"]),
    }


def _with_anchors(name: str, drawing: Drawing) -> Drawing:
    """The places above and below a letter's middle where its marks attach."""
    if not drawing.contours:
        return drawing

    places = [x for contour in drawing.contours for x, _ in contour.flatten()]
    middle = (min(places) + max(places)) / 2
    top = CAP_HEIGHT if name.isupper() else RECIPE.x_height
    return replace(drawing, anchors={"top": (middle, top), "bottom": (middle, 0)})


def _glyphs(style: Style) -> dict[str, Drawing]:
    spacing = letter_spacing(style)
    own = {name: _with_anchors(name, draw(style)) for name, draw in GLYPHS.items()}
    spaced = {
        name: replace(drawing, spacing=spacing.get(name, drawing.spacing))
        for name, drawing in own.items()
    }
    return {**_all_borrowed(style), **spaced}


def rising_display() -> Typeface:
    def master(name: str, weight: float) -> Master:
        style = Style(weight, RECIPE)
        return Master(
            name=name,
            location={"wght": weight},
            metrics=VerticalMetrics(RECIPE.x_height, CAP_HEIGHT, ASCENDER, DESCENDER),
            spacing=SpacingRule(style.at((44, 34)), depth=60, least_bearing=8),
            glyphs=_glyphs(style),
        )

    return Typeface(
        family="Rising Display",
        version=VERSION,
        units_per_em=1000,
        axes=[Axis("wght", "Weight", BOLD, BOLD, BLACK, NAMED_WEIGHTS)],
        masters=[master("Bold", BOLD), master("Black", BLACK)],
        instances={name: {"wght": weight} for name, weight in NAMED_WEIGHTS.items()},
        characters={**rising_sans.CHARACTERS, **CHARACTERS},
        kerning=rising_sans.KERNING,
        features=rising_sans.FEATURES,
        sample="El pingüino voló a Ñuñoa",
        smallest_text=SMALLEST_TEXT,
    )
