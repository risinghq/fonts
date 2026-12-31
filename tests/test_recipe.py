import json
from pathlib import Path

import pytest
from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont

from fonts.checks import check_heights, check_legibility, check_sanitizer
from fonts.compiler import write_font
from fonts.lab import write_lab
from fonts.rising_sans import rising_sans, rising_sans_lab
from fonts.rising_sans.recipe import CONTROLS
from fonts.typeface import Location, Typeface

ROUNDING = 4


@pytest.fixture(scope="module")
def site(typeface: Typeface, tmp_path_factory: pytest.TempPathFactory) -> Path:
    folder = tmp_path_factory.mktemp("lab")
    write_lab(typeface, rising_sans_lab(), CONTROLS, folder / "build", folder / "site")
    return folder / "site"


def outline(path: Path, name: str, location: Location) -> tuple[float, ...]:
    """A glyph's bounds and its advance."""
    glyphs = TTFont(path).getGlyphSet(location=dict(location))
    pen = BoundsPen(glyphs)
    glyphs[name].draw(pen)
    assert pen.bounds is not None
    return *pen.bounds, glyphs[name].width


def test_the_lab_font_is_sound(site: Path) -> None:
    path = site / "RisingSansCustom.ttf"
    assert list(check_sanitizer(rising_sans_lab(), path)) == []
    assert list(check_heights(rising_sans_lab(), path)) == []


def test_the_lab_describes_an_axis_for_each_control(site: Path) -> None:
    described = json.loads((site / "controls.json").read_text())["controls"]
    axes = {axis.axisTag: axis for axis in TTFont(site / "RisingSansCustom.ttf")["fvar"].axes}
    for control in described:
        axis = axes[control["tag"]]
        assert (axis.minValue, axis.defaultValue, axis.maxValue) == (
            control["lowest"],
            0,
            control["highest"],
        )


@pytest.mark.parametrize("optical_size", [16, 40])
def test_the_lab_previews_what_a_custom_build_gives(
    site: Path, tmp_path: Path, optical_size: int
) -> None:
    changes = {"x_height": 20, "spacing": 12, "rise": 24}
    custom = write_font(rising_sans(changes), tmp_path)
    turned = {control.tag: changes.get(control.field, 0) for control in CONTROLS}

    for name in ("n", "o", "a", "H", "ntilde"):
        previewed = outline(
            site / "RisingSansCustom.ttf", name, {**turned, "opsz": optical_size, "wght": 400}
        )
        built = outline(custom, name, {"opsz": optical_size, "wght": 400})
        assert previewed == pytest.approx(built, abs=ROUNDING), name


def test_text_too_small_and_tight_is_found(tmp_path: Path) -> None:
    typeface = rising_sans({"x_height": -22, "spacing": -12})
    findings = list(check_legibility(typeface, write_font(typeface, tmp_path)))
    assert [finding.split(":")[0] for finding in findings] == ["x-height", "gap between two stems"]


def test_an_unknown_recipe_value_is_named() -> None:
    with pytest.raises(ValueError, match="xheight"):
        rising_sans({"xheight": 4})
