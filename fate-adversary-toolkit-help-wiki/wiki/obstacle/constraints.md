Constraints change how the PCs must deal with an adversary.

- A **resistance** is a lock, an aspect saying what it is immune to, and a key, the one thing that gets past it. `+obstacle/lock <obstacle>=<lock>[/<key>]` sets one on an obstacle, and nobody overcomes or disables it until the GM clears it with `+obstacle/lock <obstacle>=`. On an NPC: `+npc/set <npc>/lock=<lock>` and `+npc/set <npc>/key=<key>`.
- A **limitation** is a fact or aspect that makes the obvious approach a bad idea, such as a werewolf who is a PC's son: `+npc/set <npc>/limit=<limitation>`.
- A **countdown** makes it urgent: [[+help countdown|help:fate-adversary-toolkit.countdown]].

Use one resistance at a time, and one or two limitations an adventure: they are there to make a foe memorable, not to stop play.

For example:

`+obstacle/lock Razor Wire=Electrified/Cut the power at the junction box`

Output: `[OBSTACLE] Done: Razor Wire is Electrified: nobody overcomes or disables it without the key: Cut the power at the junction box`
