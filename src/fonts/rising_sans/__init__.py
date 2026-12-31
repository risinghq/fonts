"""Rising Sans, the RisingHQ typeface."""

from fonts.rising_sans import accents, capitals, figures, lowercase, symbols
from fonts.rising_sans.style import (
    ASCENDER,
    BLACK,
    CAP_HEIGHT,
    CHARACTERS,
    DESCENDER,
    GLYPHS,
    LIGHT,
    REGULAR,
    X_HEIGHT,
    Style,
)
from fonts.typeface import KerningGroups, Master, SpacingRule, Typeface, VerticalMetrics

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


def _master(name: str, weight: int) -> Master:
    style = Style(weight)
    return Master(
        name=name,
        weight=weight,
        spacing=SpacingRule(
            stem_bearing=style.at(80, 52), depth=style.at(76, 62), least_bearing=style.at(16, 8)
        ),
        glyphs={glyph_name: draw(style) for glyph_name, draw in GLYPHS.items()},
    )


def rising_sans() -> Typeface:
    return Typeface(
        family="Rising Sans",
        version="0.1",
        units_per_em=1000,
        metrics=VerticalMetrics(X_HEIGHT, CAP_HEIGHT, ASCENDER, DESCENDER),
        masters=[_master("Light", LIGHT), _master("Regular", REGULAR), _master("ExtraBold", BLACK)],
        default_weight=REGULAR,
        instances={
            "Light": 300,
            "Regular": 400,
            "Medium": 500,
            "SemiBold": 600,
            "Bold": 700,
            "ExtraBold": 800,
        },
        characters=CHARACTERS,
        kerning=KERNING,
        features=FEATURES,
        sample="El pingüino voló a Ñuñoa: ¿qué más?",
    )
