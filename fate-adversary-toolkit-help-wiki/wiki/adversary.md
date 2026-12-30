`+adversary` is a library of ready opposition for the Fate sheet's `+npc`: threats that soak up hits, hitters that deal them, bosses, and fillers that come in groups.

- `+adversary` lists the library; `+adversary <name>` shows one in full.
- `+adversary/make <name>[/<PCs' best skill>][=<new name>]` copies one into `+npc` as yours. Its ratings move up or down to match your PCs: the game sets their best skill (`+help adversary/settings`), and `/<rating>` overrides it for one copy.
- `+adversary/build <name>=<type> <skills>` makes one from the toolkit's recipe: [[+help adversary/build|help:fate-adversary-toolkit.adversary/build]].
- `+adversary/mob <filler>[=<how many>]` brings a group of fillers into the encounter you run: [[+help adversary/mob|help:fate-adversary-toolkit.adversary/mob]].
- `+adversary/stunts` lists quick stunts for an enemy who may not last past one fight.

What you make is an ordinary NPC: `+npc`, `+npc/aspect`, `+npc/stunt` and `+encounter/npc` work on it. `+npc/set <npc>/type=`, `lock=`, `key=` and `limit=` set its type, a resistance and a limitation ([[+help obstacle/constraints|help:fate-adversary-toolkit.obstacle/constraints]]).

For example:

`+adversary/make baron/4=Baron`

Output: `[ADVERSARY] Done: You make Baron, a boss, its ratings raised 1 step for PCs whose best skill is Great (+4). +npc Baron shows it, and +encounter/npc Baron brings it into an encounter. +countdown/start Baron von Darkness starts its countdown.`

[[+help adversary/credits|help:fate-adversary-toolkit.adversary/credits]] names the source this is based on.

**See also:** [[obstacle|help:fate-adversary-toolkit.obstacle]] · [[countdown|help:fate-adversary-toolkit.countdown]] · [[npc|help:sheet-fate.npc]]
