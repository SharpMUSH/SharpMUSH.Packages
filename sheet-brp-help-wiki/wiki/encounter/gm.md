Whoever starts an encounter runs it; sheet keepers run any. Give the number after `=` when the room has more than one.

- `+encounter/add <name>[=<n>]` brings someone in the room into it, with a copy of their sheet.
- `+encounter/remove <name>[=<n>]` takes them out; their copy goes.
- `+encounter/keep <name>[=<n>]` writes their hit points, power points and coin from the copy to their sheet, and adds its experience checks.
- `+encounter/end [<n>]` ends it. Every copy goes, and nothing is written back unless you kept it first.

While a member plays from your encounter's copy, you change it: `+sheet/hp <name>=-<n>`, `/pp`, `/coin <name>=<n>` and `/mark <name>/<skill>`.

For example:

`+encounter/keep Alice=1`

Output: `[ENCOUNTER] Done: Alice's sheet keeps the hit points, power points, coin and experience checks from 1 (Cave).`
