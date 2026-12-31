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


SENTENCE = "Run the migration before you deploy the service."
LONGEST_LETTER = 480
"""The most units a letter may take on average, so documentation keeps its line breaks."""


@pytest.mark.parametrize("weight", [300, 400, 500])
def test_text_stays_as_compact_as_the_sites_need(weight: int, display_path: Path) -> None:
    glyphs = Shaper(display_path).shape(SENTENCE, {"wght": weight, "opsz": 16})
    assert sum(glyph.advance for glyph in glyphs) / len(SENTENCE) < LONGEST_LETTER
