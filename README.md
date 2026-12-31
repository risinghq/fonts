# fonts

Draw, build and proof our own typefaces from code.

The first is **Rising Sans**, a variable sans from Light 300 to ExtraBold 800.
It covers Latin-1, so Spanish is complete, plus typographic punctuation and
arrows. It is version 0.1 and still being drawn.

## Start

```sh
mise install
uv sync
uv run fonts proof
```

Open `build/proof.html`. The page holds the font, so the file can be sent alone.

## Commands

| Command                           | What it does                                      |
| --------------------------------- | ------------------------------------------------- |
| `fonts build`                     | Writes UFO masters, `RisingSans.ttf` and `.woff2` |
| `fonts check`                     | Builds, then reports every defect it finds        |
| `fonts proof --since old.ttf`     | Writes the proof page, with each changed glyph    |
| `fonts show 'Ñandú' --weight 400` | Draws text to `build/show.png`                    |

Run each with `uv run`. `mise run check` runs the linter, the types and the
tests, which include every font check.

## Change a glyph

1. Keep the current build: `cp build/RisingSans.ttf /tmp/before.ttf`.
2. Edit its function in `src/fonts/rising_sans/`.
3. Look at it: `uv run fonts show 'aeo' --weight 300 800`.
4. Compare: `uv run fonts proof --since /tmp/before.ttf`.

[docs/drawing.md](docs/drawing.md) explains strokes, weights and accents.
[ARCHITECTURE.md](ARCHITECTURE.md) explains how a drawing becomes a font.
