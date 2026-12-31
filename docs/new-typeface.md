# Starting a typeface

A new typeface has no original to fit, so no score can say that it is good. The
eye decides the shapes, and the tools keep them consistent. This order comes from
[recreating Inter and Lilex](recreate.md). Rising Display was the first typeface
drawn this way.

1. **Key letters.** Draw `n`, `o`, `v`, `H`, `O` and `A` at one weight. Look at
   them in words and at the sizes they are for. Settle the character here,
   while a change touches six glyphs.
2. **Hard letters.** Draw `a`, `e`, `g`, `s`, `R`, `S` and `2`. They need
   `Joint` and separate inner curves. A style that fails here is cheaper to drop
   now than after the alphabet.
3. **The heaviest weight.** Redraw both sets there before you add letters.
   Counters close and joins clog at this end, so expect new numbers and not
   scaled ones. Look at the middle weight, and correct it with `Axis.bends`.
4. **Spacing.** Set the sides of the key letters by hand, in `nnonoo` and
   `HHOHOO`. Related letters copy them with `SideOf`. The measured rule fills in
   the rest, and `j`, `t`, `z`, `f`, `k` and `s` get checked by eye.
5. **The alphabet.** Take each remaining letter from its relatives: `h`, `m` and
   `u` from `n`, `b`, `d`, `p` and `q` from `n` and `o`.
6. **Kerning, last.** Kerning added earlier hides a wrong side.

Add the typeface to `TYPEFACES` in `cli.py`, and every command takes it with
`--typeface`. After each step run `fonts proof --since` and look at the text, not
at single letters.

Before step 1, settle what the typeface is for. The first Rising Display was a
condensed title face. It was dropped after it was finished, because the RisingHQ
sites are mostly documentation and had no use for it.

A new typeface need not draw every glyph. `rising_sans.family()` takes a recipe
and the glyphs that differ, and draws the rest from Rising Sans with that recipe.
Rising Display is made this way, so it covered Spanish from the first build. An
existing font can set the practical targets, such as text length and stem
thickness. Rising Display took those from the font it replaced, measured from the
outside, and none of its outlines.

When a shape cannot be drawn, find a font that has it and recreate that glyph.
The fit then says whether the tool lacks something or the numbers were wrong.
