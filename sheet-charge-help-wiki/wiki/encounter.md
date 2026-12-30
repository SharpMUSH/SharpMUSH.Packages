An encounter is a fight, chase or other scene that keeps its own copy of each member's sheet. Rolls and changes made in it touch only that copy, so a fight that runs for days never changes your sheet or another scene.

- `+encounter` shows the encounter you are in here, or lists every open one. `+encounter <n>` shows one.
- `+encounter/start [<title>]` starts one in this room. You run it as its GM.
- `+encounter/join [<n>]` joins with a copy of your dots, talents, momentum, stress and condition, taken now. Give the number when the room holds more than one.
- `+encounter/leave [<n>]` drops your copy. Nothing from it goes back to your sheet.
- `+encounter/use <n>` picks which of your encounters here your rolls and changes go to.

- `+check <action>=vs <threat>` rolls against a threat in it: [[+help encounter/threats|help:sheet-charge.encounter/threats]].
- `+encounter/accept` and `+encounter/protect <name>` answer a consequence: [[+help encounter/consequences|help:sheet-charge.encounter/consequences]].

A room may hold several encounters, and you may be in several. Your copy is used while you are in the room where its encounter runs: the one you picked with `/use`, else the one you joined last. Anywhere else, your sheet is used. Milestones, the ledger and Duties always use your sheet.

For example:

`+encounter/join`

Output: `[ENCOUNTER] Alice joins encounter 4: Docks fight. Rolls and changes there use a copy of their sheet.`

See [[+help encounter/gm|help:sheet-charge.encounter/gm]] for running one.

**See also:** [[sheet|help:sheet-charge.sheet]] · [[check|help:sheet-charge.check]] · [[threat|help:sheet-charge.threat]]
