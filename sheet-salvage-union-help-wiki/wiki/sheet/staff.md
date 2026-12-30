Wizards and sheet keepers (`softcode.salvage.admin`, or the Salvage Union Sheet Keeper role) read every sheet and change any pilot's at any time, without spending TP:

- The `+sheet` and `+mech` switches take `<name>/` first: `+sheet/learn Alice/jury rig`, `+mech/install Alice/red laser`.
- The meters and texts take `<name>=` first: `+sheet/tp Alice=+1` awards a training point.
- `+sheet/max <name>/<hp, ap or slots>=<n>` changes a pilot's most.
- `+sheet/tp <name>=+<n> <reason>` awards Training Points, such as the one a week of training in the Pilot Bay gives. `+sheet/downtime <name>` runs a pilot's downtime.
- `+sheet/take <name>/<equipment>` and `+mech/install <name>/<part>` give what a pilot found, free; the ledger shows who gave it.
- `+crawler/name`, `/type`, `/weapon <system>`, `/tech <n>`, `/sp` and `/pool` run the Union Crawler, and `+crawler/scrap <tech>=+<n> <reason>` adds scrap to its hold; `+crawler/ledger` keeps every change. `+crawler/upkeep` pays 5 scrap of its Tech Level into the upgrade pool, or rolls on the deterioration table; `+crawler/upgrade` raises its Tech Level when the pool is full.

- `+sheet/revoke <name>/<n>` takes back entry `<n>` of their ledger and pays back the TP it cost; `+sheet/revoke <name>/T<n>` takes back a Training Point entry; `+sheet/clear <name>` takes back the whole build, so they build the sheet again with the TP it cost.
- `+sheet/rebuild <name>` writes a sheet and its TP again from the two ledgers, and `+crawler/rebuild` the crawler's hold, pool and Tech Level from its ledger.
- `+encounter/end`, `/keep`, `/add` and `/remove` work on any encounter.

`@role/assign <player>=salvage-sheet-keeper` makes someone a keeper.
