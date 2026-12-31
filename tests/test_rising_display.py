"""Rising Display as a built font."""

from pathlib import Path
from statistics import mean, pstdev

import pytest

from fonts.checks import CHECKS
from fonts.compiler import write_font
from fonts.render import Shaper
from fonts.rising_display import rising_display
from fonts.spacing import resolve_contours, space_glyphs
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


@pytest.mark.parametrize("size", [16, 40])
def test_letters_that_end_alike_stand_equally_far_from_the_next(
    size: int, display: Typeface
) -> None:
    location = {"wght": 400, "opsz": size}
    spaced = space_glyphs(next(m for m in display.masters if m.location == location))

    def right_side(name: str) -> float:
        contours = resolve_contours(spaced[name].drawing, spaced)
        edge = max(x for contour in contours for x, _ in contour.flatten())
        return spaced[name].width - spaced[name].shift - edge

    for group in ("nhm", "bpo", "dqil"):
        sides = [right_side(name) for name in group]
        assert max(sides) - min(sides) <= 1.5, group


def test_small_letters_are_nearly_one_width(display_path: Path) -> None:
    shaper = Shaper(display_path)
    place = {"wght": 400, "opsz": 16}
    advances = [shaper.shape(letter, place)[0].advance for letter in "abcdeghnopqu"]
    assert pstdev(advances) / mean(advances) < 0.02


SENTENCE = "Run the migration before you deploy the service."
LONGEST_LETTER = 480
"""The most units a letter may take on average, so documentation keeps its line breaks."""


@pytest.mark.parametrize("weight", [300, 400, 500])
def test_text_stays_as_compact_as_the_sites_need(weight: int, display_path: Path) -> None:
    glyphs = Shaper(display_path).shape(SENTENCE, {"wght": weight, "opsz": 16})
    assert sum(glyph.advance for glyph in glyphs) / len(SENTENCE) < LONGEST_LETTER
