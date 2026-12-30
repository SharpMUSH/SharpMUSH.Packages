Foes are the GM's side of an encounter, added from the game's bestiary. Each is numbered, so two wolves are Wolf 1 and Wolf 2, and each has a rank and a progress track of ten boxes, as a vow does.

- `+foe` lists the foes in the encounter here; `+foe <foe>` shows one, with its features, drives and tactics. Name it by its number or its name.
- `+foe/bestiary` lists what the GM can add; `+foe/bestiary <kind>` shows one.
- `+foe/mark <foe>` marks progress when you strike or gain ground: three boxes for troublesome, two for dangerous, one for formidable, two ticks for extreme and one for epic. `=<n>` marks n times; below 0 takes it off.
- `+foe/end <foe>` makes the progress roll to end the fight: a strong hit beats it, a weak hit beats it at a cost the GM names, a miss turns the fight against you.
- `+encounter/initiative [=yes|no]` says whether you have the initiative.

The members of an encounter and its GM mark progress and end fights. Foes go when the encounter ends.

For example:

`+foe/mark wolf 2`

Output: `[ENCOUNTER] Alice marks progress against Wolf 2: [##........] 2/10.`

See [[+help foe/gm|help:sheet-ironsworn.foe/gm]] for running them.

**See also:** [[encounter|help:sheet-ironsworn.encounter]] · [[vow|help:sheet-ironsworn.vow]]
