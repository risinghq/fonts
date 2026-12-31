# Architecture

```text
rising_sans/  ->  typeface.py  ->  spacing.py  ->  compiler.py  ->  build/*.ufo
 drawings          Typeface         bearings,       UFO masters      build/*.ttf
 per master                         kerning         ufo2ft           build/*.woff2
                                                                         |
                                             checks, compare, render, proof
```

| Module         | Owns                                                   |
| -------------- | ------------------------------------------------------ |
| `geometry.py`  | Outlines and the strokes that build them               |
| `typeface.py`  | The data a typeface is made of                         |
| `rising_sans/` | The drawings, proportions, kerning groups and features |
| `rising_display/` | The recipe and the drawings that make the neo-grotesque |
| `spacing.py`   | Side bearings and kerning, measured from the shapes    |
| `seams.py`     | Edges where shapes touch but do not overlap            |
| `compiler.py`  | The UFO masters and the binary fonts                   |
| `render.py`    | Shaping and drawing text with a built font             |
| `checks.py`    | Findings about a built font                            |
| `compare.py`   | The glyphs that differ between two builds              |
| `proof.py`     | The proof page                                         |
| `lab.py`       | The files fonts.rising.sh serves                       |
| `recreate/`    | Letters after other fonts, fitted and scored           |

## Rules

- The Python drawings are the source. The UFO files are output, there to inspect
  in an editor such as Fontra. An edit made in one is lost at the next build.
- A stroke's number of points depends on its nodes, never on its thickness. This
  is what lets one source give every weight. Libraries that expand strokes break
  it, so `geometry.py` builds the edges itself.
- Checks, comparisons and proofs read glyphs from the font file, never from the
  drawings. A defect the compiler adds is therefore visible to them.
- `spacing.py` does not know any typeface. Each one is a package that returns a
  `Typeface`. `rising_display/` takes the glyphs it does not draw from
  `rising_sans/`, set to its own recipe, and never the other way round.
- ufo2ft and fontTools own the OpenType tables. This repository writes none.
