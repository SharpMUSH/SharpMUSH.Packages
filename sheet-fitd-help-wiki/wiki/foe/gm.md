The GM of an encounter, or a sheet keeper, runs its threats:

- `+foe/add <kind>[=<count>]` adds threats from the list: `+foe/add guard=3`. `+foe/remove <threat>` takes one out.
- `+foe/tick <threat>[=<effect>]` fills its clock by an effect, limited, standard (the default) or great, or by a number of segments; below 0 empties some. Full, it is overcome.
- `+foe/harm <threat>=<name>[/<level>]` marks the threat's harm on that member's copy, at its level or the one given. A full level pushes it up one, as `+sheet/harm` does.
- `+foe/run <n>` picks which encounter your `+foe` commands use, when the room has several.

For example:

`+foe/harm guard 1=Alice`

Output: `[ENCOUNTER] Watch guard 1 deals Alice level 2 harm: Cut.`

Staff change the list with `+config fitd/foes`.
