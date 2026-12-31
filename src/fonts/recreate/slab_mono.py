"""Letters after Lilex: one advance, slab feet and counters with flat sides."""

from functools import partial
from typing import TypedDict

from fonts.geometry import (
    EAST,
    NORTH,
    SOUTH,
    WEST,
    Contour,
    Edge,
    Joint,
    Node,
    bar,
    ellipse,
    polygon,
    rounded_box,
    stroke,
)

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
    crotch=370.0,
    crotch_heading=78.0,
    counter_side=235.0,
    arm=475.0,
    counter_arm=440.0,
    arm_right=559.0,
    hair=80.0,
    curve=0.59,
    counter=0.59,
) -> list[Contour]:
    return [
        bar(foot_left, 0, foot_right, foot),
        bar(stem_left, 0, stem_right, top - slab / 2),
        bar(slab_left, top - slab, stem_right, top),
        stroke(
            Joint(
                (stem_right, crotch),
                (stem_right, counter_side),
                crotch_heading,
                NORTH,
                left_tension=curve,
                right_tension=counter,
            ),
            Joint((arm, top), (counter_arm, top - hair), EAST, EAST, straight=True),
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
    ear_turn=461.0,
    ear_top=586.0,
    ear_right=556.0,
    ear=70.0,
    neck_x=248.0,
    neck_y=176.0,
    neck_heading=190.0,
    nape_x=198.0,
    nape_y=190.0,
    nape_heading=195.0,
    link_left=105.0,
    link_y=105.0,
    link_side=69.0,
    link_curve=0.59,
    link_counter=0.59,
    waist=151.0,
    waist_top=27.0,
    waist_top_heading=-25.0,
    waist_bottom=15.0,
    waist_bottom_heading=15.0,
    loop_top=79.0,
    loop_hair=74.0,
    loop_left=257.0,
    loop_right_turn=371.0,
    loop_right=561.0,
    loop_y=-59.0,
    loop_side=75.0,
    loop_bottom=-212.0,
    belly=300.0,
    belly_counter=338.0,
    belly_end=299.0,
    belly_counter_end=260.0,
    belly_hair=64.0,
    loop_x=67.0,
    left_y=-84.0,
    left_side=76.0,
    close_x=195.0,
    loop_curve=0.59,
    loop_counter=0.59,
) -> list[Contour]:
    turning: Turning = {"tension": loop_curve, "other_tension": loop_counter}
    bowl_counter = rounded_box(
        left + side, bowl_bottom + hair, right - side, top - hair, turn_x, turn_y, counter
    )
    return [
        ellipse(left, bowl_bottom, right, top, curve),
        bowl_counter.cut_out(),
        stroke(
            outer_clockwise(ear_x, top - 2 * hair, NORTH, ear_width, straight=True),
            outer_clockwise(ear_x, ear_top - ear, NORTH, ear_width),
            Joint(
                (ear_turn, ear_top),
                (ear_x + ear_width, ear_top - ear),
                EAST,
                EAST,
                straight=True,
            ),
            outer_clockwise(ear_right, ear_top, EAST, ear),
        ),
        stroke(
            Joint(
                (neck_x, neck_y + hair / 2),
                (nape_x, nape_y + hair / 2),
                SOUTH,
                SOUTH,
                straight=True,
            ),
            Joint(
                (neck_x, neck_y),
                (nape_x, nape_y),
                neck_heading,
                nape_heading,
                left_tension=link_counter,
                right_tension=link_curve,
            ),
            outer(
                link_left,
                link_y,
                SOUTH,
                link_side,
                tension=link_curve,
                other_tension=link_counter,
            ),
            Joint((loop_left, loop_top), (waist, waist_top), EAST, waist_top_heading),
        ),
        bar(waist, loop_top - loop_hair, loop_right_turn, loop_top),
        stroke(
            outer_clockwise(loop_right_turn, loop_top, EAST, loop_hair, **turning),
            outer_clockwise(loop_right, loop_y, SOUTH, loop_side, **turning),
            Joint(
                (belly, loop_bottom),
                (belly_counter, loop_bottom + belly_hair),
                WEST,
                WEST,
                straight=True,
            ),
            Joint(
                (belly_end, loop_bottom),
                (belly_counter_end, loop_bottom + belly_hair),
                WEST,
                WEST,
                left_tension=loop_curve,
                right_tension=loop_counter,
            ),
            outer_clockwise(loop_x, left_y, NORTH, left_side, **turning),
            Joint(
                (waist, waist_bottom),
                (close_x, loop_top - loop_hair),
                waist_bottom_heading,
                waist_bottom_heading,
            ),
        ),
    ]


def hyphen(left=155.0, right=445.0, bottom=272.0, top=340.0) -> list[Contour]:
    return [bar(left, bottom, right, top)]


def greater(
    left=85.0,
    right=515.0,
    inside=440.0,
    middle=304.0,
    tip=40.0,
    crotch=4.0,
    reach=289.0,
    reach_inside=205.0,
) -> list[Contour]:
    upper = [(inside, crotch), (left, reach_inside), (left, reach), (right, tip)]
    lower = [(x, -y) for x, y in reversed(upper)]
    return [polygon(*((x, middle + y) for x, y in upper + lower))]


def arrow_head(
    shaft_left=-10.0,
    shaft_right=299.0,
    shaft=68.0,
    tip=515.0,
    middle=306.0,
    crotch=396.0,
    crotch_reach=30.0,
    bend=346.0,
    bend_reach=73.0,
    barb=202.0,
    barb_reach=313.0,
    barb_inside=155.0,
    barb_inside_reach=266.0,
) -> list[Contour]:
    upper = [
        (shaft_left, shaft / 2),
        (shaft_right, shaft / 2),
        (crotch, crotch_reach),
        (bend, bend_reach),
        (barb_inside, barb_inside_reach),
        (barb, barb_reach),
    ]
    lower = [(x, -y) for x, y in reversed(upper)]
    return [polygon(*((x, middle + y) for x, y in [*upper, (tip, 0.0), *lower]))]


CODE_FEATURES = """
feature calt {
    sub hyphen' greater by hyphen_start.seq;
    sub hyphen_start.seq greater' by greater_hyphen_end.seq;
} calt;
"""
"""`->` keeps two glyphs, so a cursor can still stop between them. The first is a
shaft that reaches into the next cell, and the second draws the rest."""

SKETCHES = {
    "i": i,
    "l": ell,
    "r": r,
    "zero": zero,
    "a": a,
    "g": g,
    "hyphen": hyphen,
    "greater": greater,
    "hyphen_start.seq": partial(hyphen, right=610.0),
    "greater_hyphen_end.seq": arrow_head,
}
