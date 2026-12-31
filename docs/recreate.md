# Recreating other fonts

If these tools can redraw a good font closely, they can draw our own. `fonts
recreate` tests that. It redraws hard letters of an existing font with our
strokes, builds a variable font from them and measures it against the original.

```sh
uv run fonts recreate inter path/to/Inter.ttf
uv run fonts recreate lilex 'path/to/Lilex[wght].ttf'
```

The reference must be the variable TTF. Both are under the Open Font License.
References and recreations stay out of the repository.

## How it works

A sketch in `src/fonts/recreate/` is a function from named numbers to strokes.
The fit turns the numbers until the edges match the target at the lightest and
heaviest weights. What is left is what our strokes cannot draw.

The score is the distance between the edges, in thousandths of the em, read from
the built file. The weight between the two masters is scored but never fitted.
`build/study/` gets the font and a sheet of overlays: red is ink the recreation
lacks, blue is ink it adds.

Advances come from the target, so that score says nothing about our spacing
rule. A second table does, for Inter: it spaces the font's own letters with our
rule and prints how far each side lands from the original. Each case and weight
gets the rule that fits it best. The `families` rows set `n`, `o`, `v`, `H`, `O`
and `A` by hand and let related letters copy them, as Inter's sources do. The
letters named at the end need their own sides set by hand.

## What it found

| Shortcoming                                             | Answer                              |
| ------------------------------------------------------- | ----------------------------------- |
| Both edges of a heavy stroke shared one curve           | `other_tension` and `splay`         |
| No counter with flat sides, as in Lilex's zero          | `rounded_box`                       |
| Weights were spread evenly, which made SemiBold wrong   | `Axis.bends`                        |
| A side could not be set by hand                         | `Spacing(left=..., right=...)`      |
| A monospaced font did not say it was one                | The compiler sets it from the widths |
| A stroke's end was as thick as its crown                 | Its own thickness in each sketch     |
| Tails and ascenders loosened a letter's sides            | `SpacingRule.band` and `share`       |
| Both edges of a join had to touch the stem side by side   | `Joint` places each edge             |
| One tension bent both ends of a curve alike               | A pair of tensions                   |
| Long edges were cut coarsely, so crossings scored badly   | The score cuts pieces of 6 units     |
| The rule misses diagonals by 15 or more                   | `SideOf` copies a key letter's side  |
| The rule misses `j`, `t`, `z`, `f`, `k`, `s`, `E`, `F`, `R`, `Z` | Open: set those sides by hand |

Every glyph is now within 10 units at its worst spot, except the notch of
Lilex's Bold `r`, at 10.1.

A fit only finds the nearest answer. `n` missed its join by 30 units until the
sketch started from a thin, splayed joint. When one spot stays wrong, change the
starting numbers before you add a number. If it still stays wrong, print the
target's points there: they show which edge the sketch cannot place.
