A clock tracks progress towards a goal, or danger that grows. Clocks belong to the game, so anyone may read them.

- `+clock` lists the clocks; `+clock <name>` shows one.
- `+clock/new <name>=<segments>` starts one with 4, 6 or 8 segments.
- `+clock/tick <name>` fills a segment; `+clock/tick <name>=<n>` fills n, or empties some with a number below 0.
- `+clock/remove <name>` takes it away.

A success ticks a progress clock 1, 2 or 3 for a limited, standard or great effect. A consequence ticks a danger clock 1, 2 or 3 for a low, moderate or high risk. Only whoever started a clock, and sheet keepers, change it.

For example:

`+clock/tick alarm=2`

Output: `[CLOCK] Alice ticks a clock: Alarm [##..] 2/4`

**See also:** [[sheet|help:sheet-charge.sheet]] · [[check|help:sheet-charge.check]]
