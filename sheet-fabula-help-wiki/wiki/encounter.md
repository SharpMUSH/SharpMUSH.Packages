`+encounter` keeps an encounter's own copy of each character's HP, MP, IP and status effects. A fight, a chase or any scene can be one. While you are in the room where it runs, your damage, healing, spent IP and status effects go to the copy, so an encounter that runs for days never changes your sheet, another scene or another encounter.

- `+encounter` shows the encounter you are in, or the one here.
- `+encounter/start <title>` starts one in this room, with you as its GM.
- `+encounter/join [<n>]` takes a copy of your HP, MP, IP and status effects into it. A room can hold several encounters: give the number when it does.
- `+encounter/leave [<n>]` drops your copy.
- `+encounter/use [<n>]` picks which of your encounters in this room your commands use; with nothing, the last one you joined.

You can be in several encounters at once, each with its own copy. Anywhere else your sheet is used. When an encounter ends, your sheet has only what its GM kept. Fabula Points, experience and zenit are always your sheet's. Automated Duties roll on your sheet, never on a copy.

For example:

`+encounter/join`

Output: `[SHEET] Alice joins Goblin ambush (#3) with HP 56 of 56, MP 51 of 51, IP 6 of 6 and no status effects.`

See [[+help encounter/conflict|help:sheet-fabula.encounter/conflict]] and [[+help encounter/attack|help:sheet-fabula.encounter/attack]] for fights, [[+help encounter/gm|help:sheet-fabula.encounter/gm]], [[+help encounter/foes|help:sheet-fabula.encounter/foes]] and [[+help encounter/villains|help:sheet-fabula.encounter/villains]] for running one.
