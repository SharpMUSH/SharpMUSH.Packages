![Palette logo](logo.webp)

# Palette

`+palette` shows every colour softcode can use, each drawn in itself with the number to type, how to blend
colours into a gradient, and the colours of the game's themes.

![All 256 colours with their numbers](shots/cover.webp)

*`+palette`: the number goes into `ansi()`.*

- `+palette` shows all 256 colours, and `+palette/hex` shows them with two-digit hex codes.
- `+palette <colour>` shows one: as text, behind text, its nearest number, its code and its name. `<colour>` is a number, a code such as `#ff8700`, or a name such as `orange`.
- `+palette/tones` shows the colours that follow each reader's theme, for `tone()`. `+palette/tones <text>` shows them on your text.
- `+palette/gradient` shows ways to blend colours, each with the code to copy. `+palette/gradient orange|purple=<text>` blends the colours you give, two or more, on your text.
- `+palette/themes` lists the game's themes, and `+palette/theme <name>` shows one: its colours, how easy each is to read, and a box drawn in it.

![The theme colours and what each is for](shots/tones.webp)

*`+palette/tones`: the same names in every theme, each theme with its own shades.*

![Gradients with the code for each](shots/gradients.webp)

*`+palette/gradient`: a preview, and what to write.*

It keeps no data and has no settings.

## Add-ons

| Package | Adds |
|---|---|
| [`palette-help`](../palette-help/) | the `+help palette` topic |
