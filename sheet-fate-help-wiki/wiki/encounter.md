An encounter keeps its own copy of each player's fate points, stress and consequences, so a fight or a chase does not change your sheet unless the GM says so. A room can hold several encounters, and one can run for days.

- `+encounter` lists the encounters in the room, or shows the one there is: who is in it, their stress and consequences, the opposition, the aspects on the scene and whose turn it is. `+encounter <number>` shows one.
- `+encounter/start [<title>]` begins one. You run it as its GM.
- `+encounter/join [<number>]` takes part. The copy is taken from your sheet now.
- `+encounter/use <number>` picks which of your encounters your play goes to when you are in several in one room. Without it, the last one you joined is used.
- `+encounter/leave [<number>]` takes you out. Your copy is dropped and your sheet is as it was.

While you are in the room of an encounter you joined, `+sheet/stress`, `/consequence`, `/spend` and `/recover` change its copy, and `+sheet` shows it. Anywhere else you play on your sheet itself.

For example:

`+encounter/start Warehouse brawl`

Output: `[SHEET] Alice starts Warehouse brawl (encounter 1). +encounter/join 1 takes part with a copy of your fate points, stress and consequences.`

See [[+help encounter/conflict|help:sheet-fate.encounter/conflict]] for taking turns, aspects and conceding, and [[+help encounter/gm|help:sheet-fate.encounter/gm]] for running one.

**See also:** [[sheet|help:sheet-fate.sheet]] · [[check|help:sheet-fate.check]] · [[npc|help:sheet-fate.npc]]
