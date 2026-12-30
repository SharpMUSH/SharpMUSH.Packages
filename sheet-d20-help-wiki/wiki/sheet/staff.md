Wizards and sheet keepers (`softcode.d20.admin`, or the D20 Sheet Keeper role) read every sheet and change any character's at any time:

- `/set`, `/advance`, `/gear` and `/use` take `<name>/` first: `+sheet/set Alice/level=4`. A keeper may set any score up to 30, any training, and give an advance without XP.
- `/damage`, `/heal` and `/coin` take `<name>=` first: `+sheet/coin Alice=+50`.
- `+sheet/xp <name>=+<n> [<reason>]` gives XP, `-<n>` takes, `<n>` sets: `+sheet/xp Alice=+10 Ended the siege`. `/coin` and `/gear` take a reason after the number too.
- `+sheet/log <name>` shows their XP, coin and gear ledgers; `+sheet/log <name>=xp` more of one. `+sheet/rebuild <name>` works their totals out again from those ledgers.
- `+sheet/ledger <name>` lists their entries. `+sheet/revoke <name>/<n>` takes one back.
- `+sheet/clear <name>` revokes their whole build, so character creation starts again. XP, hit points, coin and gear stay.

Every keeper change to the build is a new ledger entry, so nothing is lost: a revoke or clear is an entry too.

`@role/assign <player>=d20-sheet-keeper` makes someone a keeper.
