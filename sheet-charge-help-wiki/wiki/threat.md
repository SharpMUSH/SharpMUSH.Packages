`+threat` is the game's list of threats for GMs to bring into encounters: a gang, a beast, a storm, a locked vault. Anyone may read it.

- `+threat` lists them; `+threat <name>` shows one, with its description and moves.
- `+threat/new <name>=<segments> <risk> <effect>` adds one: 4, 6 or 8 segments to overcome it, the risk of acting against it, and the effect members get: `+threat/new Dockside thugs=6 moderate standard`.
- `+threat/desc <name>=<text>` describes it.
- `+threat/moves <name>=<move>|<move>` lists what it does when a roll against it goes badly.
- `+threat/remove <name>` takes it off the list. Encounters keep their copies.

Only sheet keepers change the list. [[+help encounter/threats|help:sheet-charge.encounter/threats]] covers using them.

For example:

`+threat/new Ash wolf=8 high limited`

Output: `[THREAT] Done: Ash wolf is a threat: 8 segments, high risk, limited effect. +threat/desc and +threat/moves describe it.`

**See also:** [[encounter|help:sheet-charge.encounter]] · [[clock|help:sheet-charge.clock]]
