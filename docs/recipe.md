# The recipe

`rising_sans/recipe.py` holds the decisions that shape every letter at once,
such as the x-height, the thickness of flat strokes and the white between
letters. A glyph function reads them from its `Style`, so a decision changes in
one place.

There are two recipes. `TEXT` draws for 16 px and below, `DISPLAY` for 40 px and
above. The `opsz` axis blends them in between, and browsers set it from the font
size.

## Why text has its own drawing

At 13 px one pixel is 77 units. Version 0.1 had one drawing, set tight and thin
for large sizes, so its small text blurred together. The text recipe is taller,
wider, darker and looser, measured against the text faces Inter and Roboto.

The `legibility` check holds the result: at 13 px the x-height covers 7 pixels,
a stem 1 and the gap between two stems 2. It measures the font file. It cannot
see an ugly letter, so look at real text at 13 and 16 px too.

## Change it

`uv run fonts build --change x_height=12 spacing=4` builds "Rising Sans Custom"
with those amounts added to both recipes. To change Rising Sans itself, edit the
recipe.

## The lab

fonts.rising.sh turns the recipe live. `rising_sans_lab()` has one axis for each
entry of `CONTROLS`, with a master at each end of its range, so a browser can
move a slider without building anything. The download fixes those axes and keeps
the weight and the optical size.

Each control is drawn alone, and a browser adds them up. A real build applies
them together. `tests/test_recipe.py` holds the two within 4 units.

The site keeps copies of the built files. After a change to the font, run
`uv run fonts lab PATH/TO/rising.sh/sites/fonts.rising.sh/src/lab/font` and
commit them there.
