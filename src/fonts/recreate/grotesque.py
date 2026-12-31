"""Letters after Inter: round, even strokes with level ends."""

from functools import partial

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
    diagonal,
    polygon,
    ring,
    stroke,
)

outer = partial(Node, edge=Edge.RIGHT)
outer_clockwise = partial(Node, edge=Edge.LEFT)


def n(
    left=77.0,
    stem=88.0,
    top=546.0,
    neck=85.0,
    joint_y=187.0,
    joint=28.0,
    lean=94.0,
    crown=320.0,
    crown_top=553.0,
    hair=79.0,
    right=514.0,
    shoulder=347.0,
    rise=0.59,
    fall=0.59,
    joint_splay=5.0,
    crown_cut=90.0,
    rise_counter=0.59,
    fall_counter=0.59,
) -> list[Contour]:
    return [
        bar(left, 0, left + stem, joint_y),
        bar(left, 0, left + neck, top),
        stroke(
            outer_clockwise(
                left + stem / 2,
                joint_y,
                lean,
                joint,
                splay=joint_splay,
                tension=rise,
                other_tension=rise_counter,
            ),
            outer_clockwise(
                crown,
                crown_top,
                EAST,
                hair,
                cut=crown_cut,
                tension=fall,
                other_tension=fall_counter,
            ),
            outer_clockwise(right, shoulder, SOUTH, stem, straight=True),
            outer_clockwise(right, 0, SOUTH, stem),
        ),
    ]


def o(left=51.0, right=549.0, bottom=-12.0, top=553.0, side=89.0, hair=79.0) -> list[Contour]:
    return ring(left, bottom, right, top, side, hair)


def a(
    end_x=60.0,
    end_y=423.0,
    end_heading=65.0,
    end_cut=165.0,
    crown=280.0,
    top=553.0,
    hair=77.0,
    end=77.0,
    right=484.0,
    shoulder=360.0,
    stem=88.0,
    corner=372.0,
    counter_top=273.0,
    counter_heading=196.0,
    waist_x=256.0,
    waist_y=316.0,
    waist_heading=187.0,
    waist=74.0,
    waist_cut=97.0,
    left=44.0,
    bowl_y=155.0,
    bottom=-13.0,
    belly=235.0,
    bowl_hair=78.0,
    crotch=121.0,
    crotch_heading=65.0,
    counter_side=197.0,
    corner_curve=0.59,
    shelf_counter=0.59,
    end_splay=0.0,
    crown_cut=90.0,
    belly_cut=90.0,
    curve=0.59,
    counter=0.59,
    end_counter=0.59,
) -> list[Contour]:
    return [
        stroke(
            outer_clockwise(
                end_x,
                end_y,
                end_heading,
                end,
                cut=end_cut,
                splay=end_splay,
                tension=curve,
                other_tension=end_counter,
            ),
            outer_clockwise(
                crown, top, EAST, hair, cut=crown_cut, tension=curve, other_tension=counter
            ),
            outer_clockwise(right, shoulder, SOUTH, stem, straight=True),
            outer_clockwise(right, 0, SOUTH, stem),
        ),
        stroke(
            Joint(
                (right - stem, counter_top),
                (right - stem, corner),
                counter_heading,
                SOUTH,
                left_tension=shelf_counter,
                right_tension=corner_curve,
            ),
            outer(
                waist_x,
                waist_y,
                waist_heading,
                waist,
                cut=waist_cut,
                tension=curve,
                other_tension=counter,
            ),
            outer(left, bowl_y, SOUTH, stem, tension=curve, other_tension=counter),
            outer(
                belly, bottom, EAST, bowl_hair, cut=belly_cut, tension=curve, other_tension=counter
            ),
            Joint((right - stem, counter_side), (right - stem, crotch), NORTH, crotch_heading),
        ),
    ]


def e(
    left=51.0,
    right=534.0,
    top=553.0,
    bottom=-12.0,
    stem=89.0,
    hair=78.0,
    end=78.0,
    crown=296.0,
    middle=269.0,
    shelf=243.0,
    bar_height=74.0,
    belly=307.0,
    end_x=525.0,
    end_y=127.0,
    end_heading=60.0,
    end_cut=165.0,
    end_splay=0.0,
    crown_cut=270.0,
    belly_cut=90.0,
    curve=0.59,
    counter=0.59,
    end_counter=0.59,
    right_heading=90.0,
) -> list[Contour]:
    return [
        stroke(
            outer(right, shelf, right_heading, stem, cut=180, tension=curve, other_tension=counter),
            outer(crown, top, WEST, hair, cut=crown_cut, tension=curve, other_tension=counter),
            outer(left, middle, SOUTH, stem, tension=curve, other_tension=counter),
            outer(
                belly, bottom, EAST, hair, cut=belly_cut, tension=curve, other_tension=end_counter
            ),
            outer(end_x, end_y, end_heading, end, cut=end_cut, splay=end_splay),
        ),
        bar(left + stem / 2, shelf, right - stem / 2, shelf + bar_height),
    ]


