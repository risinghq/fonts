"""Side bearings: the key letters by hand, and the letters that copy them."""

from collections.abc import Mapping

from fonts.rising_display.style import Style
from fonts.typeface import SideOf, Spacing

type Pair = tuple[float, float]
"""The Bold and the Black value."""

KEY_SIDES: Mapping[str, tuple[Pair, Pair]] = {
    "n": ((42, 32), (39, 30)),
    "o": ((26, 21), (26, 21)),
    "v": ((8, 7), (8, 7)),
    "H": ((46, 35), (46, 35)),
    "O": ((29, 23), (29, 23)),
    "A": ((8, 7), (8, 7)),
}

LEFT_FAMILIES = {
    "n": "bhiklmprı",
    "o": "cdegq",
    "v": "wxy",
    "H": "BDEFIKLMNPRU",
    "O": "CGQ",
    "A": "VWXY",
}
RIGHT_FAMILIES = {
    "n": "adghilmquı",
    "o": "bep",
    "v": "kwxy",
    "H": "IMNU",
    "O": "D",
    "A": "KRVWXY",
}

HAND_SIDES: Mapping[str, tuple[Pair | None, Pair | None]] = {
    "a": ((22, 17), None),
    "c": (None, (19, 15)),
    "f": ((12, 10), (4, 4)),
    "j": ((10, 8), (39, 30)),
    "r": (None, (6, 5)),
    "s": ((19, 15), (20, 16)),
    "t": ((12, 10), (12, 10)),
    "u": ((39, 30), None),
    "z": ((18, 14), (18, 14)),
    "B": (None, (26, 20)),
    "C": (None, (22, 17)),
    "E": (None, (22, 17)),
    "F": (None, (12, 10)),
    "G": (None, (36, 28)),
    "J": ((18, 14), (44, 34)),
    "L": (None, (12, 10)),
    "P": (None, (18, 14)),
    "Q": (None, (12, 10)),
    "S": ((22, 17), (23, 18)),
    "T": ((14, 11), (14, 11)),
    "Z": ((20, 16), (20, 16)),
}

GLYPH_NAMES = {"ı": "dotlessi"}


def _families() -> dict[str, Spacing]:
    lefts = {name: key for key, family in LEFT_FAMILIES.items() for name in family}
    rights = {name: key for key, family in RIGHT_FAMILIES.items() for name in family}
    return {
        name: Spacing(
            left=SideOf(lefts[name], "left") if name in lefts else None,
            right=SideOf(rights[name], "right") if name in rights else None,
        )
        for name in lefts.keys() | rights.keys()
    }


def letter_spacing(style: Style) -> dict[str, Spacing]:
    """The spacing of every letter, by glyph name."""
    spacing = _families()
    for name, (left, right) in {**KEY_SIDES, **HAND_SIDES}.items():
        shared = spacing.get(name, Spacing())
        spacing[name] = Spacing(
            left=shared.left if left is None else style.at(left),
            right=shared.right if right is None else style.at(right),
        )
    return {GLYPH_NAMES.get(name, name): sides for name, sides in spacing.items()}
