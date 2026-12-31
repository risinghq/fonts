"""One HTML page that shows a built font, with the font inside it."""

import base64
import unicodedata
from html import escape
from pathlib import Path

from fontTools.ttLib import TTFont

from fonts.compare import GlyphChange, GlyphShape
from fonts.typeface import Typeface

STYLES = Path(__file__).with_name("proof.css")

SPACING_WORDS = (
    "nnonoonn",
    "HHOHOOHH",
    "nanbncndnenfngnhninjnknlnmn",
    "AVATAR Tomo Yo LT P. r. f’ “A”",
)
READING = (
    "El veloz murciélago hindú comía feliz cardillo y kiwi. La cigüeña tocaba el saxofón "
    "detrás del palenque de paja. ¿Quién añadió 1.234,56 € a la cuenta? ¡Nadie! "
    "The quick brown fox jumps over the lazy dog while five wizards vex a sphinx of quartz."
)


def _embedded_font(path: Path) -> str:
    data = base64.b64encode(path.with_suffix(".woff2").read_bytes()).decode()
    return f"data:font/woff2;base64,{data}"


def _weights(typeface: Typeface) -> str:
    rows = "".join(
        f'<li style="font-weight:{place["wght"]:g}">'
        f'<span class="label">{escape(name)} {place["wght"]:g}</span>'
        f"<p>{escape(typeface.sample)}</p></li>"
        for name, place in typeface.instances.items()
    )
    return f'<section><h2>Weights</h2><ul class="weights">{rows}</ul></section>'


def _reading() -> str:
    columns = "".join(
        f'<div><span class="label">{size}px</span><p style="font-size:{size}px">{READING}</p></div>'
        for size in (20, 16, 13)
    )
    return f'<section><h2>Reading sizes</h2><div class="reading">{columns}</div></section>'


def _spacing() -> str:
    lines = "".join(f"<p>{escape(line)}</p>" for line in SPACING_WORDS)
    return f'<section><h2>Spacing and kerning</h2><div class="spacing">{lines}</div></section>'


def _characters(path: Path) -> str:
    cells = "".join(
        f'<li title="U+{codepoint:04X} {escape(unicodedata.name(chr(codepoint), name))}">'
        f"{escape(chr(codepoint))}</li>"
        for codepoint, name in sorted((TTFont(path).getBestCmap() or {}).items())
        if not (chr(codepoint).isspace() or unicodedata.combining(chr(codepoint)))
        and codepoint != 0xAD
    )
    return f'<section><h2>Characters</h2><ul class="characters">{cells}</ul></section>'


def _outline(shape: GlyphShape | None, role: str) -> str:
    return "" if shape is None else f'<path class="{role}" d="{shape.path}"/>'


def _changes(changes: list[GlyphChange], since: str) -> str:
    figures = []
    for change in changes:
        width = max(shape.width for shape in (change.before, change.after) if shape)
        figures.append(
            f'<li><svg viewBox="-40 -980 {width + 80:g} 1260" role="img" '
            f'aria-label="{escape(change.name)}: {escape(change.summary)}">'
            f'<g transform="scale(1 -1)">{_outline(change.before, "before")}'
            f"{_outline(change.after, 'after')}</g></svg>"
            f"<span>{escape(change.name)}</span><small>{escape(change.summary)}</small></li>"
        )
    body = f'<ul class="changes">{"".join(figures)}</ul>' if figures else "<p>No glyph changed.</p>"
    return (
        f"<section><h2>Changes since {escape(since)}</h2>"
        f"<p>Outlined: before. Filled: now.</p>{body}</section>"
    )


def build_proof(
    typeface: Typeface, path: Path, changes: list[GlyphChange] | None = None, since: str = ""
) -> str:
    name = escape(typeface.family)
    weight = next(axis for axis in typeface.axes if axis.tag == "wght")
    font_face = (
        f'@font-face{{font-family:"Proof";src:url({_embedded_font(path)}) format("woff2");'
        f"font-weight:{weight.lowest} {weight.highest}}}"
    )
    sections = [
        _weights(typeface),
        _reading(),
        _spacing(),
        _characters(path),
        *([] if changes is None else [_changes(changes, since)]),
    ]
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{name} {typeface.version}</title>
<style>{font_face}{STYLES.read_text()}</style>
</head>
<body>
<header>
<h1>{name}</h1>
<p>Version {typeface.version}, still being drawn</p>
<label>Weight <input type="range" min="{weight.lowest}" max="{weight.highest}"
value="{weight.default}"
oninput="document.querySelector('h1').style.fontWeight=this.value"></label>
</header>
<main>{"".join(sections)}</main>
</body>
</html>
"""
