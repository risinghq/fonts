"""The `fonts` command."""

import argparse
import sys
from collections.abc import Callable, Mapping
from pathlib import Path
from statistics import mean, median

from fonts.checks import run_checks
from fonts.compare import compare
from fonts.compiler import write_font
from fonts.lab import write_lab
from fonts.proof import build_proof
from fonts.recreate.sides import CASES, beyond, distances, score_spacing
from fonts.recreate.study import STUDIES, Study
from fonts.recreate.study import run as run_study
from fonts.render import render_lines
from fonts.rising_display import rising_display
from fonts.rising_sans import DISPLAY_SIZE, TEXT_SIZE, rising_sans, rising_sans_lab
from fonts.rising_sans.recipe import CONTROLS
from fonts.typeface import Location, Typeface

RISING_SANS = "rising-sans"

TYPEFACES: Mapping[str, Callable[[], Typeface]] = {
    RISING_SANS: rising_sans,
    "rising-display": rising_display,
}


def build(arguments: argparse.Namespace) -> int:
    if arguments.change and arguments.typeface != RISING_SANS:
        print(f"--change only works on {RISING_SANS}", file=sys.stderr)
        return 2

    if arguments.change:
        typeface = rising_sans(dict(arguments.change))
    else:
        typeface = TYPEFACES[arguments.typeface]()
    path = write_font(typeface, arguments.out)
    print(f"{path}\n{path.with_suffix('.woff2')}")
    return 0


def check(arguments: argparse.Namespace) -> int:
    typeface = TYPEFACES[arguments.typeface]()
    results = run_checks(typeface, write_font(typeface, arguments.out))
    for name, findings in results.items():
        print(f"{name}: {'ok' if not findings else f'{len(findings)} found'}")
        for finding in findings:
            print(f"  {finding}")
    return 1 if any(results.values()) else 0


def proof(arguments: argparse.Namespace) -> int:
    typeface = TYPEFACES[arguments.typeface]()
    path = write_font(typeface, arguments.out)
    since: Path | None = arguments.since
    changes = None if since is None else compare(since, path, typeface.default_location)

    page = arguments.out / "proof.html"
    page.write_text(build_proof(typeface, path, changes, since.name if since else ""))
    print(page)
    return 0


def show(arguments: argparse.Namespace) -> int:
    typeface = TYPEFACES[arguments.typeface]()
    path = write_font(typeface, arguments.out)
    weights = next(axis for axis in typeface.axes if axis.tag == "wght")
    shown = arguments.weight or sorted({weights.lowest, weights.default, weights.highest})
    optical_size = min(max(arguments.size, TEXT_SIZE), DISPLAY_SIZE)
    lines: list[tuple[str, int, Location]] = [
        (text, arguments.size, {"wght": weight, "opsz": optical_size})
        for text in arguments.text
        for weight in shown
    ]
    image = arguments.out / "show.png"
    render_lines(path, lines).save(image)
    print(image)
    return 0


def lab(arguments: argparse.Namespace) -> int:
    files = write_lab(rising_sans(), rising_sans_lab(), CONTROLS, arguments.out, arguments.site)
    print("\n".join(map(str, files)))
    return 0


def recreate(arguments: argparse.Namespace) -> int:
    results = run_study(STUDIES[arguments.study], arguments.reference, arguments.out / "study")
    print(f"{'glyph':22}  weight   mean  worst  advance")
    for result in results:
        print(
            f"{result.glyph:22} {result.weight:7g} {result.score.mean:6.2f}"
            f" {result.score.worst:6.1f} {result.advance_error:+8.1f}"
        )
    if STUDIES[arguments.study].spaced_by_shape:
        print_spacing(STUDIES[arguments.study], arguments.reference)
    return 0


SIDE_ALLOWED = 10
"""How far a side may land from the original, in units, before the table names its letter."""


def print_spacing(study: Study, reference: Path) -> None:
    print(f"\nletters    weight  spaced by   mean  median  more than {SIDE_ALLOWED} off")
    for case in CASES:
        for weight in (study.lightest, study.heaviest):
            found = score_spacing(reference, case, {"wght": weight})
            for method, misses in (("rule", found.by_rule), ("families", found.by_family)):
                missed = distances(misses)
                print(
                    f"{case:9} {weight:7g}  {method:9} {mean(missed):6.1f}"
                    f" {median(missed):7.1f}  {' '.join(beyond(misses, SIDE_ALLOWED))}"
                )


def parse_change(word: str) -> tuple[str, float]:
    name, _, amount = word.partition("=")
    return name, float(amount)


def parse_arguments(words: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(prog="fonts", description="Build and proof our typefaces.")
    parser.add_argument("--typeface", choices=TYPEFACES, default=RISING_SANS)
    parser.add_argument("--out", type=Path, default=Path("build"), help="output directory")
    commands = parser.add_subparsers(required=True)

    build_command = commands.add_parser("build", help="write the UFO masters, TTF and WOFF2")
    build_command.add_argument(
        "--change",
        type=parse_change,
        nargs="+",
        default=[],
        metavar="NAME=AMOUNT",
        help="add to values of the recipe, such as x_height=+12",
    )
    build_command.set_defaults(run=build)

    commands.add_parser("check", help="build, then check the font").set_defaults(run=check)

    proof_command = commands.add_parser("proof", help="write a proof page")
    proof_command.add_argument("--since", type=Path, help="an earlier TTF to compare with")
    proof_command.set_defaults(run=proof)

    show_command = commands.add_parser("show", help="draw text to a PNG")
    show_command.add_argument("text", nargs="+")
    show_command.add_argument("--weight", type=int, nargs="+")
    show_command.add_argument("--size", type=int, default=160)
    show_command.set_defaults(run=show)

    lab_command = commands.add_parser("lab", help="write the files fonts.rising.sh serves")
    lab_command.add_argument("site", type=Path, help="the site's folder for fonts")
    lab_command.set_defaults(run=lab)

    recreate_command = commands.add_parser(
        "recreate", help="rebuild letters of an existing font and score them"
    )
    recreate_command.add_argument("study", choices=STUDIES)
    recreate_command.add_argument("reference", type=Path, help="the existing variable TTF")
    recreate_command.set_defaults(run=recreate)
    return parser.parse_args(words)


def main() -> None:
    arguments = parse_arguments(sys.argv[1:])
    sys.exit(arguments.run(arguments))
