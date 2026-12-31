# Drawing a glyph

A glyph is a function that takes a `Style` and returns a `Drawing`. It runs once
for each master: Light, Regular and ExtraBold, in the text and in the display
drawing. What differs between those two is in the [recipe](recipe.md).

```python
@glyph("l", "l")
def draw_l(style: Style) -> Drawing:
    return Drawing([rising_stem(0, 0, style.stem, ASCENDER)])
```

The units are 1000 to the em, with y = 0 on the baseline.

## Weight

`style.at(light, black)` gives a length for the weight. Use it for widths as
well as strokes: a heavy letter is wider. `style.stem` is the vertical stroke,
`style.hair` the horizontal one and `style.joint` a curve where it leaves a stem.
Capitals use `cap_stem` and `cap_hair`.

Do not branch on the weight. Every master must draw the same strokes with the
same nodes, or the weights between them cannot be computed.

## Strokes

`stroke(node, node, ...)` follows nodes and gives them thickness. A node has a
position, the heading of travel, and a thickness. `outer` and `outer_clockwise`
place the node on the outside of a turn, so the letter keeps its size as it gets
heavier. `straight=True` draws a line to the next node. `cut` sets the angle of
an end.

In a heavy letter the inside of a stroke is a different curve from the outside.
`other_tension` rounds the inside on its own, and `splay` lets the two edges
leave a node at different angles.

Where a stroke leaves a stem, use a `Joint` instead of a `Node`. Its two edges
touch the stem at different heights and headings, so it takes each on its own.

A tension can be a pair: the first bends the start of the curve, the second its
end.

Two nodes joined by a curve need different headings. Put a node at each extreme
of a curve, where it runs flat or upright.

Strokes may overlap. Rasterizers fill the union. Strokes that only touch leave a
hairline between them in a browser, so push one into the other. `fonts check`
lists the places it finds under `seams`.

## Spacing

The sides come from the shape. Draw from x = 0 and leave them alone.
`Spacing(width=...)` fixes the advance, as the figures do. `Spacing(like="a")`
copies another glyph's advance. `Spacing(left=..., right=...)` sets a side by
hand, for shapes such as `j`, `t` and `z` that the measured rule gets wrong.
`Spacing(left=SideOf("n", "left"))` copies a side of another glyph, and `plus`
adjusts the copy.

To change the rhythm of the whole font, edit the `SpacingRule` in
`rising_sans/__init__.py`. Kerning is measured too: add a letter to `KERNING` to
have its pairs considered.

## Accents

Give a letter a `top` anchor and add the composed character to `ACCENTED` in
`accents.py`.