def _double_curve(
    right_end_x: float,
    right_end_y: float,
    right_heading: float,
    right_cut: float,
    crown: float,
    top: float,
    hair: float,
    right_end: float,
    left_end: float,
    left: float,
    upper: float,
    stem: float,
    spine_x: float,
    spine_y: float,
    spine_heading: float,
    spine: float,
    right: float,
    lower: float,
    belly: float,
    bottom: float,
    left_end_x: float,
    left_end_y: float,
    left_heading: float,
    left_cut: float,
    right_splay: float,
    left_splay: float,
    crown_cut: float,
    belly_cut: float,
    curve: float,
    counter: float,
    end_counter: float,
    turn: float,
    spine_curve: float,
    spine_turn: float,
) -> list[Contour]:
    return [
        stroke(
            outer(
                right_end_x,
                right_end_y,
                right_heading,
                right_end,
                cut=right_cut,
                splay=right_splay,
                tension=curve,
                other_tension=end_counter,
            ),
            outer(crown, top, WEST, hair, cut=crown_cut, tension=curve, other_tension=counter),
            outer(
                left,
                upper,
                SOUTH,
                stem,
                tension=(curve, spine_curve),
                other_tension=(turn, spine_turn),
            ),
            Node(
                spine_x,
                spine_y,
                spine_heading,
                spine,
                tension=(spine_curve, curve),
                other_tension=(spine_turn, turn),
            ),
            outer_clockwise(right, lower, SOUTH, stem, tension=curve, other_tension=counter),
            outer_clockwise(
                belly, bottom, WEST, hair, cut=belly_cut, tension=curve, other_tension=end_counter
            ),
            outer_clockwise(
                left_end_x, left_end_y, left_heading, left_end, cut=left_cut, splay=left_splay
            ),
        )
    ]


def s(
    right_end_x=468.0,
    right_end_y=421.0,
    right_heading=115.0,
    right_cut=195.0,
    crown=271.0,
    top=553.0,
    hair=76.0,
    right_end=76.0,
    left_end=76.0,
    left=69.0,
    upper=394.0,
    stem=90.0,
    spine_x=275.0,
    spine_y=272.0,
    spine_heading=-14.0,
    spine=80.0,
    right=478.0,
    lower=154.0,
    belly=263.0,
    bottom=-12.0,
    left_end_x=53.0,
    left_end_y=132.0,
    left_heading=115.0,
    left_cut=15.0,
    right_splay=0.0,
    left_splay=0.0,
    crown_cut=270.0,
    belly_cut=270.0,
    curve=0.59,
    counter=0.59,
    end_counter=0.59,
    turn=0.59,
    spine_curve=0.59,
    spine_turn=0.59,
) -> list[Contour]:
    return _double_curve(**locals())


def S(
    right_end_x=575.0,
    right_end_y=544.0,
    right_heading=95.0,
    right_cut=180.0,
    crown=327.0,
    top=737.0,
    hair=83.0,
    right_end=83.0,
    left_end=83.0,
    left=77.0,
    upper=533.0,
    stem=90.0,
    spine_x=325.0,
    spine_y=370.0,
    spine_heading=-16.0,
    spine=80.0,
    right=585.0,
    lower=198.0,
    belly=321.0,
    bottom=-13.0,
    left_end_x=57.0,
    left_end_y=190.0,
    left_heading=95.0,
    left_cut=0.0,
    right_splay=0.0,
    left_splay=0.0,
    crown_cut=270.0,
    belly_cut=270.0,
    curve=0.59,
    counter=0.59,
    end_counter=0.59,
    turn=0.59,
    spine_curve=0.59,
    spine_turn=0.59,
) -> list[Contour]:
    return _double_curve(**locals())


