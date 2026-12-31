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

Advances come from the target, so the score says nothing about our spacing rule.

## What it found

| Shortcoming                                             | Answer                              |
| ------------------------------------------------------- | ----------------------------------- |
| Both edges of a heavy stroke shared one curve           | `other_tension` and `splay`         |
| No counter with flat sides, as in Lilex's zero          | `rounded_box`                       |
| Weights were spread evenly, which made SemiBold wrong   | `Axis.bends`                        |
| A side could not be set by hand                         | `Spacing(left=..., right=...)`      |
| A monospaced font did not say it was one                | The compiler sets it from the widths |
| The measured rule is about 6 units off Inter's own sides | Open: set `j`, `t`, `z`, `f` by hand |
| Joins and heavy stroke ends still miss by 10 to 20 units | Open                                |
