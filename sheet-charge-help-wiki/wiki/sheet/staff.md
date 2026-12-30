Wizards and sheet keepers (`softcode.charge.admin`, or the Charge Sheet Keeper role) read every sheet and change any character's at any time:

- `+sheet <name>` shows a character's sheet.
- `/set`, `/detail`, `/advance` and `/talent` take `<name>/` first: `+sheet/set Alice/muscle=3`. A keeper may put up to 4 dots in an action, past the starting dots.
- `+sheet/momentum <name>=<n>`, `+sheet/stress <name>=<n>` and `+sheet/condition <name>=<condition>` change those.
- `+sheet/milestone <name>=<n>/<reason>` gives milestones, or takes them with a number below 0. The reason goes on the milestones ledger: `+sheet/milestone Alice=1/Finished the docks job`. A wrong grant is corrected with a negative one.
- `+sheet/talent <name>/<talent>=remove` takes a talent off and gives the milestone back.
- `+sheet/revoke <name>/<entry>` undoes an entry on a character's ledger: `+sheet/revoke Alice/3`. `+sheet/ledger <name>` numbers them. A clear is not undone.
- `+sheet/clear <name>=confirm` starts a sheet over: one ledger entry clears the build, and the details, momentum, stress and condition are wiped. It takes the character out of every encounter. The milestones ledger stays, so every milestone earned is there to spend again.
- Keepers run any encounter as its GM, and tick and remove anyone's clocks.

`@role/assign <player>=charge-sheet-keeper` makes someone a keeper.
