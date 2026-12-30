Wizards and sheet keepers (`softcode.pbta.admin`, or the PbtA Sheet Keeper role) read every sheet and change any character's at any time:

- `/set`, `/take`, `/drop` and `/advance` take `<name>/` first: `+sheet/set Alice/str=3`. A keeper may set a stat up to the highest, give a move from any playbook, and give an advance without XP.
- `/playbook`, `/forward` and `/ongoing` take `<name>=` first: `+sheet/playbook Alice=wayfarer`.
- `+sheet/xp <name>=+<n> [<reason>]` gives XP, `-<n>` takes, `<n>` sets: `+sheet/xp Alice=+1 Ended the siege`. `+sheet/log <name>` shows their XP ledger; `+sheet/rebuild <name>` works their XP out again from it.
- `+sheet/ledger <name>` lists their entries. `+sheet/revoke <name>/<n>` takes one back.
- `+sheet/clear <name>` revokes their whole build, so character creation starts again. XP, forward, ongoing and hold stay.

Every keeper change is a new ledger entry, so nothing is lost: a revoke or clear is an entry too.

`@role/assign <player>=pbta-sheet-keeper` makes someone a keeper.
