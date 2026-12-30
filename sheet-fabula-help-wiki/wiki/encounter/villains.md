- A villain has Ultima Points: 5 for a minor one, 10 major, 15 supreme. `+foe/ultima <foe>=escape` leaves the scene, `=recover` (an action) takes every status effect off and gives 50 MP back, and `=invoke` pays for an invoke. `+encounter/end` tells the GM how many were spent.
- `+encounter/entrance <foe>` gives each character still in a Fabula Point when a villain makes an entrance, once.
- A sheet keeper gives every member experience or zenit with `+encounter/reward <xp|zenit> <n> <reason>`.
- Staff add foes with `+config/add fabula/foes/<key>=<name>` and set their fields with `+config fabula/foes/<key>/<field>=<value>`; `+config fabula/foes/<key>` lists the fields.

For example:

`+encounter/entrance witch`

Output: `[SHEET] Thorn Witch makes an entrance! Dana gains a Fabula Point.`

`+foe/ultima witch=escape`

Output: `[SHEET] Thorn Witch spends an Ultima Point and escapes the scene, and has 2 left.`

`+encounter/reward xp 10 Hedge cleared`

Output: `[SHEET] Dana and Finn each gain 10 experience for Hedge cleared.`
