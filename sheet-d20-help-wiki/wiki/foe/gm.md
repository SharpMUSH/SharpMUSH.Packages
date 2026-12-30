The GM of an encounter, or a sheet keeper, runs its foes:

- `+foe/add <kind>[=<count>]` adds foes from the bestiary: `+foe/add goblin=3`.
- `+foe/remove <foe>` takes one out.
- `+foe/attack <foe>` rolls its attack and damage for the room. `+foe/attack <foe>=<name>` names the target; `=<name>/<AC>` also gives their AC, and a hit takes the damage off their copy.
- `+foe/damage <foe>=<n>` takes hit points; at 0 it is down. `+foe/heal <foe>=<n>` or `=all` gives them back.
- `+foe/run <n>` picks which encounter your `+foe` commands use, when the room has several.

On a natural 20 the attack hits and its damage dice are doubled; on a natural 1 it misses, unless your game turns that off.

For example:

`+foe/attack goblin 1=Alice/15`

Output: `[ENCOUNTER] Goblin 1 attacks Alice: 1d20[14] + 4 = 18 vs AC 15: hit, 1d6[3] + 2 = 5 damage. Alice has 12/17 hit points. (roll 62)`

Staff change the bestiary with `+config d20/foes`.
