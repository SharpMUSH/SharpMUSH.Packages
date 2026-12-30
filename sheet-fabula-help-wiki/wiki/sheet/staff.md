Wizards and sheet keepers (`softcode.fabula.admin`, or the JRPG Sheet Keeper role) read every sheet and change any character's at any time:

- `+sheet <name>` shows a character's sheet.
- `/set`, `/class`, `/skill`, `/levelup`, `/raise`, `/bonus`, `/buy` and `/bond` take `<name>/` first: `+sheet/class Alice/guardian=4`. A keeper's classes may go to the highest level.
- `+sheet/hp <name>=<n>`, and the other resources, traits and `/status` the same way; `+sheet/rest <name>`.
- `+sheet/ledger <name>` lists their ledger, and `+sheet/revoke <name>/<entry>` takes any entry off, saying what no longer adds up.
- `+sheet/award <name>=xp <n> <reason>` gives experience and `=zenit <n> <reason>` zenit; `-<n>` takes some back. The reason is the ledger entry's source, and the character is told.
- `+sheet/buy <name>/<item>=<cost>` spends their zenit.
- `+sheet/clear <name>=confirm` takes the build's entries off, so their attributes, classes, skills and bonuses start over and the experience spent on levels comes back, and takes them out of every encounter. Awards and zenit stay.
- A keeper runs any encounter as its GM: see [[+help encounter/gm|help:sheet-fabula.encounter/gm]].

`@role/assign <player>=fabula-sheet-keeper` makes someone a keeper.
