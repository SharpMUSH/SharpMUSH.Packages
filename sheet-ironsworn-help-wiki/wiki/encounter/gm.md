Whoever starts an encounter runs it; sheet keepers run any. Give the number after `=` when the room has more than one.

- `+encounter/add <name>[=<n>]` brings someone in the room into it, with a copy of their sheet.
- `+encounter/remove <name>[=<n>]` takes them out; their copy goes.
- `+encounter/keep <name>[=<n>]` writes their meters and companions' health from the copy to their sheet.
- `+encounter/end [<n>]` ends it. Every copy goes, and nothing is written back unless you kept it first.

While a member plays from your encounter's copy, you change it: `+sheet/health <name>=-<n>`, the other meters the same way, and `+sheet/companion <name>/<asset>=-<n>`.

For example:

`+encounter/keep Alice=1`

Output: `[ENCOUNTER] Done: Alice's sheet keeps the meters and companions from 1 (Ambush at the ford).`
