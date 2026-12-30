The GM plays the NPCs in an encounter:

- `+encounter/roll <npc>/<skill>[+<n>][=<opposition>]` rolls for one where the room sees it.
- `+encounter/harm <name>[/<track>]=<shifts>` lands a hit. An NPC marks its stress boxes, one shift each, and is taken out when what is left is more than its consequences take. A player is told what to mark.
- `+encounter/stress <npc>/<track>=<box>` marks a box, or clears a marked one. `=clear` clears the track.
- `+encounter/consequence <npc>/<slot>=<aspect>` gives an NPC a consequence. Empty clears it.
- `+encounter/out <name>[=<what happens>]` takes someone out, or says what happened to them. With nothing after it, one who is out comes back in.
- `+encounter/concede <npc>` concedes for an NPC. A major NPC banks a fate point, and one for each consequence it took. They go to your pool the next time you bring it in.
- `+encounter/victory <name>[=<n>]` gives a victory in a contest, 2 for success with style. Three wins it.

For example:

`+encounter/harm thug 3=4`

Output: `[SHEET] Thug 3 takes a hit of 4 shifts. Physical stress box 1 takes 1, and the 3 shifts left are more than it can take: taken out.`
