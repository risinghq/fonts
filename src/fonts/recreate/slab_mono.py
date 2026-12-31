"""Letters after Lilex: one advance, slab feet and counters with flat sides."""

from functools import partial
from typing import TypedDict

from fonts.geometry import (
    EAST,
    SOUTH,
    WEST,
    Contour,
    Edge,
    Node,
    bar,
    ellipse,
    polygon,
    rounded_box,
    stroke,
)
from fonts.typeface import Drawing, Spacing

outer = partial(Node, edge=Edge.RIGHT)
outer_clockwise = partial(Node, edge=Edge.LEFT)


class Turning(TypedDict):
    tension: float
    other_tension: float


def i(
    foot_left=106.0,
    foot_right=546.0,
    foot=68.0,
    stem_left=292.0,
    stem_right=372.0,
    top=516.0,
    slab=68.0,
    slab_left=106.0,
    dot_left=269.0,
    dot_right=395.0,
    dot_bottom=630.0,
    dot_top=748.0,
    turn_x=60.0,
    turn_y=50.0,
    dot_curve=0.6,
) -> list[Contour]:
    return [
        bar(foot_left, 0, foot_right, foot),
        bar(stem_left, 0, stem_right, top),
        bar(slab_left, top - slab, stem_right, top),
        rounded_box(dot_left, dot_bottom, dot_right, dot_top, turn_x, turn_y, dot_curve),
    ]


def ell(
    foot_left=80.0,
    foot_right=520.0,
    foot=68.0,
    stem_left=260.0,
    stem_right=340.0,
    top=740.0,
    slab=68.0,
    slab_left=80.0,
) -> list[Contour]:
    return [
        bar(foot_left, 0, foot_right, foot),
        bar(stem_left, 0, stem_right, top),
        bar(slab_left, top - slab, stem_right, top),
    ]


def r(
    foot_left=77.0,
    foot_right=469.0,
    foot=68.0,
    stem_left=228.0,
    stem_right=308.0,
    top=516.0,
    slab=68.0,
    slab_left=77.0,
    joint_y=290.0,
    joint=40.0,
    joint_heading=82.0,
    joint_splay=0.0,
    arm=475.0,
    arm_right=559.0,
    hair=80.0,
    arm_cut=90.0,
    curve=0.59,
    counter=0.59,
) -> list[Contour]:
    return [
        bar(foot_left, 0, foot_right, foot),
        bar(stem_left, 0, stem_right, top - slab / 2),
        bar(slab_left, top - slab, stem_right, top),
        stroke(
            Node(
                stem_right,
                joint_y,
                joint_heading,
                joint,
                Edge.RIGHT,
                splay=joint_splay,
                tension=counter,
                other_tension=curve,
            ),
            outer_clockwise(arm, top, EAST, hair, cut=arm_cut, straight=True),
            outer_clockwise(arm_right, top, EAST, hair),
        ),
    ]


def zero(
    left=56.0,
    right=544.0,
    bottom=-12.0,
    top=710.0,
    side=87.0,
    hair=73.0,
    curve=0.55,
    turn_x=157.0,
    turn_y=230.0,
    counter=0.59,
    dot_left=238.0,
    dot_right=362.0,
    dot_bottom=290.0,
    dot_top=408.0,
    dot_turn_x=60.0,
    dot_turn_y=50.0,
    dot_curve=0.6,
) -> list[Contour]:
    inside = rounded_box(
        left + side, bottom + hair, right - side, top - hair, turn_x, turn_y, counter
    )
    return [
        ellipse(left, bottom, right, top, curve),
        inside.cut_out(),
        rounded_box(dot_left, dot_bottom, dot_right, dot_top, dot_turn_x, dot_turn_y, dot_curve),
    ]


def a(
    end_x=83.0,
    end_y=424.0,
    end_heading=60.0,
    end_cut=143.0,
    end_splay=0.0,
    crown=280.0,
    top=528.0,
    hair=68.0,
    right=478.0,
    shoulder=354.0,
    stem=80.0,
    tail_y=70.0,
    tail_right=550.0,
    tail_turn=500.0,
    tail=68.0,
    tail_cut=90.0,
    shelf=295.0,
    shelf_x=288.0,
    shelf_hair=60.0,
    left=66.0,
    bowl_y=145.0,
    bowl_side=84.0,
    bottom=-12.0,
    belly=243.0,
    bowl_hair=68.0,
    joint_y=120.0,
    joint=40.0,
    joint_heading=70.0,
    crown_cut=90.0,
    belly_cut=90.0,
    curve=0.59,
    counter=0.59,
) -> list[Contour]:
    turning: Turning = {"tension": curve, "other_tension": counter}
    return [
        stroke(
            outer_clockwise(
                end_x, end_y, end_heading, hair, cut=end_cut, splay=end_splay, **turning
            ),
            outer_clockwise(crown, top, EAST, hair, cut=crown_cut, **turning),
            outer_clockwise(right, shoulder, SOUTH, stem, straight=True),
            outer_clockwise(right, tail, SOUTH, stem),
        ),
        stroke(
            Node(right - stem, tail_y, SOUTH, stem, Edge.RIGHT),
            Node(tail_turn, 0, EAST, tail, Edge.RIGHT, cut=tail_cut, straight=True),
            Node(tail_right, 0, EAST, tail, Edge.RIGHT),
        ),
        stroke(
            outer(right - stem / 2, shelf, WEST, shelf_hair, straight=True),
            outer(shelf_x, shelf, WEST, shelf_hair, **turning),
            outer(left, bowl_y, SOUTH, bowl_side, **turning),
            outer(belly, bottom, EAST, bowl_hair, cut=belly_cut, **turning),
            outer(right - stem / 2, joint_y, joint_heading, joint),
        ),
    ]


