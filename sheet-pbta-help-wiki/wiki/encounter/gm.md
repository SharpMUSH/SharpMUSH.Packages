Whoever starts an encounter runs it; sheet keepers run any. Give the number after `=` when the room has more than one.

- `+encounter/add <name>[=<n>]` brings someone in the room into it, with a copy of their sheet.
- `+encounter/remove <name>[=<n>]` takes them out; their copy goes.
- `+encounter/keep <name>[=<n>]` writes their forward, ongoing, hold and harm from the copy to their sheet.
- `+encounter/end [<n>]` ends it. Every copy goes, and nothing is written back unless you kept it first.

You change the harm of anyone playing from your encounter's copy: `+sheet/harm <name>=<n>` and `+sheet/heal <name>=<n>`.

For example:

`+encounter/keep Alice=1`

Output: `[ENCOUNTER] Done: Alice's sheet keeps the forward, ongoing, hold and harm from 1 (Goblin ambush).`
