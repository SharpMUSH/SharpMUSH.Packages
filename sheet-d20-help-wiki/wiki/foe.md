Foes are the GM's side of an encounter, added from the game's bestiary. Each is numbered, so two goblins are Goblin 1 and Goblin 2.

- `+foe` lists the foes in the encounter here; `+foe <foe>` shows one. Name a foe by its number or its name.
- `+foe/bestiary` lists what the GM can add; `+foe/bestiary <kind>` shows one.
- `+check <trait>=<foe>` rolls against that foe's AC: `+check athletics=goblin 2`.

Nothing a foe takes reaches the bestiary, and the foes go when the encounter ends.

For example:

`+check athletics=goblin 1`

Output: `[SHEET] Alice checks Athletics: 1d20[15] + 4 = 19 vs Goblin 1's AC 13: success (roll 61)`

See [[+help foe/gm|help:sheet-d20.foe/gm]] for running them.

**See also:** [[encounter|help:sheet-d20.encounter]] · [[check|help:sheet-d20.check]]
