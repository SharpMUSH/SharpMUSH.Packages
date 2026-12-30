A conflict is an encounter run in turns. The two sides, the characters and the foes, take turns one creature at a time: a character acts, then a foe, then a character, until one side has no turns left and the other takes the rest. A round ends when everyone has acted. An elite foe takes two turns a round, a champion as many as its number.

- `+encounter/initiative`, before the GM begins, rolls Dexterity + Insight with your Initiative modifier against the foes' best Initiative. On a success the characters act first.
- `+encounter` shows the battle screen: the round, whose turn it is, the foes, the party and, on your turn, your commands. See [[+help encounter/screen|help:sheet-fabula.encounter/screen]].
- `+encounter/turn` ends your turn after an action other than an attack. `+encounter/guard` guards: resistant to every damage type and +2 to opposed checks until your next turn.

See [[+help encounter/attack|help:sheet-fabula.encounter/attack]] for attacks and damage, [[+help encounter/foes|help:sheet-fabula.encounter/foes]] and [[+help encounter/villains|help:sheet-fabula.encounter/villains]] for the GM.

For example:

`+encounter/initiative`

Output: `[SHEET] Dana rolls Initiative against the foes' best: Dexterity + Insight: d10[4] + d8[3] - 3 = 4 vs 9: a failure, high roll 4 (roll 2778). The foes act first when the GM begins the conflict.`

`+encounter/guard`

Output: `[SHEET] Finn guards: resistant to every damage type and +2 to opposed checks until their next turn. Round 1: the foes' turn. Bramble Imp A and Bramble Imp B have turns left.`
