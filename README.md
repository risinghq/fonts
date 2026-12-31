# fonts

Draw, build and proof our own typefaces from code.

The first is **Rising Sans**, a variable sans from Light 300 to ExtraBold 800.
It covers Latin-1, so Spanish is complete, plus typographic punctuation and
arrows. It is version 0.2 and still being drawn.

It has two drawings. The text one, for 16 px and below, is wider, taller and
looser so it reads easily. The display one, for 40 px and above, is tighter.
Browsers blend them by size, through the `opsz` axis.

Try it, tune it and download it at [fonts.rising.sh](https://fonts.rising.sh).

The second is **Rising Display**, the neo-grotesque of the RisingHQ sites and their
documentation. It has the same weights, sizes and characters. Its stems are
level, its curves end level and its dots are square. In small text its letters
have nearly one width, and titles are set closer. It is version 0.3.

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
| `fonts --typeface rising-display` | Goes before any of these, to pick the typeface    |
| `fonts build --change width=4`    | Builds a custom cut from changed recipe values    |
| `fonts lab FOLDER`                | Writes the files fonts.rising.sh serves           |
| `fonts recreate inter Inter.ttf`  | Rebuilds letters of another font and scores them  |

Run each with `uv run`. `mise run check` runs the linter, the types and the
tests, which include every font check.

Before a release, also run `uvx fontbakery check-universal build/RisingSans.ttf`.
FontBakery knows the defects that apps and foundries have met in other fonts.

The social cards of the sites need one file per weight, because their renderer
cannot vary a font. Cut one with
`uv run fonttools varLib.instancer build/RisingDisplay.ttf wght=500 opsz=40 -o OUT.ttf`.

## Change a glyph

1. Keep the current build: `cp build/RisingSans.ttf /tmp/before.ttf`.
2. Edit its function in `src/fonts/rising_sans/`.
3. Look at it: `uv run fonts show 'aeo' --weight 300 800`.
4. Compare: `uv run fonts proof --since /tmp/before.ttf`.

[docs/recipe.md](docs/recipe.md) explains the values that shape every letter,
the two drawings and the lab. [docs/drawing.md](docs/drawing.md) explains
strokes, weights and accents. [docs/recreate.md](docs/recreate.md) tests the
tools against fonts we admire. [docs/new-typeface.md](docs/new-typeface.md) gives
the order to draw a new one in. [ARCHITECTURE.md](ARCHITECTURE.md) explains how a
drawing becomes a font.
