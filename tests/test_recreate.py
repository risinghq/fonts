import math
from dataclasses import replace
from pathlib import Path

import pytest
from fontTools.ttLib import TTFont

from fonts.compiler import write_font
from fonts.geometry import EAST, NORTH, Contour, Joint, bar, ring, stroke
from fonts.recreate import slab_mono
from fonts.recreate.fit import fit, score
from fonts.recreate.outline import outline, read_glyph
from fonts.recreate.study import NO_KERNING, UNUSED_RULE
from fonts.render import Shaper
from fonts.spacing import SpacedGlyph, measure, side_bearings, space_glyphs
from fonts.typeface import (
    Axis,
    Drawing,
    Master,
    SideOf,
    Spacing,
    SpacingRule,
    Typeface,
    VerticalMetrics,
)


def box(left: float = 0, right: float = 100) -> list[Contour]:
    return [bar(left, 0, right, 700)]


@pytest.fixture(scope="module")
def mono() -> Typeface:
    """A monospaced font of two weights, with a bent axis and an arrow ligature."""

    def master(name: str, weight: float, stem: float) -> Master:
        blank = Drawing(spacing=Spacing(width=600))
        letter = Drawing(box(0, stem), spacing=Spacing(left=100, right=500 - stem))
        code_glyphs = {
            name: Drawing(slab_mono.SKETCHES[name](), spacing=Spacing(width=600))
            for name in ("hyphen", "greater", "hyphen_start.seq", "greater_hyphen_end.seq")
        }
        glyphs = {".notdef": blank, "l": letter, **code_glyphs}
        metrics = VerticalMetrics(500, 700, 700, -200)
        return Master(name, {"wght": weight}, metrics, UNUSED_RULE, glyphs)

    return Typeface(
        family="Test Mono",
        version="0.1",
        units_per_em=1000,
        axes=[Axis("wght", "Weight", 400, 400, 700, bends={400: 400, 550: 475, 700: 700})],
        masters=[master("Light", 400, 80), master("Heavy", 700, 160)],
        instances={},
        characters={ord("l"): "l", ord("-"): "hyphen", ord(">"): "greater"},
        kerning=NO_KERNING,
        features=slab_mono.CODE_FEATURES,
        sample="l",
    )


@pytest.fixture(scope="module")
def mono_path(mono: Typeface, tmp_path_factory: pytest.TempPathFactory) -> Path:
    return write_font(mono, tmp_path_factory.mktemp("mono"))


def test_a_shape_moved_sideways_scores_the_distance_on_its_upright_edges() -> None:
    assert score(outline(box()), outline(box())).mean == pytest.approx(0)
    assert score(outline(box(5, 105)), outline(box())).worst == pytest.approx(5)


def test_an_edge_buried_in_other_ink_does_not_count() -> None:
    halves = [*box(0, 60), *box(40, 100)]
    assert score(outline(halves), outline(box())).worst == pytest.approx(0, abs=0.01)


def test_a_long_edge_that_runs_into_other_ink_is_not_blamed_for_it() -> None:
    crossed = [bar(0, 0, 700, 100), bar(333, -300, 433, 400)]
    cut_at_the_crossing = [
        bar(0, 0, 333, 100),
        bar(333, -300, 433, 400),
        bar(433, 0, 700, 100),
    ]
    assert score(outline(crossed), outline(cut_at_the_crossing)).worst < 4


def test_a_joint_puts_each_edge_of_a_stroke_where_it_is_told() -> None:
    joint = Joint((100, 370), (100, 235), left_heading=75, right_heading=NORTH)
    arm = Joint((300, 500), (280, 420), EAST, EAST)
    points = stroke(joint, arm).flatten()
    for edge in (*joint.edges, *arm.edges):
        assert min(math.dist(edge, point) for point in points) < 0.01


def space(**drawings: Drawing) -> dict[str, SpacedGlyph]:
    rule = SpacingRule(stem_bearing=80, depth=60, least_bearing=0)
    return space_glyphs(Master("Test", {}, VerticalMetrics(500, 700, 700, -200), rule, drawings))


def test_a_side_follows_the_key_letter_it_copies() -> None:
    sides = Spacing(left=SideOf("key", "right"), right=SideOf("key", "left", -4))
    copy = Drawing(box(0, 200), spacing=sides)
    key = Drawing(box(), spacing=Spacing(left=30, right=50))
    spaced = space(copy=copy, key=key)["copy"]
    assert (spaced.shift, spaced.width) == (50, 50 + 200 + 26)


def test_sides_that_copy_each_other_are_refused() -> None:
    first = Drawing(box(), spacing=Spacing(left=SideOf("second", "left")))
    second = Drawing(box(), spacing=Spacing(left=SideOf("first", "left")))
    with pytest.raises(ValueError, match="first -> second -> first"):
        space(first=first, second=second)


def test_a_tail_below_the_band_does_not_change_a_letters_sides() -> None:
    rule = SpacingRule(stem_bearing=80, depth=60, least_bearing=0, band=500)
    stem, tail = bar(0, 0, 100, 500), bar(0, -200, 40, 0)

    assert side_bearings(measure([stem, tail]), rule) == pytest.approx((80, 80))
    whole_height = replace(rule, band=None)
    assert side_bearings(measure([stem, tail]), whole_height)[1] < 70


def test_only_a_share_of_the_white_comes_off_a_side() -> None:
    rule = SpacingRule(stem_bearing=80, depth=60, least_bearing=0, share=0.5)
    foot_and_stem = measure([bar(0, 0, 100, 250), bar(0, 250, 40, 500)])
    full = side_bearings(foot_and_stem, replace(rule, share=1))[1]
    assert 80 - side_bearings(foot_and_stem, rule)[1] == pytest.approx((80 - full) / 2)


def test_a_fit_finds_the_numbers_a_shape_was_drawn_with() -> None:
    def bowl(side: float = 60, right: float = 460) -> list[Contour]:
        return ring(40, 0, right, 500, side, 70)

    found = fit(bowl, bowl(side=110, right=520))
    assert found.numbers == pytest.approx({"side": 110, "right": 520}, abs=0.5)
    assert found.score.mean < 0.1


def test_a_bent_axis_changes_the_weights_between_masters(mono_path: Path) -> None:
    middle = read_glyph(mono_path, "l", {"wght": 550})
    assert score(middle.outline, outline(box(100, 200))).worst < 1


def test_a_monospaced_font_keeps_one_width_and_says_so(
    mono: Typeface, mono_path: Path, font_path: Path
) -> None:
    shaper = Shaper(mono_path)
    for weight in (400, 700):
        assert {glyph.advance for glyph in shaper.shape("l->l->", {"wght": weight})} == {600}
    assert TTFont(mono_path)["post"].isFixedPitch  # pyright: ignore[reportAttributeAccessIssue]
    assert not TTFont(font_path)["post"].isFixedPitch  # pyright: ignore[reportAttributeAccessIssue]


def test_an_arrow_joins_two_characters_and_keeps_both_cells(mono_path: Path) -> None:
    names = [glyph.name for glyph in Shaper(mono_path).shape("->", {})]
    assert names == ["hyphen_start.seq", "greater_hyphen_end.seq"]


def test_bends_do_not_touch_a_font_without_them(mono: Typeface, tmp_path: Path) -> None:
    straight = replace(mono, axes=[replace(mono.axes[0], bends={})])
    middle = read_glyph(write_font(straight, tmp_path), "l", {"wght": 550})
    assert score(middle.outline, outline(box(100, 220))).worst < 1
