An iron vow is a promise your character swears, with a progress track of ten boxes. Vows stay on your sheet, whatever encounter you are in.

- `+vow` lists your vows; `+vow <name>` another character's, when the game lets you read it.
- `+vow/swear <vow>=<rank>` swears one: troublesome, dangerous, formidable, extreme or epic.
- `+vow/mark <vow>` marks progress by its rank: three boxes for troublesome, two for dangerous, one for formidable, two ticks for extreme and one for epic. `=<n>` marks n times; below 0 takes it off.
- `+vow/fulfil <vow>` makes the progress roll: the full boxes against two ten-sided dice. A strong hit fulfils it and marks experience, 1 for troublesome up to 5 for epic; a weak hit fulfils it for one less. A miss leaves it sworn.
- `+vow/forsake <vow>` takes it off.

For example:

`+vow/swear Find my brother=dangerous`

Output: `[VOW] Alice swears an iron vow: Find my brother (dangerous).`

**See also:** [[sheet|help:sheet-ironsworn.sheet]] · [[check|help:sheet-ironsworn.check]]
