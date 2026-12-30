Wizards and sheet keepers (`softcode.fitd.admin`, or the FitD Sheet Keeper role) read every sheet and change any character's at any time:

- `/set`, `/advance`, `/trauma` and `/harm` take `<name>/` first: `+sheet/set Alice/hunt=4`. A keeper rates an action up to 4 and gives an advance without XP.
- `/stress` and `/coin` take `<name>=` first: `+sheet/coin Alice=+4 Score payout`.
- `+sheet/xp <name>/<attribute>=+<n> [<reason>]` gives XP, `-<n>` takes, `<n>` sets: `+sheet/xp Alice/prowess=+2 Won the duel`.
- `+sheet/log <name>` shows their XP and coin ledgers; `+sheet/log <name>=xp` more of one. `+sheet/rebuild <name>` works their totals out again from those ledgers.
- `+sheet/trauma <name>/<trauma>=remove` takes a trauma off.
- `+sheet/revoke <name>/<n>` takes back one ledger entry; `+sheet/clear <name>` revokes them all, and character creation starts again.
- Keepers run any encounter, and tick and remove anyone's clocks.

`@role/assign <player>=fitd-sheet-keeper` makes someone a keeper.
