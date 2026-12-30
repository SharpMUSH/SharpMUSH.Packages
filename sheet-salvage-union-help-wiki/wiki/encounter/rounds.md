Group Initiative runs a fight in rounds. Pilots and NPCs alternate, one at a time, until everyone has taken a turn.

- `+encounter/initiative` starts a round with a roll on the Group Initiative table, which says who acts first.
- `+encounter/turn` marks your turn taken; the GM marks anyone's, or an NPC's: `+encounter/turn 2`. An NPC's turn action marks its turn too.
- `+encounter` shows who has still to act. When everyone has, the next `+encounter/initiative` starts the next round.
- `+encounter/hit <npc>=<damage> [HP or SP]` hits an NPC. An HP NPC takes double SP damage, an SP one half of HP damage. At 0 it is down, or wrecked.

For example:

`+encounter/hit 2=3 SP`

Output: `[ENCOUNTER] Alice hits #2 Raider for 3 SP. #2 Raider takes 6 HP: 0/3. #2 Raider is down.`
