import pytest

from fonts.geometry import NORTH, SOUTH, WEST, Contour, Edge, Node, limb, stroke


def arch(thickness: float) -> Contour:
    return stroke(
        Node(0, 0, NORTH, thickness, Edge.LEFT, straight=True),
        Node(0, 300, NORTH, thickness, Edge.LEFT),
        Node(200, 500, 0, thickness, Edge.LEFT),
        Node(400, 300, SOUTH, thickness, Edge.LEFT),
    )


def test_every_weight_has_the_same_points() -> None:
    shapes = {
        tuple(len(part.handles) for part in arch(weight).segments) for weight in (10, 90, 260)
    }
    assert len(shapes) == 1


def test_a_stroke_keeps_its_outer_edge_as_it_thickens() -> None:
    for thickness in (20, 120):
        points = arch(thickness).flatten()
        assert min(x for x, _ in points) == pytest.approx(0)
        assert max(x for x, _ in points) == pytest.approx(400)
        assert max(y for _, y in points) == pytest.approx(500)


def test_filled_and_cut_out_contours_run_opposite_ways() -> None:
    contour = limb((0, 0), (100, 200), 30)
    assert contour.filled().area() > 0
    assert contour.cut_out().area() < 0


def test_a_curve_between_equal_headings_is_refused() -> None:
    with pytest.raises(ValueError, match="share a heading"):
        stroke(Node(0, 0, WEST, 10), Node(-50, 20, WEST, 10))