def g(
    left=51.0,
    right=536.0,
    top=553.0,
    stem_top=546.0,
    stem=88.0,
    neck=85.0,
    hair=79.0,
    crown=283.0,
    middle=275.0,
    bottom=9.0,
    joint_top=440.0,
    joint_bottom=130.0,
    joint=50.0,
    joint_heading=55.0,
    hook_y=-14.0,
    hook=298.0,
    hook_bottom=-216.0,
    hook_hair=77.0,
    end=77.0,
    end_x=74.0,
    end_y=-104.0,
    end_heading=125.0,
    end_cut=32.0,
    end_splay=0.0,
    joint_splay=0.0,
    crown_cut=270.0,
    base_cut=90.0,
    hook_cut=270.0,
    curve=0.59,
    counter=0.59,
    end_counter=0.59,
) -> list[Contour]:
    inside_stem = right - stem / 2
    return [
        stroke(
            outer(
                inside_stem,
                joint_top,
                180 - joint_heading,
                joint,
                splay=joint_splay,
                tension=curve,
                other_tension=counter,
            ),
            outer(crown, top, WEST, hair, cut=crown_cut, tension=curve, other_tension=counter),
            outer(left, middle, SOUTH, stem, tension=curve, other_tension=counter),
            outer(crown, bottom, EAST, hair, cut=base_cut, tension=curve, other_tension=counter),
            outer(inside_stem, joint_bottom, joint_heading, joint, splay=-joint_splay),
        ),
        bar(right - neck, joint_top - 60, right, stem_top),
        stroke(
            outer_clockwise(right, joint_top, SOUTH, stem, straight=True),
            outer_clockwise(right, hook_y, SOUTH, stem, tension=curve, other_tension=counter),
            outer_clockwise(
                hook,
                hook_bottom,
                WEST,
                hook_hair,
                cut=hook_cut,
                tension=curve,
                other_tension=end_counter,
            ),
            outer_clockwise(end_x, end_y, end_heading, end, cut=end_cut, splay=end_splay),
        ),
    ]


def R(
    left=88.0,
    stem=93.0,
    top=728.0,
    lobe=337.0,
    right=585.0,
    middle=503.0,
    waist=282.0,
    hair=82.0,
    waist_hair=82.0,
    side=92.0,
    hip=380.0,
    foot=560.0,
    leg=94.0,
    curve=0.59,
    counter=0.59,
) -> list[Contour]:
    inside_stem = left + stem / 2
    return [
        bar(left, 0, left + stem, top),
        stroke(
            outer_clockwise(inside_stem, top, EAST, hair, straight=True),
            outer_clockwise(lobe, top, EAST, hair, tension=curve, other_tension=counter),
            outer_clockwise(right, middle, SOUTH, side, tension=curve, other_tension=counter),
            outer_clockwise(lobe, waist, WEST, waist_hair, straight=True),
            outer_clockwise(inside_stem, waist, WEST, waist_hair),
        ),
        diagonal((foot, 0), (hip, waist + waist_hair / 2), leg),
    ]


def two(
    end_x=77.0,
    end_y=521.0,
    end_heading=88.0,
    end_cut=180.0,
    crown=304.0,
    top=737.0,
    hair=80.0,
    end=80.0,
    right=526.0,
    side=88.0,
    shoulder=534.0,
    knee_x=400.0,
    knee_y=300.0,
    knee_heading=227.0,
    slope=85.0,
    base_left=75.0,
    base_right=539.0,
    base=82.0,
    foot=67.0,
    notch=128.0,
    end_splay=0.0,
    crown_cut=90.0,
    side_cut=0.0,
    knee_splay=0.0,
    curve=0.59,
    counter=0.59,
    end_counter=0.59,
) -> list[Contour]:
    return [
        stroke(
            outer_clockwise(
                end_x,
                end_y,
                end_heading,
                end,
                cut=end_cut,
                splay=end_splay,
                tension=curve,
                other_tension=end_counter,
            ),
            outer_clockwise(
                crown, top, EAST, hair, cut=crown_cut, tension=curve, other_tension=counter
            ),
            outer_clockwise(
                right, shoulder, SOUTH, side, cut=side_cut, tension=curve, other_tension=counter
            ),
            outer_clockwise(knee_x, knee_y, knee_heading, slope, splay=knee_splay, straight=True),
            outer(base_left, foot, knee_heading, slope, cut=0),
        ),
        polygon(
            (base_left, 0),
            (base_right, 0),
            (base_right, base),
            (base_left + notch, base),
            (base_left, foot),
        ),
    ]


SKETCHES = {"n": n, "o": o, "a": a, "e": e, "s": s, "g": g, "R": R, "S": S, "two": two}
