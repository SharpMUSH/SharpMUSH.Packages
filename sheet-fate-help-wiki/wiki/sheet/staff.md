Wizards and sheet keepers (`softcode.fate.admin`, or the Fate Sheet Keeper role) read every sheet and change any character's at any time:

- `+sheet <name>` shows a character's sheet.
- `/set`, `/aspect`, `/stunt`, `/stress` and `/consequence` take `<name>/` first: `+sheet/set Alice/fight=5`. A keeper may rate a skill up to +8. `+sheet/recover <name>` clears their stress.
- `+sheet/boxes <name>/<track>=<boxes>` gives one character a stress track of their own length, `=default` the game's again.
- `+sheet/award <name>[=<points>]` gives fate points, 1 unless you say, or takes them with a number below 0.
- `+sheet/refresh <name>` brings their fate points up to their refresh. `+sheet/refresh <name>=<n>` gives them a refresh of their own, `=default` the game's again.
- `+sheet/grant <name>/<what>=<n>` adds a grant to their ledger for a skill, a stress track or `refresh`: a plain number sets the value, `+<n>` or `-<n>` adds to it. `+sheet/grant Alice/fight=+1`.
- `+sheet/revoke <name>/<n>` takes away grant `<n>` of `+sheet/ledger <name>`.
- `+sheet/clear <name>` takes away their whole build: every grant, aspect and stunt, and what packages build, such as modes. They make the character again with `+chargen`, and what their awards bought is given back to spend again, except what the clear left alone. The award log keeps each spend, marked given back.
- `+sheet/milestone <name>[=<reason>]` and `+sheet/breakthrough <name>[=<reason>]` give an award. `+sheet/powerup <name>/refresh[=<reason>]` or `<name>/skill` gives a power-up.
- `+sheet/void <name>/<n>=<reason>` takes back what award `<n>` has not spent. The award stays on `+sheet/advances <name>`, marked void with your name and reason.
- `+sheet/advance <name>/<option> <what>[=<value>]` spends one of their awards for them.

`@role/assign <player>=fate-sheet-keeper` makes someone a keeper.
