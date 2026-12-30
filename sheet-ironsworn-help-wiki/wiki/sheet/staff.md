Wizards and sheet keepers (`softcode.ironsworn.admin`, or the Ironsworn Sheet Keeper role) read every sheet and change any character's at any time:

- `/set`, `/asset`, `/upgrade` and `/companion` take `<name>/` first: `+sheet/set Alice/iron=4`. A keeper sets a stat from 1 to 5, and gives assets and abilities without experience. `+sheet/asset <name>/<asset>=remove` takes one away.
- The meters take `<name>=` first: `+sheet/health Alice=-2`.
- `+sheet/xp <name>=+<n> [<reason>]` gives experience, `-<n>` takes, `<n>` sets: `+sheet/xp Alice=+2 Saved the village`.
- `+sheet/log <name>` shows their experience ledger; `+sheet/rebuild <name>` works their experience out again from it.
- The `+vow` switches take `<name>/` first: `+vow/mark Alice/Find my brother`.
- `+sheet/revoke <name>/<n>` takes back one ledger entry; `+sheet/clear <name>` revokes them all, and character creation starts again.
- Keepers run any encounter.

`@role/assign <player>=ironsworn-sheet-keeper` makes someone a keeper.
