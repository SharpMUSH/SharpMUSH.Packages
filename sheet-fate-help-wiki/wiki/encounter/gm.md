Whoever starts an encounter runs it, and sheet keepers run every encounter. Without a number, these act on the one you picked with `+encounter/use`, else the one you run here:

- `+encounter/add <name>[=<number>]` brings in someone in the room. `+encounter/remove <name>[=<number>]` takes a player or an NPC out.
- `+encounter/npc <opposition>[=<how many>]` brings in NPCs you made with `+npc`, numbered when there are several. `+encounter/stats <npc>` shows one in full.
- `+encounter/exchange` starts the next exchange. The first gives you a fate point for each player.
- `+encounter/pool [<n>|+<n>|-<n>][=<why>]` shows or changes your fate points. Your invokes come from it.
- `+encounter/point <name>[=<why>]` gives a player a fate point, such as for a compel.
- `+encounter/keep <name>[=<number>]` writes a player's copy back onto their sheet.
- `+encounter/end [<number>]` ends it. Every copy not kept is dropped.

For example:

`+encounter/npc thug=3`

Output: `[SHEET] Alice brings Thug 1, Thug 2, and Thug 3 into Dockside brawl (encounter 7).`

See [[+help encounter/opposition|help:sheet-fate.encounter/opposition]] for playing the NPCs.
