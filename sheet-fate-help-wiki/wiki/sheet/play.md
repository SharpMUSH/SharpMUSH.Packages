In play you keep your own stress, consequences and fate points:

- `+sheet/stress <track>=<box>` marks a stress box: `+sheet/stress physical=2`. `+sheet/stress <track>=clear` empties the track.
- `+sheet/recover` clears every stress box, once a scene is over.
- `+sheet/consequence <slot>=<aspect>` takes a consequence: `+sheet/consequence mild=Bruised ribs`. Leave the aspect out to clear it.
- `+sheet/spend [<what for>]` spends a fate point where the room sees it: `+sheet/spend Invoking Owes the Duke`.

For example:

`+sheet/spend Invoking Never leaves a friend`

Output: `[SHEET] Alice spends a fate point: Invoking Never leaves a friend. 2 left.`

Staff give fate points back at the start of a session, up to your refresh. While you are in an encounter in the room you are in, these commands change the encounter's copy instead of your sheet: see [[+help encounter|help:sheet-fate.encounter]].
