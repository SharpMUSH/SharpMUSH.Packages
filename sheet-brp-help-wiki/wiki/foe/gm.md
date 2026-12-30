The GM of an encounter, or a sheet keeper, runs its creatures:

- `+foe/add <kind>[=<count>]` adds creatures from the bestiary: `+foe/add wolf=3`. `+foe/remove <creature>` takes one out.
- `+foe/attack <creature>=<name>[/<armour>]` rolls its attack, and on a hit, its damage with its damage bonus, which comes off that member's copy less their armour. A special hit rolls the weapon's dice twice; a critical does too, and ignores armour. A parry or dodge is the member's own roll first.
- `+foe/damage <creature>=<n> [ignore]` takes damage off it, less its armour, none with `ignore`. Half its hit points or more in one blow is a major wound; at 0 it is down. `+foe/heal <creature>=<n>` or `=all` gives them back.
- `+foe/run <n>` picks which encounter your `+foe` commands use, when the room has several.

With the `locations` setting, each blow also says where it lands, from 1d20: legs, abdomen, chest, arms or head.

For example:

`+foe/attack wolf 1=Alice/1`

Output: `[ENCOUNTER] Wolf 1 attacks Alice with Bite: 1d100[20] = 20 vs 40%: a hit, 1d8[6] = 6 damage. Alice takes 5 (less 1 armour): 7/12 hit points. (roll 81)`
