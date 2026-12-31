"""Rising Display, the RisingHQ typeface for sites and documentation.

A neo-grotesque: level stems, even strokes, and curves that end level. It draws
the glyphs that carry this character and takes the rest from Rising Sans, set to
its own recipe.
"""

from fonts import rising_sans
from fonts.rising_display import capitals, figures, lowercase, symbols
from fonts.rising_display.style import DISPLAY, GLYPHS, TEXT
from fonts.typeface import Typeface

VERSION = "0.2"

DRAWN_IN = (lowercase, capitals, figures, symbols)


def rising_display() -> Typeface:
    return rising_sans.family(
        "Rising Display", VERSION, text=TEXT, display=DISPLAY, own_glyphs=GLYPHS
    )
