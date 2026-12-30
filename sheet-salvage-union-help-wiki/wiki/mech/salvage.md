Parts you salvage in an encounter ([[+help encounter/salvage|help:sheet-salvage-union.encounter/salvage]]) arrive damaged once the GM keeps them. `+mech` lists them under Salvage.

- Downtime repairs every damaged part of the Union Crawler's Tech Level or lower in its Mech Bay.
- `+mech/install <part>` fits a repaired system or module; `+mech/chassis <chassis>` rebuilds your mech on a repaired chassis.
- `+mech/breakdown <part>` breaks a salvaged part down, damaged or repaired, into its Salvage Value in scrap of its Tech Level, for the crawler's hold.

Every step is a ledger entry: `+sheet/ledger` shows it.

For example:

`+mech/breakdown red laser`

Output: `[MECH] Done: Alice breaks down Red Laser into 3 Tech 1 scrap for the Union Crawler's hold.`
