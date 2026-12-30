`+crawler` shows the Union Crawler the pilots share: its Tech Level, SP, upkeep, upgrade pool, weapon and scrap.

- `+crawler/unload` moves the scrap your mech carries into the crawler's hold.
- `+crawler/trade <n> <tech>=<tech>` trades scrap at the Trading Bay, each piece worth its Tech Level: `+crawler/trade 4 1=2` makes 4 Tech 1 into 2 Tech 2.
- `+crawler/bay [<bay>]` reads one of its bays.
- `+crawler/ledger` lists every change to the hold, the upgrade pool and the Tech Level: what changed, for whom, by whom and when.

The hold pays for parts (`+mech/craft`) and the crawler's upkeep. Staff add scrap with `+crawler/scrap <tech>=+<n> <reason>`.

For example:

`+crawler/unload`

Output: `[CRAWLER] Alice unloads 3 Tech 1 scrap into the Union Crawler.`

**See also:** [[sheet|help:sheet-salvage-union.sheet]] · [[mech|help:sheet-salvage-union.mech]]
