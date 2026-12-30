The GM of an encounter, or a sheet keeper, runs its foes:

- `+foe/add <kind>[=<count>]` adds foes from the bestiary: `+foe/add wolf=2`. `+foe/remove <foe>` takes one out.
- `+foe/harm <foe>=<name>[/<harm>]` deals harm off that member's copy: by the foe's rank, 1 for troublesome up to 5 for epic, or the harm given. The member endures it with `+check`.
- `+encounter/initiative <name>=yes|no` gives a member the initiative or puts them in a bad spot.
- `+foe/run <n>` picks which encounter your `+foe` commands use, when the room has several.

A beaten foe deals no harm and takes no more progress.

For example:

`+foe/harm wolf 2=Alice`

Output: `[ENCOUNTER] Wolf 2 deals Alice 2 harm: Alice's health is 3 of 5. Endure harm with +check.`
