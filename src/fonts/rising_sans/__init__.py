"""Rising Sans, the RisingHQ typeface."""

from collections.abc import Callable, Mapping
from dataclasses import replace

from fonts.geometry import Point
from fonts.rising_sans import accents, capitals, figures, lowercase, symbols
from fonts.rising_sans.recipe import CONTROLS, DISPLAY, TEXT, Recipe
from fonts.rising_sans.style import (
    ASCENDER,
    BLACK,
    CAP_HEIGHT,
    CHARACTERS,
    DESCENDER,
    GLYPHS,
    LIGHT,
    REGULAR,
    Style,
)
from fonts.typeface import (
    Axis,
    Drawing,
    KerningGroups,
    Location,
    Master,
    SpacingRule,
    Typeface,
    VerticalMetrics,
)

VERSION = "0.2"

DRAWN_IN = (lowercase, capitals, figures, accents, symbols)


def accented(*letters: str) -> dict[str, list[str]]:
    """Each letter with the accented letters that share its sides."""
    marks = accents.MARKS.values()
    return {
        letter: [letter, *(f"{letter}{mark}" for mark in marks if f"{letter}{mark}" in GLYPHS)]
        for letter in letters
    }


KERNING = KerningGroups(
    first={
        **accented(*"ACKLORSUYZaceknorstuvwxyz"),
        **{name: [name] for name in ("D", "F", "J", "P", "T", "V", "W", "X", "b", "f")},
        "period": ["period", "comma", "ellipsis"],
        "quoteright": ["quoteright", "quotedblright"],
        "quoteleft": ["quoteleft", "quotedblleft"],
        "hyphen": ["hyphen", "endash", "emdash"],
        "slash": ["slash"],
    },
    second={
        **accented(*"ACJOSTUVWXYZacenostuvwxyz"),
        "d": ["d", "q", "g", "gacute"],
        "period": ["period", "comma", "ellipsis"],
        "quoteright": ["quoteright", "quotedblright"],
        "quoteleft": ["quoteleft", "quotedblleft"],
        "hyphen": ["hyphen", "endash", "emdash"],
        "slash": ["slash"],
    },
    open_first=frozenset({*"AFKLPTVWXYfkrvwxy", "period", "quoteright", "quoteleft", "slash"}),
    open_second=frozenset({*"AJTVWXYvwxy", "period", "quoteright", "quoteleft", "slash"}),
)

FEATURES = """
languagesystem DFLT dflt;
languagesystem latn dflt;

feature sups {
    sub one by onesuperior;
    sub two by twosuperior;
    sub three by threesuperior;
    sub four by foursuperior;
} sups;
"""


def _finish(drawing: Drawing, recipe: Recipe) -> Drawing:
    """Square and widen a drawing. Both act on any outline, so no glyph handles them."""
    wider = recipe.width / 100
    squarer = recipe.squareness / DISPLAY.squareness

    def widen(point: Point) -> Point:
        return point[0] * wider, point[1]

    spacing = drawing.spacing
    if spacing.width and drawing.contours:
        spacing = replace(spacing, width=spacing.width * wider + 2 * recipe.spacing)
    return replace(
        drawing,
        contours=[contour.tightened(squarer).map(widen) for contour in drawing.contours],
        components=[replace(part, x=part.x * wider) for part in drawing.components],
        anchors={name: widen(point) for name, point in drawing.anchors.items()},
        spacing=spacing,
    )


type Draw = Callable[[Style], Drawing]
type Glyphs = Mapping[str, Draw]


def _draw(name: str, draw: Draw, style: Style) -> Drawing:
    """Draw a letter at the width its recipe gives it. Its stems keep their thickness."""
    recipe = style.recipe
    if name in recipe.letter_widths:
        recipe = replace(recipe, width=recipe.width * recipe.letter_widths[name] / 100)
    return _finish(draw(replace(style, recipe=recipe)), recipe)


def _master(name: str, location: Location, recipe: Recipe, glyphs: Glyphs = GLYPHS) -> Master:
    style = Style(location["wght"], recipe)
    return Master(
        name=name,
        location=location,
        metrics=VerticalMetrics(recipe.x_height, CAP_HEIGHT, ASCENDER, DESCENDER),
        spacing=SpacingRule(
            stem_bearing=style.at(80, 52) + recipe.spacing,
            depth=style.at(76, 62),
            least_bearing=max(0, style.at(16, 8) + recipe.spacing),
        ),
        glyphs={glyph: _draw(glyph, draw, style) for glyph, draw in glyphs.items()},
    )


WEIGHTS = {"Light": LIGHT, "Regular": REGULAR, "ExtraBold": BLACK}
TEXT_SIZE, DISPLAY_SIZE = 16, 40
NAMED_WEIGHTS = {
    "Light": 300,
    "Regular": 400,
    "Medium": 500,
    "SemiBold": 600,
    "Bold": 700,
    "ExtraBold": 800,
}


CUSTOM_FAMILY = "Rising Sans Custom"
"""The lab font has this name too, since the site turns that font into the custom one."""


def rising_sans(changes: Mapping[str, float] | None = None) -> Typeface:
    """Rising Sans, or a custom cut when `changes` adds to values of its recipe."""
    changes = changes or {}
    return family(
        CUSTOM_FAMILY if changes else "Rising Sans",
        VERSION,
        text=TEXT.changed(changes),
        display=DISPLAY.changed(changes),
    )


def family(
    name: str,
    version: str,
    text: Recipe,
    display: Recipe,
    own_glyphs: Glyphs | None = None,
) -> Typeface:
    """A typeface on this skeleton, with `own_glyphs` in place of Rising Sans's drawings."""
    glyphs = {**GLYPHS, **(own_glyphs or {})}
    return Typeface(
        family=name,
        version=version,
        units_per_em=1000,
        axes=[
            Axis("wght", "Weight", LIGHT, REGULAR, BLACK, NAMED_WEIGHTS),
            Axis(
                "opsz",
                "Optical size",
                TEXT_SIZE,
                TEXT_SIZE,
                DISPLAY_SIZE,
                {"Text": TEXT_SIZE, "Large": DISPLAY_SIZE},
            ),
        ],
        masters=[
            _master(f"{cut}{style}", {"wght": weight, "opsz": size}, recipe, glyphs)
            for cut, size, recipe in (("", TEXT_SIZE, text), ("Display ", DISPLAY_SIZE, display))
            for style, weight in WEIGHTS.items()
        ],
        instances={style: {"wght": weight} for style, weight in NAMED_WEIGHTS.items()},
        characters=CHARACTERS,
        kerning=KERNING,
        features=FEATURES,
        sample="El pingüino voló a Ñuñoa: ¿qué más?",
    )


def rising_sans_lab() -> Typeface:
    """Rising Sans with an axis for each control, so a browser can turn them live."""
    typeface = rising_sans()
    turned = [
        _master(
            f"{control.tag}{amount:+} {name}",
            {"wght": weight, control.tag: amount},
            TEXT.changed({control.field: amount}),
        )
        for control in CONTROLS
        for amount in (control.lowest, control.highest)
        for name, weight in WEIGHTS.items()
    ]
    return replace(
        typeface,
        family=CUSTOM_FAMILY,
        axes=[
            *typeface.axes,
            *(Axis(item.tag, item.label, item.lowest, 0, item.highest) for item in CONTROLS),
        ],
        masters=[*typeface.masters, *turned],
    )