def g(
    left=97.0,
    right=498.0,
    bowl_bottom=172.0,
    top=528.0,
    side=84.0,
    hair=62.0,
    curve=0.57,
    turn_x=117.0,
    turn_y=100.0,
    counter=0.57,
    ear_x=399.0,
    ear_width=41.0,
    ear_y=500.0,
    ear_turn=461.0,
    ear_top=586.0,
    ear_right=556.0,
    ear=70.0,
    link_top_x=198.0,
    link_top_y=190.0,
    link_left=105.0,
    link_y=98.0,
    link_side=69.0,
    link_top_hair=50.0,
    link_heading=200.0,
    loop_top=79.0,
    loop_hair=74.0,
    loop_left=257.0,
    loop_right_turn=371.0,
    loop_right=561.0,
    loop_y=-59.0,
    loop_side=75.0,
    loop_bottom=-212.0,
    belly=300.0,
    belly_hair=64.0,
    loop_x=67.0,
    left_y=-84.0,
    left_side=76.0,
    close_x=195.0,
    close_y=30.0,
) -> list[Contour]:
    bowl_counter = rounded_box(
        left + side, bowl_bottom + hair, right - side, top - hair, turn_x, turn_y, counter
    )
    return [
        ellipse(left, bowl_bottom, right, top, curve),
        bowl_counter.cut_out(),
        stroke(
            outer_clockwise(ear_x, ear_y, 90, ear_width),
            outer_clockwise(ear_turn, ear_top, EAST, ear, straight=True),
            outer_clockwise(ear_right, ear_top, EAST, ear),
        ),
        stroke(
            outer(link_top_x, link_top_y, link_heading, link_top_hair),
            outer(link_left, link_y, SOUTH, link_side),
            outer(loop_left, loop_top - loop_hair, EAST, loop_hair, straight=True),
            Node(loop_right_turn, loop_top, EAST, loop_hair, Edge.LEFT),
            outer_clockwise(loop_right, loop_y, SOUTH, loop_side),
            outer_clockwise(belly, loop_bottom, WEST, belly_hair),
            outer_clockwise(loop_x, left_y, 90, left_side),
            outer_clockwise(close_x, close_y, EAST, 40),
        ),
    ]


CELL = 600

CODE_FEATURES = """
feature calt {
    sub hyphen' greater by hyphen.start;
    sub hyphen.start greater' by greater.arrow;
} calt;
"""
"""`->` keeps two glyphs, so a cursor can still stop between them. The first turns
blank and the second draws the arrow back over it."""


def code_glyphs(heaviness: float) -> dict[str, Drawing]:
    """The hyphen, the greater sign and the arrow they join into."""
    middle, shaft = 258, 68 + 44 * heaviness
    shaft_bottom, shaft_top = middle - shaft / 2, middle + shaft / 2

    def chevron(left: float, tip: float, reach: float) -> list[Contour]:
        return [
            polygon(
                (tip - shaft * 1.4, middle),
                (tip, middle),
                (left + shaft * 1.4, middle + side * reach),
                (left, middle + side * reach),
            )
            for side in (1, -1)
        ]

    def cell(contours: list[Contour], left: float, right: float) -> Drawing:
        return Drawing(contours, spacing=Spacing(left=left, right=CELL - right))

    return {
        "hyphen": cell([bar(130, shaft_bottom, 470, shaft_top)], 130, 470),
        "greater": cell(chevron(90, 510, 220), 90, 510),
        "hyphen.start": Drawing(spacing=Spacing(width=CELL)),
        "greater.arrow": cell(
            [bar(-560, shaft_bottom, 500, shaft_top), *chevron(270, 550, 230)], -560, 550
        ),
    }


SKETCHES = {"i": i, "l": ell, "r": r, "zero": zero, "a": a, "g": g}
