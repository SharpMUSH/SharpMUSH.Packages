The Core Book's NPCs, vehicles, drones and Bio-Titans, with their actions:

- `+encounter/bestiary [<group or npc>]` lists them, a group (Meld, Vehicles, Bio-Titans, Drones, Creatures, People, Squads), or reads one.
- `+encounter/stat <npc>` reads one in your encounter, with its HP or SP now.

The GM runs them:

- `+encounter/npc [<count>] <npc>[=<n>]` adds them: `+encounter/npc 3 raider`. Each gets a number.
- `+encounter/npc <chassis>` adds an enemy mech on that chassis, and `+encounter/fit <npc>=<system or module>` arms it within its slots.
- `+encounter/act <npc>[/<action>][=<target>[/pilot]]` rolls its action on the NPC Action table. An attack rolls once for each Multi-Attack and takes its damage from the target's copy on 6 or more, double on a 20. A mech takes the hit unless `/pilot` is given, and half of HP damage; a pilot takes double SP damage.
- `+encounter/heal <npc>=<n>` gives back HP or SP, such as for a reaction that turns a hit away.

For example:

`+encounter/npc 2 raider`

Output: `[ENCOUNTER] Alice adds #1 Raider and #2 Raider to #1 Scrap run.`
