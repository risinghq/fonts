from pathlib import Path

import pytest
from fontTools.ttLib import TTFont

from fonts.checks import (
    CHECKS,
    check_coverage,
    check_line_room,
    check_marks,
    check_name_length,
    check_style_names,
    check_thin_strokes,
)
from fonts.compare import compare
from fonts.proof import build_proof
from fonts.render import Shaper
from fonts.typeface import Typeface


@pytest.mark.parametrize("name", CHECKS)
def test_rising_sans_passes(name: str, typeface: Typeface, font_path: Path) -> None:
    assert list(CHECKS[name](typeface, font_path)) == []


def test_kerning_pulls_open_shapes_together(font_path: Path) -> None:
    shaper = Shaper(font_path)
    for weight in (300, 800):
        together = sum(glyph.advance for glyph in shaper.shape("AV", {"wght": weight}))
        apart = sum(shaper.shape(letter, {"wght": weight})[0].advance for letter in "AV")
        assert together < apart


def test_accented_letters_take_their_base_width(font_path: Path) -> None:
    shaper = Shaper(font_path)
    for accented, base in zip("ñáíÜ", "naıU", strict=True):
        assert shaper.shape(accented, {})[0].advance == shaper.shape(base, {})[0].advance


def altered(font_path: Path, tmp_path: Path, change: str) -> Path:
    font = TTFont(font_path)
    if change == "unmapped":
        for table in font["cmap"].tables:
            table.cmap.pop(ord("ñ"), None)
    if change == "no marks in Latin":
        gpos = font["GPOS"].table
        features = [record.FeatureTag for record in gpos.FeatureList.FeatureRecord]
        latin = next(item for item in gpos.ScriptList.ScriptRecord if item.ScriptTag == "latn")
        language = latin.Script.DefaultLangSys
        language.FeatureIndex = [i for i in language.FeatureIndex if features[i] != "mark"]
        language.FeatureCount = len(language.FeatureIndex)
    if change == "too tall":
        font["hhea"].ascent = 600
    if change == "wider n":
        advance, bearing = font["hmtx"]["n"]
        font["hmtx"]["n"] = (advance + 40, bearing)
    if change == "no style names":
        font["STAT"].table.AxisValueArray = None
    if change == "long name":
        font["name"].setName("Rising Documentation", 1, 3, 1, 0x409)
    if change == "no dropout":
        del font["prep"]
    path = tmp_path / "altered.ttf"
    font.save(path)
    return path


def test_a_missing_character_is_named(typeface: Typeface, font_path: Path, tmp_path: Path) -> None:
    path = altered(font_path, tmp_path, "unmapped")
    assert list(check_coverage(typeface, path)) == ["U+00F1 ñ: no glyph"]


def test_unplaced_marks_are_found(typeface: Typeface, font_path: Path, tmp_path: Path) -> None:
    assert list(check_marks(typeface, altered(font_path, tmp_path, "no marks in Latin")))


def test_unnamed_styles_are_found(typeface: Typeface, font_path: Path, tmp_path: Path) -> None:
    findings = list(check_style_names(typeface, altered(font_path, tmp_path, "no style names")))
    assert "Bold: STAT has no name for wght 700" in findings


def test_a_name_too_long_for_word_is_found(
    typeface: Typeface, font_path: Path, tmp_path: Path
) -> None:
    findings = list(check_name_length(typeface, altered(font_path, tmp_path, "long name")))
    assert findings == ["Rising Documentation ExtraBold Large: 36 characters, over 31"]


def test_missing_dropout_is_found(typeface: Typeface, font_path: Path, tmp_path: Path) -> None:
    findings = list(check_thin_strokes(typeface, altered(font_path, tmp_path, "no dropout")))
    assert findings == ["prep does not turn on smart dropout"]


def test_glyphs_outside_the_line_are_found(
    typeface: Typeface, font_path: Path, tmp_path: Path
) -> None:
    findings = list(check_line_room(typeface, altered(font_path, tmp_path, "too tall")))
    assert any(finding.startswith("H:") for finding in findings)


def test_a_comparison_names_only_what_changed(font_path: Path, tmp_path: Path) -> None:
    assert compare(font_path, font_path, {}) == []

    changes = compare(font_path, altered(font_path, tmp_path, "wider n"), {})
    assert [change.name for change in changes] == ["n"]
    assert changes[0].summary.startswith("width ")


def test_the_proof_page_shows_changes(typeface: Typeface, font_path: Path, tmp_path: Path) -> None:
    changes = compare(font_path, altered(font_path, tmp_path, "wider n"), {})
    page = build_proof(typeface, font_path, changes, "0.0")

    assert "Changes since 0.0" in page
    assert 'class="before"' in page
    assert "data:font/woff2;base64," in page
