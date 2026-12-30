What you salvage waits with the encounter until the GM keeps your copy.

- `+encounter/salvage <npc>` salvages a wrecked mech, vehicle or drone. A vehicle or drone breaks down into its Salvage Value in scrap of its Tech Level.
- A mech rolls on the Mech Salvage table: 2 to 5 is half its chassis's Salvage Value in scrap, 6 to 10 a system or module, 11 to 19 the chassis or one of them, 20 the chassis, a system and a module. `+encounter/salvage <npc>=<part>` takes what the roll allows.
- The GM gives what a Bio-Titan or a ruin yields with `+encounter/spoils <name>=<n> <tech>` (scrap) or `=<part>`.

`+encounter/keep <name>` keeps it: scrap goes into the Union Crawler's hold, parts onto the mech's salvage, damaged ([[+help mech/salvage|help:sheet-salvage-union.mech/salvage]]). Salvage not kept is lost when the encounter ends.

For example:

`+encounter/salvage 3`

Output: `[ENCOUNTER] Alice breaks #3 Hover Drone down into 3 Tech 4 scrap. It is Alice's once the GM keeps it.`
