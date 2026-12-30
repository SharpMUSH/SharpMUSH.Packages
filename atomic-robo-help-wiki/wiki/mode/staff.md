Sheet keepers (`softcode.fate.admin`, or the Fate Sheet Keeper role) change anyone's modes at any time:

- `/set`, `/focus`, `/unfocus`, `/stress`, `/mega` and `/weakness` take `<name>/` first: `+mode/set Alice/robot=good`.
- `+mode/points <name>=<points>` gives one character a skill point total of their own, `=default` the game's again.
- `+machine/set <name>/<field>=<value>`, `+machine/scrap <name>` and the `/catch`, `/flaw` and `/drop` switches of `+invent` work on anyone's.
- `+brainstorm/next` and `+brainstorm/stop` work on anyone's brainstorm.

The modes go into the Fate sheet's ledger as grants, so `+check`, `+sheet` and Duties read the same numbers, and `+sheet/grant` adds a bonus of your own that stays when the modes change. `+sheet/clear <name>` takes the modes away with the rest of the build.
