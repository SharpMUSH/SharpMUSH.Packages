The GM of an encounter, or a sheet keeper, runs its foes:

- `+foe/add <kind>[=<count>]` adds foes from the bestiary: `+foe/add goblin=3`. `+foe/remove <foe>` takes one out.
- `+foe/harm <foe>=<harm>` takes harm off its hit points, less its armour; at 0 it is down. Add `ignore` for harm that ignores armour, or `piercing <n>`. `+foe/heal <foe>=<n>` or `=all` gives it back.
- `+foe/deal <foe>=<name>[/<armour>]` rolls the foe's damage and marks it on that member's harm, less their armour. Without a name it only rolls.
- `+foe/move` shows you a GM move picked at random; `+foe/move <foe>` one of the foe's own moves. `+foe/moves` lists the GM moves.
- `+foe/run <n>` picks which encounter your `+foe` commands use, when the room has several.

For example:

`+foe/deal goblin 1=Alice/1`

Output: `[ENCOUNTER] Goblin 1 deals 1d6[4] = 4 harm to Alice, less 1 armour: Alice has 3/6 harm. (roll 62)`

Staff change the bestiary with `+config pbta/foes`, and the GM moves with `+config pbta/gmmoves`.
