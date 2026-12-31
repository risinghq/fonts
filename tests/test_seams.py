"""Shapes that touch without overlapping."""

from fontTools.pens.recordingPen import RecordingPen

from fonts.seams import seams


def box(left: float, right: float) -> RecordingPen:
    pen = RecordingPen()
    pen.moveTo((left, 0))
    pen.lineTo((right, 0))
    pen.lineTo((right, 100))
    pen.lineTo((left, 100))
    pen.closePath()
    return pen


def test_boxes_that_only_touch_leave_a_seam() -> None:
    assert list(seams([box(0, 50), box(50, 100)])) == [(50, 50)]


def test_boxes_that_overlap_leave_none() -> None:
    assert list(seams([box(0, 60), box(50, 100)])) == []


def test_a_third_box_hides_the_seam() -> None:
    assert list(seams([box(0, 50), box(50, 100), box(30, 70)])) == []
