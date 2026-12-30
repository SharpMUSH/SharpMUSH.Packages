`+palette` shows every colour you can use in a description or in softcode, each with the number to type.

- `+palette` shows all 256 colours.
- `+palette <colour>` shows one. `<colour>` is a number, a code such as `#ff8700`, or a name such as `orange`.
- `+palette/hex` shows two-digit hex codes in place of the numbers.
- `+palette/tones` shows the colours that follow each reader's theme. `+palette/tones <text>` shows them on your text.
- `+palette/gradient` shows ways to blend colours, each with the code to copy. `+palette/gradient orange|purple` blends yours, and `+palette/gradient orange|purple=<text>` does it on your text. Copy the `[ ]` too, they make the code run. Put `{ }` around a text with commas.
- `+palette/themes` lists the themes. `+palette/themes dark` lists those with `dark` in their name.
- `+palette/theme <name>` shows one theme: its colours and how easy each is to read.

A switch can be singular or plural, and shortened as long as it fits only one.

## Fixed colours and theme colours

Colours 0 to 15 look a little different in each client and theme. The others look the same everywhere.

`[ansi(70,text)]` is always the same green. `[tone(success,text)]` is the green of each reader's own theme, so it stays readable on a light screen and on a dark one. Use `tone()` when the colour means something, such as a warning, and `ansi()` when you want that exact colour.
