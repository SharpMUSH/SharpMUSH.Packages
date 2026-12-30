Wizards and sheet keepers (`softcode.brp.admin`, or the BRP Sheet Keeper role) read every sheet and change any character's at any time:

- `/set` takes `<name>/` first: `+sheet/set Alice/dodge=80`. A keeper sets a characteristic up to 99 and a skill up to 999, without points.
- `/hp`, `/pp` and `/coin` take `<name>=` first: `+sheet/coin Alice=+50 Inheritance`.
- `+sheet/mark <name>/<skill>` marks an experience check; `=remove` takes it off. `+sheet/improve <name>` rolls their checks.
- `+sheet/log <name>` shows their coin ledger; `+sheet/rebuild <name>` works their coin out again from it.
- `+sheet/revoke <name>/<n>` takes back one ledger entry; `+sheet/clear <name>` revokes them all, and character creation starts again.
- Keepers run any encounter.

`@role/assign <player>=brp-sheet-keeper` makes someone a keeper.
