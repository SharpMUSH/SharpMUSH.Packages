`+npc` keeps the opposition you bring into encounters: thugs, monsters, rivals, giant robots. Each player keeps their own, and sheet keepers change any.

- `+npc` lists the NPCs you may use. `+npc <name>` shows one.
- `+npc/create <name>[=minor|major]` makes one. A minor NPC has one stress box and no consequences, so a good hit takes it out. A major one has every stress track and consequence a player has.
- `+npc/skill <npc>/<skill>=<rating>` rates a skill: `+npc/skill thug/fight=fair`. Every other skill is Mediocre (+0).
- `+npc/aspect <npc>/<1 to 5>=<aspect>` and `+npc/stunt <npc>/<1 to 5>=<stunt>` write its aspects and stunts. Empty clears one.
- `+npc/stress <npc>/<track>=<boxes>` sets how many stress boxes it has, 0 to 10. `+npc/consequences <npc>=<slots>`, `all` or `none` sets its consequence slots.
- `+npc/set <npc>/<field>=<value>` sets a field a package adds, such as a scale.
- `+npc/share <npc>` lets every GM use it, or only you again. `+npc/destroy <npc>` removes it.

An encounter takes a copy, so a change here never reaches a fight already going.

For example:

`+npc/create Baron Vex=major`

Output: `[SHEET] Done: You make Baron Vex, a major NPC. +npc/skill, /aspect, /stunt and /stress fill it in, and +npc Baron Vex shows it.`

**See also:** [[encounter|help:sheet-fate.encounter]]
