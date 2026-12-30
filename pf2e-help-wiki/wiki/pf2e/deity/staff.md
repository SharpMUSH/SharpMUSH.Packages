Pathfinder's own deities are Paizo's, so each game keeps a table of its own. Staff fill it in.

- `+deity/samples` adds nine sample deities with names of their own, such as Solenne the Dawnmother and Brannoch Stormfist. Change them, or use them as worked examples.
- `+deity/create <name>` adds a deity.
- `+deity/set <deity>/<field>=<value>` fills one field. An empty value clears it.
- `+deity/destroy <deity>` removes one. A character who chose it gets nothing from it until it is added again.

## Fields

- `font`: `heal`, `harm`, `heal harm` or `none`.
- `sanctification`: `none`, or `can` or `must` with `holy`, `unholy` or both: `can holy`.
- `domains` and `alternate`: domains from Player Core, such as `fire healing sun truth`.
- `weapon`: weapon names separated by `|`, or `fist`.
- `skill`: one skill, such as `medicine`.
- `spells`: `<rank> <spell>` separated by `|`: `1 Breathe Fire|3 Fireball`.
- `name`, `title` and `text`: what `+deity <name>` shows. Put edicts and anathema in the text.

Example:

`+deity/set Solenne/domains=fire healing sun truth`

Output: `[PF2E] Done: Solenne: domains set to Fire, Healing, Sun, and Truth.`

**See also:** [[pf2e/deity|help:pf2e.pf2e/deity]] · [[pf2e/staff|help:pf2e.pf2e/staff]]
