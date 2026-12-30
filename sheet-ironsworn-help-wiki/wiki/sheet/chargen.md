Making a character takes three steps. `+sheet/chargen` shows how far you are.

1. Stats: give your stats 3, 2, 2, 1 and 1, one value each, unless your game changed that. `+sheet/set <stat>=<value>`: `+sheet/set iron=3`. `+sheet/set <stat>=` frees the value.
2. Assets: take three, unless your game changed that, each with its first ability marked. `+sheet/asset <asset>`: `+sheet/asset hound`. `+sheet/asset <asset>=remove` gives one back.
3. A background vow: an extreme or epic vow that drives your character. `+vow/swear <vow>=epic`.

`+sheet/assets` lists the assets and `+sheet/assets <asset>` shows one's abilities.

For example:

`+sheet/set heart=2`

Output: `[SHEET] Done: Heart is 2 on Alice's sheet. Next: +sheet/set <stat>=<value>. Left to give: 2, 1 and 1.`

When every step is done, your sheet is complete. Once you are approved, staff change your stats.
