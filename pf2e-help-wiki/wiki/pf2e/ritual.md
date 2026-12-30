`+ritual <ritual>[ at <rank>][ using <skill>][ for level <n>][ vs <DC>][=<secondary caster>[ with <skill>], ...]`

- You perform a ritual your sheet knows; `+ritual` alone lists them. Staff add one with `+build/ritual <ritual>` and take it off with `+build/unritual <ritual>`.
- You are the primary caster: a ritual's rank is at most half your level, rounded up, and its primary check needs the proficiency it names. `using <skill>` picks the skill when it names several; otherwise your best one.
- Name as many secondary casters as it takes, here with you. Each rolls the secondary check for their place in its list, or the one you give with `with <skill>`.
- A secondary critical success gives the primary check a +2 circumstance bonus, a failure a -4 circumstance penalty, and a critical failure the penalty and a result one degree worse.
- The DC is a very hard DC for the ritual's rank, unless the GM gives one with `vs <DC>`.
- The cost comes from your money: its gp times the rank, the target's level (`for level <n>`) or the secondary casters where the ritual says. A cost in materials without a price is left to the GM.
- The outcome shows the ritual's text for the result.

Example:

`+ritual consecrate vs 12=Brom, Tess`

Output:

```
[PF2E] Wren performs Consecrate (casting time 3 days, cost 40 gp paid).
Brom Crafting: 1d20[16] + 4 = 20 vs DC 12: Success.
Tess Performance: 1d20[5] + 1 = 6 vs DC 12: Failure.
Wren Religion: 1d20[18] + 2 = 20 (-4 circumstance) vs DC 12: Success.
Success: The consecration succeeds.
```

**See also:** [[pf2e/spells|help:pf2e.pf2e/spells]] · [[pf2e/cast|help:pf2e.pf2e/cast]]
