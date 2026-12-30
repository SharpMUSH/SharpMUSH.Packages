A partial success or a bad outcome brings a consequence. The GM picks one with `+encounter/consequence <name>=<kind>`, and its rating is the roll's risk: 1 low, 2 moderate, 3 high.

- `stress`: the member takes stress equal to the rating. A full stress clock takes them out of the encounter until the GM uses `+encounter/return`.
- `complication <danger>`: the danger clock ticks by the rating. With one danger clock, its name may be left out.
- `effect`: reduced effect. The threat rolled against loses one segment of that roll's progress.
- `risk`: escalated risk. The threat rolled against goes up one risk.
- `lost`: a lost opportunity. That action won't do it; the member tries another.

The consequence waits until it is answered:

- `+encounter/accept` takes it.
- `+check/determination <momentum>` resists it: 1 to 3 it happens, 4 or 5 it is reduced (one less stress or segment, or as the GM says), a 6 avoids it, and two 6s also lower the risk of your next roll there.
- `+encounter/protect <name>` takes a friend's consequence on yourself, to accept or resist.

For example:

`+encounter/consequence Alice=stress`

Output: `[ENCOUNTER] Keeper gives Alice a consequence: 2 stress. Alice takes it with +encounter/accept, resists it with +check/determination <momentum>, or a friend takes it with +encounter/protect Alice.`
