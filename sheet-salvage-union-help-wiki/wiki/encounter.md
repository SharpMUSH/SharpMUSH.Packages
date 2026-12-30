An encounter keeps its own copy of each member's HP, AP, mech SP, EP and heat, re-rolls and uses. A fight that runs for days, or two scenes at once, never changes the sheet itself.

- `+encounter/start [<title>]` starts one in your room and makes you its GM. A room can hold several; each has a number.
- `+encounter/join [<n>]` takes a copy of your sheet into one. `+encounter/leave [<n>]` drops your copy.
- `+encounter [<n>]` shows its members and their copies.
- `+encounter/use <n>` picks which one you play in, when you have joined several here.

While you are in the encounter's room, `+sheet/hp`, `+check` and the rest change the copy; anywhere else they change your sheet. Duties always use the sheet itself.

The GM runs it:

- `+encounter/add <name>[=<n>]` and `/remove <name>[=<n>]` bring someone in or take them out.
- `+encounter/keep <name>[=<n>]` writes that member's copy onto their sheet.
- `+encounter/end [<n>]` ends it. A copy nobody kept is dropped.

See [[+help encounter/npcs|help:sheet-salvage-union.encounter/npcs]], [[+help encounter/rounds|help:sheet-salvage-union.encounter/rounds]] and [[+help encounter/salvage|help:sheet-salvage-union.encounter/salvage]].

For example:

`+encounter/start Scrap run`

Output: `[ENCOUNTER] Alice starts encounter #1 Scrap run. +encounter/join 1 takes part with a copy of your sheet. What happens to it stays in the encounter unless the GM keeps it.`

**See also:** [[sheet|help:sheet-salvage-union.sheet]] · [[check|help:sheet-salvage-union.check]]
