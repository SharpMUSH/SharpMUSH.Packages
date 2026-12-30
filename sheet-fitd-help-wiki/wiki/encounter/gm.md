Whoever starts an encounter runs it; sheet keepers run any. Give the number after `=` when the room has more than one.

- `+encounter/add <name>[=<n>]` brings someone in the room into it, with a copy of their sheet.
- `+encounter/remove <name>[=<n>]` takes them out; their copy goes.
- `+encounter/keep <name>[=<n>]` writes their stress, trauma, harm and coin from the copy to their sheet.
- `+encounter/end [<n>]` ends it. Every copy goes, and nothing is written back unless you kept it first.
- `+encounter/position <name>=<position> [<effect>]` sets a member's position, and their effect: limited, standard or great. Nothing after `=` clears it.

While a member plays from your encounter's copy, you change it: `+sheet/stress <name>=+<n>`, `/trauma <name>/<trauma>`, `/harm <name>/<level>=<harm>` and `/coin <name>=<n>`.

For example:

`+encounter/keep Alice=1`

Output: `[ENCOUNTER] Done: Alice's sheet keeps the stress, trauma, harm and coin from 1 (Rooftop chase).`
