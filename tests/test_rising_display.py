"""Rising Display as a built font."""

from pathlib import Path

import pytest

from fonts.checks import CHECKS
from fonts.compiler import write_font
from fonts.render import Shaper
from fonts.rising_display import rising_display
from fonts.typeface import Typeface


@pytest.fixture(scope="module")
def display() -> Typeface:
    return rising_display()


@pytest.fixture(scope="module")
def display_path(display: Typeface, tmp_path_factory: pytest.TempPathFactory) -> Path:
    return write_font(display, tmp_path_factory.mktemp("display"))


@pytest.mark.parametrize("name", CHECKS)
def test_rising_display_passes(name: str, display: Typeface, display_path: Path) -> None:
    assert list(CHECKS[name](display, display_path)) == []


def test_letters_outside_a_family_keep_their_hand_set_sides(display: Typeface) -> None:
    for master in display.masters:
        for letter in "sSzZJTt":
            spacing = master.glyphs[letter].spacing
            assert isinstance(spacing.left, float)
            assert isinstance(spacing.right, float)


def test_black_is_wider_than_bold(display_path: Path) -> None:
    shaper = Shaper(display_path)
    widths = [
        sum(glyph.advance for glyph in shaper.shape("RisingHQ", {"wght": weight}))
        for weight in (700, 800, 900)
    ]
    assert widths == sorted(set(widths))
