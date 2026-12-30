A clock tracks progress against something: a guard growing suspicious, a ritual nearly done. Clocks belong to the game, so anyone may read them.

- `+clock` lists the clocks; `+clock <name>` shows one.
- `+clock/new <name>=<segments>` starts one with 4, 6, 8 or 12 segments.
- `+clock/tick <name>` fills a segment; `+clock/tick <name>=<n>` fills n, or empties some with a number below 0.
- `+clock/remove <name>` takes it away.

Only whoever started a clock, and sheet keepers, change it.

For example:

`+clock/tick alarm=2`

Output: `[CLOCK] Alice ticks a clock: Alarm [##..] 2/4`

**See also:** [[sheet|help:sheet-fitd.sheet]] · [[check|help:sheet-fitd.check]]
